const BLOCK = new Set([
  'FUCK', 'SHIT', 'CUNT', 'DICK', 'TWAT', 'SLUT', 'PORN', 'ANAL', 'COCK', 'TITS',
  'JIZZ', 'NAZI', 'RAPE', 'PUSS', 'ARSE', 'ANUS', 'SLAG', 'TURD', 'WANK', 'FAGG',
  'GOOK', 'KIKE', 'SPIC', 'COON', 'DYKE', 'TARD', 'MONG', 'SPAS', 'HOMO', 'BOOB',
  'NUDE', 'SEXY', 'DAMN', 'CRAP', 'SHAG', 'PRIK', 'PRIC', 'JISM', 'JIZM', 'FUKK'
]);

/** Fold a few lookalike digits so FUKK and F0CK land on the same list. */
export function foldName(name: string): string {
  return name
    .toUpperCase()
    .replace(/0/g, 'O')
    .replace(/1/g, 'I')
    .replace(/3/g, 'E')
    .replace(/4/g, 'A')
    .replace(/5/g, 'S')
    .replace(/7/g, 'T');
}

/** Null when the name is allowed. Checked again on the server. */
export function validateName(name: string): string | null {
  const n = name.toUpperCase();
  if (!/^[A-Z0-9]{4}$/.test(n)) return 'Name must be 4 letters or digits';
  if (BLOCK.has(n) || BLOCK.has(foldName(n))) return 'Pick another name';
  return null;
}
