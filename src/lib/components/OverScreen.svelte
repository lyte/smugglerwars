<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { money } from '#lib/game/rules';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';

  const state = $derived(session.state!);
  const over = $derived(session.score?.over ?? state.over!);
</script>

<Header title="DAY 30 · GAME OVER" right="END" />
<img class="face" src={asset(classic.id, classic.art.portrait)} alt="" width="144" height="144" />
<p class="ps hi name">{session.name}</p>
<p class="made">{classic.heroName} {over.died ? "DIDN'T MAKE IT" : 'MADE IT OUT'}</p>
<div class="pad">
  <Panel label="FINAL TALLY">
    <div class="kv"><span>CASH</span><span class="hi">{money(over.cash)}</span></div>
    <div class="kv"><span>STOCK AUTO-SOLD</span><span class="hi">{money(over.sold)}</span></div>
    <div class="kv"><span>BANK</span><span class="hi">{money(over.bank)}</span></div>
    <div class="kv"><span>DEBT TO BIG SAL</span><span class="hi">{money(over.debt)}</span></div>
    <div class="solid"></div>
    <div class="kv net"><span class="hi">NET WORTH</span><span class="hi">{money(over.net)}</span></div>
    <div class="ps mid">LOST ALONG THE WAY</div>
    <div class="kv bad"><span>MUGGINGS</span><span>-{money(over.muggings)}</span></div>
    <div class="kv bad"><span>PAY-OFFS TO COPS</span><span>-{money(over.payoffs)}</span></div>
  </Panel>
  <p class="rank hi">
    {#if session.busy}CHECKING THE BOOK...
    {:else if session.submitError}{session.submitError}
    {:else if session.score}
      {#if over.died}☠ {/if}
      {session.score.high ? `NEW HIGH SCORE · RANK #${session.score.rank}` : `RANK #${session.score.rank}`}
    {/if}
  </p>
  <div class="go">
    {#if session.submitError}
      <PxButton label="RETRY" kind="on" onclick={() => session.submit()} />
    {:else}
      <PxButton label="LEADERBOARD" kind="on" onclick={() => session.go('board')} />
    {/if}
    <PxButton label="NEW GAME" onclick={() => session.start()} />
  </div>
</div>

<style>
  .face { display: block; margin: 8px auto 0; width: 144px; height: 144px; }
  .name, .made, .rank { text-align: center; margin: 4px 0; }
  .name { font-size: 16px; line-height: 16px; }
  .net { margin-top: 4px; }
  .go { display: flex; gap: 8px; }
  .go :global(.px) { flex: 1; }
</style>
