<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { money, DEBT_CAP } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';

  const state = $derived(session.state!);
  let sharkAmt = $state(500);
  let bankAmt = $state(500);

  function bump(which: 's' | 'b', dir: number) {
    if (which === 's') sharkAmt = Math.max(100, sharkAmt + dir * 100);
    else bankAmt = Math.max(100, bankAmt + dir * 100);
  }
</script>

<Header title="BANK & LOAN" right="HOME" />
<div class="top">
  <span class="hi">{classic.homeBlurb}</span>
  <span class="hi">CASH {money(state.cash)}</span>
</div>
<div class="pad">
  <Panel label={classic.sharkName}>
    <div class="kv"><span>YOU OWE</span><span class="warn">{money(state.debt)}</span></div>
    <div class="kv"><span>INTEREST</span><span class="warn">10% / DAY</span></div>
    <div class="kv"><span>LIMIT</span><span class="mid">{money(DEBT_CAP)}</span></div>
    <p class="mid quote">{classic.sharkQuote}</p>
    <div class="warn hint">
      <img src={asset(classic.id, classic.art.warning)} alt="" width="16" height="16" />
      <span>OVER $20,000 AFTER DAY 10: SAL SENDS ENFORCERS.</span>
    </div>
    <div class="go">
      <PxButton label="REPAY" kind="on" onclick={() => session.act({ t: 'repay', amount: Math.min(sharkAmt, state.cash, state.debt) })} />
      <PxButton label="REPAY ALL" onclick={() => session.act({ t: 'repay', amount: Math.min(state.cash, state.debt) })} />
      <PxButton label="BORROW" onclick={() => session.act({ t: 'borrow', amount: Math.min(sharkAmt, DEBT_CAP - state.debt) })} />
    </div>
    <div class="amt">
      <PxButton label="-" width={40} onclick={() => bump('s', -1)} />
      <span>AMOUNT <span class="hi">{money(sharkAmt)}</span></span>
      <PxButton label="+" width={40} onclick={() => bump('s', 1)} />
    </div>
  </Panel>
  <Panel label={classic.bankName}>
    <div class="kv"><span>BALANCE</span><span class="hi">{money(state.bank)}</span></div>
    <div class="kv"><span>INTEREST</span><span>3% / DAY</span></div>
    <div class="go">
      <PxButton label="DEPOSIT" kind="on" onclick={() => session.act({ t: 'deposit', amount: Math.min(bankAmt, state.cash) })} />
      <PxButton label="WITHDRAW" onclick={() => session.act({ t: 'withdraw', amount: Math.min(bankAmt, state.bank) })} />
    </div>
    <div class="amt">
      <PxButton label="-" width={40} onclick={() => bump('b', -1)} />
      <span>AMOUNT <span class="hi">{money(bankAmt)}</span></span>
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
