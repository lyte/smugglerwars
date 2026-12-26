import { classic } from './classic';
import type { WorldDef, WorldMeta } from './types';

export function listWorlds(): WorldMeta[] {
  return [metaFrom(classic)];
}

export function getWorld(id: string): WorldDef | undefined {
  return id === 'classic' ? classic : undefined;
}

export function worldShort(id: string): string {
  return getWorld(id)?.short ?? id.toUpperCase();
}

export function asset(worldId: string, rel: string): string {
  return `/art/${worldId}/${rel}`;
}

function metaFrom(w: WorldDef): WorldMeta {
  return {
    id: w.id,
    label: w.label,
    cityLine: w.cityLine,
    short: w.short,
    playable: w.playable,
    titleCard: asset(w.id, w.art.title),
    portrait: asset(w.id, w.art.portrait),
    heroName: w.heroName,
    bio: w.bio
  };
}

export { classic };
export type { WorldDef, WorldMeta, Palette, GearDef } from './types';
