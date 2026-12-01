import { loadPrefs } from './prefs';

let ctx: AudioContext | null = null;
let timer: ReturnType<typeof setInterval> | null = null;
let step = 0;
let music = true;
let sfxOn = true;

const BASS = [110, 110, 146.83, 110, 164.81, 110, 130.81, 98];

function prefs() {
  const p = loadPrefs();
  music = p.music;
  sfxOn = p.sfx;
}

export function syncAudio(): void {
  prefs();
  if (!music) stopMusic();
  else if (ctx) startMusic();
}

export function unlock(): void {
  prefs();
  const AC = window.AudioContext || (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
  if (!AC) return;
  if (!ctx) ctx = new AC();
  if (ctx.state === 'suspended') void ctx.resume();
  if (music) startMusic();
}

export function stopMusic(): void {
  if (timer != null) {
    clearInterval(timer);
    timer = null;
  }
}

function startMusic(): void {
  if (timer != null || !ctx || !music) return;
  timer = setInterval(() => {
    if (!music || !ctx) return;
    const f = BASS[step % BASS.length];
    tone(f / 2, 0.16, 'square', 0.028);
    if (step % 2 === 0) tone(f, 0.07, 'square', 0.018);
    step += 1;
  }, 333);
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

export type SfxName = 'blip' | 'cash' | 'siren' | 'gun' | 'step' | 'no';

export function sfx(name: SfxName): void {
  prefs();
  if (!sfxOn || !ctx) return;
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
