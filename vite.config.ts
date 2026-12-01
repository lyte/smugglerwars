import adapter from '@sveltejs/adapter-node';
import tailwindcss from '@tailwindcss/vite';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vitest/config';

export default defineConfig(async () => {
  const kit = await sveltekit({
    adapter: adapter()
  });
  return {
    plugins: [tailwindcss(), ...kit],
    ssr: {
      external: ['better-sqlite3']
    },
    test: {
      include: ['src/**/*.test.ts'],
      environment: 'node'
    }
  };
});
