import type { WorldBase } from './copy';

/** Frontier Fleet / Orion mechanics. Names are in startrek.names.ts. */
export const startrekBase: WorldBase = {
  id: 'startrek',
  playable: true,
  currency: '◆',
  headerMark: 'IR',
  palette: {
    bg: '#000000',
    dim: '#4D3B66',
    mid: '#9999FF',
    ink: '#FF9900',
    hi: '#FFCC99',
    red: '#FF3322',
    orange: '#FF6611',
    dkred: '#5C1410',
    on: '#000000',
    /** Black on the orange, peach, and lavender pills. Header bars already use `on`. */
    btnFg: '#000000'
  },
  areas: [
    { id: 'jade-bazaar', shop: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    { id: 'syndicate-spire', encounterMod: 0.08, stockMin: 4, stockMax: 6, priceBias: 0.25 },
    {
      id: 'spice-docks',
      encounterMod: 0.02,
      stockMin: 4,
      stockMax: 6,
      priceBias: -0.05,
      itemBias: { ale: -0.35 }
    },
    {
      id: 'undergrove',
      encounterMod: 0,
      stockMin: 4,
      stockMax: 6,
      priceBias: 0,
      itemBias: { spray: 0.15, dermal: 0.15, cord: 0.15 }
    },
    { id: 'old-quarter', home: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    { id: 'emerald-baths', encounterMod: -0.06, stockMin: 4, stockMax: 6, priceBias: 0.15 }
  ],
  items: [
    { id: 'stims', icon: 'icons/items/item-neural-stims.png' },
    { id: 'spray', icon: 'icons/items/item-hyposprays.png' },
    { id: 'ale', icon: 'icons/items/item-romulan-ale.png' },
    { id: 'dermal', icon: 'icons/items/item-dermal-regenerators.png' },
    { id: 'cord', icon: 'icons/items/item-cordrazine.png' },
    { id: 'vita', icon: 'icons/items/item-ketracel-white.png' }
  ],
  gear: [
    {
      id: 'uniform',
      price: 600,
      icon: 'icons/gear/gear-uniform.png',
      blurb: 'ENC -25%',
      runBonus: 0,
      encounterMod: -0.25,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'field',
      price: 3000,
      icon: 'icons/gear/gear-force-field.png',
      blurb: 'DAMAGE HALVED',
      runBonus: 0,
      encounterMod: 0,
      damageFactor: 0.5,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'transport',
      price: 2500,
      icon: 'icons/gear/gear-transport.png',
      blurb: '3 SURE ESCAPES',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0,
      shots: 0,
      escapes: 3
    },
    {
      id: 'pistol',
      price: 3500,
      icon: 'icons/gear/gear-phaser.png',
      blurb: 'FIGHT 65% NO LOOT',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0.65,
      shots: 1,
      loots: false
    }
  ],
  packs: [
    { id: 'pockets', capacity: 100, cost: 0, icon: 'icons/packs/pack-pockets.png' },
    { id: 'away', capacity: 150, cost: 2000, icon: 'icons/packs/pack-away-pack.png' },
    { id: 'satchel', capacity: 220, cost: 6000, icon: 'icons/packs/pack-satchel.png' },
    { id: 'pouch', capacity: 300, cost: 15000, icon: 'icons/packs/pack-subspace-pouch.png' }
  ],
  art: {
    map: 'map/velshara-map-160x146.png',
    mapPlain: 'map/velshara-map-nolabels-160x146.png',
    areas: 'map/areas.json',
    title: 'title/title-card-startrek-128x32.png',
    wordmark: 'title/wordmark-smugglerwars.png',
    portrait: 'sprites/jorin/jorin-portrait-48.png',
    heroIdle: 'sprites/jorin/jorin-idle-32.png',
    heroHurt: 'sprites/jorin/jorin-hurt-32.png',
    enemyIdle: 'sprites/enemy/enforcer-idle-32.png',
    enemyAttack: 'sprites/enemy/enforcer-attack-32.png',
    enemyExtra: 'sprites/enemy/enforcer2-idle-32.png',
    homeMarker: 'markers/marker-home.png',
    shopMarker: 'markers/marker-shop.png',
    youMarker: 'markers/marker-you-are-here.png',
    header: 'ui/header-bar-24x8.png',
    headerAlert: 'ui/header-bar-alert-24x8.png',
    panel: 'ui/panel-9slice-24.png',
    btn: 'ui/button-9slice-24.png',
    btnOn: 'ui/button-primary-9slice-24.png',
    btnPressed: 'ui/button-pressed-9slice-24.png',
    btnDis: 'ui/button-disabled-9slice-24.png',
    btnDanger: 'ui/button-danger-9slice-24.png',
    danger: 'icons/alerts/icon-danger.png',
    warning: 'icons/alerts/icon-warning.png',
    coffee: 'icons/settings/icon-coffee.png',
    burger: 'icons/settings/icon-burger.png',
    musicOn: 'icons/settings/icon-music-on.png',
    musicOff: 'icons/settings/icon-music-off.png',
    sfxOn: 'icons/settings/icon-sfx-on.png',
    sfxOff: 'icons/settings/icon-sfx-off.png',
    labelMode: 'live',
    panelAlt: 'ui/panel-alt-9slice-24.png'
  }
};
