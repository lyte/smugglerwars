import { nameModeFromEnv, setNameMode } from '#lib/worlds/mode';

setNameMode(nameModeFromEnv(process.env.ORIGINAL_NAMES));

/** Default the server's name set before any score is stored. */
export function handle({ event, resolve }: { event: unknown; resolve: (event: unknown) => Promise<Response> }) {
  void event;
  return resolve(event);
}
