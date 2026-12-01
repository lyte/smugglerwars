export interface Palette {
  bg: string;
  dim: string;
  mid: string;
  ink: string;
  hi: string;
  red: string;
  orange: string;
  dkred: string;
  /** Text drawn on a primary button or header bar. */
  on: string;
}

export interface AreaDef {
  id: string;
  name: string;
  /** Short label used in news copy. */
  label: string;
  home?: boolean;
  shop?: boolean;
  /** Added to the base encounter chance. Negative means quieter. */
  encounterMod: number;
  stockMin: number;
  stockMax: number;
  /** Shifts the 0–1 price roll. Positive is richer buyers. */
  priceBias: number;
  itemBias?: Record<string, number>;
}

export interface ItemDef {
  id: string;
  name: string;
  icon: string;
}

export interface GearDef {
  id: string;
  name: string;
  price: number;
  icon: string;
  blurb: string;
  runBonus: number;
  encounterMod: number;
  /** Multiply damage taken. Omit for 1. */
  damageFactor?: number;
  hitChance: number;
  shots: number;
}

export interface PackDef {
  id: string;
  name: string;
  capacity: number;
  cost: number;
  icon: string;
}

export interface WorldArt {
  map: string;
  mapPlain: string;
  areas: string;
  title: string;
  wordmark: string;
  portrait: string;
  heroIdle: string;
  heroHurt: string;
  enemyIdle: string;
  enemyAttack: string;
  enemyExtra: string;
  homeMarker: string;
  shopMarker: string;
  youMarker: string;
  header: string;
  headerAlert: string;
  panel: string;
  btn: string;
  btnOn: string;
  btnPressed: string;
  btnDis: string;
  btnDanger: string;
  danger: string;
  warning: string;
  coffee: string;
  burger: string;
  musicOn: string;
  musicOff: string;
  sfxOn: string;
  sfxOff: string;
}

export interface WorldDef {
  id: string;
  /** Row title on the choose screen, e.g. CLASSIC. */
  label: string;
  /** Right-hand city on the choose screen. */
  cityLine: string;
  /** Header city, e.g. NEW YORK. */
  city: string;
  /** Leaderboard column. */
  short: string;
  playable: boolean;
  currency: string;
  palette: Palette;
  heroName: string;
  bio: string[];
  sharkName: string;
  sharkQuote: string;
  bankName: string;
  homeBlurb: string;
  areas: AreaDef[];
  items: ItemDef[];
  gear: GearDef[];
  packs: PackDef[];
  art: WorldArt;
  /** Chase line. `n` is the size of the group. */
  chase: (n: number) => string;
  sharkChase: (n: number) => string;
}

export interface WorldMeta {
  id: string;
  label: string;
  cityLine: string;
  short: string;
  playable: boolean;
  titleCard: string;
  portrait: string;
  heroName: string;
  bio: string[];
}
