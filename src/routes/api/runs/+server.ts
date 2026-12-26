import { randomInt, randomUUID } from 'node:crypto';
import { and, eq, gt, isNull, lt } from 'drizzle-orm';
import { json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { validateName } from '#lib/game/names';
import { getWorld } from '#lib/worlds';
import { getDb } from '#lib/server/db';
import { runs } from '#lib/server/schema';

const HOUR = 60 * 60 * 1000;
const DAY = 24 * HOUR;
const LIMIT = 30;

export const POST: RequestHandler = async ({ request, getClientAddress }) => {
  const body = await request.json().catch(() => null);
  const name = typeof body?.name === 'string' ? body.name.toUpperCase() : '';
  const worldId = typeof body?.worldId === 'string' && body.worldId ? body.worldId : 'classic';
  const nameError = validateName(name);
  if (nameError) return json({ error: nameError }, { status: 400 });
  const world = getWorld(worldId);
  if (!world?.playable) return json({ error: 'only Classic is playable' }, { status: 400 });

  let ip = 'local';
  try {
    ip = getClientAddress();
  } catch {
    ip = 'local';
  }

  const db = getDb();
  const now = Date.now();
  db.delete(runs).where(and(lt(runs.expiresAt, now), isNull(runs.finishedAt))).run();
  const recent = db
    .select({ id: runs.id })
    .from(runs)
    .where(and(eq(runs.ip, ip), gt(runs.createdAt, now - HOUR)))
    .all();
  if (recent.length >= LIMIT) return json({ error: 'too many new runs this hour' }, { status: 429 });

  const id = randomUUID();
  const seed = randomInt(1, 2_147_483_646);
  db.insert(runs)
    .values({
      id,
      name,
      worldId,
      seed,
      createdAt: now,
      expiresAt: now + DAY,
      finishedAt: null,
      ip
    })
    .run();

  return json({ runId: id, seed, expiresAt: now + DAY });
};
