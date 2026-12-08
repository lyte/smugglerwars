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
  /**
   * Label on a filled button (default, hover, focus, selected, pressed).
   * Omit to use `ink`, and `on` when the button is selected or pressed.
   */
  btnFg?: string;
}

export interface AreaDef {
  id: string;
  name: string;
  /** Short label used in news copy. */
  label: string;
  /** Live map caption. Used when the painted map has no labels. */
  mapLabel: string;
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
  /** Extra shot during a fight, rolled after the main weapon. */
  coverHit?: number;
  coverShots?: number;
  /** Winning with this weapon skips loot. Omit to loot as usual. */
  loots?: boolean;
  /** Sure escapes granted on purchase. A run spends one and always gets away. */
  escapes?: number;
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
  /** art: the painted map already has area names. live: draw the active names. */
  labelMode: 'art' | 'live';
  /** Optional second panel frame, used for the lender. */
  panelAlt?: string;
}

/** Event and screen sentences. `{area}` `{item}` `{n}` `{got}` `{amt}` `{name}` `{heal}` get filled in. */
export interface WorldLines {
  spikeLead: string;
  crashLead: string;
  spikeBang: string;
  crashBang: string;
  findFull: string;
  findFit: string;
  mugged: string;
  muggedEmpty: string;
  gearOffer: string;
  packOffer: string;
  foundCash: string;
  clinic: string;
  clinicTip: string;
  quiet: string;
  monthOver: string;
  runMade: string;
  runFail: string;
  escape: string;
  miss: string;
  dropOne: string;
  dropMany: string;
  stillUp: string;
  loot: string;
  noLoot: string;
  shotsWide: string;
  tookDamage: string;
  paid: string;
  needWeapon: string;
  borrowCap: string;
  travelKind: string;
  debtTo: string;
  payoffsTo: string;
  sharkWarn: string;
  shopTitle: string;
  lowHealth: string;
  emptyBag: string;
  sellHint: string;
  heroTag: string;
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
  /** Short mark for the header bar, where the body font's symbol may not exist. */
  headerMark: string;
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
  lines: WorldLines;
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
