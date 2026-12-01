/** Mulberry32. Same sequence in the browser and on the server. */

export function rngNext(state: number): { state: number; u: number } {
  let a = state | 0;
  a = (a + 0x6d2b79f5) | 0;
  let t = Math.imul(a ^ (a >>> 15), 1 | a);
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
  const u = ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  return { state: a >>> 0, u };
}

export function rngInt(state: number, n: number): { state: number; value: number } {
  const next = rngNext(state);
  return { state: next.state, value: Math.floor(next.u * n) };
}

export function normalizeSeed(seed: number): number {
  const s = seed >>> 0;
  return s === 0 ? 1 : s;
}
