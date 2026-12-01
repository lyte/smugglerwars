<script lang="ts">
  let { title, right = '', alert = false }: { title: string; right?: string; alert?: boolean } = $props();
</script>

<div class="hbar" class:alert>
  <i></i><i class="m"></i><i class="r"></i>
  <b>{title}</b>
  {#if right}<em>{right}</em>{/if}
</div>
