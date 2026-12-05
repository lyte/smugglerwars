/**
 * Worlds that ship a loop at static/audio/<world-id>/music.mp3
 * (served as /audio/<world-id>/music.mp3).
 * Drop the file in that folder and add the world id here.
 * Any other world keeps the synthesized bass loop.
 */
const WITH_MUSIC = ['classic', 'gta6'];

export function musicFor(worldId: string): string | null {
  return WITH_MUSIC.includes(worldId) ? `/audio/${worldId}/music.mp3` : null;
}
