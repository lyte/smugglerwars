export interface Prefs {
  music: boolean;
  sfx: boolean;
  defaultWorld: string;
  lastName: string;
}

const KEY = 'smugglerwars-prefs';

const defaults: Prefs = {
  music: true,
  sfx: true,
  defaultWorld: 'classic',
  lastName: ''
};

export function loadPrefs(): Prefs {
  if (typeof localStorage === 'undefined') return { ...defaults };
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '{}') as Partial<Prefs>;
    return { ...defaults, ...raw };
  } catch {
    return { ...defaults };
  }
}

export function savePrefs(patch: Partial<Prefs>): Prefs {
  const next = { ...loadPrefs(), ...patch };
  if (typeof localStorage !== 'undefined') localStorage.setItem(KEY, JSON.stringify(next));
  return next;
}
