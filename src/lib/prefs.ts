export interface Prefs {
  music: boolean;
  sfx: boolean;
  lastName: string;
}

const KEY = 'smugglerwars-prefs';

const defaults: Prefs = {
  music: true,
  sfx: true,
  lastName: ''
};

export function loadPrefs(): Prefs {
  if (typeof localStorage === 'undefined') return { ...defaults };
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '{}') as Partial<Prefs>;
    return {
      ...defaults,
      music: typeof raw.music === 'boolean' ? raw.music : defaults.music,
      sfx: typeof raw.sfx === 'boolean' ? raw.sfx : defaults.sfx,
      lastName: typeof raw.lastName === 'string' ? raw.lastName : defaults.lastName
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
