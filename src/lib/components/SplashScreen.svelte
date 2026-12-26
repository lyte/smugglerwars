<script lang="ts">
  import { onMount } from 'svelte';
  import { session } from '#lib/game/session.svelte.ts';
  import PxButton from './PxButton.svelte';
  import GearButton from './GearButton.svelte';

  const STORY =
    'YOU HAVE 30 DAYS IN NEW YORK. BUY LOW, SELL HIGH, PAY OFF THE LOAN SHARK, DODGE THE COPS, AND BUILD THE BIGGEST NET WORTH.';

  let typed = $state('');
  let done = $state(false);

  onMount(() => {
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) {
      typed = STORY;
      done = true;
      return;
    }
    let i = 0;
    const timer = window.setInterval(() => {
      i += 1;
      typed = STORY.slice(0, i);
      if (i >= STORY.length) {
        window.clearInterval(timer);
        done = true;
      }
    }, 32);
    return () => window.clearInterval(timer);
  });

  function start() {
    session.go('name');
  }
</script>

<div class="splash">
  <img
    class="art"
    src="/share-image.png"
    alt="SmugglerWars: Dez in front of the New York skyline"
    width="360"
    height="189"
  />
  <div class="go">
    <PxButton label="START >" kind="on" tall="h40" width={220} onclick={start} />
  </div>
  <p class="story hi" aria-live="polite">
    {typed}<span class="typecaret" class:blink={done} aria-hidden="true">_</span>
  </p>
  <div class="corner"><GearButton /></div>
</div>

<style>
  .splash {
    min-height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
  }
  .art {
    display: block;
    width: 360px;
    height: 189px;
    object-fit: contain;
    background: #000;
  }
  .go {
    display: flex;
    justify-content: center;
    margin-top: 18px;
  }
  .story {
    margin: 16px 18px 0;
    min-height: 100px;
    text-align: center;
    line-height: 22px;
  }
  .typecaret {
    color: var(--hi);
  }
  .typecaret.blink {
    animation: blink 1s steps(1) infinite;
  }
  @keyframes blink {
    50% {
      opacity: 0;
    }
  }
  .corner {
    margin-top: auto;
    display: flex;
    justify-content: flex-end;
    width: 100%;
    padding: 8px;
  }
</style>
