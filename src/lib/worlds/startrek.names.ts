import type { WorldCopy, WorldNames } from './copy';
import type { WorldLines } from './types';

/**
 * Frontier Fleet / Orion names. Prices use ◆, which this font draws as a diamond.
 * Every proper name for this world lives in this file.
 */

const sharedLines: Pick<
  WorldLines,
  | 'spikeBang'
  | 'crashBang'
  | 'miss'
  | 'dropOne'
  | 'dropMany'
  | 'stillUp'
  | 'shotsWide'
  | 'tookDamage'
  | 'paid'
  | 'needWeapon'
  | 'borrowCap'
  | 'monthOver'
> = {
  spikeBang: '{item} PRICES SPIKE!',
  crashBang: '{item} PRICES CRASH!',
  miss: 'YOU MISS.',
  dropOne: 'YOU DROP ONE.',
  dropMany: 'YOU DROP {n}.',
  stillUp: '{n} STILL UP.',
  shotsWide: 'THEIR SHOTS GO WIDE.',
  tookDamage: 'THEY FIRE. YOU TAKE {n} DAMAGE.',
  paid: 'YOU PAY {amt}. THEY LET YOU GO.',
  needWeapon: 'you need a weapon',
  borrowCap: 'the lender will not go past the cap',
  monthOver: 'THE MONTH IS OVER.'
};

const publicCopy: WorldCopy = {
  label: 'FRONTIER FLEET',
  cityLine: "VEL'SHARA",
  city: "VEL'SHARA",
  short: 'VEYRA',
  heroName: 'JORIN KESH',
  bio: [
    'JORIN KESH LOST HIS',
    'RANK MOVING MEDICINE',
    'TO A CUT-OFF COLONY.',
    'NO SHIP. NO PARDON.',
    '30 DAYS. ◆5,500.'
  ],
  sharkName: 'JADE LENDER',
  sharkQuote: '"JADE ALWAYS COLLECTS."',
  bankName: 'VEYRA EXCHANGE',
  homeBlurb: 'OLD QUARTER',
  chase: (n) =>
    n <= 1
      ? 'A JADE SYNDICATE ENFORCER BLOCKS THE LANE!'
      : `${n} JADE SYNDICATE ENFORCERS BLOCK THE LANE!`,
  sharkChase: (n) => `THE JADE LENDER SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'}.`,
  areas: {
    'jade-bazaar': { name: 'Jade Bazaar', label: 'JADE BAZAAR', mapLabel: 'JADE BAZAAR' },
    'syndicate-spire': { name: 'Jade Spire', label: 'JADE SPIRE', mapLabel: 'JADE SPIRE' },
    'spice-docks': { name: 'Spice Docks', label: 'SPICE DOCKS', mapLabel: 'SPICE DOCKS' },
    undergrove: { name: 'Undergrove', label: 'UNDERGROVE', mapLabel: 'UNDERGROVE' },
    'old-quarter': { name: 'Old Quarter', label: 'OLD QUARTER', mapLabel: 'OLD QTR' },
    'emerald-baths': { name: 'Emerald Baths', label: 'EMERALD BATHS', mapLabel: 'EMERALD' }
  },
  items: {
    stims: 'NEURAL STIMS',
    spray: 'MED SPRAY',
    ale: 'NEBULA ALE',
    dermal: 'DERMAL REGEN',
    cord: 'CORDEXIN',
    vita: 'VITA-WHITE'
  },
  gear: {
    uniform: 'FLEET UNIFORM',
    field: 'FORCE FIELD',
    transport: 'EMERGENCY TELEPORT',
    pistol: 'PHASE PISTOL'
  },
  packs: {
    pockets: 'DUTY POCKETS',
    away: 'FIELD PACK',
    satchel: 'BUFFER SATCHEL',
    pouch: 'FAR POUCH'
  },
  lines: {
    ...sharedLines,
    spikeLead: 'BUYERS IN {area} PAY WHATEVER THE BOARD SAYS.',
    crashLead: 'A BUST AT {area} DUMPS THE HOLD CHEAP.',
    findFull: 'A DYING RUNNER PRESSES {n} {item} INTO YOUR HAND.',
    findFit: 'A DYING RUNNER HAD {n} {item}. BAG FITS {got}.',
    mugged: 'TAX COLLECTORS TAKE {amt}.',
    muggedEmpty: 'TAX COLLECTORS FIND THE POCKETS EMPTY.',
    gearOffer: 'A QUARTERMASTER OFFERS A {name} FOR {amt}.',
    packOffer: 'A QUARTERMASTER OFFERS A {name} FOR {amt}.',
    foundCash: 'YOU FIND {amt} IN AN UNCLAIMED LOCKER.',
    clinic: 'A GROVE CLINIC CAN PATCH {heal} HP FOR {amt}.',
    clinicTip: 'A CLINIC TECH SLIPS YOU {amt}.',
    quiet: 'THE NIGHT CYCLE PASSES WITH NO ALERTS.',
    runMade: 'YOU LOSE THEM IN THE CANAL ALLEYS.',
    runFail: 'THE ALLEY DEAD-ENDS.',
    escape: 'THE TELEPORT FIRES. YOU ARE GONE.',
    loot: 'THEY ARE DOWN. LOOT {amt}.',
    noLoot: 'STUNNED. THEY DROP NOTHING.',
    travelKind: 'SKIFF',
    debtTo: 'DEBT TO THE LENDER',
    payoffsTo: 'PAY-OFFS TO ENFORCERS',
    sharkWarn: 'OVER ◆20,000 AFTER DAY 10: THE LENDER SENDS COLLECTORS.',
    shopTitle: 'JADE BAZAAR',
    lowHealth: 'LOW HEALTH: A CLINIC HEALS ~15/HP',
    emptyBag: 'THE POCKETS ARE EMPTY.',
    sellHint: "SELL FROM THE MAP, IN THE DISTRICT YOU'RE STANDING IN.",
    heroTag: 'JORIN'
  }
};

