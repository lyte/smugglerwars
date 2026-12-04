import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';
import Database from 'better-sqlite3';
import { eq } from 'drizzle-orm';
import { describe, expect, it } from 'vitest';
import { applyAction, createGame } from '../game/engine';
import type { Action, GameState } from '../game/types';

const dir = mkdtempSync(path.join(tmpdir(), 'sw-abandon-'));
process.env.DATA_DIR = dir;

const sqlite = new Database(path.join(dir, 'game.db'));
sqlite.exec(`
CREATE TABLE runs (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  world_id TEXT NOT NULL,
  seed INTEGER NOT NULL,
  created_at INTEGER NOT NULL,
  expires_at INTEGER NOT NULL,
  finished_at INTEGER,
  ip TEXT NOT NULL
);
`);
sqlite.close();

const { POST: startRun } = await import('../../routes/api/runs/+server');
const { POST: finishRun } = await import('../../routes/api/runs/[id]/finish/+server');
const { POST: abandonRun } = await import('../../routes/api/runs/[id]/abandon/+server');
const { getDb } = await import('./db');
const { runs, scores } = await import('./schema');

function post(handler: (event: never) => Response | Promise<Response>, body: unknown, id = '') {
  return Promise.resolve(
    handler({
      params: { id },
      request: new Request('http://localhost/api/runs', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify(body)
      }),
      getClientAddress: () => '203.0.113.9'
    } as never)
  );
}

function played(name: string, seed: number): Action[] {
  const actions: Action[] = [];
  let state: GameState = createGame({ name, worldId: 'classic', seed });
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
  step({ t: 'finish' });
  if (state.phase !== 'over') throw new Error('game did not finish');
  return actions;
}

describe('abandoned runs', () => {
  it('adds abandoned_at to a database created before that column', () => {
    const cols = getDb().$client.pragma('table_info(runs)') as { name: string }[];
    expect(cols.some((col) => col.name === 'abandoned_at')).toBe(true);
  });

  it('refuses to score an abandoned run and leaves a finished score in place', async () => {
    const started = await post(startRun, { name: 'DEZ9', worldId: 'classic' });
    const created = await started.json();
    expect(started.status).toBe(200);
    const actions = played('DEZ9', created.seed);

    const abandoned = await post(abandonRun, {}, created.runId);
    expect(abandoned.status).toBe(200);
    const again = await post(abandonRun, {}, created.runId);
    expect(again.status).toBe(200);

    const blocked = await post(finishRun, { actions }, created.runId);
    expect(blocked.status).toBe(409);
    expect(await blocked.json()).toMatchObject({ error: 'run abandoned' });
    expect(getDb().select().from(scores).all()).toHaveLength(0);

    const missing = await post(abandonRun, {}, 'no-such-run');
    expect(missing.status).toBe(404);

    const second = await post(startRun, { name: 'DEZ9', worldId: 'classic' });
    const other = await second.json();
    const log = played('DEZ9', other.seed);
    const finished = await post(finishRun, { actions: log }, other.runId);
    const body = await finished.json();
    expect(finished.status).toBe(200);
    expect(body.score).toBeTypeOf('number');

    const late = await post(abandonRun, {}, other.runId);
    expect(late.status).toBe(409);
    const stored = getDb().select().from(scores).where(eq(scores.runId, other.runId)).all();
    expect(stored).toHaveLength(1);
    const row = getDb().select().from(runs).where(eq(runs.id, created.runId)).get();
    expect(row?.abandonedAt).toBeTypeOf('number');
    expect(row?.finishedAt).toBeNull();
  });
});
