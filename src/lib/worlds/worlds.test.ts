import { existsSync } from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { applyAction, createGame, encounterChance, runChance, scoreGame } from '../game/engine';
import type { Action, GameState } from '../game/types';
import { getWorld, listWorlds, worldShort } from './index';
import type { WorldDef } from './types';

function must(state: GameState, action: Action): GameState {
  const next = applyAction(state, action);
  if (!next.ok) throw new Error(next.error);
  return next.state;
}

function playMonth(seed: number): { actions: Action[]; net: number } {
  const actions: Action[] = [];
  let state = createGame({ name: 'DEZ9', worldId: 'classic', seed });
  const step = (action: Action) => {
    actions.push(action);
    state = must(state, action);
  };
  const home = state.area;
  const priced = state.prices[state.prices.findIndex((_, i) => getWorld('classic')!.areas[i].id === home)];
  const item = priced.findIndex((price) => price != null && price <= state.cash);
  if (item >= 0) step({ t: 'buy', item, qty: 1 });
  for (let n = 0; n < 29; n++) {
    step({ t: 'wait' });
    if (state.phase === 'travel' && state.travel?.offer) step({ t: 'decline' });
    if (state.phase === 'travel') step({ t: 'continue' });
    let guard = 0;
    while (state.phase === 'encounter' && guard < 8) {
      step({ t: 'pay' });
      guard += 1;
    }
  }
  step({ t: 'finish' });
  if (!state.over) throw new Error('month did not finish');
  return { actions, net: state.over.net };
}

describe('classic world data', () => {
  it('lists only the Classic New York world', () => {
    expect(listWorlds().map((world) => world.id)).toEqual(['classic']);
    expect(getWorld('classic')?.playable).toBe(true);
    expect(getWorld('starwars')).toBeUndefined();
    expect(getWorld('startrek')).toBeUndefined();
    expect(getWorld('gta6')).toBeUndefined();
    expect(getWorld('classic')!.label).toBe('CLASSIC');
    expect(getWorld('classic')!.city).toBe('NEW YORK');
    expect(worldShort('classic')).toBe('NYC');
  });

  it('shares the bag ladder, tiers and one home and shop', () => {
    const world = getWorld('classic')!;
    expect(world.items).toHaveLength(6);
    expect(world.gear).toHaveLength(4);
    expect(world.packs.map((pack) => pack.capacity)).toEqual([100, 150, 220, 300]);
    expect(world.packs.map((pack) => pack.cost)).toEqual([0, 2000, 6000, 15000]);
    expect(world.packs[1].name.toUpperCase()).toMatch(/PACK|BACKPACK|CARGO/);
    expect(world.areas.filter((area) => area.home)).toHaveLength(1);
    expect(world.areas.filter((area) => area.shop)).toHaveLength(1);
    const itemIds = new Set(world.items.map((item) => item.id));
    for (const area of world.areas) {
      expect(area.stockMin).toBeLessThanOrEqual(area.stockMax);
      for (const key of Object.keys(area.itemBias ?? {})) expect(itemIds.has(key)).toBe(true);
    }
  });

  it('points every icon and map at a file that exists', () => {
    const world = getWorld('classic')!;
    const files = [
      world.art.map,
      world.art.mapPlain,
      world.art.areas,
      world.art.title,
      world.art.portrait,
      world.art.heroIdle,
      world.art.heroHurt,
      world.art.enemyIdle,
      world.art.enemyAttack,
      world.art.enemyExtra,
      ...world.items.map((item) => item.icon),
      ...world.gear.map((gear) => gear.icon),
      ...world.packs.map((pack) => pack.icon)
    ];
    for (const file of files) {
      expect(existsSync(path.join('static/art', 'classic', file)), `classic/${file}`).toBe(true);
    }
    expect(existsSync('static/share-image.png')).toBe(true);
  });

  it('keeps the brief gear prices and the shared fight stats', () => {
    const world = getWorld('classic') as WorldDef;
    expect(world.gear.map((gear) => gear.price)).toEqual([400, 1500, 2500, 9000]);
    expect(world.gear[0].runBonus).toBe(0.15);
    expect(world.gear[1].runBonus).toBe(0.3);
    expect(world.gear[1].encounterMod).toBe(-0.1);
    expect(world.gear[2].hitChance).toBe(0.55);
    expect(world.gear[3].hitChance).toBe(0.8);
    expect(world.gear[3].shots).toBe(2);
  });
});

describe('playable months', () => {
  it('finishes a Classic month and scores the same replay', () => {
    const played = playMonth(11);
    const scored = scoreGame('DEZ9', 'classic', 11, played.actions);
    expect(scored.ok).toBe(true);
    if (scored.ok) expect(scored.score).toBe(played.net);
  });

  it('refuses to start a removed world', () => {
    expect(() => createGame({ name: 'DEZ9', worldId: 'gta6', seed: 1 })).toThrow(/not playable/);
  });

  it('keeps classic run and encounter math', () => {
    const plain = createGame({ name: 'DEZ9', worldId: 'classic', seed: 8 });
    expect(runChance(plain)).toBeCloseTo(0.4);
    plain.area = 'staten';
    plain.gear = [false, true, false, false];
    expect(encounterChance(plain)).toBeCloseTo(0.02);
  });
});
