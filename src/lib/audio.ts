import { musicFor } from './music';
import { loadPrefs } from './prefs';
import { SFX_NAMES, sfxFor, type SfxName } from './sfx';

export type { SfxName };

let ctx: AudioContext | null = null;
let musicGain: GainNode | null = null;
let sfxGain: GainNode | null = null;
let timer: ReturnType<typeof setInterval> | null = null;
let fileSource: AudioBufferSourceNode | null = null;
let step = 0;
let music = true;
let sfxOn = true;
let worldId = 'classic';
let activeWorld: string | null = null;
let loadingWorld: string | null = null;
let loadToken = 0;
let primed = false;

const buffers = new Map<string, AudioBuffer>();
const decoding = new Map<string, Promise<AudioBuffer>>();
const bytes = new Map<string, Promise<ArrayBuffer>>();

const BASS = [110, 110, 146.83, 110, 164.81, 110, 130.81, 98];

/**
 * The Classic file is already mastered to about -20 LUFS (peak about 0.40).
 * SFX oscillators peak between 0.04 and 0.06, so this bus gain keeps the
 * loop under them. The file itself is not attenuated or re-encoded.
 */
const MUSIC_GAIN = 0.08;

/**
 * Clips peak around -4 dBFS. This bus gain lands that peak near 0.06, the
 * same range as the synth oscillators, so a file effect sits over the music
 * bus the way the synth already does. The file itself is not attenuated.
 */
const SFX_GAIN = 0.09;

/** Listed clips that failed to fetch or decode. Later plays use the synth. */
const failedClips = new Set<string>();

function prefs() {
  const p = loadPrefs();
  music = p.music;
  sfxOn = p.sfx;
}

function webAudio(): typeof AudioContext | undefined {
  if (typeof window === 'undefined') return undefined;
  return window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
}

function ensure(): AudioContext | null {
  const AC = webAudio();
  if (!AC) return null;
  if (!ctx) ctx = new AC();
  if (!musicGain) {
    musicGain = ctx.createGain();
    musicGain.gain.value = MUSIC_GAIN;
    musicGain.connect(ctx.destination);
  }
  if (!sfxGain) {
    sfxGain = ctx.createGain();
    sfxGain.gain.value = SFX_GAIN;
    sfxGain.connect(ctx.destination);
  }
  return ctx;
}

function busyWith(id: string): boolean {
  return activeWorld === id && (fileSource != null || timer != null || loadingWorld === id);
}

function haltPlayback(): void {
  if (timer != null) {
    clearInterval(timer);
    timer = null;
  }
  const src = fileSource;
  fileSource = null;
  if (!src) return;
  try {
    src.stop();
  } catch {
    /* already stopped */
  }
  try {
    src.disconnect();
  } catch {
    /* already disconnected */
  }
}

export function syncAudio(): void {
  prefs();
  if (!music) stopMusic();
  else if (ctx) startMusic();
}

/** First tap creates the audio context. Later taps resume it if the OS suspended it. */
export function unlock(): void {
  prefs();
  const audio = ensure();
  if (!audio) return;
  if (audio.state === 'suspended') void audio.resume();
  if (!primed) {
    primed = true;
    // A one-sample buffer started in the gesture keeps iOS unlocked while a file decodes.
    const silence = audio.createBuffer(1, 1, audio.sampleRate);
    const kick = audio.createBufferSource();
    kick.buffer = silence;
    kick.connect(audio.destination);
    kick.start();
  }
  warmSfx(worldId);
  if (music) startMusic();
}

/** Follow the world on screen. Before the first tap this remembers the id and prefetches that world's audio. */
export function playForWorld(id: string): void {
  worldId = id || 'classic';
  if (typeof window === 'undefined') return;
  prefs();
  const url = musicFor(worldId);
  if (music && url) void prefetch(url);
  warmSfx(worldId);
  if (!ctx || !music || busyWith(worldId)) return;
  startMusic();
}

export function stopMusic(): void {
  loadToken += 1;
  loadingWorld = null;
  activeWorld = null;
  haltPlayback();
}

function startMusic(): void {
  if (!ctx || !music) return;
  const id = worldId;
  if (busyWith(id)) return;
  const url = musicFor(id);
  if (url) void startFile(id, url);
  else startSynth(id);
}

function startSynth(id: string): void {
  if (activeWorld === id && timer != null && fileSource == null && loadingWorld == null) return;
  loadToken += 1;
  loadingWorld = null;
  haltPlayback();
  activeWorld = id;
  if (!ctx) return;
  timer = setInterval(() => {
    if (!music || !ctx) return;
    const f = BASS[step % BASS.length];
    tone(f / 2, 0.16, 'square', 0.028);
    if (step % 2 === 0) tone(f, 0.07, 'square', 0.018);
    step += 1;
  }, 333);
}

function prefetch(url: string): void {
  void loadBytes(url).catch(() => {});
}

