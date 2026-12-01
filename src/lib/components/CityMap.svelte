<script lang="ts">
  import { onMount } from 'svelte';
  import { asset } from '#lib/worlds';
  import { classic } from '#lib/worlds/classic';
  import { session } from '#lib/game/session.svelte.ts';

  let { plain = false }: { plain?: boolean } = $props();

  interface AreaMeta {
    id: string;
    marker_xy: [number, number];
    bbox: [number, number, number, number];
    home: boolean;
    shop: boolean;
    mask: string;
    highlight: string;
  }

  let areas = $state<AreaMeta[]>([]);
  let masks: { id: string; data: Uint8ClampedArray }[] = [];
  let root: HTMLDivElement | undefined = $state();

  const here = $derived(session.state?.area ?? 'bronx');
  const viewed = $derived(session.state?.viewed ?? here);

  onMount(async () => {
    const meta = await fetch(asset(classic.id, classic.art.areas)).then((r) => r.json());
    areas = meta.areas;
    for (const area of meta.areas as AreaMeta[]) {
      const img = new Image();
      img.src = asset(classic.id, `map/${area.mask}`);
      try {
        await img.decode();
        const canvas = document.createElement('canvas');
        canvas.width = 160;
        canvas.height = 146;
        const ctx = canvas.getContext('2d', { willReadFrequently: true });
        if (!ctx) continue;
        ctx.drawImage(img, 0, 0);
        masks.push({ id: area.id, data: ctx.getImageData(0, 0, 160, 146).data });
      } catch {
        /* bbox fallback covers a failed mask */
      }
    }
  });

  function hit(id: string) {
    session.act({ t: 'view', area: id });
  }

  function tap(e: PointerEvent) {
    if (!root || !session.state || session.state.phase !== 'play') return;
    const rect = root.getBoundingClientRect();
    const x = Math.floor(((e.clientX - rect.left) / rect.width) * 160);
    const y = Math.floor(((e.clientY - rect.top) / rect.height) * 146);
    if (x < 0 || y < 0 || x >= 160 || y >= 146) return;
    for (const mask of masks) {
      if (mask.data[(y * 160 + x) * 4 + 3] > 16) {
        hit(mask.id);
        return;
      }
    }
    const box = areas.find((a) => x >= a.bbox[0] && y >= a.bbox[1] && x <= a.bbox[2] && y <= a.bbox[3]);
    if (box) hit(box.id);
  }
</script>

<div class="map" bind:this={root} onpointerdown={tap} role="img" aria-label="New York map. Tap a borough.">
  <img class="base" alt="" src={asset(classic.id, plain ? classic.art.mapPlain : classic.art.map)} />
  {#if areas.length}
    <img class="over" alt="" src={asset(classic.id, `map/highlight/highlight-${viewed}.png`)} />
    {#each areas as area}
      {#if area.home}
        <img class="marker" alt="" src={asset(classic.id, classic.art.homeMarker)} style="left:{area.marker_xy[0] * 2}px;top:{area.marker_xy[1] * 2}px" />
      {/if}
      {#if area.shop}
        <img class="marker" alt="" src={asset(classic.id, classic.art.shopMarker)} style="left:{area.marker_xy[0] * 2}px;top:{area.marker_xy[1] * 2}px" />
      {/if}
      {#if area.id === here}
        <img class="marker" alt="" src={asset(classic.id, classic.art.youMarker)} style="left:{area.marker_xy[0] * 2}px;top:{area.marker_xy[1] * 2}px" />
      {/if}
    {/each}
  {/if}
</div>
