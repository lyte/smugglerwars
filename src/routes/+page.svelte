<script lang="ts">
  import { onMount } from 'svelte';
  import { screenStyle } from '#lib/chrome';
  import { playForWorld, unlock } from '#lib/audio';
  import { session } from '#lib/game/session.svelte.ts';
  import { activeWorldId } from '#lib/worlds/live.svelte.ts';
  import NameEntry from '#lib/components/NameEntry.svelte';
  import WorldSelect from '#lib/components/WorldSelect.svelte';
  import MapScreen from '#lib/components/MapScreen.svelte';
  import TradeDialog from '#lib/components/TradeDialog.svelte';
  import TravelScreen from '#lib/components/TravelScreen.svelte';
  import EncounterScreen from '#lib/components/EncounterScreen.svelte';
  import ShopScreen from '#lib/components/ShopScreen.svelte';
  import BankScreen from '#lib/components/BankScreen.svelte';
  import BagScreen from '#lib/components/BagScreen.svelte';
  import OverScreen from '#lib/components/OverScreen.svelte';
  import BoardScreen from '#lib/components/BoardScreen.svelte';
  import SettingsScreen from '#lib/components/SettingsScreen.svelte';

  let { data } = $props();
  let scale = $state(1);

  const skin = $derived(activeWorldId());

  $effect(() => {
    session.version = data.version;
    session.commit = data.commit;
    session.applyNameDefault(!!data.originalNames);
  });

  $effect(() => {
    playForWorld(activeWorldId());
  });

  onMount(() => {
    const fit = () => {
      scale = Math.min(window.innerWidth / 360, window.innerHeight / 640);
    };
    fit();
    window.addEventListener('resize', fit);
    window.addEventListener('pointerdown', unlock);
    if (import.meta.env.PROD && 'serviceWorker' in navigator) {
      navigator.serviceWorker.register('/sw.js').catch(() => {});
    }
    return () => {
      window.removeEventListener('resize', fit);
      window.removeEventListener('pointerdown', unlock);
    };
  });
</script>

<div class="fit">
  <div class="holder" style="width:{360 * scale}px;height:{640 * scale}px">
    <div
      class="screen"
      data-screen={session.screen}
      style="transform:scale({scale});{screenStyle(skin)}"
    >
      {#if session.screen === 'name'}
        <NameEntry />
      {:else if session.screen === 'world'}
        <WorldSelect />
      {:else if session.state && (session.screen === 'map' || session.screen === 'trade')}
        <MapScreen />
        {#if session.screen === 'trade'}<TradeDialog />{/if}
      {:else if session.state && session.screen === 'travel'}
        <TravelScreen />
      {:else if session.state && session.screen === 'encounter'}
        <EncounterScreen />
      {:else if session.state && session.screen === 'shop'}
        <ShopScreen />
      {:else if session.state && session.screen === 'bank'}
        <BankScreen />
      {:else if session.state && session.screen === 'bag'}
        <BagScreen />
      {:else if session.state && session.screen === 'over'}
        <OverScreen />
      {:else if session.screen === 'board'}
        <BoardScreen />
      {:else if session.screen === 'settings'}
        <SettingsScreen />
      {/if}
      {#if session.toast}<div class="toast">{session.toast}</div>{/if}
    </div>
  </div>
</div>
