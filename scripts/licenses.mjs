import { readdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const root = 'node_modules';
const out = [];

function add(dir) {
  try {
    const pkg = JSON.parse(readFileSync(join(dir, 'package.json'), 'utf8'));
    const license = pkg.license || (pkg.licenses && pkg.licenses[0] && pkg.licenses[0].type) || 'UNKNOWN';
    out.push({ name: pkg.name, version: pkg.version || '', license: String(license) });
  } catch {
    /* not a package */
  }
}

for (const ent of readdirSync(root)) {
  if (ent.startsWith('.') || ent.startsWith('@')) {
    if (ent.startsWith('@')) {
      for (const sub of readdirSync(join(root, ent))) add(join(root, ent, sub));
    }
    continue;
  }
  add(join(root, ent));
}

out.sort((a, b) => a.name.localeCompare(b.name));
writeFileSync('src/lib/third-party.json', JSON.stringify(out, null, 2));
console.log(`wrote ${out.length} package licenses`);
