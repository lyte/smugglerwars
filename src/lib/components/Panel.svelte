<script lang="ts">
  import type { Snippet } from 'svelte';
  let { label = '', children }: { label?: string; children: Snippet } = $props();
</script>

<div class="panel">
  {#if label}<div class="tag">{label}</div>{/if}
  {@render children()}
</div>
