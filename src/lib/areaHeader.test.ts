import { describe, expect, it } from 'vitest';
import { applyAction, createGame } from './game/engine';
import type { Action, GameState } from './game/types';
import { getWorld } from './worlds';
import { areaHeading, type AreaHeadingPlace } from './areaHeader';

function must(state: GameState, action: Action): GameState {
  const next = applyAction(state, action);
  if (!next.ok) throw new Error(next.error);
  return next.state;
}

function place(id: string): AreaHeadingPlace {
  const area = getWorld('classic')!.areas.find((a) => a.id === id);
  if (!area) throw new Error(`missing classic.${id}`);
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

  it('uses Classic borough names', () => {
    const world = getWorld('classic')!;
    const current = world.areas[0];
    const other = world.areas[world.areas.length - 1];
    const here = areaHeading(current, current);
    expect(here.currentLabel).toBe(current.label);
    expect(here.destinationLabel).toBeNull();
    expect(here.ariaLabel).toBe(`In ${current.name}`);

    const away = areaHeading(current, other);
    expect(away.currentLabel).toBe(current.label);
    expect(away.destinationLabel).toBe(other.label);
    expect(away.ariaLabel).toBe(`In ${current.name}, viewing ${other.name}`);
  });

  it('returns to just the new current area after travel, and when the selection comes back', () => {
    let state = createGame({ name: 'DEZ9', worldId: 'classic', seed: 1 });
    state = must(state, { t: 'view', area: 'manhattan' });
    expect(areaHeading(place(state.area), place(state.viewed))).toEqual({
      currentLabel: 'THE BRONX',
      destinationLabel: 'MANHATTAN',
      ariaLabel: 'In The Bronx, viewing Manhattan'
    });

    state = must(state, { t: 'view', area: 'bronx' });
    expect(areaHeading(place(state.area), place(state.viewed)).destinationLabel).toBeNull();

    state = must(state, { t: 'view', area: 'manhattan' });
    state = must(state, { t: 'travel', area: 'manhattan' });
    expect(areaHeading(place(state.area), place(state.viewed))).toEqual({
      currentLabel: 'MANHATTAN',
      destinationLabel: null,
      ariaLabel: 'In Manhattan'
    });
  });
});
