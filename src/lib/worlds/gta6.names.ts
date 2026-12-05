import type { WorldCopy, WorldNames } from './copy';
import type { WorldLines } from './types';

/**
 * Sunrise City / Vice City names. Gear and goods stay generic in both sets.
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
  | 'loot'
  | 'noLoot'
  | 'shotsWide'
  | 'tookDamage'
  | 'paid'
  | 'needWeapon'
  | 'borrowCap'
  | 'monthOver'
  | 'escape'
> = {
  spikeBang: '{item} PRICES SPIKE!',
  crashBang: '{item} PRICES CRASH!',
  miss: 'YOU MISS.',
  dropOne: 'YOU DROP ONE.',
  dropMany: 'YOU DROP {n}.',
  stillUp: '{n} STILL UP.',
  loot: 'THEY ARE DOWN. LOOT {amt}.',
  noLoot: 'THEY ARE DOWN. NO LOOT.',
  shotsWide: 'THEIR SHOTS GO WIDE.',
  tookDamage: 'THEY FIRE. YOU TAKE {n} DAMAGE.',
  paid: 'YOU PAY {amt}. THEY LET YOU GO.',
  needWeapon: 'you need a gun',
  borrowCap: 'beto will not lend past the cap',
  monthOver: 'THE MONTH IS OVER.',
  escape: 'THE SMOKE POPS. YOU ARE ALREADY GONE.'
};

const publicCopy: WorldCopy = {
  label: 'SUNRISE CITY',
  cityLine: 'SOL CITY',
  city: 'SOL CITY',
  short: 'SOL',
  heroName: 'MIGUEL ORTEGA',
  bio: [
    'MIGUEL ORTEGA GREW UP',
    "ON A COUSIN'S STORIES.",
    'HE WANTS HIS OWN NAME',
    "AND OWES A MAN WHO",
    'DOES NOT FORGET. $5,500.'
  ],
  sharkName: 'TIO BETO · LENDER',
  sharkQuote: '"FAMILY TABS COME DUE."',
  bankName: 'PALMETTO SAVINGS',
  homeBlurb: 'LITTLE HAVANA',
  chase: (n) => (n <= 1 ? 'AN SCPD CRUISER LIGHTS YOU UP!' : `AN SCPD CRUISER (${n} COPS) LIGHTS YOU UP!`),
  sharkChase: (n) => `TIO BETO SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'} FOR THE TAB.`,
  areas: {
    havana: { name: 'Little Havana', label: 'LITTLE HAVANA', mapLabel: 'HAVANA' },
    downtown: { name: 'Downtown', label: 'DOWNTOWN', mapLabel: 'DOWNTOWN' },
    starfish: { name: 'Pelican Island', label: 'PELICAN ISLAND', mapLabel: 'ISLE' },
    port: { name: 'Sol Port', label: 'SOL PORT', mapLabel: 'SOL PORT' },
    beach: { name: 'Sol Beach', label: 'SOL BEACH', mapLabel: 'BEACH' }
  },
  items: {
    bars: 'BARS',
    weed: 'WEED',
    ket: 'KET',
    molly: 'MOLLY',
    lean: 'LEAN',
    coke: 'COKE'
  },
  gear: {
    ebike: 'E-BIKE',
    smoke: 'SMOKE BOMB',
    pistol: 'PISTOL',
    mgun: 'MACHINE GUN'
  },
  packs: {
    pockets: 'FANNY PACK',
    backpack: 'BACKPACK',
    duffel: 'GYM DUFFEL',
    cooler: 'ROLLING COOLER'
  },
  lines: {
    ...sharedLines,
    spikeLead: 'BUYERS IN {area} PAY SPRING-BREAK PRICES.',
    crashLead: 'A RAID IN {area} DUMPS THE STASH.',
    findFull: 'A COOLER WASHES UP WITH {n} {item}.',
    findFit: 'A COOLER HAD {n} {item}. BAG FITS {got}.',
    mugged: 'JACKED AT A LIGHT. LOST {amt}.',
    muggedEmpty: 'JACKED AT A LIGHT. POCKETS WERE EMPTY.',
    gearOffer: 'A PAWN-SHOP GUY OFFERS A {name} FOR {amt}.',
    packOffer: 'A PAWN-SHOP GUY OFFERS A {name} FOR {amt}.',
    foundCash: 'YOU FIND {amt} IN A DROPPED FANNY PACK.',
    clinic: 'A NIGHT CLINIC CAN PATCH {heal} HP FOR {amt}.',
    clinicTip: 'A NIGHT CLINIC SLIPS YOU {amt}.',
    quiet: 'QUIET NIGHT. NOTHING ON THE SCANNER.',
    runMade: 'YOU CUT THROUGH AN ALLEY AND LOSE THEM.',
    runFail: 'THE ALLEY IS A DEAD END.',
    travelKind: 'CAUSEWAY',
    debtTo: 'DEBT TO TIO BETO',
    payoffsTo: 'PAY-OFFS TO SCPD',
    sharkWarn: 'OVER $20,000 AFTER DAY 10: BETO SENDS COLLECTORS.',
    shopTitle: 'PELICAN GARAGE',
    lowHealth: 'LOW HEALTH: A CLINIC HEALS ~15/HP',
    emptyBag: 'THE PACK IS EMPTY.',
    sellHint: "SELL FROM THE MAP, IN THE DISTRICT YOU'RE STANDING IN.",
    heroTag: 'MIGUEL'
  }
};

const originalCopy: WorldCopy = {
  label: 'GTA6',
  cityLine: 'VICE CITY',
  city: 'VICE CITY',
  short: 'VICE',
  heroName: 'MIGUEL CAMINOS',
  bio: [
    "LUCIA'S COUSIN. HE GREW",
    'UP ON THE STORIES AND',
    'WANTS HIS OWN NAME IN',
    'VICE. THE TAB IS REAL.',
    '30 DAYS. $5,500.'
  ],
  sharkName: 'TIO BETO · LENDER',
  sharkQuote: '"FAMILY TABS COME DUE."',
  bankName: 'LEONIDA SAVINGS',
  homeBlurb: 'LITTLE HAVANA',
  chase: (n) => (n <= 1 ? 'A VCPD CRUISER LIGHTS YOU UP!' : `A VCPD CRUISER (${n} COPS) LIGHTS YOU UP!`),
  sharkChase: (n) => `TIO BETO SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'} FOR THE TAB.`,
  areas: {
    havana: { name: 'Little Havana', label: 'LITTLE HAVANA', mapLabel: 'HAVANA' },
    downtown: { name: 'Downtown', label: 'DOWNTOWN', mapLabel: 'DOWNTOWN' },
    starfish: { name: 'Starfish Island', label: 'STARFISH ISLAND', mapLabel: 'STAR' },
    port: { name: 'Vice Port', label: 'VICE PORT', mapLabel: 'VICE PORT' },
    beach: { name: 'Vice Beach', label: 'VICE BEACH', mapLabel: 'BEACH' }
  },
  items: publicCopy.items,
  gear: publicCopy.gear,
  packs: publicCopy.packs,
  lines: {
    ...publicCopy.lines,
    spikeLead: 'SPRING BREAK HITS {area}. BUYERS PAY WILD.',
    crashLead: 'VCPD RAIDS {area}. THE STASH HITS THE STREET.',
    payoffsTo: 'PAY-OFFS TO VCPD',
    shopTitle: 'STARFISH GARAGE',
    quiet: 'QUIET NIGHT ON THE VICE STRIP.',
    debtTo: 'DEBT TO TIO BETO'
  }
};

export const gta6Names: WorldNames = {
  public: publicCopy,
  original: originalCopy
};
