import type { WorldBase } from './copy';

/**
 * Sunrise City / Vice City mechanics. Names are in gta6.names.ts.
 * Secondary UI text uses teal. Pink stays in the painted art.
 */
export const gta6Base: WorldBase = {
  id: 'gta6',
  playable: true,
  currency: '$',
  headerMark: '$',
  palette: {
    bg: '#1B0B2E',
    dim: '#5B1F5E',
    mid: '#3FD6C6',
    ink: '#FFB36B',
    hi: '#FFE3A3',
    red: '#F01E2C',
    orange: '#FF7610',
    dkred: '#5C0814',
    on: '#1B0B2E'
  },
  areas: [
    { id: 'havana', home: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    {
      id: 'downtown',
      encounterMod: 0.04,
      stockMin: 4,
      stockMax: 6,
      priceBias: 0.05,
      itemBias: { coke: 0.2, molly: 0.2 }
    },
    { id: 'starfish', shop: true, encounterMod: 0.02, stockMin: 4, stockMax: 6, priceBias: 0.1 },
    { id: 'port', encounterMod: 0.06, stockMin: 5, stockMax: 6, priceBias: -0.1 },
    { id: 'beach', encounterMod: 0.02, stockMin: 4, stockMax: 6, priceBias: 0.2 }
  ],
  items: [
    { id: 'bars', icon: 'icons/items/item-bars.png' },
    { id: 'weed', icon: 'icons/items/item-weed.png' },
    { id: 'ket', icon: 'icons/items/item-ket.png' },
    { id: 'molly', icon: 'icons/items/item-molly.png' },
    { id: 'lean', icon: 'icons/items/item-lean.png' },
    { id: 'coke', icon: 'icons/items/item-coke.png' }
  ],
  gear: [
    {
      id: 'ebike',
      price: 1500,
      icon: 'icons/gear/gear-ebike.png',
      blurb: 'RUN +30%  ENC -10%',
      runBonus: 0.3,
      encounterMod: -0.1,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'smoke',
      price: 300,
      icon: 'icons/gear/gear-smokebomb.png',
      blurb: '3 SURE ESCAPES',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0,
      shots: 0,
      escapes: 3
    },
    {
      id: 'pistol',
      price: 2500,
      icon: 'icons/gear/gear-pistol.png',
      blurb: 'FIGHT 55% HIT',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0.55,
      shots: 1
    },
    {
      id: 'mgun',
      price: 9000,
      icon: 'icons/gear/gear-mgun.png',
      blurb: 'FIGHT 80%  2 SHOTS',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0.8,
      shots: 2
    }
  ],
  packs: [
    { id: 'pockets', capacity: 100, cost: 0, icon: 'icons/packs/pack-pockets.png' },
    { id: 'backpack', capacity: 150, cost: 2000, icon: 'icons/packs/pack-backpack.png' },
    { id: 'duffel', capacity: 220, cost: 6000, icon: 'icons/packs/pack-duffel.png' },
    { id: 'cooler', capacity: 300, cost: 15000, icon: 'icons/packs/pack-cooler.png' }
  ],
  art: {
    map: 'map/vice-map-160x146.png',
    mapPlain: 'map/vice-map-nolabels-160x146.png',
    areas: 'map/areas.json',
    title: 'title/title-card-gta6-128x32.png',
    wordmark: 'title/wordmark-smugglerwars.png',
    portrait: 'sprites/miguel/miguel-portrait-48.png',
    heroIdle: 'sprites/miguel/miguel-idle-32.png',
    heroHurt: 'sprites/miguel/miguel-hurt-32.png',
    enemyIdle: 'sprites/enemy/vcpd-idle-32.png',
    enemyAttack: 'sprites/enemy/vcpd-attack-32.png',
    enemyExtra: 'sprites/enemy/vcpd-partner-idle-32.png',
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
    labelMode: 'live'
  }
};
