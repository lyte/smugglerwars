/**
 * Worlds that ship a clip at static/audio/<world-id>/<name>.<ext>
 * (served as /audio/<world-id>/<name>.<ext>).
 * Drop the file in that folder and add its name here.
 * Classic and Frontier Fleet ship mp3. Sunrise City (world id `gta6`) ships wav.
 * Any other world, or a name that world does not list, keeps the synthesized effect.
 */
export const SFX_NAMES = ['blip', 'cash', 'siren', 'gun', 'step', 'no'] as const;

export type SfxName = (typeof SFX_NAMES)[number];

const WITH_SFX: Record<string, readonly SfxName[]> = {
  classic: SFX_NAMES,
  // Frontier Fleet (world id `startrek`) has no cash or no clip yet.
  startrek: ['blip', 'siren', 'gun', 'step'],
  gta6: SFX_NAMES
};

/** Worlds that keep the supplied WAV. Every other listed world ships mp3. */
const WAV_WORLDS = new Set(['gta6']);

export function sfxFor(worldId: string, name: SfxName): string | null {
  const names = WITH_SFX[worldId];
  if (!names?.includes(name)) return null;
  const ext = WAV_WORLDS.has(worldId) ? 'wav' : 'mp3';
  return `/audio/${worldId}/${name}.${ext}`;
}
