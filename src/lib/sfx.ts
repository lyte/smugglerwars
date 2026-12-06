/**
 * Worlds that ship a clip at static/audio/<world-id>/<name>.mp3
 * (served as /audio/<world-id>/<name>.mp3).
 * Drop the file in that folder and add its name here.
 * Any other world, or a name that world does not list, keeps the synthesized effect.
 */
export const SFX_NAMES = ['blip', 'cash', 'siren', 'gun', 'step', 'no'] as const;

export type SfxName = (typeof SFX_NAMES)[number];

const WITH_SFX: Record<string, readonly SfxName[]> = {
  classic: SFX_NAMES,
  // Frontier Fleet (world id `startrek`) has no cash or no clip yet.
  startrek: ['blip', 'siren', 'gun', 'step']
};

export function sfxFor(worldId: string, name: SfxName): string | null {
  const names = WITH_SFX[worldId];
  if (!names?.includes(name)) return null;
  return `/audio/${worldId}/${name}.mp3`;
}
