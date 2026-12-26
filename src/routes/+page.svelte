<script lang="ts">
  import { onMount } from 'svelte';
  import { screenStyle } from '#lib/chrome';
  import { playForWorld, unlock } from '#lib/audio';
  import { session } from '#lib/game/session.svelte.ts';
  import SplashScreen from '#lib/components/SplashScreen.svelte';
  import NameEntry from '#lib/components/NameEntry.svelte';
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
  let screenH = $state(640);
  let pinTop = $state(false);

  $effect(() => {
    session.version = data.version;
    session.commit = data.commit;
  });

  $effect(() => {
    playForWorld('classic');
  });

  function safeArea() {
    const probe = document.createElement('div');
    probe.style.cssText =
      'position:absolute;visibility:hidden;pointer-events:none;padding:env(safe-area-inset-top,0px) env(safe-area-inset-right,0px) env(safe-area-inset-bottom,0px) env(safe-area-inset-left,0px)';
    document.body.appendChild(probe);
    const cs = getComputedStyle(probe);
    const box = {
      top: parseFloat(cs.paddingTop) || 0,
      right: parseFloat(cs.paddingRight) || 0,
      bottom: parseFloat(cs.paddingBottom) || 0,
      left: parseFloat(cs.paddingLeft) || 0
    };
    probe.remove();
    return box;
  }

  onMount(() => {
    const fit = () => {
      const view = window.visualViewport;
      const width = view?.width ?? window.innerWidth;
      const height = view?.height ?? window.innerHeight;
      const safe = safeArea();
      const availW = Math.max(1, width - safe.left - safe.right);
      const availH = Math.max(1, height - safe.top - safe.bottom);
      const widthScale = availW / 360;
      const heightScale = availH / 640;
      const portrait = availH > availW;
      // Tall phones are width-limited. Scale to width, grow the 360-wide
      // stage to the leftover height, and pin it under the top safe area.
      if (portrait && widthScale <= heightScale) {
        scale = widthScale;
        screenH = availH / widthScale;
        pinTop = true;
      } else {
        scale = Math.min(widthScale, heightScale);
        screenH = 640;
        pinTop = false;
      }
    };
    fit();
    window.addEventListener('resize', fit);
    window.visualViewport?.addEventListener('resize', fit);
    window.addEventListener('pointerdown', unlock);
    if (import.meta.env.PROD && 'serviceWorker' in navigator) {
      navigator.serviceWorker.register('/sw.js').catch(() => {});
    }
    return () => {
      window.removeEventListener('resize', fit);
      window.visualViewport?.removeEventListener('resize', fit);
      window.removeEventListener('pointerdown', unlock);
    };
  });
</script>

<div class="fit" class:pin-top={pinTop}>
  <div class="holder" style="width:{360 * scale}px;height:{screenH * scale}px">
    <div
      class="screen"
      data-screen={session.screen}
      style="transform:scale({scale});--screen-h:{screenH}px;{screenStyle('classic')}"
    >
      {#if session.screen === 'splash'}
        <SplashScreen />
      {:else if session.screen === 'name'}
        <NameEntry />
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
