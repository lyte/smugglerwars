import { existsSync, statSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { musicFor } from './music';

describe('world music', () => {
  it('plays a shipped file and falls back when a world has none', () => {
    const shipped = [
      ['classic', 2_094_079],
      ['gta6', 2_139_224]
    ] as const;
    for (const [id, size] of shipped) {
      const file = path.join('static', 'audio', id, 'music.mp3');
      expect(musicFor(id), id).toBe(`/audio/${id}/music.mp3`);
      expect(existsSync(file), id).toBe(true);
      // The mastered file. A different size means it was re-encoded.
      expect(statSync(file).size, id).toBe(size);
    }

    for (const id of ['starwars', 'startrek', 'missing']) {
      expect(musicFor(id), id).toBeNull();
    }
  });
});
