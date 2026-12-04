<script lang="ts">
  import { session } from '#lib/game/session.svelte.ts';
</script>

<button class="gear" type="button" aria-label="Settings" onclick={() => session.go('settings')}>
  <svg viewBox="48 31 416 449" aria-hidden="true" shape-rendering="geometricPrecision">
    <g transform="translate(0,512) scale(0.1,-0.1)">
      <path
        fill="currentColor"
        d="M2510 4793 c-30 -12 -1936 -1127 -1969 -1151 -64 -48 -61 7 -61 -1082 0 -1089 -3 -1034 61 -1082 19 -14 468 -279 999 -588 956 -558 966 -564 1020 -564 55 0 60 3 1030 569 536 312 986 578 999 589 53 47 51 10 51 1076 0 1053 1 1030 -47 1072 -10 10 -460 275 -999 589 -1017 594 -1024 597 -1084 572z m281 -1302 c808 -212 989 -1268 296 -1729 -170 -113 -314 -156 -527 -156 -278 0 -503 94 -691 291 -182 190 -263 395 -263 668 -1 281 91 496 297 692 233 221 585 314 888 234z"
      />
    </g>
  </svg>
</button>

<style>
  button.gear {
    width: 44px;
    height: 44px;
    padding: 0;
    flex: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border: 0;
    background: transparent;
    color: var(--ink);
    cursor: pointer;
    appearance: none;
  }
  button.gear:focus-visible {
    outline: 1px solid var(--hi);
    outline-offset: 2px;
  }
  svg {
    width: 26px;
    height: 26px;
    display: block;
    overflow: visible;
  }
</style>
