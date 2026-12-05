import { session } from '../game/session.svelte.ts';
import { getWorld } from './index';
import type { WorldDef } from './types';

/** World id that should paint the current screen. */
export function activeWorldId(): string {
  if (session.screen === 'name') return 'classic';
  if (session.screen === 'world') return session.previewId || 'classic';
  if (session.screen === 'settings' && (session.back === 'world' || session.back === 'name')) {
    return session.back === 'name' ? 'classic' : session.previewId || 'classic';
  }
  return session.state?.worldId || session.previewId || 'classic';
}

/** Active world, tracking the names toggle and the screen. */
export function liveWorld(): WorldDef {
  void session.originalNames;
  void session.screen;
  void session.previewId;
  void session.back;
  void session.state?.worldId;
  return getWorld(activeWorldId()) ?? getWorld('classic')!;
}
