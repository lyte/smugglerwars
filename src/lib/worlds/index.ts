import { classic } from './classic';
import type { WorldDef, WorldMeta } from './types';

/**
 * Worlds that are not playable yet still show on the choose screen.
 * Turning one on later means a WorldDef (data) plus the art already in static/art.
 */
const soon: WorldMeta[] = [
  {
    id: 'starwars',
    label: 'STAR WARS',
    cityLine: 'CORUSCANT',
    short: 'CORU',
    playable: false,
    titleCard: '/art/starwars/title/title-card-starwars-128x32.png',
    portrait: '/art/starwars/sprites/kade/kade-portrait-48.png',
    heroName: 'KADE VOSS',
    bio: ['COMING SOON.', 'THE LOWER LEVELS ARE', 'STILL BEING WIRED.']
  },
  {
    id: 'startrek',
    label: 'STAR TREK',
    cityLine: 'ORION',
    short: 'ORION',
    playable: false,
    titleCard: '/art/startrek/title/title-card-startrek-128x32.png',
    portrait: '/art/startrek/sprites/jorin/jorin-portrait-48.png',
    heroName: 'JORIN KESH',
    bio: ['COMING SOON.', 'THE BAZAAR IS CLOSED', 'UNTIL THE NEXT BUILD.']
  },
  {
    id: 'gta6',
    label: 'GTA6',
    cityLine: 'VICE CITY',
    short: 'VICE',
    playable: false,
    titleCard: '/art/gta6/title/title-card-gta6-128x32.png',
    portrait: '/art/gta6/sprites/miguel/miguel-portrait-48.png',
    heroName: 'MIGUEL CAMINOS',
    bio: ['COMING SOON.', 'THE BEACH RUN IS', 'NOT OPEN YET.']
  }
];

const playable: WorldDef[] = [classic];

export function listWorlds(): WorldMeta[] {
  return [
    metaFrom(classic),
    ...soon
  ];
}

export function getWorld(id: string): WorldDef | undefined {
  return playable.find((w) => w.id === id);
}

export function worldShort(id: string): string {
  return listWorlds().find((w) => w.id === id)?.short ?? id.toUpperCase();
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

export type { WorldDef, WorldMeta, Palette, GearDef } from './types';
