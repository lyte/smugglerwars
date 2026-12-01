import { json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { getDb } from '#lib/server/db';
import { scores, settings } from '#lib/server/schema';

export const POST: RequestHandler = async ({ request }) => {
  const body = await request.json().catch(() => null);
  if (body?.confirm !== 'RESET') return json({ error: 'type RESET to confirm' }, { status: 400 });
  const db = getDb();
  db.delete(scores).run();
  db.insert(settings)
    .values({ key: 'leaderboard_reset_at', value: String(Date.now()) })
    .onConflictDoUpdate({ target: settings.key, set: { value: String(Date.now()) } })
    .run();
  return json({ ok: true });
};
