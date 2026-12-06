<script lang="ts">
  import notices from '#lib/third-party.json';
  import { config } from '#lib/config';
  let { data } = $props();
</script>

<svelte:head><title>Licenses · SmugglerWars</title></svelte:head>

<main class="mx-auto max-w-3xl px-4 py-8 text-[#33ff33]">
  <p class="mb-4 font-['Press_Start_2P',monospace] text-[10px]"><a href="/">← SMUGGLERWARS</a></p>
  <h1 class="mb-2 font-['Press_Start_2P',monospace] text-xs">LICENSES</h1>
  <p class="mb-4 text-xl">Build v{data.version} · {data.commit}{data.date ? ` · ${data.date}` : ''}</p>
  <ul class="mb-6 space-y-1 text-xl">
    <li>Game code: MIT © 2026 {config.author}.</li>
    <li>Pixel art, maps and writing: CC BY 4.0, credit {config.author}.</li>
    <li>
      Classic and Sunrise City background music: CC BY 4.0, credit {config.author}. Generated with ElevenLabs.
      Galaxy and Frontier Fleet use the built-in synth loop.
    </li>
    <li>
      Sound effects: CC BY 4.0, credit {config.author}. Classic and Sunrise City play all six clips. Frontier Fleet
      plays blip, step, siren, and gun. Galaxy and any missing clip use the built-in synth. No franchise melodies.
    </li>
    <li>Press Start 2P and VT323: SIL Open Font License 1.1. Copies are in /fonts.</li>
  </ul>
  <p class="mb-6 text-xl text-[#1a8c1a]">{config.disclaimer}</p>
  <h2 class="mb-2 font-['Press_Start_2P',monospace] text-[10px]">PACKAGES</h2>
  <table class="w-full text-left text-lg">
    <thead class="text-[#1a8c1a]"><tr><th>Package</th><th>Version</th><th>License</th></tr></thead>
    <tbody>
      {#each notices as pkg}
        <tr>
          <td>{pkg.name}</td>
          <td>{pkg.version}</td>
          <td>{pkg.license}</td>
        </tr>
      {/each}
    </tbody>
  </table>
</main>
