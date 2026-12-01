<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';

  const state = $derived(session.state!);
  const held = $derived(classic.items.map((item, i) => ({ item, qty: state.inv[i] })).filter((row) => row.qty > 0));
</script>

<Header title="BAG" right="{carried(state)}/{capacityOf(state)}" />
<div class="pad">
  <Panel label={classic.packs[state.packTier].name}>
    {#if held.length === 0}
      <p class="mid">POCKETS ARE EMPTY.</p>
    {:else}
      {#each held as row}
        <div class="kv line">
          <span><img src={asset(classic.id, row.item.icon)} alt="" width="32" height="32" /> {row.item.name}</span>
          <span class="hi">x{row.qty}</span>
        </div>
      {/each}
    {/if}
    <p class="mid">SELL FROM THE MAP, IN THE BOROUGH YOU'RE STANDING IN.</p>
  </Panel>
  <Panel label="GEAR">
    {#each classic.gear as gear, i}
      <div class="kv">
        <span class={state.gear[i] ? '' : 'dim'}>{gear.name}</span>
        <span class={state.gear[i] ? 'hi' : 'dim'}>{state.gear[i] ? 'OWNED' : '—'}</span>
      </div>
    {/each}
  </Panel>
  <div class="go">
    <PxButton label="SETTINGS" onclick={() => session.go('settings')} />
    <PxButton label="BACK" kind="on" onclick={() => (session.screen = 'map')} />
  </div>
</div>

<style>
  .line span { display: flex; align-items: center; gap: 8px; }
  .line img { width: 32px; height: 32px; }
  .go { display: flex; gap: 8px; margin-top: 12px; }
  .go :global(.px) { flex: 1; }
</style>
