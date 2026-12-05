import type { WorldCopy, WorldNames } from './copy';

/**
 * Classic / New York. Real place names, so the public set and the original set
 * are the same text. Every proper name for this world lives in this file.
 */
const classicCopy: WorldCopy = {
  label: 'CLASSIC',
  cityLine: 'NEW YORK',
  city: 'NEW YORK',
  short: 'NYC',
  heroName: 'DEZ MERCER',
  bio: [
    '24. FOUR YEARS UPSTATE.',
    'EVERY APPLICATION DIES',
    'AT THE RECORD BOX.',
    'OWES BIG SAL $5,500.',
    '30 DAYS TO MAKE IT RIGHT.'
  ],
  sharkName: 'BIG SAL · LOAN SHARK',
  sharkQuote: '"PAY ME BACK, KID. OR ELSE."',
  bankName: 'FIRST BRONX SAVINGS',
  homeBlurb: 'THE BRONX',
  chase: (n) =>
    n <= 1
      ? 'DET. KOWALSKI IS ON YOUR TAIL!'
      : `DET. KOWALSKI + ${n - 1} DEPUT${n - 1 === 1 ? 'Y' : 'IES'} ARE ON YOUR TAIL!`,
  sharkChase: (n) => `BIG SAL SENDS ${n} ENFORCER${n === 1 ? '' : 'S'} FOR THE CASH.`,
  areas: {
    bronx: { name: 'The Bronx', label: 'THE BRONX', mapLabel: 'BRONX' },
    harlem: { name: 'Harlem', label: 'HARLEM', mapLabel: 'HARLEM' },
    manhattan: { name: 'Manhattan', label: 'MANHATTAN', mapLabel: 'MANHATTAN' },
    queens: { name: 'Queens', label: 'QUEENS', mapLabel: 'QUEENS' },
    brooklyn: { name: 'Brooklyn', label: 'BROOKLYN', mapLabel: 'BROOKLYN' },
    staten: { name: 'Staten Island', label: 'STATEN ISLAND', mapLabel: 'STATEN' }
  },
  items: {
    ludes: 'LUDES',
    speed: 'SPEED',
    weed: 'WEED',
    acid: 'ACID',
    heroin: 'HEROIN',
    cocaine: 'COCAINE'
  },
  gear: {
    sneakers: 'SNEAKERS',
    skateboard: 'SKATEBOARD',
    pistol: '6-SHOOTER',
    mgun: 'MACHINE GUN'
  },
  packs: {
    pockets: 'COAT POCKETS',
    backpack: 'BACKPACK',
    duffel: 'DUFFEL BAG',
    cart: 'SHOPPING CART'
  },
  lines: {
    spikeLead: 'BUYERS IN {area} PAY WILD PRICES.',
    crashLead: 'COPS RAID A {area} STASH HOUSE.',
    spikeBang: '{item} PRICES SPIKE!',
    crashBang: '{item} PRICES CRASH!',
    findFull: 'YOU FIND {n} {item} UNDER A BENCH.',
    findFit: 'YOU FIND {n} {item}. BAG FITS {got}.',
    mugged: 'MUGGED ON THE TRAIN. LOST {amt}.',
    muggedEmpty: 'MUGGED ON THE TRAIN. POCKETS WERE EMPTY.',
    gearOffer: 'A GUY IN AN ALLEY OFFERS A {name} FOR {amt}.',
    packOffer: 'SOMEONE OFFERS A {name} FOR {amt}.',
    foundCash: 'YOU FIND {amt} IN A COAT.',
    clinic: 'A FREE CLINIC CAN PATCH {heal} HP FOR {amt}.',
    clinicTip: 'A CLINIC TIPS YOU {amt}.',
    quiet: 'A QUIET NIGHT. NO NEWS.',
    monthOver: 'THE MONTH IS OVER.',
    runMade: 'YOU LOSE THEM IN THE ALLEY.',
    runFail: 'YOU CANNOT BREAK FREE.',
    escape: 'YOU SLIP THE TAIL.',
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
    borrowCap: 'sal will not lend past the cap',
    travelKind: 'SUBWAY',
    debtTo: 'DEBT TO BIG SAL',
    payoffsTo: 'PAY-OFFS TO COPS',
    sharkWarn: 'OVER $20,000 AFTER DAY 10: SAL SENDS ENFORCERS.',
    shopTitle: 'QUEENS GEAR SHOP',
    lowHealth: 'LOW HEALTH: A CLINIC HEALS ~15/HP',
    emptyBag: 'POCKETS ARE EMPTY.',
    sellHint: "SELL FROM THE MAP, IN THE BOROUGH YOU'RE STANDING IN.",
    heroTag: 'DEZ'
  }
};

export const classicNames: WorldNames = {
  public: classicCopy,
  original: classicCopy
};
