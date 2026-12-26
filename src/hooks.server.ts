/** Classic-only build. No theme-name switch. */
export function handle({ event, resolve }: { event: unknown; resolve: (event: unknown) => Promise<Response> }) {
  void event;
  return resolve(event);
}
