import type { WorldBase } from './copy';

/** Galaxy / Coruscant mechanics. Names are in starwars.names.ts. */
export const starwarsBase: WorldBase = {
  id: 'starwars',
  playable: true,
  currency: 'Cr',
  headerMark: 'CR',
  palette: {
    bg: '#0D1B6E',
    dim: '#2B44B8',
    mid: '#7F93E0',
    ink: '#E6ECFF',
    hi: '#FFFFFF',
    red: '#FF5C6C',
    orange: '#FFA94D',
    dkred: '#5C123E',
    on: '#0D1B6E'
  },
  areas: [
    { id: 'spires', encounterMod: 0.08, stockMin: 4, stockMax: 6, priceBias: 0.25 },
    {
      id: 'senate',
      encounterMod: 0.06,
      stockMin: 4,
      stockMax: 6,
      priceBias: 0.05,
      itemBias: { gel: 0.2 }
    },
    {
      id: 'uscru',
      encounterMod: 0.02,
      stockMin: 4,
      stockMax: 6,
      priceBias: 0,
      itemBias: { sticks: 0.25 }
    },
    { id: 'works', shop: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    { id: 'southern', home: true, encounterMod: 0, stockMin: 4, stockMax: 6, priceBias: 0 },
    { id: 'l1313', encounterMod: 0.08, stockMin: 4, stockMax: 6, priceBias: -0.15 }
  ],
  items: [
    { id: 'stims', icon: 'icons/items/item-stimshots.png' },
    { id: 'gel', icon: 'icons/items/item-bacta.png' },
    { id: 'sticks', icon: 'icons/items/item-deathsticks.png' },
    { id: 'ryth', icon: 'icons/items/item-ryll.png' },
    { id: 'chips', icon: 'icons/items/item-medchips.png' },
    { id: 'glimmer', icon: 'icons/items/item-glitterstim.png' }
  ],
  gear: [
    {
      id: 'boots',
      price: 500,
      icon: 'icons/gear/gear-boots.png',
      blurb: 'RUN +15%',
      runBonus: 0.15,
      encounterMod: 0,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'speeder',
      price: 2000,
      icon: 'icons/gear/gear-speeder.png',
      blurb: 'RUN +30%  ENC -15%',
      runBonus: 0.3,
      encounterMod: -0.15,
      hitChance: 0,
      shots: 0
    },
    {
      id: 'droid',
      price: 4000,
      icon: 'icons/gear/gear-droid.png',
      blurb: 'HALF DAMAGE +40% SHOT',
      runBonus: 0,
      encounterMod: 0,
      damageFactor: 0.5,
      hitChance: 0,
      shots: 0,
      coverHit: 0.4,
      coverShots: 1
    },
    {
      id: 'blaster',
      price: 3500,
      icon: 'icons/gear/gear-blaster.png',
      blurb: 'FIGHT 65% HIT',
      runBonus: 0,
      encounterMod: 0,
      hitChance: 0.65,
      shots: 1
    }
  ],
  packs: [
    { id: 'pouch', capacity: 100, cost: 0, icon: 'icons/packs/pack-belt-pouch.png' },
    { id: 'cargo', capacity: 150, cost: 2000, icon: 'icons/packs/pack-cargo-pack.png' },
    { id: 'satchel', capacity: 220, cost: 6000, icon: 'icons/packs/pack-satchel.png' },
    { id: 'crate', capacity: 300, cost: 15000, icon: 'icons/packs/pack-repulsor-crate.png' }
  ],
  art: {
    map: 'map/coruscant-map-160x146.png',
    mapPlain: 'map/coruscant-map-nolabels-160x146.png',
    areas: 'map/areas.json',
    title: 'title/title-card-starwars-128x32.png',
    wordmark: 'title/wordmark-smugglerwars.png',
    portrait: 'sprites/kade/kade-portrait-48.png',
    heroIdle: 'sprites/kade/kade-idle-32.png',
    heroHurt: 'sprites/kade/kade-hurt-32.png',
    enemyIdle: 'sprites/enemy/trooper-idle-32.png',
    enemyAttack: 'sprites/enemy/trooper-attack-32.png',
    enemyExtra: 'sprites/enemy/trooper-squad-idle-32.png',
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
