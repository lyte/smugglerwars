import { existsSync } from 'node:fs';
import path from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import { applyAction, createGame, encounterChance, runChance, scoreGame } from '../game/engine';
import type { Action, GameState } from '../game/types';
import { getWorld, listWorlds, worldShort } from './index';
import { nameModeFromEnv, setNameMode } from './mode';
import type { WorldDef } from './types';

const IDS = ['classic', 'starwars', 'startrek', 'gta6'] as const;

afterEach(() => setNameMode('public'));

function must(state: GameState, action: Action): GameState {
  const next = applyAction(state, action);
  if (!next.ok) throw new Error(next.error);
  return next.state;
}

function textOf(world: WorldDef): string {
  return [
    world.label,
    world.cityLine,
    world.city,
    world.short,
    world.heroName,
    ...world.bio,
    world.sharkName,
    world.sharkQuote,
    world.bankName,
    world.homeBlurb,
    world.chase(1),
    world.chase(3),
    world.sharkChase(2),
    ...world.areas.flatMap((area) => [area.name, area.label, area.mapLabel]),
    ...world.items.map((item) => item.name),
    ...world.gear.map((gear) => gear.name),
    ...world.packs.map((pack) => pack.name),
    ...Object.values(world.lines)
  ]
    .join('\n')
    .toUpperCase();
}

function playMonth(worldId: string, seed: number): { actions: Action[]; net: number } {
  const actions: Action[] = [];
  let state = createGame({ name: 'DEZ9', worldId, seed });
  const step = (action: Action) => {
    actions.push(action);
    state = must(state, action);
  };
  const home = state.area;
  const priced = state.prices[state.prices.findIndex((_, i) => getWorld(worldId)!.areas[i].id === home)];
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

describe('world data', () => {
  it('lists four playable worlds in choose-screen order', () => {
    expect(listWorlds().map((world) => world.id)).toEqual([...IDS]);
    for (const id of IDS) expect(getWorld(id)?.playable).toBe(true);
  });

  it('shares the bag ladder, tiers and one home and shop', () => {
    for (const id of IDS) {
      const world = getWorld(id)!;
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
    }
  });

  it('points every icon and map at a file that exists', () => {
    for (const id of IDS) {
      const world = getWorld(id)!;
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
        expect(existsSync(path.join('static/art', id, file)), `${id}/${file}`).toBe(true);
      }
    }
  });

  it('keeps the brief gear prices and the shared fight stats', () => {
    const prices = (id: string) => getWorld(id)!.gear.map((gear) => gear.price);
    expect(prices('classic')).toEqual([400, 1500, 2500, 9000]);
    expect(prices('starwars')).toEqual([500, 2000, 4000, 3500]);
    expect(prices('startrek')).toEqual([600, 3000, 2500, 3500]);
    expect(prices('gta6')).toEqual([1500, 300, 2500, 9000]);

    const droid = getWorld('starwars')!.gear[2];
    expect(droid.damageFactor).toBe(0.5);
    expect(droid.coverHit).toBe(0.4);
    expect(droid.shots).toBe(0);

    const trek = getWorld('startrek')!.gear;
    expect(trek[0].encounterMod).toBe(-0.25);
    expect(trek[1].damageFactor).toBe(0.5);
    expect(trek[2].escapes).toBe(3);
    expect(trek[3].loots).toBe(false);
    expect(trek[3].hitChance).toBe(0.65);

    const gta = getWorld('gta6')!.gear;
    expect(gta[0].runBonus).toBe(0.3);
    expect(gta[0].encounterMod).toBe(-0.1);
    expect(gta[1].escapes).toBe(3);
    expect(gta[2].hitChance).toBe(0.55);
    expect(gta[3].shots).toBe(2);
  });
});

