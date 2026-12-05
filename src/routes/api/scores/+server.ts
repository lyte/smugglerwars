import { asc, desc, eq } from 'drizzle-orm';
import { json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { validateName } from '#lib/game/names';
import { getDb } from '#lib/server/db';
import { scores } from '#lib/server/schema';

export const GET: RequestHandler = ({ url }) => {
  const db = getDb();
  const rows = db
    .select()
    .from(scores)
    .orderBy(desc(scores.score), asc(scores.createdAt))
    .limit(50)
    .all();
  const raw = (url.searchParams.get('name') || '').toUpperCase();
  let best: number | null = null;
  if (raw && !validateName(raw)) {
    const mine = db.select({ score: scores.score }).from(scores).where(eq(scores.name, raw)).all();
    if (mine.length) best = mine.reduce((m, r) => Math.max(m, r.score), mine[0].score);
  }
  return json({
    best,
    rows: rows.map((r, i) => ({
      rank: i + 1,
      name: r.name,
      worldId: r.worldId,
      world: r.worldShort,
      score: r.score,
      died: r.died === 1
    }))
  });
};
