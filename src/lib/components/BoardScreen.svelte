<script lang="ts">
  import { onMount } from 'svelte';
  import Header from './Header.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  interface Row { rank: number; name: string; world: string; worldId?: string; score: number; died: boolean }
  let rows = $state<Row[]>([]);

  async function load() {
    const res = await fetch('/api/scores?name=' + encodeURIComponent(session.name));
    if (!res.ok) return;
    const body = await res.json();
    rows = body.rows ?? [];
  }
  onMount(load);

  const world = $derived(liveWorld());
</script>

<div class="board-page">
<Header title="GLOBAL HIGH SCORES" right="TOP" />
<p class="subhead">NEW YORK · ONE BOARD</p>
<div class="pad fill">
  <div class="board ps mid"><span>#</span><span>NAME</span><span></span><span class="r">SCORE</span></div>
  <div class="solid"></div>
  {#if rows.length === 0}
    <p class="mid empty">NO SCORES YET. FINISH A MONTH.</p>
  {/if}
  {#each rows as row}
    <div class="board" class:me={row.name === session.name}>
      <span>{row.rank}</span>
      <span>{row.name}</span>
      <span class="bad">{#if row.died}<img src={`/art/${world.id}/${world.art.danger}`} alt="died" width="16" height="16" />{/if}</span>
      <span class="r">{row.score.toLocaleString('en-US')}</span>
    </div>
  {/each}
  <p class="mid foot"><img src={`/art/${world.id}/${world.art.danger}`} alt="" width="16" height="16" /> = DIED · TIES: EARLIER RUN WINS</p>
  <div class="go">
    <PxButton label="PLAY AGAIN" kind="on" onclick={() => (session.screen = session.name ? 'name' : 'splash')} />
    <PxButton label="SETTINGS" onclick={() => session.go('settings')} />
  </div>
</div>
</div>

<style>
  .board-page { min-height: 100%; display: flex; flex-direction: column; }
  .fill { flex: 1; display: flex; flex-direction: column; }
  .subhead { text-align: center; margin: 8px 0; }
  .r { text-align: right; }
  .empty { text-align: center; }
  .foot { display: flex; align-items: center; gap: 6px; margin-top: auto; padding-top: 8px; }
  .foot img, .board img { width: 16px; height: 16px; }
  .go { display: flex; gap: 8px; margin-top: 8px; padding-bottom: 8px; }
  .go :global(.px) { flex: 1; }
</style>
