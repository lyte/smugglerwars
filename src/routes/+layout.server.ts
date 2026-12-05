export function load() {
  return {
    version: process.env.PUBLIC_VERSION || '0.1.0',
    commit: (process.env.PUBLIC_COMMIT || 'dev').slice(0, 7),
    date: process.env.PUBLIC_BUILD_DATE || '',
    originalNames: /^(1|true|yes|on)$/i.test(process.env.ORIGINAL_NAMES || '')
  };
}
