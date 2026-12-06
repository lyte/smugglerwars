import { existsSync, readFileSync, statSync } from 'node:fs';
import path from 'node:path';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { SFX_NAMES, sfxFor, type SfxName } from './sfx';

const CLASSIC: Record<SfxName, number> = {
  blip: 3030,
  cash: 8464,
  siren: 17242,
  gun: 8045,
  step: 8882,
  no: 5118
};

const FRONTIER: Partial<Record<SfxName, number>> = {
  blip: 3455,
  siren: 15577,
  gun: 8470,
  step: 17666
};

const SUNRISE: Record<SfxName, number> = {
  blip: 16016,
  cash: 34538,
  siren: 83400,
  gun: 58350,
  step: 132440,
  no: 37622
};

describe('world sound effects', () => {
  it('plays a shipped file and falls back when a world has none', () => {
    for (const name of SFX_NAMES) {
      const file = path.join('static', 'audio', 'classic', `${name}.mp3`);
      expect(sfxFor('classic', name), name).toBe(`/audio/classic/${name}.mp3`);
      expect(existsSync(file), name).toBe(true);
      expect(statSync(file).size, name).toBe(CLASSIC[name]);
      expect(readFileSync(file).subarray(0, 3).toString('ascii'), name).toBe('ID3');
    }

    for (const name of SFX_NAMES) {
      const file = path.join('static', 'audio', 'startrek', `${name}.mp3`);
      if (name === 'cash' || name === 'no') {
        expect(sfxFor('startrek', name), name).toBeNull();
        expect(existsSync(file), name).toBe(false);
        continue;
      }
      expect(sfxFor('startrek', name), name).toBe(`/audio/startrek/${name}.mp3`);
      expect(existsSync(file), name).toBe(true);
      expect(statSync(file).size, name).toBe(FRONTIER[name]);
      expect(readFileSync(file).subarray(0, 3).toString('ascii'), name).toBe('ID3');
    }

    for (const name of SFX_NAMES) {
      const file = path.join('static', 'audio', 'gta6', `${name}.wav`);
      expect(sfxFor('gta6', name), name).toBe(`/audio/gta6/${name}.wav`);
      expect(existsSync(file), name).toBe(true);
      expect(statSync(file).size, name).toBe(SUNRISE[name]);
      const head = readFileSync(file).subarray(0, 12);
      expect(head.subarray(0, 4).toString('ascii'), name).toBe('RIFF');
      expect(head.subarray(8, 12).toString('ascii'), name).toBe('WAVE');
    }

    for (const id of ['starwars', 'missing']) {
      for (const name of SFX_NAMES) {
        expect(sfxFor(id, name), `${id}/${name}`).toBeNull();
      }
    }
  });
});

type Kind = 'clip' | 'other';

const bufferStarts: Kind[] = [];
const oscStarts: string[] = [];
const fetched: string[] = [];
const rejections: unknown[] = [];

let failDecode = false;
let policy: (url: string) => 'ok' | 'missing' = () => 'ok';
let audio: typeof import('./audio') | undefined;

function onRejection(reason: unknown) {
  rejections.push(reason);
}

class FakeAudioContext {
  state = 'running';
  sampleRate = 44100;
  currentTime = 0;
  destination = {};
  resume(): Promise<void> {
    return Promise.resolve();
  }
  createGain() {
    return {
      gain: {
        value: 0,
        setValueAtTime() {},
        exponentialRampToValueAtTime() {}
      },
      connect() {}
    };
  }
  createBuffer() {
    return { silence: true };
  }
  createBufferSource() {
    const src = {
      buffer: null as { clip?: boolean; silence?: boolean } | null,
      loop: false,
      onended: null as (() => void) | null,
      connect() {},
      start() {
        bufferStarts.push(src.buffer && 'clip' in src.buffer ? 'clip' : 'other');
      },
      stop() {},
      disconnect() {}
    };
    return src;
  }
  createOscillator() {
    return {
      type: 'square',
      frequency: {
        value: 0,
        setValueAtTime() {},
        exponentialRampToValueAtTime() {}
      },
      connect() {},
      start() {
        oscStarts.push('osc');
      },
      stop() {},
      disconnect() {}
    };
  }
  decodeAudioData(): Promise<{ clip: boolean }> {
    if (failDecode) return Promise.reject(new Error('decode'));
    return Promise.resolve({ clip: true });
  }
}

async function settle(): Promise<void> {
  for (let i = 0; i < 6; i++) {
    await Promise.resolve();
    await new Promise((r) => setTimeout(r, 0));
  }
}

async function boot(): Promise<typeof import('./audio')> {
  vi.resetModules();
  vi.stubGlobal('window', { AudioContext: FakeAudioContext });
  vi.stubGlobal('fetch', (async (input: RequestInfo | URL) => {
    const url = typeof input === 'string' ? input : input instanceof URL ? input.href : input.url;
    fetched.push(url);
    if (policy(url) === 'missing') return new Response('missing', { status: 404 });
    return new Response(Uint8Array.from([1, 2, 3, 4]));
  }) as typeof fetch);
  audio = await import('./audio');
  return audio;
}

async function ready(worldId: string): Promise<typeof import('./audio')> {
  const mod = await boot();
  mod.playForWorld(worldId);
  mod.unlock();
  await settle();
  mod.stopMusic();
  bufferStarts.length = 0;
  oscStarts.length = 0;
  return mod;
}

