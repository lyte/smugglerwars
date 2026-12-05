<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { money, DEBT_CAP } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { liveWorld } from '#lib/worlds/live.svelte.ts';

  const state = $derived(session.state!);
  const world = $derived(liveWorld());
  const cash = (n: number) => money(n, world.currency);
  let sharkAmt = $state(500);
  let bankAmt = $state(500);

  function bump(which: 's' | 'b', dir: number) {
    if (which === 's') sharkAmt = Math.max(100, sharkAmt + dir * 100);
    else bankAmt = Math.max(100, bankAmt + dir * 100);
  }
</script>

<Header title="BANK & LOAN" right="HOME" />
<div class="top">
  <span class="hi">{world.homeBlurb}</span>
  <span class="hi">CASH {cash(state.cash)}</span>
</div>
<div class="pad">
  <Panel label={world.sharkName} tone={world.art.panelAlt ? 'alt' : 'n'}>
    <div class="kv"><span>YOU OWE</span><span class="warn">{cash(state.debt)}</span></div>
    <div class="kv"><span>INTEREST</span><span class="warn">10% / DAY</span></div>
    <div class="kv"><span>LIMIT</span><span class="mid">{cash(DEBT_CAP)}</span></div>
    <p class="mid quote">{world.sharkQuote}</p>
    <div class="warn hint">
      <img src={asset(world.id, world.art.warning)} alt="" width="16" height="16" />
      <span>{world.lines.sharkWarn}</span>
    </div>
    <div class="go">
      <PxButton label="REPAY" kind="on" onclick={() => session.act({ t: 'repay', amount: Math.min(sharkAmt, state.cash, state.debt) })} />
      <PxButton label="REPAY ALL" onclick={() => session.act({ t: 'repay', amount: Math.min(state.cash, state.debt) })} />
      <PxButton label="BORROW" onclick={() => session.act({ t: 'borrow', amount: Math.min(sharkAmt, DEBT_CAP - state.debt) })} />
    </div>
    <div class="amt">
      <PxButton label="-" width={40} onclick={() => bump('s', -1)} />
      <span>AMOUNT <span class="hi">{cash(sharkAmt)}</span></span>
      <PxButton label="+" width={40} onclick={() => bump('s', 1)} />
    </div>
  </Panel>
  <Panel label={world.bankName}>
    <div class="kv"><span>BALANCE</span><span class="hi">{cash(state.bank)}</span></div>
    <div class="kv"><span>INTEREST</span><span>3% / DAY</span></div>
    <div class="go">
      <PxButton label="DEPOSIT" kind="on" onclick={() => session.act({ t: 'deposit', amount: Math.min(bankAmt, state.cash) })} />
      <PxButton label="WITHDRAW" onclick={() => session.act({ t: 'withdraw', amount: Math.min(bankAmt, state.bank) })} />
    </div>
    <div class="amt">
      <PxButton label="-" width={40} onclick={() => bump('b', -1)} />
      <span>AMOUNT <span class="hi">{cash(bankAmt)}</span></span>
      <PxButton label="+" width={40} onclick={() => bump('b', 1)} />
    </div>
  </Panel>
  <p class="mid note">BANKED MONEY CAN'T BE MUGGED</p>
  <div class="back"><PxButton label="BACK TO MAP" width={200} onclick={() => (session.screen = 'map')} /></div>
</div>

<style>
  .top { display: flex; justify-content: space-between; padding: 6px 16px 0; }
  .quote { margin: 6px 0; }
  .hint { display: flex; gap: 6px; align-items: flex-start; }
  .hint img { width: 16px; height: 16px; margin-top: 2px; }
  .go, .amt { display: flex; gap: 6px; align-items: center; justify-content: space-between; margin-top: 8px; }
  .go :global(.px) { flex: 1; }
  .note, .back { text-align: center; }
  .note { margin: 8px 0; }
</style>
