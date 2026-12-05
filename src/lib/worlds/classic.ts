import { applyCopy, type WorldBase } from './copy';
import { classicNames } from './classic.names';
import type { WorldDef } from './types';

/**
 * Classic / New York mechanics. Names are in classic.names.ts.
 * `classic` is the public wording, which matches the original set.
 */
export const classicBase: WorldBase = {
  id: 'classic',
  playable: true,
  currency: '$',
  headerMark: '$',
  palette: {
    bg: '#000000',
    dim: '#0A3A0A',
    mid: '#1A8C1A',
    ink: '#33FF33',
    hi: '#B6FFB6',
    red: '#E04E3C',
    orange: '#E8963A',
    dkred: '#4A1610',
    on: '#000000'
  },
  areas: [
    { id: 'bronx', home: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    {
      id: 'harlem',
      encounterMod: 0.04,
      stockMin: 4,
      stockMax: 6,
      priceBias: -0.05,
      itemBias: { heroin: -0.35 }
    },
    { id: 'manhattan', encounterMod: 0.08, stockMin: 4, stockMax: 6, priceBias: 0.25 },
    { id: 'queens', shop: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    { id: 'brooklyn', encounterMod: 0.02, stockMin: 5, stockMax: 6, priceBias: 0 },
    { id: 'staten', encounterMod: -0.07, stockMin: 4, stockMax: 4, priceBias: -0.1 }
  ],
  items: [
    { id: 'ludes', icon: 'icons/items/item-ludes.png' },
    { id: 'speed', icon: 'icons/items/item-speed.png' },
    { id: 'weed', icon: 'icons/items/item-weed.png' },
    { id: 'acid', icon: 'icons/items/item-acid.png' },
    { id: 'heroin', icon: 'icons/items/item-heroin.png' },
    { id: 'cocaine', icon: 'icons/items/item-cocaine.png' }
  ],
  gear: [
    {
      id: 'sneakers',
      price: 400,
      icon: 'icons/gear/gear-sneakers.png',
      blurb: 'RUN +15%',
      runBonus: 0.15,
      encounterMod: 0,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'skateboard',
      price: 1500,
      icon: 'icons/gear/gear-skateboard.png',
      blurb: 'RUN +30%  ENC -10%',
      runBonus: 0.3,
      encounterMod: -0.1,
      hitChance: 0,
      shots: 0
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
    { id: 'cart', capacity: 300, cost: 15000, icon: 'icons/packs/pack-cart.png' }
  ],
  art: {
    map: 'map/nyc-map-160x146.png',
    mapPlain: 'map/nyc-map-nolabels-160x146.png',
    areas: 'map/areas.json',
    title: 'title/title-card-classic-128x32.png',
    wordmark: 'title/wordmark-smugglerwars.png',
    portrait: 'sprites/dez/dez-portrait-48.png',
    heroIdle: 'sprites/dez/dez-idle-32.png',
    heroHurt: 'sprites/dez/dez-hurt-32.png',
    enemyIdle: 'sprites/enemy/kowalski-idle-32.png',
    enemyAttack: 'sprites/enemy/kowalski-attack-32.png',
    enemyExtra: 'sprites/enemy/deputy-idle-32.png',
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
    labelMode: 'art'
  }
};

export const classic: WorldDef = applyCopy(classicBase, classicNames.public);
