<script lang="ts">
  import { onMount } from 'svelte';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';
  import { validateName } from '#lib/game/names';
  import { session } from '#lib/game/session.svelte.ts';
  import { loadPrefs } from '#lib/prefs';
  import PxButton from './PxButton.svelte';
  import GearButton from './GearButton.svelte';

  const keys = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'.split('');
  function blank(name: string): string[] {
    const chars = name.toUpperCase().replace(/[^A-Z0-9]/g, '').slice(0, 4).split('');
    while (chars.length < 4) chars.push('');
    return chars;
  }
  let chars = $state(blank(loadPrefs().lastName));
  let cursor = $state(Math.max(0, blank(loadPrefs().lastName).findIndex((c) => c === '')));
  let down = $state('');
  let error = $state('');

  const name = $derived(chars.join(''));

  function press(k: string) {
    error = '';
    const next = chars.slice();
    next[cursor] = k;
    chars = next;
    if (cursor < 3) cursor += 1;
    down = k;
    setTimeout(() => {
      if (down === k) down = '';
    }, 80);
  }

  function del() {
    error = '';
    const next = chars.slice();
    if (next[cursor] && cursor === 3 && next.join('').length === 4) {
      next[cursor] = '';
    } else {
      const at = Math.max(0, next.findLastIndex((c) => c !== ''));
      next[at] = '';
      cursor = at;
    }
    chars = next;
  }

  async function ok() {
    const err = validateName(name);
    if (err) {
      error = err;
      return;
    }
    session.setName(name);
    await session.start();
  }

  function onKey(e: KeyboardEvent) {
    if (session.screen !== 'name') return;
    if (e.key === 'Backspace') {
      e.preventDefault();
      del();
    } else if (e.key === 'Enter') void ok();
    else if (/^[a-z0-9]$/i.test(e.key)) press(e.key.toUpperCase());
  }

  onMount(() => {
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  });
</script>

<div class="name">
<img class="mark" src={asset(classic.id, classic.art.wordmark)} alt="SmugglerWars" width="348" height="36" />
<div class="ps mid label">// ENTER YOUR NAME _</div>
<div class="slots">
  {#each chars as c, i}
    <button class="slot" class:on={i === cursor} onclick={() => (cursor = i)} aria-label="character {i + 1}">
      <span class="ps glyph">{c}</span>
      {#if i === cursor && !c}<i class="caret"></i>{/if}
    </button>
  {/each}
</div>
<div class="keys">
  {#each keys as k}
    <PxButton label={k} kind={down === k ? 'on' : 'n'} tall="h40" width={52} onclick={() => press(k)} />
  {/each}
</div>
<div class="pair">
  <PxButton label="DEL" width={165} onclick={del} />
  <PxButton label={session.busy ? '...' : 'OK >'} kind="on" width={165} disabled={session.busy} onclick={() => void ok()} />
</div>
<p class="foot {error ? 'bad' : 'mid'}">{error || 'LAST NAME REMEMBERED ON THIS DEVICE'}</p>
<div class="corner"><GearButton /></div>
</div>

<style>
  .mark { display: block; margin: 16px auto 8px; }
  .label { margin: 8px 16px 10px; }
  .slots { display: flex; justify-content: center; gap: 8px; margin-bottom: 16px; }
  .glyph { font-size: 16px; line-height: 16px; color: var(--hi); }
  .keys {
    display: grid;
    grid-template-columns: repeat(6, 52px);
    gap: 6px;
    justify-content: center;
  }
  .pair { display: flex; justify-content: center; gap: 12px; margin-top: 10px; }
  .foot { text-align: center; margin: 12px 8px 0; }
  .name { min-height: 100%; display: flex; flex-direction: column; }
  .corner { margin-top: auto; display: flex; justify-content: flex-end; padding: 8px; }
</style>
