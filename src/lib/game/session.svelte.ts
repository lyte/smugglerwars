import { sfx } from '../audio';
import { loadPrefs, savePrefs } from '../prefs';
import { setNameMode } from '../worlds/mode';
import { applyAction, createGame } from './engine';
import type { Action, GameState, OverInfo } from './types';

export type Screen =
  | 'name'
  | 'world'
  | 'map'
  | 'shop'
  | 'bank'
  | 'bag'
  | 'travel'
  | 'encounter'
  | 'over'
  | 'board'
  | 'settings'
  | 'trade';

export interface ScoreCard {
  score: number;
  rank: number;
  high: boolean;
  died: boolean;
  name: string;
  world: string;
  over: OverInfo;
}

interface Save {
  runId: string;
  name: string;
  state: GameState;
  actions: Action[];
  score: ScoreCard | null;
}

const SAVE = 'smugglerwars-run-v1';

function screenFor(state: GameState): Screen {
  if (state.phase === 'travel') return 'travel';
  if (state.phase === 'encounter') return 'encounter';
  if (state.phase === 'over') return 'over';
  return 'map';
}

class Session {
  screen = $state<Screen>('name');
  name = $state('');
  state = $state<GameState | null>(null);
  actions = $state<Action[]>([]);
  runId = $state<string | null>(null);
  toast = $state('');
  score = $state<ScoreCard | null>(null);
  busy = $state(false);
  submitError = $state('');
  tradeItem = $state(0);
  tradeMode = $state<'buy' | 'sell'>('buy');
  version = $state('0.1.0');
  commit = $state('dev');
  back = $state<Screen>('world');
  hasSave = $state(false);
  /** World highlighted on the choose screen, and the skin used there. */
  previewId = $state('classic');
  /** Franchise names for Galaxy, Frontier Fleet and Sunrise City. Off by default. */
  originalNames = $state(false);
  private toastTimer = 0;

  constructor() {
    const prefs = loadPrefs();
    this.name = prefs.lastName;
    this.previewId = prefs.defaultWorld || 'classic';
    if (prefs.originalNames !== null) this.setOriginalNames(prefs.originalNames);
    this.restore();
  }

  /** Use the server default only when this device has not chosen yet. */
  applyNameDefault(envOn: boolean) {
    const stored = loadPrefs().originalNames;
    this.setOriginalNames(stored === null ? envOn : stored);
  }

  setOriginalNames(on: boolean) {
    this.originalNames = on;
    setNameMode(on ? 'original' : 'public');
  }

  flash(msg: string) {
    this.toast = msg.toUpperCase();
    if (typeof window === 'undefined') return;
    window.clearTimeout(this.toastTimer);
    this.toastTimer = window.setTimeout(() => {
      this.toast = '';
    }, 1600);
  }

  setName(name: string) {
    this.name = name.toUpperCase();
    savePrefs({ lastName: this.name });
    this.screen = 'world';
    sfx('blip');
  }

  go(screen: Screen) {
    if (screen === 'settings') this.back = this.screen === 'settings' ? this.back : this.screen;
    this.screen = screen;
    sfx('blip');
  }

  backOut() {
    this.screen = this.state ? screenFor(this.state) : 'world';
    if (this.back === 'board' || this.back === 'world' || this.back === 'over' || this.back === 'bag') {
      this.screen = this.back === 'bag' ? 'map' : this.back;
    }
  }

  openTrade(item: number, mode: 'buy' | 'sell') {
    this.tradeItem = item;
    this.tradeMode = mode;
    this.screen = 'trade';
    sfx('blip');
  }

