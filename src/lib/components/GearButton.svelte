<script lang="ts">
  import { session } from '#lib/game/session.svelte.ts';
</script>

<button class="px gear" type="button" aria-label="Settings" onclick={() => session.go('settings')}>
  <svg width="16" height="16" viewBox="0 0 16 16" shape-rendering="crispEdges" aria-hidden="true">
    <g class="ink">
      <rect x="6" y="1" width="4" height="1" />
      <rect x="4" y="2" width="2" height="1" /><rect x="7" y="2" width="2" height="1" /><rect x="10" y="2" width="2" height="1" />
      <rect x="3" y="3" width="1" height="1" /><rect x="5" y="3" width="6" height="1" /><rect x="12" y="3" width="1" height="1" />
      <rect x="2" y="4" width="3" height="1" /><rect x="11" y="4" width="3" height="1" />
      <rect x="1" y="5" width="1" height="1" /><rect x="3" y="5" width="1" height="1" /><rect x="7" y="5" width="2" height="1" /><rect x="12" y="5" width="1" height="1" /><rect x="14" y="5" width="1" height="1" />
      <rect x="0" y="6" width="4" height="1" /><rect x="6" y="6" width="1" height="1" /><rect x="9" y="6" width="1" height="1" /><rect x="12" y="6" width="4" height="1" />
      <rect x="0" y="7" width="2" height="1" /><rect x="3" y="7" width="1" height="1" /><rect x="12" y="7" width="1" height="1" /><rect x="14" y="7" width="2" height="1" />
      <rect x="0" y="8" width="2" height="1" /><rect x="3" y="8" width="1" height="1" /><rect x="12" y="8" width="1" height="1" /><rect x="14" y="8" width="2" height="1" />
      <rect x="1" y="9" width="1" height="1" /><rect x="3" y="9" width="1" height="1" /><rect x="7" y="9" width="2" height="1" /><rect x="12" y="9" width="1" height="1" /><rect x="14" y="9" width="1" height="1" />
      <rect x="2" y="10" width="3" height="1" /><rect x="11" y="10" width="3" height="1" />
      <rect x="3" y="11" width="1" height="1" /><rect x="5" y="11" width="6" height="1" /><rect x="12" y="11" width="1" height="1" />
      <rect x="4" y="12" width="2" height="1" /><rect x="7" y="12" width="2" height="1" /><rect x="10" y="12" width="2" height="1" />
      <rect x="6" y="13" width="4" height="1" />
    </g>
    <g class="mid">
      <rect x="6" y="2" width="1" height="1" /><rect x="9" y="2" width="1" height="1" />
      <rect x="4" y="3" width="1" height="1" /><rect x="11" y="3" width="1" height="1" />
      <rect x="7" y="4" width="2" height="1" />
      <rect x="2" y="5" width="1" height="1" /><rect x="6" y="5" width="1" height="1" /><rect x="9" y="5" width="1" height="1" /><rect x="13" y="5" width="1" height="1" />
      <rect x="5" y="6" width="1" height="1" /><rect x="10" y="6" width="1" height="1" />
      <rect x="2" y="7" width="1" height="1" /><rect x="5" y="7" width="1" height="1" /><rect x="10" y="7" width="1" height="1" /><rect x="13" y="7" width="1" height="1" />
      <rect x="2" y="8" width="1" height="1" /><rect x="5" y="8" width="1" height="1" /><rect x="10" y="8" width="1" height="1" /><rect x="13" y="8" width="1" height="1" />
      <rect x="2" y="9" width="1" height="1" /><rect x="6" y="9" width="1" height="1" /><rect x="9" y="9" width="1" height="1" /><rect x="13" y="9" width="1" height="1" />
      <rect x="7" y="10" width="2" height="1" />
      <rect x="4" y="11" width="1" height="1" /><rect x="11" y="11" width="1" height="1" />
      <rect x="6" y="12" width="1" height="1" /><rect x="9" y="12" width="1" height="1" />
    </g>
  </svg>
</button>

<style>
  button.gear {
    width: 44px;
    height: 44px;
    padding: 0;
    flex: none;
  }
  svg {
    position: relative;
    z-index: 1;
    width: 22px;
    height: 22px;
  }
  .ink { fill: currentColor; }
  .mid { fill: currentColor; opacity: 0.55; }
</style>
