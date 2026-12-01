/** Shared economy. Every world uses these numbers; only names and art change. */

export const DAYS = 30;
export const START_CASH = 2000;
export const START_DEBT = 5500;
export const START_BANK = 0;
export const START_HP = 100;
export const DEBT_RATE = 0.1;
export const BANK_RATE = 0.03;
/** Borrowing cannot push debt above this. Interest can. */
export const DEBT_CAP = 20_000;
export const SELL_RATIO = 0.9;
export const PAY_RATIO = 0.15;
export const RUN_BASE = 0.4;
export const RUN_MIN = 0.05;
export const RUN_MAX = 0.95;
export const ENCOUNTER_BASE = 0.1;
export const ENCOUNTER_PER_20 = 0.01;
export const ENCOUNTER_MIN = 0.02;
export const ENCOUNTER_MAX = 0.8;
export const PRICE_EVENT_CHANCE = 0.15;
export const OTHER_EVENT_CHANCE = 0.1;
export const ENEMY_HIT = 0.3;
export const CLINIC_PER_HP = 15;
export const SHARK_DAY = 10;

export const TIERS: readonly [number, number][] = [
  [15, 60],
  [90, 250],
  [300, 900],
  [1000, 4500],
  [5000, 14000],
  [15000, 30000]
];

export function clamp(n: number, lo: number, hi: number): number {
  return Math.min(hi, Math.max(lo, n));
}

/** Top 20% of the tier range: p >= lo + 0.8 * (hi - lo). */
export function isHighPrice(tier: number, price: number | null): boolean {
  if (price == null) return false;
  const [lo, hi] = TIERS[tier];
  return price >= lo + 0.8 * (hi - lo);
}

export function sellOf(buy: number): number {
  return Math.round((buy * 9) / 10);
}

/** Fence price for an item the current area is not buying, used only at game end. */
export function fencePrice(tier: number): number {
  return sellOf(TIERS[tier][0]);
}

export function interestOf(debt: number, bank: number): { debt: number; bank: number } {
  return {
    debt: Math.round((debt * 11) / 10),
    bank: Math.round((bank * 103) / 100)
  };
}

export function money(n: number, symbol = '$'): string {
  const sign = n < 0 ? '-' : '';
  return sign + symbol + Math.abs(Math.round(n)).toLocaleString('en-US');
}

/** Push a unit interval toward 1 (positive bias) or toward 0 (negative). */
export function biasUnit(u: number, bias: number): number {
  const b = clamp(bias, -0.85, 0.85);
  if (b >= 0) return b + u * (1 - b);
  return u * (1 + b);
}
