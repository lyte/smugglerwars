export type NameMode = 'public' | 'original';

let mode: NameMode = 'public';

export function nameMode(): NameMode {
  return mode;
}

export function setNameMode(next: NameMode): void {
  mode = next === 'original' ? 'original' : 'public';
}

/** `ORIGINAL_NAMES=1` (also true, yes, on) defaults a private install to the franchise set. */
export function nameModeFromEnv(value: string | undefined | null): NameMode {
  return /^(1|true|yes|on)$/i.test((value || '').trim()) ? 'original' : 'public';
}
