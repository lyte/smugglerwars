<script lang="ts">
  import Header from './Header.svelte';
  import PxButton from './PxButton.svelte';
  import Panel from './Panel.svelte';
  import CityMap from './CityMap.svelte';
  import GearButton from './GearButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { DAYS, isHighPrice, money, sellOf } from '#lib/game/rules';
  import { areaHeading } from '#lib/areaHeader';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const cash = (n: number) => money(n, world.currency);
  const current = $derived(world.areas.find((a) => a.id === state.area) ?? world.areas[0]);
  const area = $derived(world.areas.find((a) => a.id === state.viewed) ?? world.areas[0]);
  const heading = $derived(areaHeading(current, area));
  const here = $derived(state.area === state.viewed);
  const ai = $derived(world.areas.findIndex((a) => a.id === state.viewed));
  const day = $derived(String(state.day).padStart(2, '0'));
  let ask = $state(false);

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

<div class="map-page">
<div class="scroller">
<Header title="{world.label} // {world.city}" right="D{day}" />
<div class="pad fill">
  <Panel label="STATUS">
    <div class="kv"><span class="hi">DAY {day}/{DAYS}</span><span class="hi">CASH {cash(state.cash)}</span></div>
    <div class="kv">
      <span>DEBT <span class="warn">{cash(state.debt)}</span></span>
      <span>BAG {carried(state)}/{capacityOf(state)} <span class={state.hp <= 40 ? 'bad' : ''}>HP {state.hp}</span></span>
    </div>
  </Panel>
  <CityMap />
  <div class="where" role="group" aria-label={heading.ariaLabel}>
    <svg width="14" height="14" viewBox="0 0 7 7" shape-rendering="crispEdges" aria-hidden="true">
      <rect x="1" y="0" width="1" height="1" fill="var(--hi)" /><rect x="1" y="1" width="2" height="1" fill="var(--hi)" />
      <rect x="1" y="2" width="3" height="1" fill="var(--hi)" /><rect x="1" y="3" width="4" height="1" fill="var(--hi)" />
      <rect x="1" y="4" width="3" height="1" fill="var(--hi)" /><rect x="1" y="5" width="2" height="1" fill="var(--hi)" />
      <rect x="1" y="6" width="1" height="1" fill="var(--hi)" />
    </svg>
    <span class="hi">{heading.currentLabel}</span>
    {#if heading.destinationLabel}
      <span class="sep mid" aria-hidden="true">&gt;</span>
      <span class="dest mid">{heading.destinationLabel}</span>
    {/if}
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
  <div class="market">
    <div class="cols">
      <span></span>
      <span class="ps">ITEM</span>
      <span></span>
      <span class="ps buy">BUY</span>
      <span class="ps sell">SELL</span>
    </div>
    <div class="solid"></div>
    {#each world.items as item, i}
      {@const price = state.prices[ai][i]}
      {@const hot = isHighPrice(i, price)}
      <button class="price" type="button" onclick={() => open(i)}>
        <span class="row">
          <img src={asset(world.id, item.icon)} alt="" />
          <span class="iname {price == null ? 'dim' : ''}">{item.name}</span>
          <span class="hot">
            {#if hot}
              <svg width="10" height="6" viewBox="0 0 5 3" shape-rendering="crispEdges" role="img" aria-label="high price">
                <rect x="2" y="0" width="1" height="1" fill="currentColor" />
                <rect x="1" y="1" width="3" height="1" fill="currentColor" />
                <rect x="0" y="2" width="5" height="1" fill="currentColor" />
              </svg>
            {/if}
          </span>
          <span class="buy {hot ? 'warn' : price == null ? 'dim' : ''}">{price == null ? '--' : cash(price)}</span>
          <span class="sell {hot ? 'warn' : price == null ? 'dim' : 'hi'}">{price == null ? '--' : cash(sellOf(price))}</span>
        </span>
      </button>
      {#if i < world.items.length - 1}<div class="rule"></div>{/if}
    {/each}
    <div class="dock">
      <span class="spacer" aria-hidden="true"></span>
      <div class="restart"><PxButton label="RESTART" onclick={() => (ask = true)} /></div>
      <GearButton />
    </div>
  </div>
</div>
</div>
{#if ask}
  <div class="shade" onclick={() => (ask = false)} role="presentation"></div>
  <div class="dialog" role="dialog" aria-modal="true" aria-label="Restart this run">
    <Panel label="RESTART">
      <p>ABANDON THIS RUN? NO SCORE IS POSTED.</p>
      <div class="confirm">
        <PxButton label="CANCEL" onclick={() => (ask = false)} />
        <PxButton label="RESTART" kind="danger" disabled={session.busy} onclick={() => session.abandon()} />
      </div>
    </Panel>
  </div>
{/if}
</div>

<style>
  .map-page { height: 100%; position: relative; }
  .scroller { height: 100%; overflow-y: auto; }
  .fill { min-height: calc(100% - 24px); display: flex; flex-direction: column; }
  .where {
    display: flex;
    align-items: center;
    gap: 6px;
    margin: 2px 4px;
    min-width: 0;
    overflow: hidden;
    white-space: nowrap;
  }
  .where > svg,
  .where .hi,
  .sep { flex: none; }
  /* VT323 has no →. '>' is in the pixel font. Destination stays one line. */
  .dest {
    min-width: 0;
    overflow: hidden;
    text-overflow: ellipsis;
  }
  .actions { display: flex; flex-wrap: wrap; gap: 6px; margin: 0 0 4px; }
  .actions :global(.px) { flex: 1; min-width: 72px; }
  .market { display: flex; flex-direction: column; flex: 1; }
  .dock {
    display: grid;
    grid-template-columns: 44px minmax(0, 1fr) 44px;
    align-items: center;
    margin-top: auto;
    padding: 10px 0 8px;
  }
  .restart { display: flex; justify-content: center; }
  .confirm { display: flex; gap: 8px; margin-top: 8px; }
  .confirm :global(.px) { flex: 1; }
</style>
