import { session } from '../game/session.svelte.ts';
import { classic } from './classic';
import type { WorldDef } from './types';

/** Classic is the only world. The skin stays locked to New York. */
export function activeWorldId(): string {
  return 'classic';
}

/** Active world. Always Classic. */
export function liveWorld(): WorldDef {
  void session.screen;
  void session.state?.worldId;
  return classic;
}
