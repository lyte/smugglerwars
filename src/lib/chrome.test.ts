import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { screenStyle } from './chrome';
import { getWorld } from './worlds';

describe('Classic chrome', () => {
  const classic = getWorld('classic')!;
  const css = readFileSync('src/app.css', 'utf8');

  it('paints the Classic green palette and leaves button text on the ink colour', () => {
    expect(classic.palette.bg).toBe('#000000');
    expect(classic.palette.ink).toBe('#33FF33');
    expect(classic.palette.hi).toBe('#B6FFB6');
    expect(classic.palette.btnFg).toBeUndefined();
    expect(screenStyle('classic')).toContain('--ink:#33FF33');
    expect(screenStyle('classic')).toContain('--hi:#B6FFB6');
    expect(screenStyle('classic')).toContain('--mid:#1A8C1A');
    expect(screenStyle('classic')).not.toContain('--btn-fg');
  });

  it('keeps the shared pill label colours', () => {
    expect(css).toContain('color: var(--btn-fg, var(--ink))');
    expect(css).toContain('color: var(--btn-fg, var(--on))');
    expect(css).toContain('.line.on .mid { color: var(--btn-fg, var(--mid)); }');
    expect(css).toContain('.px:not(.danger):not(:disabled):not(.dis) .warn { color: var(--btn-fg, var(--orange)); }');
    expect(css).toContain('color: var(--red)');
    expect(css).toContain('color: var(--dim)');
  });
});
