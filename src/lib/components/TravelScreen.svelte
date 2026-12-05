<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import CityMap from './CityMap.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { money } from '#lib/game/rules';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const cash = (n: number) => money(n, world.currency);
  const travel = $derived(state.travel!);
  const from = $derived(world.areas.find((a) => a.id === travel.fromId)?.label ?? '');
  const to = $derived(world.areas.find((a) => a.id === travel.toId)?.label ?? '');
  const filled = $derived(Math.round((travel.dayFrom / 30) * 10));
</script>

<Header title="TRAVELING" right={travel.ended ? `D${String(travel.dayFrom).padStart(2, '0')}>END` : `D${String(travel.dayFrom).padStart(2, '0')}>${String(travel.dayTo).padStart(2, '0')}`} />
<p class="route hi">{from} >> {to}</p>
<CityMap plain />
<div class="pad">
  <div class="ps mid">{world.lines.travelKind}</div>
  <div class="sub" aria-hidden="true">
    {#each Array(10) as _, i}<i class:on={i < Math.max(1, filled)}></i>{/each}
  </div>
  <div class="kv"><span>DAY {String(travel.dayFrom).padStart(2, '0')} > {travel.ended ? 'END' : String(travel.dayTo).padStart(2, '0')}</span><span class="hi">{travel.ended ? 'LAST DAY' : '+1 DAY'}</span></div>
  <div class="kv warn"><span>DEBT +10%</span><span>{cash(travel.debtAfter)}</span></div>
  <div class="kv"><span>BANK +3%</span><span class="hi">{cash(travel.bankAfter)}</span></div>
  <Panel label="NEWS FLASH">
    {#each travel.news as line}
      <div class={line.tone === 'ink' ? '' : line.tone === 'hi' ? 'hi' : line.tone === 'red' ? 'bad' : line.tone === 'orange' ? 'warn' : 'mid'}>{line.text}</div>
    {/each}
    {#if travel.offer}
      <div class="offer">
        <PxButton label="ACCEPT" kind="on" onclick={() => session.act({ t: 'accept' })} />
        <PxButton label="SKIP" onclick={() => session.act({ t: 'decline' })} />
      </div>
    {/if}
  </Panel>
  <div class="go">
    <PxButton label="CONTINUE >" kind="on" width={200} onclick={() => session.act({ t: 'continue' })} />
  </div>
</div>

<style>
  .route { text-align: center; margin: 6px 0 0; }
  .sub { margin: 4px 0 8px; }
  .offer { display: flex; gap: 8px; margin-top: 8px; }
  .go { text-align: center; margin-top: 8px; }
  :global(.travel) { }
</style>