  act(action: Action) {
    if (!this.state) return;
    const prev = this.state.phase;
    const next = applyAction(this.state, action);
    if (!next.ok) {
      this.flash(next.error);
      sfx('no');
      return;
    }
    this.state = next.state;
    this.actions = [...this.actions, action];
    if (action.t === 'buy' || action.t === 'sell' || action.t === 'pay' || action.t === 'deposit' || action.t === 'withdraw' || action.t === 'repay') {
      sfx('cash');
    } else if (action.t === 'fight') sfx('gun');
    else if (action.t === 'travel' || action.t === 'wait') sfx('step');
    else if (action.t !== 'view') sfx('blip');
    if (prev !== 'encounter' && next.state.phase === 'encounter') sfx('siren');
    if (next.state.phase === 'over') {
      this.screen = 'over';
      void this.submit();
    } else if (next.state.phase === 'travel') this.screen = 'travel';
    else if (next.state.phase === 'encounter') this.screen = 'encounter';
    else if (this.screen === 'travel' || this.screen === 'encounter' || this.screen === 'trade') {
      this.screen = 'map';
    }
    this.persist();
  }

  async start(worldId?: string) {
    if (this.busy || !this.name) return;
    const id = worldId || this.previewId || 'classic';
    this.busy = true;
    this.submitError = '';
    this.score = null;
    try {
      const res = await fetch('/api/runs', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ name: this.name, worldId: id })
      });
      const body = await res.json().catch(() => ({}));
      if (!res.ok) {
        this.flash(body.error || 'could not start');
        return;
      }
      this.runId = body.runId;
      this.actions = [];
      this.state = createGame({ name: this.name, worldId: id, seed: body.seed });
      this.screen = 'map';
      this.persist();
      sfx('blip');
    } catch {
      this.flash('could not reach the server');
    } finally {
      this.busy = false;
    }
  }

  resume() {
    if (!this.state) return;
    this.screen = screenFor(this.state);
    if (this.state.phase === 'over' && !this.score) void this.submit();
  }

  async abandon() {
    if (this.busy) return;
    this.busy = true;
    try {
      if (this.runId) {
        const res = await fetch(`/api/runs/${this.runId}/abandon`, { method: 'POST' });
        if (!res.ok && res.status !== 404) {
          const body = await res.json().catch(() => ({}));
          this.flash(body.error || 'could not restart');
          return;
        }
      }
      this.runId = null;
      this.state = null;
      this.actions = [];
      this.score = null;
      this.submitError = '';
      this.hasSave = false;
      if (typeof localStorage !== 'undefined') localStorage.removeItem(SAVE);
      this.screen = this.name ? 'world' : 'name';
      sfx('blip');
    } catch {
      this.flash('could not reach the server');
    } finally {
      this.busy = false;
    }
  }

  async submit() {
    if (!this.runId || !this.state || this.state.phase !== 'over') return;
    this.busy = true;
    this.submitError = '';
    try {
      const res = await fetch(`/api/runs/${this.runId}/finish`, {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ actions: this.actions })
      });
      const body = await res.json().catch(() => ({}));
      if (!res.ok) {
        this.submitError = body.error || 'score rejected';
        return;
      }
      this.score = body as ScoreCard;
      this.persist();
    } catch {
      this.submitError = 'could not reach the server';
    } finally {
      this.busy = false;
    }
  }

  persist() {
    if (typeof localStorage === 'undefined' || !this.state || !this.runId) return;
    const save: Save = {
      runId: this.runId,
      name: this.name,
      state: this.state,
      actions: this.actions,
      score: this.score
    };
    localStorage.setItem(SAVE, JSON.stringify(save));
    this.hasSave = true;
  }

  restore() {
    if (typeof localStorage === 'undefined') return;
    try {
      const raw = localStorage.getItem(SAVE);
      if (!raw) return;
      const save = JSON.parse(raw) as Save;
      if (!save?.state || !save.runId) return;
      this.runId = save.runId;
      this.name = save.name || this.name;
      if (save.state.escapes == null) save.state.escapes = 0;
      this.state = save.state;
      this.actions = save.actions || [];
      this.score = save.score;
      this.hasSave = true;
      this.screen = screenFor(save.state);
    } catch {
      this.hasSave = false;
    }
  }
}

export const session = new Session();
