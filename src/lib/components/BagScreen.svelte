<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const held = $derived(world.items.map((item, i) => ({ item, qty: state.inv[i] })).filter((row) => row.qty > 0));
</script>

<Header title="BAG" right="{carried(state)}/{capacityOf(state)}" />
<div class="pad">
  <Panel label={world.packs[state.packTier].name}>
    {#if held.length === 0}
      <p class="mid">{world.lines.emptyBag}</p>
    {:else}
      {#each held as row}
        <div class="kv line">
          <span><img src={asset(world.id, row.item.icon)} alt="" width="32" height="32" /> {row.item.name}</span>
          <span class="hi">x{row.qty}</span>
        </div>
      {/each}
    {/if}
    <p class="mid">{world.lines.sellHint}</p>
  </Panel>
  <Panel label="GEAR">
    {#each world.gear as gear, i}
      <div class="kv">
        <span class={state.gear[i] ? '' : 'dim'}>{gear.name}</span>
        <span class={state.gear[i] ? 'hi' : 'dim'}>{state.gear[i] ? 'OWNED' : '—'}</span>
      </div>
    {/each}
  </Panel>
  <div class="go">
    <PxButton label="BACK" kind="on" onclick={() => (session.screen = 'map')} />
  </div>
</div>

<style>
  .line span { display: flex; align-items: center; gap: 8px; }
  .line img { width: 32px; height: 32px; }
  .go { display: flex; justify-content: flex-end; margin-top: 12px; }
</style>
