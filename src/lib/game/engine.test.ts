import { describe, expect, it } from 'vitest';
import { applyAction, createGame, encounterChance, runChance, scoreGame } from './engine';
import { validateName } from './names';
import { fencePrice, interestOf, isHighPrice, sellOf, TIERS } from './rules';
import type { Action, GameState } from './types';
import { classic } from '../worlds/classic';

function must(state: GameState, action: Action): GameState {
  const next = applyAction(state, action);
  if (!next.ok) throw new Error(next.error);
  return next.state;
}

function stocked(row: (number | null)[]): number {
  return row.filter((p) => p != null).length;
}

describe('prices', () => {
  it('flags the top 20% of a tier and sells at 90%', () => {
    const [lo, hi] = TIERS[0];
    const line = lo + 0.8 * (hi - lo);
    expect(isHighPrice(0, line)).toBe(true);
    expect(isHighPrice(0, line - 0.01)).toBe(false);
    expect(isHighPrice(0, null)).toBe(false);
    expect(sellOf(658)).toBe(592);
    expect(sellOf(158)).toBe(142);
    expect(fencePrice(0)).toBe(sellOf(TIERS[0][0]));
  });

  it('stocks each area inside its band and keeps day-1 prices inside the tier', () => {
    for (let seed = 1; seed <= 40; seed++) {
      const s = createGame({ name: 'DEZ9', worldId: 'classic', seed });
      s.prices.forEach((row, a) => {
        const area = classic.areas[a];
        const n = stocked(row);
        expect(n).toBeGreaterThanOrEqual(area.stockMin);
        expect(n).toBeLessThanOrEqual(area.stockMax);
        row.forEach((p, i) => {
          if (p == null) return;
          expect(p).toBeGreaterThanOrEqual(TIERS[i][0]);
          expect(p).toBeLessThanOrEqual(TIERS[i][1]);
        });
      });
      expect(stocked(s.prices[5])).toBe(4);
      expect(stocked(s.prices[4])).toBeGreaterThanOrEqual(5);
    }
  });

  it('lets a price event leave the tier', () => {
    let saw = false;
    for (let seed = 1; seed <= 80 && !saw; seed++) {
      let s = createGame({ name: 'DEZ9', worldId: 'classic', seed });
      s = must(s, { t: 'wait' });
      s.prices.forEach((row) => {
        row.forEach((p, i) => {
          if (p != null && (p < TIERS[i][0] || p > TIERS[i][1])) saw = true;
        });
      });
    }
    expect(saw).toBe(true);
  });
});

describe('interest and the loan shark', () => {
  it('compounds debt at 10% and the bank at 3%', () => {
    expect(interestOf(5500, 0)).toEqual({ debt: 6050, bank: 0 });
    expect(interestOf(9750, 3000)).toEqual({ debt: 10725, bank: 3090 });
  });

  it('caps new borrowing at 20000 and lets interest go past it', () => {
    let s = createGame({ name: 'DEZ9', worldId: 'classic', seed: 3 });
    s = must(s, { t: 'borrow', amount: 14500 });
    expect(s.debt).toBe(20000);
    expect(s.cash).toBe(2000 + 14500);
    const refused = applyAction(s, { t: 'borrow', amount: 1 });
    expect(refused.ok).toBe(false);
    s = must(s, { t: 'wait' });
    expect(s.travel?.debtAfter).toBe(22000);
  });

  it('sends enforcers after day 10 once debt is over the cap', () => {
    let s = createGame({ name: 'DEZ9', worldId: 'classic', seed: 4 });
    s.day = 11;
    s.debt = 21000;
    s = must(s, { t: 'wait' });
    expect(s.queue.some((e) => e.kind === 'shark')).toBe(true);
  });
});

