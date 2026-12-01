import { expect, it } from 'vitest';
import { applyAction, createGame } from './engine';
import type { Action, GameState } from './types';

const url = process.env.SMOKE_URL;
if (!url) {
  it.skip('docker smoke', () => {});
} else {
  it('posts a replayed Classic score through the container', async () => {
    const started = await fetch(url + '/api/runs', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ name: 'Q8K2', worldId: 'classic' })
    }).then((r) => r.json());
    expect(started.runId).toBeTruthy();
    const actions: Action[] = [];
    let state = createGame({ name: 'Q8K2', worldId: 'classic', seed: started.seed });
    const step = (action: Action) => {
      actions.push(action);
      const next = applyAction(state, action);
      if (!next.ok) throw new Error(next.error);
      state = next.state;
    };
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
    expect(state.day).toBe(30);
    step({ t: 'finish' });
    expect(state.phase).toBe('over');
    const finished = await fetch(url + '/api/runs/' + started.runId + '/finish', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ actions })
    });
    const body = await finished.json();
    expect(finished.ok).toBe(true);
    expect(body.score).toBe(state.over?.net);
    const board = await fetch(url + '/api/scores?name=Q8K2').then((r) => r.json());
    expect(board.rows.some((row: { name: string; score: number }) => row.name === 'Q8K2' && row.score === body.score)).toBe(true);
    const forged = await fetch(url + '/api/runs/' + started.runId + '/finish', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ actions: [{ t: 'buy', item: 0, qty: 300 }] })
    });
    const again = await forged.json();
    expect(again.score).toBe(body.score);
  });
}
