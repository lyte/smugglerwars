<script lang="ts">
  import { onMount } from 'svelte';
  import Header from './Header.svelte';
  import PxButton from './PxButton.svelte';
  import GearButton from './GearButton.svelte';
  import Panel from './Panel.svelte';
  import { getWorld, listWorlds } from '#lib/worlds';
  import { session } from '#lib/game/session.svelte.ts';
  import { loadPrefs, savePrefs } from '#lib/prefs';
  import { money } from '#lib/game/rules';

  const worlds = $derived.by(() => {
    void session.originalNames;
    return listWorlds();
  });
  let selected = $state(loadPrefs().defaultWorld || 'classic');
  let best = $state<number | null>(null);
  const meta = $derived(worlds.find((w) => w.id === selected) ?? worlds[0]);
  const symbol = $derived(getWorld(selected)?.currency ?? '$');

  async function loadBest() {
    if (!session.name) return;
    const res = await fetch('/api/scores?name=' + encodeURIComponent(session.name));
    if (!res.ok) return;
    const body = await res.json();
    best = typeof body.best === 'number' ? body.best : null;
  }

  onMount(() => {
    if (!listWorlds().some((w) => w.id === selected)) selected = 'classic';
    session.previewId = selected;
    void loadBest();
  });

  function pick(id: string) {
    selected = id;
    session.previewId = id;
    savePrefs({ defaultWorld: id });
  }
</script>

<div class="world">
<Header title="CHOOSE YOUR WORLD" right="//" />
<div class="top">
  <span class="hi">PLAYER: {session.name || '----'}</span>
  <span>BEST {best == null ? money(0, symbol) : money(best, symbol)}</span>
</div>
{#if selected === 'classic'}
  <img class="card" src={meta.titleCard} alt={meta.label} width="256" height="64" />
{:else}
  <div class="live-title">
    <div class="ps main">{meta.label}</div>
    <div class="ps sub">{meta.cityLine}</div>
  </div>
{/if}
<Panel label={meta.heroName}>
  <div class="bio">
    <img src={meta.portrait} alt="" width="96" height="96" />
    <div>
      {#each meta.bio as line, i}
        <div class={i === 0 ? 'hi' : ''}>{line}</div>
      {/each}
    </div>
  </div>
</Panel>
<div class="rows">
  {#each worlds as w}
    <button class="px rowbtn" class:on={w.id === selected} onclick={() => pick(w.id)}>
      <span>{#if w.id === selected}▶ {/if}{w.label}</span>
      <span class="grow">
        {#if !w.playable}<span class="{w.id === selected ? '' : 'warn'} soon">SOON</span>{/if}{w.cityLine}
      </span>
    </button>
  {/each}
</div>
<div class="go">
  {#if meta.playable}
    <PxButton label={session.busy ? '...' : 'START >'} kind="on" width={200} onclick={() => session.start(selected)} />
  {:else}
    <PxButton label="SOON" kind="dis" width={200} />
  {/if}
  {#if session.hasSave}
    <PxButton label="RESUME" width={200} onclick={() => session.resume()} />
  {/if}
</div>
<div class="corner"><GearButton /></div>
</div>

<style>
  .top { display: flex; justify-content: space-between; padding: 8px 16px 0; }
  .card { display: block; margin: 8px auto; }
  :global(.panel) { margin: 0 8px; }
  .bio { display: flex; gap: 10px; align-items: flex-start; min-height: 96px; }
  .bio img { width: 96px; height: 96px; flex: none; }
  .rows { display: flex; flex-direction: column; gap: 6px; padding: 8px; }
  .go { display: flex; flex-direction: column; align-items: center; gap: 8px; margin-top: 8px; }
  .soon { margin-right: 8px; }
  .world { min-height: 100%; display: flex; flex-direction: column; }
  .corner { margin-top: auto; display: flex; justify-content: flex-end; padding: 8px; }
</style>
