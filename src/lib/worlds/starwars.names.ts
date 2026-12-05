import type { WorldCopy, WorldNames } from './copy';
import type { WorldLines } from './types';

/**
 * Galaxy / Coruscant names. Public set is the default. Original set is the
 * franchise wording, switched on from Settings or ORIGINAL_NAMES.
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
  borrowCap: 'gorran will not lend past the cap',
  monthOver: 'THE MONTH IS OVER.'
};

const publicCopy: WorldCopy = {
  label: 'GALAXY',
  cityLine: 'CORVANIS PRIME',
  city: 'CORVANIS PRIME',
  short: 'CORV',
  heroName: 'KADE VOSS',
  bio: [
    'KADE VOSS WALKED OFF',
    'A PATROL HE WOULD NOT',
    'FINISH. THE ARMOR IS',
    'SCRAP. THE LEDGER IS',
    'NOT. 30 DAYS. CR5,500.'
  ],
  sharkName: 'OLD GORRAN · LENDER',
  sharkQuote: '"THE LEDGER DOES NOT SLEEP."',
  bankName: 'UNDERLEVEL CREDIT',
  homeBlurb: 'SOUTHERN UNDERGROUND',
  chase: (n) =>
    n <= 1 ? 'A HEGEMONY ENFORCER IS ON YOU!' : `HEGEMONY ENFORCERS (${n}) CLOSE IN!`,
  sharkChase: (n) => `GORRAN SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'} FOR THE DEBT.`,
  areas: {
    spires: { name: 'Upper Spires', label: 'UPPER SPIRES', mapLabel: 'UPPER SPIRES' },
    senate: { name: 'Assembly District', label: 'ASSEMBLY', mapLabel: 'ASSEMBLY' },
    uscru: { name: 'Neon Tier', label: 'NEON TIER', mapLabel: 'NEON TIER' },
    works: { name: 'The Works', label: 'THE WORKS', mapLabel: 'THE WORKS' },
    southern: { name: 'Southern Underground', label: 'SOUTHERN', mapLabel: 'SOUTHERN' },
    l1313: { name: 'Tier 1919', label: 'TIER 1919', mapLabel: 'TIER 1919' }
  },
  items: {
    stims: 'STIMS',
    gel: 'HEAL-GEL',
    sticks: 'DREAMSTICKS',
    ryth: 'RYTH',
    chips: 'MEDCHIPS',
    glimmer: 'GLIMMER'
  },
  gear: {
    boots: 'GRAV BOOTS',
    speeder: 'HOVER-BIKE',
    droid: 'BATTLE-BOT',
    blaster: 'LASER GUN'
  },
  packs: {
    pouch: 'BELT POUCH',
    cargo: 'CARGO PACK',
    satchel: 'SMUGGLER SATCHEL',
    crate: 'REPULSOR CRATE'
  },
  lines: {
    ...sharedLines,
    spikeLead: 'BUYERS IN {area} BID LIKE THE SKY IS FALLING.',
    crashLead: 'A SWEEP HITS {area}. STOCK FLOODS THE LANE.',
    findFull: 'A WRECKED HAULER HID {n} {item}.',
    findFit: 'A WRECKED HAULER HID {n} {item}. BAG FITS {got}.',
    mugged: 'A PICKER LIFTS {amt} OFF YOUR BELT.',
    muggedEmpty: 'A PICKER FINDS YOUR BELT EMPTY.',
    gearOffer: 'A SCRAP DEALER OFFERS A {name} FOR {amt}.',
    packOffer: 'A SCRAP DEALER OFFERS A {name} FOR {amt}.',
    foundCash: 'YOU FIND {amt} IN A DROPPED TOOL CASE.',
    clinic: 'AN UNDERLEVEL MED-BAY CAN PATCH {heal} HP FOR {amt}.',
    clinicTip: 'A MED-BAY SLIPS YOU {amt}.',
    quiet: 'A QUIET WATCH. NO WORD FROM THE LEVELS.',
    runMade: 'YOU LOSE THEM DOWN A SIDE SHAFT.',
    runFail: 'THE GAP CLOSES. YOU ARE STILL IN IT.',
    escape: 'YOU DROP OFF THE LANE AND THEY LOSE YOU.',
    loot: 'THEY ARE DOWN. LOOT {amt}.',
    noLoot: 'THEY ARE DOWN. NOTHING TO TAKE.',
    travelKind: 'LANE',
    debtTo: 'DEBT TO GORRAN',
    payoffsTo: 'PAY-OFFS TO PATROLS',
    sharkWarn: 'OVER CR20,000 AFTER DAY 10: GORRAN SENDS COLLECTORS.',
    shopTitle: 'THE WORKS',
    lowHealth: 'LOW HEALTH: A MED-BAY HEALS ~15/HP',
    emptyBag: 'THE POUCH IS EMPTY.',
    sellHint: "SELL FROM THE MAP, ON THE LEVEL YOU'RE STANDING ON.",
    heroTag: 'KADE'
  }
};

const originalCopy: WorldCopy = {
  label: 'STAR WARS',
  cityLine: 'CORUSCANT',
  city: 'CORUSCANT',
  short: 'CORU',
  heroName: 'KADE VOSS',
  bio: [
    'EX-TK-4417. HE DROPPED',
    'THE ARMOR AFTER ONE',
    'ORDER HE WOULD NOT',
    'FOLLOW. THE RECORD',
    'STAYED. OWES CR5,500.'
  ],
  sharkName: 'OLD GORRAN · LENDER',
  sharkQuote: '"THE LEDGER DOES NOT SLEEP."',
  bankName: 'UNDERLEVEL CREDIT',
  homeBlurb: 'SOUTHERN UNDERGROUND',
  chase: (n) =>
    n <= 1
      ? 'A STORMTROOPER HAS YOU IN HIS SIGHTS!'
      : `A STORMTROOPER PATROL (${n}) HAS SPOTTED YOU!`,
  sharkChase: (n) => `GORRAN SENDS ${n} COLLECTOR${n === 1 ? '' : 'S'} FOR THE DEBT.`,
  areas: {
    spires: { name: 'Upper Spires', label: 'UPPER SPIRES', mapLabel: 'UPPER SPIRES' },
    senate: { name: 'Senate District', label: 'SENATE', mapLabel: 'SENATE' },
    uscru: { name: 'Uscru Entertainment', label: 'USCRU', mapLabel: 'USCRU' },
    works: { name: 'The Works', label: 'THE WORKS', mapLabel: 'THE WORKS' },
    southern: { name: 'Southern Underground', label: 'SOUTHERN', mapLabel: 'SOUTHERN' },
    l1313: { name: 'Level 1313', label: 'LEVEL 1313', mapLabel: 'LEVEL 1313' }
  },
  items: {
    stims: 'STIMS',
    gel: 'BACTA',
    sticks: 'DEATHSTICKS',
    ryth: 'RYLL',
    chips: 'MEDCHIPS',
    glimmer: 'GLITTERSTIM'
  },
  gear: {
    boots: 'GRAV BOOTS',
    speeder: 'SPEEDER BIKE',
    droid: 'BATTLE DROID',
    blaster: 'LASER GUN'
  },
  packs: {
    pouch: 'BELT POUCH',
    cargo: 'CARGO PACK',
    satchel: 'SMUGGLER SATCHEL',
    crate: 'REPULSOR CRATE'
  },
  lines: {
    ...publicCopy.lines,
    spikeLead: 'BUYERS IN {area} BID LIKE THE SPIRES ARE BURNING.',
    crashLead: 'A PATROL SWEEP HITS {area}. STOCK FLOODS THE LANE.',
    findFull: 'A WRECKED SPEEDER HID {n} {item}.',
    findFit: 'A WRECKED SPEEDER HID {n} {item}. BAG FITS {got}.',
    mugged: 'A PICKPOCKET DROID LIFTS {amt}.',
    muggedEmpty: 'A PICKPOCKET DROID FINDS NOTHING.',
    gearOffer: 'A SCRAP DEALER OFFERS A USED {name} FOR {amt}.',
    packOffer: 'A SCRAP DEALER OFFERS A {name} FOR {amt}.',
    clinic: 'AN UNDERGROUND MED-DROID CAN PATCH {heal} HP FOR {amt}.',
    clinicTip: 'A MED-DROID SLIPS YOU {amt}.',
    quiet: 'A QUIET WATCH BETWEEN THE LEVELS.',
    runMade: 'YOU LOSE THE PATROL IN THE TRAFFIC LANE.',
    runFail: 'THE LANE BOXES YOU IN.',
    payoffsTo: 'PAY-OFFS TO TROOPERS',
    lowHealth: 'LOW HEALTH: A MED-DROID HEALS ~15/HP',
    sharkWarn: 'OVER CR20,000 AFTER DAY 10: GORRAN SENDS COLLECTORS.'
  }
};

export const starwarsNames: WorldNames = {
  public: publicCopy,
  original: originalCopy
};
