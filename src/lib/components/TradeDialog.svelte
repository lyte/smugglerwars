<script lang="ts">
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { carried, capacityOf } from '#lib/game/engine';
  import { money } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  let qty = $state(1);
  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const cash = (n: number) => money(n, world.currency);
  const item = $derived(world.items[session.tradeItem]);
  const ai = $derived(world.areas.findIndex((a) => a.id === state.area));
  const price = $derived(state.prices[ai][session.tradeItem] ?? 0);

  $effect(() => {
    session.tradeItem;
    session.tradeMode;
    qty = 1;
  });

  const room = $derived(capacityOf(state) - carried(state));
  const maxQty = $derived(
    session.tradeMode === 'sell'
      ? state.inv[session.tradeItem]
      : Math.max(0, Math.min(room, price > 0 ? Math.floor(state.cash / price) : 0))
  );
  const total = $derived(price * qty);

  function setQty(n: number) {
    qty = Math.max(1, Math.min(maxQty || 1, n));
  }

  function confirm() {
    if (qty < 1 || qty > maxQty) {
      session.flash(session.tradeMode === 'buy' ? 'not enough cash or space' : 'you do not have that many');
      return;
    }
    session.act(
      session.tradeMode === 'buy'
        ? { t: 'buy', item: session.tradeItem, qty }
        : { t: 'sell', item: session.tradeItem, qty }
    );
  }
</script>

<div class="shade" onclick={() => (session.screen = 'map')} role="presentation"></div>
<div class="dialog">
  <Panel label="{session.tradeMode} {item.name}">
    <div class="head">
      <img src={asset(world.id, item.icon)} alt="" width="64" height="64" />
      <div>
        <div class="ps hi">{item.name}</div>
        <div>PRICE {cash(price)} EA</div>
        <div class="mid">YOU HAVE {state.inv[session.tradeItem]} · SPACE {room}</div>
      </div>
    </div>
    <div class="modes">
      <PxButton label="BUY" kind={session.tradeMode === 'buy' ? 'on' : 'n'} onclick={() => (session.tradeMode = 'buy')} />
      <PxButton
        label="SELL"
        kind={session.tradeMode === 'sell' ? 'on' : 'n'}
        disabled={state.inv[session.tradeItem] <= 0}
        onclick={() => (session.tradeMode = 'sell')}
      />
    </div>
    <div class="step">
      <PxButton label="-10" width={56} onclick={() => setQty(qty - 10)} />
      <PxButton label="-" width={40} onclick={() => setQty(qty - 1)} />
      <span class="ps n">{qty}</span>
      <PxButton label="+" width={40} onclick={() => setQty(qty + 1)} />
      <PxButton label="+10" width={56} onclick={() => setQty(qty + 10)} />
    </div>
    <div class="solid"></div>
    <div class="kv"><span>TOTAL</span><span class="hi">{cash(total)}</span></div>
    <div class="kv">
      <span>CASH AFTER</span>
      <span class="hi">{cash(session.tradeMode === 'buy' ? state.cash - total : state.cash + total)}</span>
    </div>
    <div class="kv">
      <span>BAG AFTER</span>
      <span>{session.tradeMode === 'buy' ? carried(state) + qty : carried(state) - qty}/{capacityOf(state)}</span>
    </div>
    <div class="go">
      <PxButton label={session.tradeMode === 'sell' ? 'ALL' : 'MAX'} width={72} onclick={() => setQty(maxQty)} />
      <PxButton label="CANCEL" width={100} onclick={() => (session.screen = 'map')} />
      <PxButton label={session.tradeMode === 'buy' ? 'BUY' : 'SELL'} kind="on" width={88} onclick={confirm} />
    </div>
  </Panel>
</div>

<style>
  .head { display: flex; gap: 10px; align-items: center; }
  .head img { width: 64px; height: 64px; }
  .modes, .step, .go { display: flex; justify-content: space-between; align-items: center; gap: 6px; margin: 8px 0; }
  .n { font-size: 16px; line-height: 16px; color: var(--hi); min-width: 36px; text-align: center; }
</style>
