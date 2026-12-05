<script lang="ts">
  import type { Snippet } from 'svelte';
  let { label = '', tone = 'n', children }: { label?: string; tone?: 'n' | 'alt'; children: Snippet } = $props();
</script>

<div class="panel" class:alt={tone === 'alt'}>
  {#if label}<div class="tag">{label}</div>{/if}
  {@render children()}
</div>
