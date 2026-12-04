import { integer, sqliteTable, text } from 'drizzle-orm/sqlite-core';

export const runs = sqliteTable('runs', {
  id: text('id').primaryKey(),
  name: text('name').notNull(),
  worldId: text('world_id').notNull(),
  seed: integer('seed').notNull(),
  createdAt: integer('created_at').notNull(),
  expiresAt: integer('expires_at').notNull(),
  finishedAt: integer('finished_at'),
  abandonedAt: integer('abandoned_at'),
  ip: text('ip').notNull()
});

export const scores = sqliteTable('scores', {
  id: integer('id').primaryKey({ autoIncrement: true }),
  runId: text('run_id').notNull().unique(),
  name: text('name').notNull(),
  worldId: text('world_id').notNull(),
  worldShort: text('world_short').notNull(),
  score: integer('score').notNull(),
  died: integer('died').notNull(),
  createdAt: integer('created_at').notNull(),
  detail: text('detail').notNull()
});

export const settings = sqliteTable('settings', {
  key: text('key').primaryKey(),
  value: text('value').notNull()
});
