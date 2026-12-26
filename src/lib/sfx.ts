/**
 * Classic ships a clip at static/audio/classic/<name>.mp3
 * (served as /audio/classic/<name>.mp3).
 * Any missing clip keeps the synthesized effect.
 */
export const SFX_NAMES = ['blip', 'cash', 'siren', 'gun', 'step', 'no'] as const;

export type SfxName = (typeof SFX_NAMES)[number];

export function sfxFor(worldId: string, name: SfxName): string | null {
  if (worldId !== 'classic') return null;
  if (!SFX_NAMES.includes(name)) return null;
  return `/audio/classic/${name}.mp3`;
}