describe('name toggle', () => {
  it('reads ORIGINAL_NAMES as the private-install default', () => {
    expect(nameModeFromEnv(undefined)).toBe('public');
    expect(nameModeFromEnv('')).toBe('public');
    expect(nameModeFromEnv('0')).toBe('public');
    expect(nameModeFromEnv('1')).toBe('original');
    expect(nameModeFromEnv('true')).toBe('original');
    expect(nameModeFromEnv('YES')).toBe('original');
  });

  it('starts on the public names and swaps only the three themed worlds', () => {
    expect(getWorld('starwars')!.label).toBe('GALAXY');
    expect(getWorld('startrek')!.label).toBe('FRONTIER FLEET');
    expect(getWorld('gta6')!.label).toBe('SUNRISE CITY');
    expect(worldShort('starwars')).toBe('CORV');

    const before = getWorld('starwars')!;
    setNameMode('original');
    const after = getWorld('starwars')!;
    expect(after.label).toBe('STAR WARS');
    expect(after.city).toBe('CORUSCANT');
    expect(after.items.map((item) => item.id)).toEqual(before.items.map((item) => item.id));
    expect(after.gear.map((gear) => gear.price)).toEqual(before.gear.map((gear) => gear.price));
    expect(after.areas.map((area) => area.id)).toEqual(before.areas.map((area) => area.id));
    expect(getWorld('startrek')!.short).toBe('ORION');
    expect(getWorld('gta6')!.heroName).toBe('MIGUEL CAMINOS');
    expect(getWorld('classic')!.label).toBe('CLASSIC');
    expect(getWorld('classic')!.city).toBe('NEW YORK');
    expect(worldShort('gta6')).toBe('VICE');
  });

  it('keeps franchise names out of the public set', () => {
    const banned = [
      'STAR WARS',
      'STAR TREK',
      'CORUSCANT',
      'STORMTROOPER',
      'BACTA',
      'DEATHSTICK',
      'GLITTERSTIM',
      'RYLL',
      'TK-4417',
      'SPEEDER',
      'DROID',
      'USCRU',
      '1313',
      'STARFLEET',
      'ROMULAN',
      'KETRACEL',
      'CORDRAZINE',
      'LATINUM',
      'PHASER',
      'BOLARUS',
      'ORION',
      'HYPOSPRAY',
      'SUBSPACE',
      'VICE',
      'VCPD',
      'LEONIDA',
      'LUCIA',
      'STARFISH',
      'GTA'
    ];
    for (const id of ['starwars', 'startrek', 'gta6'] as const) {
      const text = textOf(getWorld(id)!);
      for (const word of banned) {
        expect(text.includes(word), `${id} public text contains ${word}`).toBe(false);
      }
    }
  });

  it('puts the original names back when the toggle is on', () => {
    setNameMode('original');
    expect(textOf(getWorld('starwars')!)).toContain('CORUSCANT');
    expect(textOf(getWorld('starwars')!)).toContain('STORMTROOPER');
    expect(textOf(getWorld('starwars')!)).toContain('BACTA');
    expect(textOf(getWorld('startrek')!)).toContain('ORION');
    expect(textOf(getWorld('startrek')!)).toContain('ROMULAN ALE');
    expect(textOf(getWorld('startrek')!)).toContain('PHASER');
    expect(textOf(getWorld('gta6')!)).toContain('VICE CITY');
    expect(textOf(getWorld('gta6')!)).toContain('VCPD');
    expect(textOf(getWorld('gta6')!)).toContain('LEONIDA');
  });
});

describe('playable months', () => {
  it('finishes a month in every world, with the same score under either name set', () => {
    for (const id of IDS) {
      setNameMode('public');
      const played = playMonth(id, 11);
      const scored = scoreGame('DEZ9', id, 11, played.actions);
      expect(scored.ok).toBe(true);
      if (scored.ok) expect(scored.score).toBe(played.net);

      setNameMode('original');
      const again = scoreGame('DEZ9', id, 11, played.actions);
      expect(again.ok).toBe(true);
      if (again.ok && scored.ok) expect(again.score).toBe(scored.score);
    }
  });

  it('spends a sure escape before rolling the run', () => {
    const start = createGame({ name: 'DEZ9', worldId: 'gta6', seed: 1 });
    let state = must({ ...start, area: 'starfish', viewed: 'starfish' }, { t: 'buyGear', slot: 1 });
    expect(state.escapes).toBe(3);
    expect(state.cash).toBe(1700);
    state.phase = 'encounter';
    state.encounter = { kind: 'police', enemies: 2, enemiesStart: 2, chase: 'X', log: [] };
    state.queue = [];
    state = must(state, { t: 'run' });
    expect(state.escapes).toBe(2);
    expect(state.hp).toBe(100);
    expect(state.phase).toBe('play');
  });

  it('stuns with the phase pistol and adds the bodyguard shot without changing classic run math', () => {
    let state = createGame({ name: 'DEZ9', worldId: 'startrek', seed: 4 });
    state = must({ ...state, cash: 20000, area: 'jade-bazaar', viewed: 'jade-bazaar' }, { t: 'buyGear', slot: 3 });
    const cash = state.cash;
    state.phase = 'encounter';
    state.encounter = { kind: 'police', enemies: 1, enemiesStart: 1, chase: 'X', log: [] };
    state.queue = [];
    let guard = 0;
    while (state.phase === 'encounter' && state.hp > 0 && guard < 12) {
      state = must(state, { t: 'fight' });
      guard += 1;
    }
    expect(state.phase).toBe('play');
    expect(state.cash).toBe(cash);

    const plain = createGame({ name: 'DEZ9', worldId: 'classic', seed: 8 });
    expect(runChance(plain)).toBeCloseTo(0.4);
    plain.area = 'staten';
    plain.gear = [false, true, false, false];
    expect(encounterChance(plain)).toBeCloseTo(0.02);

    const blended = createGame({ name: 'DEZ9', worldId: 'startrek', seed: 8 });
    blended.gear[0] = true;
    expect(encounterChance(blended)).toBeCloseTo(0.02);
  });
});
