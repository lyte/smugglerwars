import { readFileSync } from 'node:fs';
import { inflateSync } from 'node:zlib';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { screenStyle } from './chrome';
import { getWorld } from './worlds';

const OTHERS = ['classic', 'starwars', 'gta6'] as const;

/** WCAG 2 relative luminance contrast. */
function contrast(a: string, b: string): number {
  const lum = (hex: string) => {
    const n = hex.replace('#', '');
    const chan = (i: number) => {
      const s = parseInt(n.slice(i, i + 2), 16) / 255;
      return s <= 0.04045 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4;
    };
    return 0.2126 * chan(0) + 0.7152 * chan(2) + 0.0722 * chan(4);
  };
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
}

/** Opaque center pixel of a 9-slice, which is the fill behind the label. */
function centerFill(rel: string): string {
  const file = readFileSync(path.join('static/art/startrek', rel));
  let pos = 8;
  let width = 0;
  let height = 0;
  let color = 0;
  const idat: Buffer[] = [];
  while (pos < file.length) {
    const len = file.readUInt32BE(pos);
    const type = file.toString('ascii', pos + 4, pos + 8);
    const chunk = file.subarray(pos + 8, pos + 8 + len);
    pos += 12 + len;
    if (type === 'IHDR') {
      width = chunk.readUInt32BE(0);
      height = chunk.readUInt32BE(4);
      color = chunk[9];
    } else if (type === 'IDAT') idat.push(chunk);
    else if (type === 'IEND') break;
  }
  const bpp = color === 6 ? 4 : 3;
  const raw = inflateSync(Buffer.concat(idat));
  const stride = width * bpp;
  let i = 0;
  let prev = Buffer.alloc(stride);
  const rows: Buffer[] = [];
  for (let y = 0; y < height; y++) {
    const filter = raw[i++];
    const row = Buffer.from(raw.subarray(i, i + stride));
    i += stride;
    if (filter === 1) {
      for (let x = 0; x < stride; x++) row[x] = (row[x] + (x >= bpp ? row[x - bpp] : 0)) & 255;
    } else if (filter === 2) {
      for (let x = 0; x < stride; x++) row[x] = (row[x] + prev[x]) & 255;
    } else if (filter === 3) {
      for (let x = 0; x < stride; x++) {
        const left = x >= bpp ? row[x - bpp] : 0;
        row[x] = (row[x] + Math.floor((left + prev[x]) / 2)) & 255;
      }
    } else if (filter === 4) {
      for (let x = 0; x < stride; x++) {
        const a = x >= bpp ? row[x - bpp] : 0;
        const b = prev[x];
        const c = x >= bpp ? prev[x - bpp] : 0;
        const p = a + b - c;
        const pa = Math.abs(p - a);
        const pb = Math.abs(p - b);
        const pc = Math.abs(p - c);
        const pr = pa <= pb && pa <= pc ? a : pb <= pc ? b : c;
        row[x] = (row[x] + pr) & 255;
      }
    } else if (filter !== 0) {
      throw new Error(`unsupported png filter ${filter} in ${rel}`);
    }
    prev = row;
    rows.push(row);
  }
  const x = Math.floor(width / 2);
  const y = Math.floor(height / 2);
  const px = rows[y].subarray(x * bpp, x * bpp + 3);
  return '#' + [...px].map((v) => v.toString(16).padStart(2, '0')).join('').toUpperCase();
}

describe('Frontier Fleet button text', () => {
  const trek = getWorld('startrek')!;
  const css = readFileSync('src/app.css', 'utf8');

  it('sets a black button foreground and leaves the other themes alone', () => {
    expect(trek.palette.btnFg).toBe('#000000');
    expect(trek.palette.on).toBe('#000000');
    expect(screenStyle('startrek')).toContain('--btn-fg:#000000');
    expect(screenStyle('startrek')).toContain('--ink:#FF9900');
    expect(screenStyle('startrek')).toContain('--mid:#9999FF');
    expect(screenStyle('startrek')).toContain('--hi:#FFCC99');
    expect(screenStyle('startrek')).toContain('--orange:#FF6611');
    for (const id of OTHERS) {
      expect(getWorld(id)!.palette.btnFg).toBeUndefined();
      expect(screenStyle(id)).not.toContain('--btn-fg');
    }
  });

  it('keeps black text at WCAG AA on the orange, peach, and lavender fills', () => {
    const fills = {
      normal: centerFill('ui/button-9slice-24.png'),
      selected: centerFill('ui/button-primary-9slice-24.png'),
      pressed: centerFill('ui/button-pressed-9slice-24.png')
    };
    expect(fills.normal).toBe('#9999FF');
    expect(fills.selected).toBe('#FF9900');
    expect(fills.pressed).toBe('#FFCC99');
    expect(contrast(trek.palette.ink, fills.normal)).toBeLessThan(4.5);
    for (const fill of Object.values(fills)) {
      expect(contrast('#000000', fill)).toBeGreaterThanOrEqual(4.5);
      expect(contrast(trek.palette.btnFg!, fill)).toBeGreaterThanOrEqual(4.5);
    }
    expect(centerFill('ui/button-danger-9slice-24.png')).toBe('#5C1410');
    expect(centerFill('ui/button-disabled-9slice-24.png')).toBe('#000000');
  });

  it('applies the button foreground on the pill states and not on danger or disabled', () => {
    expect(css).toContain('color: var(--btn-fg, var(--ink))');
    expect(css).toContain('color: var(--btn-fg, var(--on))');
    expect(css).toContain('.line.on .mid { color: var(--btn-fg, var(--mid)); }');
    expect(css).toContain('.px:not(.danger):not(:disabled):not(.dis) .warn { color: var(--btn-fg, var(--orange)); }');
    expect(css).toContain('color: var(--red)');
    expect(css).toContain('color: var(--dim)');
    expect(css).not.toContain('color: var(--btn-fg, var(--red))');
    expect(css).not.toContain('color: var(--btn-fg, var(--dim))');
  });
});
