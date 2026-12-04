import { eq } from 'drizzle-orm';
import { json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { getDb } from '#lib/server/db';
import { runs, scores } from '#lib/server/schema';

/** Mark a run abandoned. No score is written, and finish will refuse it. */
export const POST: RequestHandler = async ({ params }) => {
  const db = getDb();
  const outcome = db.transaction((tx) => {
    const run = tx.select().from(runs).where(eq(runs.id, params.id)).get();
    if (!run) return { status: 404, error: 'unknown run' };
    const existing = tx.select({ id: scores.id }).from(scores).where(eq(scores.runId, run.id)).get();
    if (existing || run.finishedAt) return { status: 409, error: 'run already finished' };
    if (!run.abandonedAt) {
      tx.update(runs).set({ abandonedAt: Date.now() }).where(eq(runs.id, run.id)).run();
    }
    return { status: 200 };
  });
  if (outcome.status !== 200) return json({ error: outcome.error }, { status: outcome.status });
  return json({ ok: true });
};
