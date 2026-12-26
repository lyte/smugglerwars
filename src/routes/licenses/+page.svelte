<script lang="ts">
  import notices from '#lib/third-party.json';
  import { config } from '#lib/config';
  let { data } = $props();
  const author = config.author.toUpperCase();
</script>

<svelte:head><title>Licenses · SmugglerWars</title></svelte:head>

<main class="licenses mx-auto max-w-3xl px-4 py-8 text-[#33ff33]">
  <p class="mb-4 font-['Press_Start_2P',monospace] text-[10px]"><a href="/">← SMUGGLERWARS</a></p>
  <h1 class="mb-2 font-['Press_Start_2P',monospace] text-xs">LICENSES</h1>
  <p class="mb-4 text-xl">Build v{data.version} · {data.commit}{data.date ? ` · ${data.date}` : ''}</p>

  <section class="credits mb-6">
    <div class="kv"><span>CODE</span><span>MIT (C) 2026 {author}</span></div>
    <div class="kv"><span>ART/MAPS</span><span>CC BY 4.0 {author}</span></div>
    <div class="kv"><span>MUSIC</span><span>CC BY 4.0 {author}</span></div>
    <div class="kv"><span>SFX</span><span>ORIGINAL</span></div>
    <div class="kv"><span>FONTS</span><span>PRESS START 2P, VT323: OFL</span></div>
    <p class="note">CLASSIC LOOP BY {author}, GENERATED WITH ELEVENLABS.</p>
    <p class="note">NOT AFFILIATED WITH DOPE WARS OR ANY FRANCHISE. FICTIONAL, MATURE THEMES.</p>
  </section>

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

<style>
  :global(html),
  :global(body) {
    height: auto;
    overflow: auto;
  }
  .credits {
    border: 2px solid #1a8c1a;
    padding: 12px;
  }
  .kv {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    font-size: 20px;
    line-height: 24px;
  }
  .kv span:first-child {
    color: #1a8c1a;
    flex: none;
  }
  .kv span:last-child {
    text-align: right;
  }
  .note {
    margin: 8px 0 0;
    color: #1a8c1a;
    font-size: 20px;
    line-height: 24px;
  }
</style>
