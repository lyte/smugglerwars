<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { money } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const cash = (n: number) => money(n, world.currency);
  let pick = $state<'pack' | 'gear'>('pack');
  let index = $state(1);

  const nextPack = $derived(state.packTier + 1);
  $effect(() => {
    if (nextPack <= 3) {
      pick = 'pack';
      index = nextPack;
    }
  });

  function buy() {
    if (pick === 'pack') session.act({ t: 'buyPack', tier: index });
    else session.act({ t: 'buyGear', slot: index });
  }

  const label = $derived.by(() => {
    if (pick === 'pack') {
      const pack = world.packs[index];
      if (!pack || index !== nextPack) return 'OWNED';
      return `BUY ${pack.name.split(' ')[0]}`;
    }
    if (state.gear[index]) return 'OWNED';
    return `BUY ${world.gear[index].name.split(' ')[0]}`;
  });
  const can = $derived(label !== 'OWNED');
</script>

<Header title={world.lines.shopTitle} right={world.headerMark} />
<div class="top">
  <span class="hi">CASH {cash(state.cash)}</span>
  <span>BAG {carried(state)}/{capacityOf(state)}</span>
</div>
<div class="pad">
  <Panel label="CARRY">
    {#each world.packs as pack, i}
      {@const owned = i <= state.packTier}
      {@const on = pick === 'pack' && index === i}
      <button class="line" class:on onclick={() => { pick = 'pack'; index = i; }}>
        <img src={asset(world.id, pack.icon)} alt="" width="32" height="32" />
        <span class="name">{pack.name}</span>
        <span class="cap">{pack.capacity}</span>
        <span class="pr">{owned ? 'OWNED' : cash(pack.cost)}</span>
      </button>
    {/each}
  </Panel>
  <Panel label="GEAR">
    {#each world.gear as gear, i}
      {@const on = pick === 'gear' && index === i}
      <button class="line gear" class:on onclick={() => { pick = 'gear'; index = i; }}>
        <img src={asset(world.id, gear.icon)} alt="" width="32" height="32" />
        <span>
          <span class="name">{gear.name}</span>
          <span class="mid blurb">{gear.blurb}</span>
        </span>
        <span class="pr">{state.gear[i] ? 'OWNED' : cash(gear.price)}</span>
      </button>
      {#if i < world.gear.length - 1}<div class="rule"></div>{/if}
    {/each}
  </Panel>
  <div class="go">
    <PxButton label={label} kind={can ? 'on' : 'dis'} onclick={buy} />
    <PxButton label="BACK" onclick={() => (session.screen = 'map')} />
  </div>
</div>

<style>
  .top { display: flex; justify-content: space-between; padding: 6px 16px 0; }
  .line {
    display: grid;
    grid-template-columns: 36px 1fr auto auto;
    gap: 6px;
    align-items: center;
    width: 100%;
    background: transparent;
    border: 0;
    color: inherit;
    text-align: left;
    padding: 3px 2px;
    cursor: pointer;
  }
  .line.on { background: var(--mid); color: var(--btn-fg, var(--on)); }
  .line img { width: 32px; height: 32px; }
  .gear { grid-template-columns: 36px 1fr auto; }
  .name, .blurb { display: block; }
  .cap { margin-right: 8px; }
  .go { display: flex; gap: 8px; margin-top: 8px; }
  .go :global(.px) { flex: 1; }
</style>
