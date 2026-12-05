export interface Prefs {
  music: boolean;
  sfx: boolean;
  defaultWorld: string;
  lastName: string;
  /** Null until the player sets it. Then it wins over the server default. */
  originalNames: boolean | null;
}

const KEY = 'smugglerwars-prefs';

const defaults: Prefs = {
  music: true,
  sfx: true,
  defaultWorld: 'classic',
  lastName: '',
  originalNames: null
};

export function loadPrefs(): Prefs {
  if (typeof localStorage === 'undefined') return { ...defaults };
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '{}') as Partial<Prefs>;
    return {
      ...defaults,
      ...raw,
      originalNames: typeof raw.originalNames === 'boolean' ? raw.originalNames : null
    };
  } catch {
    return { ...defaults };
  }
}

export function savePrefs(patch: Partial<Prefs>): Prefs {
  const next = { ...loadPrefs(), ...patch };
  if (typeof localStorage !== 'undefined') localStorage.setItem(KEY, JSON.stringify(next));
  return next;
}