function loadBytes(url: string): Promise<ArrayBuffer> {
  const existing = bytes.get(url);
  if (existing) return existing;
  const job = fetch(url).then((res) => {
    if (!res.ok) throw new Error(String(res.status));
    return res.arrayBuffer();
  });
  job.catch(() => {
    if (bytes.get(url) === job) bytes.delete(url);
  });
  bytes.set(url, job);
  return job;
}

function loadBuffer(url: string, audio: AudioContext): Promise<AudioBuffer> {
  const hit = buffers.get(url);
  if (hit) return Promise.resolve(hit);
  const existing = decoding.get(url);
  if (existing) return existing;
  const job = loadBytes(url)
    .then((raw) => audio.decodeAudioData(raw.slice(0)))
    .then((buffer) => {
      buffers.set(url, buffer);
      decoding.delete(url);
      return buffer;
    })
    .catch((err: unknown) => {
      decoding.delete(url);
      throw err;
    });
  decoding.set(url, job);
  return job;
}

async function startFile(id: string, url: string): Promise<void> {
  const token = ++loadToken;
  haltPlayback();
  activeWorld = id;
  loadingWorld = id;
  const audio = ctx;
  if (!audio) return;
  try {
    const buffer = await loadBuffer(url, audio);
    if (token !== loadToken || !music || ctx !== audio) return;
    if (audio.state === 'suspended') await audio.resume();
    if (token !== loadToken || !music || ctx !== audio) return;
    if (!musicGain) return;
    const src = audio.createBufferSource();
    src.buffer = buffer;
    src.loop = true;
    src.connect(musicGain);
    src.onended = () => {
      if (fileSource === src) fileSource = null;
    };
    src.start();
    fileSource = src;
    loadingWorld = null;
    activeWorld = id;
  } catch {
    if (token !== loadToken || !music) return;
    loadingWorld = null;
    startSynth(id);
  }
}

function tone(freq: number, dur: number, type: OscillatorType, gain: number): void {
  if (!ctx) return;
  const o = ctx.createOscillator();
  const g = ctx.createGain();
  o.type = type;
  o.frequency.value = freq;
  g.gain.setValueAtTime(gain, ctx.currentTime);
  g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + dur);
  o.connect(g);
  g.connect(ctx.destination);
  o.start();
  o.stop(ctx.currentTime + dur + 0.02);
}

export function sfx(name: SfxName): void {
  prefs();
  if (!sfxOn || !ctx) return;
  const url = sfxFor(worldId, name);
  if (!url) {
    synthSfx(name);
    return;
  }
  startClip(name, url);
}

function warmSfx(id: string): void {
  for (const name of SFX_NAMES) {
    const url = sfxFor(id, name);
    if (!url || failedClips.has(url)) continue;
    if (!ctx) {
      prefetch(url);
      continue;
    }
    const audio = ctx;
    void loadBuffer(url, audio).catch(() => {
      failedClips.add(url);
    });
  }
}

function startClip(name: SfxName, url: string): void {
  if (failedClips.has(url)) {
    synthSfx(name);
    return;
  }
  const audio = ctx;
  if (!audio) return;
  const hit = buffers.get(url);
  if (hit) {
    playClip(hit, name);
    return;
  }
  void loadBuffer(url, audio)
    .then((buffer) => {
      if (!sfxOn || ctx !== audio) return;
      playClip(buffer, name);
    })
    .catch(() => {
      failedClips.add(url);
      if (!sfxOn || ctx !== audio) return;
      synthSfx(name);
    });
}

function playClip(buffer: AudioBuffer, name: SfxName): void {
  const audio = ctx;
  if (!audio || !sfxGain || !sfxOn) return;
  try {
    const src = audio.createBufferSource();
    src.buffer = buffer;
    src.connect(sfxGain);
    src.start();
  } catch {
    synthSfx(name);
  }
}

function synthSfx(name: SfxName): void {
  if (!ctx) return;
  if (name === 'blip') tone(880, 0.05, 'square', 0.04);
  else if (name === 'cash') {
    tone(1320, 0.06, 'square', 0.05);
    setTimeout(() => tone(1760, 0.08, 'square', 0.04), 60);
  } else if (name === 'step') tone(180, 0.05, 'square', 0.04);
  else if (name === 'no') tone(90, 0.12, 'square', 0.05);
  else if (name === 'gun') {
    const o = ctx.createOscillator();
    const g = ctx.createGain();
    o.type = 'sawtooth';
    o.frequency.setValueAtTime(240, ctx.currentTime);
    o.frequency.exponentialRampToValueAtTime(40, ctx.currentTime + 0.12);
    g.gain.setValueAtTime(0.06, ctx.currentTime);
    g.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.14);
    o.connect(g);
    g.connect(ctx.destination);
    o.start();
    o.stop(ctx.currentTime + 0.16);
  } else if (name === 'siren') {
    tone(740, 0.12, 'square', 0.04);
    setTimeout(() => tone(520, 0.14, 'square', 0.04), 120);
  }
}
