import { existsSync, statSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { musicFor } from './music';

describe('world music', () => {
  it('plays the shipped Classic file and falls back when a world has none', () => {
    const file = path.join('static', 'audio', 'classic', 'music.mp3');
    expect(musicFor('classic')).toBe('/audio/classic/music.mp3');
    expect(existsSync(file)).toBe(true);
    // The mastered file. A different size means it was re-encoded.
    expect(statSync(file).size).toBe(2_094_079);

    for (const id of ['starwars', 'startrek', 'gta6', 'missing']) {
      expect(musicFor(id), id).toBeNull();
    }
  });
});
