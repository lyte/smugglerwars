import { applyCopy, type WorldBase, type WorldNames } from './copy';
import { classic, classicBase } from './classic';
import { classicNames } from './classic.names';
import { gta6Base } from './gta6';
import { gta6Names } from './gta6.names';
import { nameMode } from './mode';
import { startrekBase } from './startrek';
import { startrekNames } from './startrek.names';
import { starwarsBase } from './starwars';
import { starwarsNames } from './starwars.names';
import type { WorldDef, WorldMeta } from './types';

const bases: WorldBase[] = [classicBase, starwarsBase, startrekBase, gta6Base];

const names: Record<string, WorldNames> = {
  classic: classicNames,
  starwars: starwarsNames,
  startrek: startrekNames,
  gta6: gta6Names
};

export function listWorlds(): WorldMeta[] {
  return bases.map((base) => metaFrom(getWorld(base.id)!));
}

export function getWorld(id: string): WorldDef | undefined {
  const base = bases.find((w) => w.id === id);
  const pack = names[id];
  if (!base || !pack) return undefined;
  return applyCopy(base, nameMode() === 'original' ? pack.original : pack.public);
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
