import { afterEach, describe, expect, it } from 'vitest';
import { applyAction, createGame } from './game/engine';
import type { Action, GameState } from './game/types';
import { getWorld } from './worlds';
import { setNameMode, type NameMode } from './worlds/mode';
import { areaHeading, type AreaHeadingPlace } from './areaHeader';

const IDS = ['classic', 'starwars', 'startrek', 'gta6'] as const;

afterEach(() => setNameMode('public'));

function must(state: GameState, action: Action): GameState {
  const next = applyAction(state, action);
  if (!next.ok) throw new Error(next.error);
  return next.state;
}

function place(worldId: string, id: string): AreaHeadingPlace {
  const area = getWorld(worldId)!.areas.find((a) => a.id === id);
  if (!area) throw new Error(`missing ${worldId}.${id}`);
  return area;
}

describe('area header', () => {
  it('shows only the current area when nothing else is selected', () => {
    const heading = areaHeading(
      { id: 'bronx', name: 'The Bronx', label: 'THE BRONX' },
      null
    );
    expect(heading.currentLabel).toBe('THE BRONX');
    expect(heading.destinationLabel).toBeNull();
    expect(heading.ariaLabel).toBe('In The Bronx');
  });

  it('shows only the current area when that area is selected', () => {
    const bronx = { id: 'bronx', name: 'The Bronx', label: 'THE BRONX' };
    const heading = areaHeading(bronx, { ...bronx });
    expect(heading.destinationLabel).toBeNull();
    expect(heading.currentLabel).toBe('THE BRONX');
    expect(heading.ariaLabel).toBe('In The Bronx');
  });

  it('keeps the current area and appends a different selection', () => {
    const heading = areaHeading(
      { id: 'bronx', name: 'The Bronx', label: 'THE BRONX' },
      { id: 'manhattan', name: 'Manhattan', label: 'MANHATTAN' }
    );
    expect(heading.currentLabel).toBe('THE BRONX');
    expect(heading.destinationLabel).toBe('MANHATTAN');
    expect(heading.ariaLabel).toBe('In The Bronx, viewing Manhattan');
  });

  it('uses each world display name with the original-names setting on or off', () => {
    const modes: NameMode[] = ['public', 'original'];
    for (const id of IDS) {
      for (const mode of modes) {
        setNameMode(mode);
        const world = getWorld(id)!;
        const current = world.areas[0];
        const other = world.areas[world.areas.length - 1];
        const here = areaHeading(current, current);
        expect(here.currentLabel, `${id} ${mode}`).toBe(current.label);
        expect(here.destinationLabel, `${id} ${mode}`).toBeNull();
        expect(here.ariaLabel, `${id} ${mode}`).toBe(`In ${current.name}`);

        const away = areaHeading(current, other);
        expect(away.currentLabel, `${id} ${mode}`).toBe(current.label);
        expect(away.destinationLabel, `${id} ${mode}`).toBe(other.label);
        expect(away.ariaLabel, `${id} ${mode}`).toBe(`In ${current.name}, viewing ${other.name}`);
      }
    }
  });

  it('returns to just the new current area after travel, and when the selection comes back', () => {
    const worldId = 'classic';
    let state = createGame({ name: 'DEZ9', worldId, seed: 1 });
    state = must(state, { t: 'view', area: 'manhattan' });
    expect(areaHeading(place(worldId, state.area), place(worldId, state.viewed))).toEqual({
      currentLabel: 'THE BRONX',
      destinationLabel: 'MANHATTAN',
      ariaLabel: 'In The Bronx, viewing Manhattan'
    });

    state = must(state, { t: 'view', area: 'bronx' });
    expect(areaHeading(place(worldId, state.area), place(worldId, state.viewed)).destinationLabel).toBeNull();

    state = must(state, { t: 'view', area: 'manhattan' });
    state = must(state, { t: 'travel', area: 'manhattan' });
    expect(areaHeading(place(worldId, state.area), place(worldId, state.viewed))).toEqual({
      currentLabel: 'MANHATTAN',
      destinationLabel: null,
      ariaLabel: 'In Manhattan'
    });
  });

  it('follows original theme names after the same travel', () => {
    setNameMode('original');
    const worldId = 'gta6';
    let state = createGame({ name: 'DEZ9', worldId, seed: 4 });
    state = must(state, { t: 'view', area: 'starfish' });
    expect(areaHeading(place(worldId, state.area), place(worldId, state.viewed))).toEqual({
      currentLabel: 'LITTLE HAVANA',
      destinationLabel: 'STARFISH ISLAND',
      ariaLabel: 'In Little Havana, viewing Starfish Island'
    });
    state = must(state, { t: 'travel', area: 'starfish' });
    expect(areaHeading(place(worldId, state.area), place(worldId, state.viewed))).toEqual({
      currentLabel: 'STARFISH ISLAND',
      destinationLabel: null,
      ariaLabel: 'In Starfish Island'
    });
  });
});
