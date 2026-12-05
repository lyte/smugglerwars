export type LogTone = 'ink' | 'hi' | 'mid' | 'red' | 'orange';

export interface NewsLine {
  text: string;
  tone: LogTone;
}

export interface Offer {
  kind: 'gear' | 'pack' | 'clinic';
  /** Gear slot or pack tier. */
  index: number;
  price: number;
  heal?: number;
  text: string;
}

export interface TravelView {
  fromId: string;
  toId: string;
  dayFrom: number;
  dayTo: number;
  ended: boolean;
  debtBefore: number;
  debtAfter: number;
  bankBefore: number;
  bankAfter: number;
  news: NewsLine[];
  offer: Offer | null;
}

export interface Encounter {
  kind: 'police' | 'shark';
  enemies: number;
  enemiesStart: number;
  chase: string;
  log: NewsLine[];
}

export interface OverInfo {
  cash: number;
  sold: number;
  bank: number;
  debt: number;
  net: number;
  died: boolean;
  muggings: number;
  payoffs: number;
}

export interface GameState {
  v: 1;
  name: string;
  worldId: string;
  seed: number;
  rng: number;
  day: number;
  cash: number;
  debt: number;
  bank: number;
  hp: number;
  packTier: number;
  inv: number[];
  gear: boolean[];
  /** Sure escapes left, from gear that grants them. */
  escapes: number;
  area: string;
  viewed: string;
  /** Buy prices, [areaIndex][itemIndex]. Null means not stocked. */
  prices: (number | null)[][];
  phase: 'play' | 'travel' | 'encounter' | 'over';
  travel: TravelView | null;
  queue: Encounter[];
  encounter: Encounter | null;
  ending: boolean;
  over: OverInfo | null;
  died: boolean;
  stats: { muggings: number; payoffs: number };
}

export type Action =
  | { t: 'view'; area: string }
  | { t: 'buy'; item: number; qty: number }
  | { t: 'sell'; item: number; qty: number }
  | { t: 'travel'; area: string }
  | { t: 'wait' }
  | { t: 'finish' }
  | { t: 'accept' }
  | { t: 'decline' }
  | { t: 'continue' }
  | { t: 'run' }
  | { t: 'fight' }
  | { t: 'pay' }
  | { t: 'repay'; amount: number }
  | { t: 'borrow'; amount: number }
  | { t: 'deposit'; amount: number }
  | { t: 'withdraw'; amount: number }
  | { t: 'buyGear'; slot: number }
  | { t: 'buyPack'; tier: number };

export type ApplyResult = { ok: true; state: GameState } | { ok: false; error: string };

const TYPES = new Set<Action['t']>([
  'view', 'buy', 'sell', 'travel', 'wait', 'finish', 'accept', 'decline', 'continue',
  'run', 'fight', 'pay', 'repay', 'borrow', 'deposit', 'withdraw', 'buyGear', 'buyPack'
]);

function intField(v: unknown, min: number, max: number): number | null {
  if (typeof v !== 'number' || !Number.isInteger(v) || v < min || v > max) return null;
  return v;
}

export function parseAction(raw: unknown): Action | null {
  if (!raw || typeof raw !== 'object') return null;
  const a = raw as Record<string, unknown>;
  if (typeof a.t !== 'string' || !TYPES.has(a.t as Action['t'])) return null;
  switch (a.t) {
    case 'view':
    case 'travel':
      return typeof a.area === 'string' && a.area.length < 40 ? { t: a.t, area: a.area } : null;
    case 'buy':
    case 'sell': {
      const item = intField(a.item, 0, 5);
      const qty = intField(a.qty, 1, 300);
      return item == null || qty == null ? null : { t: a.t, item, qty };
    }
    case 'repay':
    case 'borrow':
    case 'deposit':
    case 'withdraw': {
      const amount = intField(a.amount, 1, 1_000_000_000);
      return amount == null ? null : { t: a.t, amount };
    }
    case 'buyGear': {
      const slot = intField(a.slot, 0, 3);
      return slot == null ? null : { t: 'buyGear', slot };
    }
    case 'buyPack': {
      const tier = intField(a.tier, 1, 3);
      return tier == null ? null : { t: 'buyPack', tier };
    }
    case 'wait':
    case 'finish':
    case 'accept':
    case 'decline':
    case 'continue':
    case 'run':
    case 'fight':
    case 'pay':
      return { t: a.t };
    default:
      return null;
  }
}
