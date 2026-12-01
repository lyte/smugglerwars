<script lang="ts">
  import Header from './Header.svelte';
  import PxButton from './PxButton.svelte';
  import Panel from './Panel.svelte';
  import CityMap from './CityMap.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { DAYS, isHighPrice, money, sellOf } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';

  const state = $derived(session.state!);
  const area = $derived(classic.areas.find((a) => a.id === state.viewed) ?? classic.areas[0]);
  const here = $derived(state.area === state.viewed);
  const ai = $derived(classic.areas.findIndex((a) => a.id === state.viewed));
  const day = $derived(String(state.day).padStart(2, '0'));

  function open(i: number) {
    if (!here) {
      session.flash('travel here to trade');
      return;
    }
    const price = state.prices[ai][i];
    if (price == null) {
      session.flash(state.inv[i] > 0 ? 'no buyer here' : 'not in stock');
      return;
    }
    session.openTrade(i, 'buy');
  }
</script>

<Header title="CLASSIC // NEW YORK" right="D{day}" />
<div class="pad">
  <Panel label="STATUS">
    <div class="kv"><span class="hi">DAY {day}/{DAYS}</span><span class="hi">CASH {money(state.cash)}</span></div>
    <div class="kv">
      <span>DEBT <span class="warn">{money(state.debt)}</span></span>
      <span>BAG {carried(state)}/{capacityOf(state)} <span class={state.hp <= 40 ? 'bad' : ''}>HP {state.hp}</span></span>
    </div>
  </Panel>
  <CityMap />
  <div class="where">
    <svg width="14" height="14" viewBox="0 0 7 7" shape-rendering="crispEdges" aria-hidden="true">
      <rect x="1" y="0" width="1" height="1" fill="var(--hi)" /><rect x="1" y="1" width="2" height="1" fill="var(--hi)" />
      <rect x="1" y="2" width="3" height="1" fill="var(--hi)" /><rect x="1" y="3" width="4" height="1" fill="var(--hi)" />
      <rect x="1" y="4" width="3" height="1" fill="var(--hi)" /><rect x="1" y="5" width="2" height="1" fill="var(--hi)" />
      <rect x="1" y="6" width="1" height="1" fill="var(--hi)" />
    </svg>
    <span class="hi">{area.label}</span>
  </div>
  <div class="actions">
    {#if here && state.day >= DAYS}
      <PxButton label="FINISH" kind="on" onclick={() => session.act({ t: 'finish' })} />
    {:else if here}
      <PxButton label="WAIT" kind="on" onclick={() => session.act({ t: 'wait' })} />
    {:else}
      <PxButton
        label={state.day >= DAYS ? 'TRAVEL · END' : 'TRAVEL · 1 DAY'}
        kind="on"
        onclick={() => session.act({ t: 'travel', area: area.id })}
      />
    {/if}
    {#if here && area.home}
      <PxButton label="BANK" onclick={() => session.go('bank')} />
      <PxButton label="SHARK" onclick={() => session.go('bank')} />
    {/if}
    {#if here && area.shop}
      <PxButton label="SHOP" onclick={() => session.go('shop')} />
    {/if}
    <PxButton label="BAG" onclick={() => session.go('bag')} />
  </div>
  <div class="cols ps">
    <span></span><span>ITEM</span><span></span><span>BUY</span><span>SELL</span>
  </div>
  <div class="solid"></div>
  {#each classic.items as item, i}
    {@const price = state.prices[ai][i]}
    {@const hot = isHighPrice(i, price)}
    <button class="price" onclick={() => open(i)}>
      <img src={asset(classic.id, item.icon)} alt="" />
      <span class={price == null ? 'dim' : ''}>{item.name}</span>
      {#if hot}
        <svg width="10" height="6" viewBox="0 0 5 3" shape-rendering="crispEdges" aria-label="high price">
          <rect x="2" y="0" width="1" height="1" fill="#E8963A" />
          <rect x="1" y="1" width="3" height="1" fill="#E8963A" />
          <rect x="0" y="2" width="5" height="1" fill="#E8963A" />
        </svg>
      {:else}<span></span>{/if}
      <span class="buy {hot ? 'warn' : price == null ? 'dim' : ''}">{price == null ? '--' : money(price)}</span>
      <span class="sell {hot ? 'warn' : price == null ? 'dim' : 'hi'}">{price == null ? '--' : money(sellOf(price))}</span>
    </button>
    {#if i < classic.items.length - 1}<div class="rule"></div>{/if}
  {/each}
</div>

<style>
  .where { display: flex; align-items: center; gap: 6px; margin: 2px 4px; }
  .actions { display: flex; flex-wrap: wrap; gap: 6px; margin: 0 0 4px; }
  .actions :global(.px) { flex: 1; min-width: 72px; }
</style>
