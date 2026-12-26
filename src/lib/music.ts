/**
 * Classic ships a loop at static/audio/classic/music.mp3
 * (served as /audio/classic/music.mp3).
 */
export function musicFor(worldId: string): string | null {
  return worldId === 'classic' ? '/audio/classic/music.mp3' : null;
}