describe('encounters', () => {
  it('raises the run chance with gear and the encounter chance with cargo and area', () => {
    const s = createGame({ name: 'DEZ9', worldId: 'classic', seed: 8 });
    expect(runChance(s)).toBeCloseTo(0.4);
    s.gear[0] = true;
    s.gear[1] = true;
    expect(runChance(s)).toBeCloseTo(0.85);
    s.gear[1] = false;
    s.area = 'manhattan';
    s.inv[0] = 40;
    expect(encounterChance(s)).toBeCloseTo(0.2);
    s.area = 'staten';
    s.inv[0] = 0;
    s.gear = [false, true, false, false];
    expect(encounterChance(s)).toBeCloseTo(0.02);
  });

  it('refuses a fight with no gun and takes 15% to pay them off', () => {
    let paid = false;
    for (let seed = 1; seed <= 500 && !paid; seed++) {
      let s = createGame({ name: 'DEZ9', worldId: 'classic', seed });
      s = must(s, { t: 'wait' });
      if (s.travel?.offer) s = must(s, { t: 'decline' });
      if (s.queue.length === 0) continue;
      s = must(s, { t: 'continue' });
      if (s.phase !== 'encounter') continue;
      expect(applyAction(s, { t: 'fight' }).ok).toBe(false);
      const before = s.cash;
      s = must(s, { t: 'pay' });
      expect(before - s.cash).toBe(Math.round((before * 15) / 100));
      paid = true;
    }
    expect(paid).toBe(true);
  });

  it('ends the run at 0 hp and still produces a score, marked died', () => {
    let died = false;
    for (let seed = 1; seed <= 80 && !died; seed++) {
      let s = createGame({ name: 'DEZ9', worldId: 'classic', seed });
      s = must(s, { t: 'wait' });
      if (s.travel?.offer) s = must(s, { t: 'decline' });
      s = must(s, { t: 'continue' });
      if (s.phase !== 'encounter') continue;
      s.hp = 1;
      let guard = 0;
      while (s.phase === 'encounter' && s.hp > 0 && guard < 40) {
        s = must(s, { t: 'run' });
        guard += 1;
      }
      if (!s.died) continue;
      expect(s.phase).toBe('over');
      expect(s.over?.died).toBe(true);
      expect(s.over?.sold).toBe(0);
      expect(s.over?.net).toBe((s.over?.cash ?? 0) + (s.over?.bank ?? 0) - (s.over?.debt ?? 0));
      died = true;
    }
    expect(died).toBe(true);
  });
});

describe('score validation', () => {
  it('replays a full month to the same net worth and rejects a forged log', () => {
    const seed = 42;
    const actions: Action[] = [];
    let s = createGame({ name: 'DEZ9', worldId: 'classic', seed });
    const home = classic.areas.findIndex((a) => a.home);
    const item = s.prices[home].findIndex((p) => p != null && p <= s.cash);
    expect(item).toBeGreaterThanOrEqual(0);
    const buy: Action = { t: 'buy', item, qty: 1 };
    actions.push(buy);
    s = must(s, buy);

    for (let n = 0; n < 29; n++) {
      actions.push({ t: 'wait' });
      s = must(s, { t: 'wait' });
      if (s.phase === 'travel' && s.travel?.offer) {
        actions.push({ t: 'decline' });
        s = must(s, { t: 'decline' });
      }
      if (s.phase === 'travel') {
        actions.push({ t: 'continue' });
        s = must(s, { t: 'continue' });
      }
      let guard = 0;
      while (s.phase === 'encounter' && guard < 8) {
        actions.push({ t: 'pay' });
        s = must(s, { t: 'pay' });
        guard += 1;
      }
    }
    expect(s.day).toBe(30);
    expect(s.phase).toBe('play');
    actions.push({ t: 'finish' });
    s = must(s, { t: 'finish' });
    expect(s.phase).toBe('over');
    expect(s.over?.died).toBe(false);
    expect(s.over?.net).toBe((s.over?.cash ?? 0) + (s.over?.sold ?? 0) + (s.over?.bank ?? 0) - (s.over?.debt ?? 0));

    const scored = scoreGame('DEZ9', 'classic', seed, actions);
    expect(scored.ok).toBe(true);
    if (scored.ok) expect(scored.score).toBe(s.over?.net);

    const again = scoreGame('dez9', 'classic', seed, actions);
    expect(again.ok).toBe(true);
    if (again.ok && scored.ok) expect(again.score).toBe(scored.score);

    const forged = actions.map((a) => ({ ...a }));
    forged[0] = { t: 'buy', item, qty: 300 };
    expect(scoreGame('DEZ9', 'classic', seed, forged).ok).toBe(false);
    expect(scoreGame('DEZ9', 'classic', seed, actions.slice(0, -1)).ok).toBe(false);
    expect(scoreGame('FUCK', 'classic', seed, actions).ok).toBe(false);
    expect(validateName('5H1T')).toBeTruthy();
    expect(validateName('DEZ9')).toBeNull();
  });
});
