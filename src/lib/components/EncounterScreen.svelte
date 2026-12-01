<script lang="ts">
  import Header from './Header.svelte';
  import Panel from './Panel.svelte';
  import PxButton from './PxButton.svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import { bestWeapon, runChance } from '#lib/game/engine';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';

  const state = $derived(session.state!);
  const enc = $derived(state.encounter!);
  const weapon = $derived(bestWeapon(state));
  const extras = $derived(Math.max(0, Math.min(2, enc.enemiesStart - 1)));
  const hurt = $derived(state.hp < 100 || enc.log.some((l) => l.tone === 'red'));
  const lead = $derived(
    enc.kind === 'shark' ? classic.art.enemyExtra : hurt ? classic.art.enemyAttack : classic.art.enemyIdle
  );
</script>

<Header title="ENCOUNTER!" right="!!!" alert />
<div class="fight">
  <div class="cops">
    {#each Array(extras) as _}
      <img src={asset(classic.id, classic.art.enemyExtra)} alt="" width="64" height="64" />
    {/each}
  </div>
  <img class="lead" src={asset(classic.id, lead)} alt="" width="128" height="128" />
  <img src={asset(classic.id, hurt ? classic.art.heroHurt : classic.art.heroIdle)} alt="" width="96" height="96" />
</div>
<div class="chase bad">
  <img src={asset(classic.id, classic.art.danger)} alt="" width="32" height="32" />
  <div>{enc.chase}</div>
</div>
<div class="pad">
  <Panel label="DEZ">
    <div class="kv"><span>YOUR HP</span><span class="bad">{state.hp}/100</span></div>
    <div class="hp" aria-hidden="true"><i style="width:{state.hp}%"></i></div>
    {#if state.hp <= 40}
      <div class="warn hint">
        <img src={asset(classic.id, classic.art.warning)} alt="" width="16" height="16" />
        LOW HEALTH: A CLINIC HEALS ~15/HP
      </div>
    {/if}
    <div class="kv weapon">
      {#if weapon}
        <span><img src={asset(classic.id, weapon.icon)} alt="" width="32" height="32" /> {weapon.name}</span>
        <span class="hi">{Math.round(weapon.hitChance * 100)}% HIT</span>
      {:else}
        <span class="dim">UNARMED</span><span class="dim">NO FIGHT</span>
      {/if}
    </div>
    <div class="kv"><span>RUN CHANCE</span><span class="hi">{Math.round(runChance(state) * 100)}%</span></div>
  </Panel>
  <div class="acts">
    <PxButton label="RUN" kind="on" onclick={() => session.act({ t: 'run' })} />
    <PxButton label="FIGHT" disabled={!weapon} onclick={() => session.act({ t: 'fight' })} />
    <PxButton label="PAY 15%" onclick={() => session.act({ t: 'pay' })} />
  </div>
  <div class="ps mid">// LOG _</div>
  {#each enc.log as line}
    <div class={line.tone === 'red' ? 'bad' : line.tone === 'hi' ? 'hi' : line.tone === 'orange' ? 'warn' : 'mid'}>> {line.text}</div>
  {/each}
</div>

<style>
  .fight { display: flex; align-items: center; justify-content: space-between; height: 148px; padding: 8px 8px 0; }
  .cops { display: flex; flex-direction: column; gap: 4px; width: 64px; }
  .cops img { width: 64px; height: 64px; }
  .lead { width: 128px; height: 128px; }
  .fight > img:last-child { width: 96px; height: 96px; }
  .chase { display: flex; gap: 8px; align-items: center; justify-content: center; text-align: center; padding: 4px 12px 8px; }
  .hint { display: flex; gap: 6px; align-items: center; margin-top: 4px; }
  .weapon span { display: flex; align-items: center; gap: 6px; }
  .weapon img { width: 32px; height: 32px; }
  .acts { display: flex; gap: 8px; margin: 8px 0; }
  .acts :global(.px) { flex: 1; }
</style>