const originalCopy: WorldCopy = {
  label: 'STAR TREK',
  cityLine: 'ORION',
  city: "VEL'SHARA",
  short: 'ORION',
  heroName: 'JORIN KESH',
  bio: [
    'EX-STARFLEET. HE SOLD',
    'MEDICAL PATTERNS TO A',
    'COLONY UNDER QUARANTINE.',
    'RANK GONE. RECORD KEPT.',
    '30 DAYS. ◆5,500.'
  ],
  sharkName: 'SYNDICATE LENDER',
  sharkQuote: '"THE SYNDICATE ALWAYS COLLECTS."',
  bankName: 'BANK OF BOLARUS',
  homeBlurb: 'OLD QUARTER',
  chase: (n) =>
    n <= 1
      ? 'AN ORION SYNDICATE ENFORCER BLOCKS THE ALLEY!'
      : `${n} ORION SYNDICATE ENFORCERS BLOCK THE ALLEY!`,
  sharkChase: (n) => `THE SYNDICATE SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'}.`,
  areas: {
    'jade-bazaar': { name: 'Jade Bazaar', label: 'JADE BAZAAR', mapLabel: 'JADE BAZAAR' },
    'syndicate-spire': { name: 'Syndicate Spire', label: 'SYNDICATE SPIRE', mapLabel: 'SPIRE' },
    'spice-docks': { name: 'Spice Docks', label: 'SPICE DOCKS', mapLabel: 'SPICE DOCKS' },
    undergrove: { name: 'Undergrove', label: 'UNDERGROVE', mapLabel: 'UNDERGROVE' },
    'old-quarter': { name: 'Old Quarter', label: 'OLD QUARTER', mapLabel: 'OLD QTR' },
    'emerald-baths': { name: 'Emerald Baths', label: 'EMERALD BATHS', mapLabel: 'EMERALD' }
  },
  items: {
    stims: 'NEURAL STIMS',
    spray: 'HYPOSPRAY',
    ale: 'ROMULAN ALE',
    dermal: 'DERMAL REGEN',
    cord: 'CORDRAZINE',
    vita: 'KETRACEL-WHITE'
  },
  gear: {
    uniform: 'STARFLEET UNIFORM',
    field: 'FORCE FIELD',
    transport: 'EMERGENCY TRANSPORT',
    pistol: 'PHASER'
  },
  packs: {
    pockets: 'UNIFORM POCKETS',
    away: 'AWAY-TEAM PACK',
    satchel: 'PATTERN SATCHEL',
    pouch: 'SUBSPACE POUCH'
  },
  lines: {
    ...publicCopy.lines,
    spikeLead: 'BUYERS IN {area} PAY WHATEVER THE BOARD SAYS.',
    crashLead: 'A SYNDICATE BUST AT {area} DUMPS THE HOLD CHEAP.',
    findFull: 'A DYING SMUGGLER PRESSES {n} {item} INTO YOUR HAND.',
    findFit: 'A DYING SMUGGLER HAD {n} {item}. BAG FITS {got}.',
    mugged: 'SYNDICATE TAX COLLECTORS TAKE {amt}.',
    muggedEmpty: 'SYNDICATE TAX COLLECTORS FIND NOTHING.',
    gearOffer: 'A SHADY QUARTERMASTER OFFERS A {name} FOR {amt}.',
    escape: 'THE TRANSPORTER FIRES. YOU ARE GONE.',
    quiet: 'THE NIGHT CYCLE PASSES. NO RED ALERT.',
    debtTo: 'DEBT TO THE SYNDICATE',
    payoffsTo: 'PAY-OFFS TO THE SYNDICATE',
    sharkWarn: 'OVER ◆20,000 AFTER DAY 10: THE SYNDICATE SENDS COLLECTORS.',
    lowHealth: 'LOW HEALTH: A CLINIC HEALS ~15/HP'
  }
};

export const startrekNames: WorldNames = {
  public: publicCopy,
  original: originalCopy
};
