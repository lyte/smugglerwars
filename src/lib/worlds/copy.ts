import type { AreaDef, GearDef, ItemDef, PackDef, Palette, WorldArt, WorldDef, WorldLines } from './types';

/** Stats, ids, icons and palette. Display names live in the world's names file. */
export interface WorldBase {
  id: string;
  playable: boolean;
  currency: string;
  headerMark: string;
  palette: Palette;
  art: WorldArt;
  areas: Array<Omit<AreaDef, 'name' | 'label' | 'mapLabel'>>;
  items: Array<Omit<ItemDef, 'name'>>;
  gear: Array<Omit<GearDef, 'name'>>;
  packs: Array<Omit<PackDef, 'name'>>;
}

export interface AreaCopy {
  name: string;
  label: string;
  mapLabel: string;
}

/** One naming of a world: public-safe, or the original theme names. */
export interface WorldCopy {
  label: string;
  cityLine: string;
  city: string;
  short: string;
  heroName: string;
  bio: string[];
  sharkName: string;
  sharkQuote: string;
  bankName: string;
  homeBlurb: string;
  chase: (n: number) => string;
  sharkChase: (n: number) => string;
  areas: Record<string, AreaCopy>;
  items: Record<string, string>;
  gear: Record<string, string>;
  packs: Record<string, string>;
  lines: WorldLines;
}

export interface WorldNames {
  public: WorldCopy;
  original: WorldCopy;
}

export function applyCopy(base: WorldBase, copy: WorldCopy): WorldDef {
  return {
    id: base.id,
    playable: base.playable,
    currency: base.currency,
    headerMark: base.headerMark,
    palette: base.palette,
    art: base.art,
    label: copy.label,
    cityLine: copy.cityLine,
    city: copy.city,
    short: copy.short,
    heroName: copy.heroName,
    bio: copy.bio,
    sharkName: copy.sharkName,
    sharkQuote: copy.sharkQuote,
    bankName: copy.bankName,
    homeBlurb: copy.homeBlurb,
    chase: copy.chase,
    sharkChase: copy.sharkChase,
    lines: copy.lines,
    areas: base.areas.map((area) => {
      const named = copy.areas[area.id];
      if (!named) throw new Error(`Missing area name: ${base.id}.${area.id}`);
      return { ...area, ...named };
    }),
    items: base.items.map((item) => {
      const name = copy.items[item.id];
      if (!name) throw new Error(`Missing item name: ${base.id}.${item.id}`);
      return { ...item, name };
    }),
    gear: base.gear.map((gear) => {
      const name = copy.gear[gear.id];
      if (!name) throw new Error(`Missing gear name: ${base.id}.${gear.id}`);
      return { ...gear, name };
    }),
    packs: base.packs.map((pack) => {
      const name = copy.packs[pack.id];
      if (!name) throw new Error(`Missing pack name: ${base.id}.${pack.id}`);
      return { ...pack, name };
    })
  };
}