describe('sound effect playback', () => {
  afterEach(async () => {
    audio?.stopMusic();
    if (audio) await new Promise((r) => setTimeout(r, 160));
    audio = undefined;
    failDecode = false;
    policy = () => 'ok';
    bufferStarts.length = 0;
    oscStarts.length = 0;
    fetched.length = 0;
    rejections.length = 0;
    vi.unstubAllGlobals();
    vi.resetModules();
    process.off('unhandledRejection', onRejection);
  });

  it('plays Classic clips from the buffer and does not synth them', async () => {
    process.on('unhandledRejection', onRejection);
    const mod = await ready('classic');
    for (const name of SFX_NAMES) mod.sfx(name);
    expect(bufferStarts).toEqual(SFX_NAMES.map(() => 'clip'));
    expect(oscStarts).toEqual([]);
    expect(rejections).toEqual([]);
  });

  it('plays one clip when the file is still loading, then replays the cache', async () => {
    process.on('unhandledRejection', onRejection);
    const mod = await boot();
    mod.playForWorld('classic');
    mod.unlock();
    mod.sfx('blip');
    await settle();
    mod.stopMusic();
    const clips = bufferStarts.filter((kind) => kind === 'clip');
    // The music loop and the one blip. The unlock silence is not a clip.
    expect(clips).toEqual(['clip', 'clip']);
    expect(oscStarts).toEqual([]);
    const fetches = fetched.filter((url) => url.endsWith('/blip.mp3')).length;
    expect(fetches).toBe(1);
    mod.sfx('blip');
    expect(bufferStarts.filter((kind) => kind === 'clip')).toHaveLength(3);
    expect(fetched.filter((url) => url.endsWith('/blip.mp3'))).toHaveLength(fetches);
    expect(rejections).toEqual([]);
  });

  it('plays the synth when a listed file is missing, and does not keep fetching it', async () => {
    process.on('unhandledRejection', onRejection);
    policy = (url) => (url.includes('/blip.mp3') ? 'missing' : 'ok');
    const mod = await boot();
    mod.playForWorld('classic');
    mod.unlock();
    mod.sfx('blip');
    await settle();
    mod.stopMusic();
    expect(oscStarts).toEqual(['osc']);
    expect(bufferStarts.filter((kind) => kind === 'clip')).toEqual(['clip']);
    expect(fetched.filter((url) => url.includes('/blip.mp3'))).toHaveLength(1);
    oscStarts.length = 0;
    mod.sfx('blip');
    mod.sfx('gun');
    expect(oscStarts).toEqual(['osc']);
    expect(bufferStarts.filter((kind) => kind === 'clip')).toEqual(['clip', 'clip']);
    expect(fetched.filter((url) => url.includes('/blip.mp3'))).toHaveLength(1);
    expect(rejections).toEqual([]);
  });

  it('plays the synth when a listed file will not decode', async () => {
    process.on('unhandledRejection', onRejection);
    failDecode = true;
    const mod = await boot();
    mod.playForWorld('classic');
    mod.unlock();
    mod.sfx('gun');
    mod.sfx('siren');
    await settle();
    mod.stopMusic();
    await new Promise((r) => setTimeout(r, 160));
    expect(bufferStarts.filter((kind) => kind === 'clip')).toEqual([]);
    // gun is one oscillator. siren is two, the second after 120ms.
    expect(oscStarts).toEqual(['osc', 'osc', 'osc']);
    expect(rejections).toEqual([]);
  });

  it('plays the synth when the file request rejects', async () => {
    process.on('unhandledRejection', onRejection);
    vi.resetModules();
    vi.stubGlobal('window', { AudioContext: FakeAudioContext });
    vi.stubGlobal('fetch', (() => Promise.reject(new Error('offline'))) as typeof fetch);
    const mod = await import('./audio');
    audio = mod;
    mod.playForWorld('classic');
    mod.unlock();
    mod.sfx('step');
    await settle();
    mod.stopMusic();
    expect(oscStarts).toEqual(['osc']);
    expect(bufferStarts.filter((kind) => kind === 'clip')).toEqual([]);
    expect(rejections).toEqual([]);
  });

  it('keeps Frontier Fleet cash and no on the synth', async () => {
    process.on('unhandledRejection', onRejection);
    const mod = await ready('startrek');
    const before = fetched.length;
    for (const name of SFX_NAMES) mod.sfx(name);
    await new Promise((r) => setTimeout(r, 80));
    expect(bufferStarts).toEqual(['clip', 'clip', 'clip', 'clip']);
    // cash is two tones. no is one.
    expect(oscStarts).toEqual(['osc', 'osc', 'osc']);
    const urls = fetched.slice(before).join(' ');
    expect(urls).not.toContain('cash');
    expect(urls).not.toContain('/no.mp3');
    expect(rejections).toEqual([]);
  });

  it('plays Sunrise City clips from the buffer and does not synth them', async () => {
    process.on('unhandledRejection', onRejection);
    const mod = await ready('gta6');
    for (const name of SFX_NAMES) mod.sfx(name);
    expect(bufferStarts).toEqual(SFX_NAMES.map(() => 'clip'));
    expect(oscStarts).toEqual([]);
    expect(fetched.filter((url) => url.includes('/gta6/') && url.endsWith('.wav'))).toHaveLength(SFX_NAMES.length);
    expect(rejections).toEqual([]);
  });

  it('keeps Galaxy on the synth for every effect', async () => {
    process.on('unhandledRejection', onRejection);
    const mod = await ready('starwars');
    const before = fetched.length;
    for (const name of SFX_NAMES) mod.sfx(name);
    await new Promise((r) => setTimeout(r, 150));
    expect(bufferStarts).toEqual([]);
    expect(oscStarts).toHaveLength(8);
    expect(fetched.slice(before)).toEqual([]);
    expect(rejections).toEqual([]);
  });
});
