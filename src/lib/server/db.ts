import { mkdirSync, accessSync, constants } from 'node:fs';
import path from 'node:path';
import Database from 'better-sqlite3';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import * as schema from './schema';

const DDL = `
CREATE TABLE IF NOT EXISTS runs (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  world_id TEXT NOT NULL,
  seed INTEGER NOT NULL,
  created_at INTEGER NOT NULL,
  expires_at INTEGER NOT NULL,
  finished_at INTEGER,
  abandoned_at INTEGER,
  ip TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS scores (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  run_id TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  world_id TEXT NOT NULL,
  world_short TEXT NOT NULL,
  score INTEGER NOT NULL,
  died INTEGER NOT NULL,
  created_at INTEGER NOT NULL,
  detail TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS scores_rank ON scores (score DESC, created_at ASC);
`;

function dataDir(): string {
  const fromEnv = process.env.DATA_DIR;
  const preferred = fromEnv || path.resolve('data');
  try {
    mkdirSync(preferred, { recursive: true });
    accessSync(preferred, constants.W_OK);
    return preferred;
  } catch (err) {
    const detail = err instanceof Error ? err.message : String(err);
    throw new Error(`Cannot write to DATA_DIR (${preferred}). ${detail}`);
  }
}

let cached: ReturnType<typeof drizzle<typeof schema>> | null = null;

export function getDb() {
  if (cached) return cached;
  const sqlite = new Database(path.join(dataDir(), 'game.db'));
  sqlite.pragma('journal_mode = WAL');
  sqlite.exec(DDL);
  const cols = sqlite.pragma('table_info(runs)') as { name: string }[];
  if (!cols.some((col) => col.name === 'abandoned_at')) {
    sqlite.exec('ALTER TABLE runs ADD COLUMN abandoned_at INTEGER');
  }
  cached = drizzle(sqlite, { schema });
  return cached;
}

export type DB = ReturnType<typeof getDb>;
