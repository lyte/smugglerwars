<script lang="ts">
  let {
    label,
    kind = 'n',
    onclick,
    disabled = false,
    icon = '',
    tall = '',
    width = 0
  }: {
    label: string;
    kind?: 'n' | 'on' | 'danger' | 'dis';
    onclick?: () => void;
    disabled?: boolean;
    icon?: string;
    tall?: '' | 'h40' | 'h36';
    width?: number;
  } = $props();
</script>

<button
  class="px {kind} {tall}"
  style={width ? `width:${width}px` : ''}
  disabled={disabled || kind === 'dis'}
  onclick={onclick}
>
  {#if icon}<img src={icon} alt="" />{/if}
  <span>{label}</span>
</button>
