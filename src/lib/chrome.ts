import { asset, getWorld } from './worlds';
import { classic } from './worlds/classic';

/** CSS variables for one world's palette and 9-slice frames. */
export function screenStyle(worldId = 'classic'): string {
  const w = getWorld(worldId) ?? classic;
  const p = w.palette;
  const u = (rel: string) => `url("${asset(w.id, rel)}")`;
  return [
    `--bg:${p.bg}`,
    `--dim:${p.dim}`,
    `--mid:${p.mid}`,
    `--ink:${p.ink}`,
    `--hi:${p.hi}`,
    `--red:${p.red}`,
    `--orange:${p.orange}`,
    `--dkred:${p.dkred}`,
    `--on:${p.on}`,
    ...(p.btnFg ? [`--btn-fg:${p.btnFg}`] : []),
    `--btn:${u(w.art.btn)}`,
    `--btn-on:${u(w.art.btnOn)}`,
    `--btn-down:${u(w.art.btnPressed)}`,
    `--btn-dis:${u(w.art.btnDis)}`,
    `--btn-danger:${u(w.art.btnDanger)}`,
    `--panel:${u(w.art.panel)}`,
    `--header:${u(w.art.header)}`,
    `--header-alert:${u(w.art.headerAlert)}`,
    `--panel-alt:${u(w.art.panelAlt || w.art.panel)}`
  ].join(';');
}
