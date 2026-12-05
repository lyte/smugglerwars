import { and, asc, eq, gt, isNull, lt, or } from 'drizzle-orm';
import { json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { scoreGame } from '#lib/game/engine';
import type { OverInfo } from '#lib/game/types';
import { getDb } from '#lib/server/db';
import { runs, scores } from '#lib/server/schema';
import { worldShort } from '#lib/worlds';

export const POST: RequestHandler = async ({ params, request }) => {
  const body = await request.json().catch(() => null);
  const db = getDb();
  const run = db.select().from(runs).where(eq(runs.id, params.id)).get();
  if (!run) return json({ error: 'unknown run' }, { status: 404 });

  const existing = db.select().from(scores).where(eq(scores.runId, run.id)).get();
  if (existing) return json(payload(db, existing));

  if (run.abandonedAt) return json({ error: 'run abandoned' }, { status: 409 });
  if (run.expiresAt < Date.now()) return json({ error: 'that run expired' }, { status: 410 });

  const scored = scoreGame(run.name, run.worldId, run.seed, body?.actions);
  if (!scored.ok || !scored.state.over) {
    return json({ error: scored.ok ? 'game not finished' : scored.error }, { status: 400 });
  }

  const over = scored.state.over;
  const now = Date.now();
  let rejected: string | null = null;
  db.transaction((tx) => {
    const fresh = tx.select().from(runs).where(eq(runs.id, run.id)).get();
    if (!fresh) {
      rejected = 'unknown run';
      return;
    }
    if (fresh.abandonedAt) {
      rejected = 'run abandoned';
      return;
    }
    const already = tx.select().from(scores).where(eq(scores.runId, run.id)).get();
    if (already) return;
    tx.insert(scores)
      .values({
        runId: run.id,
        name: run.name,
        worldId: run.worldId,
        worldShort: worldShort(run.worldId),
        score: over.net,
        died: over.died ? 1 : 0,
        createdAt: now,
        detail: JSON.stringify(over)
      })
      .run();
    tx.update(runs)
      .set({ finishedAt: now })
      .where(and(eq(runs.id, run.id), isNull(runs.abandonedAt)))
      .run();
  });

  if (rejected === 'run abandoned') return json({ error: rejected }, { status: 409 });
  if (rejected) return json({ error: rejected }, { status: 404 });

  const row = db.select().from(scores).where(eq(scores.runId, run.id)).get();
  if (!row) return json({ error: 'could not store score' }, { status: 500 });
  return json(payload(db, row));
};

function payload(
  db: ReturnType<typeof getDb>,
  row: typeof scores.$inferSelect
) {
  const over = JSON.parse(row.detail) as OverInfo;
  const better = db
    .select({ id: scores.id })
    .from(scores)
    .where(or(gt(scores.score, row.score), and(eq(scores.score, row.score), lt(scores.createdAt, row.createdAt))))
    .all();
  const earlier = db
    .select({ score: scores.score })
    .from(scores)
    .where(and(eq(scores.name, row.name), lt(scores.createdAt, row.createdAt)))
    .orderBy(asc(scores.createdAt))
    .all();
  const previousBest = earlier.reduce((m, r) => Math.max(m, r.score), Number.NEGATIVE_INFINITY);
  const high = earlier.length === 0 || row.score > previousBest;
  return {
    score: row.score,
    rank: better.length + 1,
    high,
    died: row.died === 1,
    name: row.name,
    worldId: row.worldId,
    world: row.worldShort,
    over
  };
}
