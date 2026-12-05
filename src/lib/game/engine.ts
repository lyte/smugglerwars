import { validateName } from './names';
import { normalizeSeed, rngInt, rngNext } from './rng';
import {
  BANK_RATE,
  CLINIC_PER_HP,
  DAYS,
  DEBT_CAP,
  DEBT_RATE,
  ENCOUNTER_BASE,
  ENCOUNTER_MAX,
  ENCOUNTER_MIN,
  ENCOUNTER_PER_20,
  ENEMY_HIT,
  OTHER_EVENT_CHANCE,
  PRICE_EVENT_CHANCE,
  RUN_BASE,
  RUN_MAX,
  RUN_MIN,
  SHARK_DAY,
  START_BANK,
  START_CASH,
  START_DEBT,
  START_HP,
  TIERS,
  biasUnit,
  clamp,
  fencePrice,
  interestOf,
  money,
  sellOf
} from './rules';
import type { Action, ApplyResult, Encounter, GameState, NewsLine, Offer } from './types';
import { parseAction } from './types';
import { getWorld, type GearDef, type WorldDef } from '../worlds';

export interface ScoreResult {
  ok: true;
  state: GameState;
  score: number;
}

const MAX_ACTIONS = 5000;

export function createGame(opts: { name: string; worldId: string; seed: number }): GameState {
  const nameError = validateName(opts.name);
  if (nameError) throw new Error(nameError);
  const world = getWorld(opts.worldId);
  if (!world?.playable) throw new Error(`World not playable: ${opts.worldId}`);
  const home = world.areas.find((a) => a.home);
  if (!home) throw new Error('World has no home area');
  const seed = normalizeSeed(opts.seed);
  const rolled = rollPrices(seed, world);
  return {
    v: 1,
    name: opts.name.toUpperCase(),
    worldId: world.id,
    seed,
    rng: rolled.rng,
    day: 1,
    cash: START_CASH,
    debt: START_DEBT,
    bank: START_BANK,
    hp: START_HP,
    packTier: 0,
    inv: world.items.map(() => 0),
    gear: world.gear.map(() => false),
    escapes: 0,
    area: home.id,
    viewed: home.id,
    prices: rolled.prices,
    phase: 'play',
    travel: null,
    queue: [],
    encounter: null,
    ending: false,
    over: null,
    died: false,
    stats: { muggings: 0, payoffs: 0 }
  };
}

export function applyAction(state: GameState, action: Action): ApplyResult {
  if (state.phase === 'over') return fail('the run is over');
  const world = getWorld(state.worldId);
  if (!world) return fail('unknown world');
  const s = JSON.parse(JSON.stringify(state)) as GameState;
  if (s.escapes == null) s.escapes = 0;
  switch (action.t) {
    case 'view':
      return view(s, world, action.area);
    case 'buy':
      return trade(s, world, action.item, action.qty, 'buy');
    case 'sell':
      return trade(s, world, action.item, action.qty, 'sell');
    case 'travel':
      if (action.area === s.area) return fail('already here');
      return advance(s, world, action.area);
    case 'wait':
      return advance(s, world, s.area);
    case 'finish':
      return finish(s, world);
    case 'accept':
      return acceptOffer(s, world);
    case 'decline':
      return declineOffer(s);
    case 'continue':
      return continueTravel(s, world);
    case 'run':
      return doRun(s, world);
    case 'fight':
      return doFight(s, world);
    case 'pay':
      return doPay(s);
    case 'repay':
      return repay(s, world, action.amount);
    case 'borrow':
      return borrow(s, world, action.amount);
    case 'deposit':
      return deposit(s, world, action.amount);
    case 'withdraw':
      return withdraw(s, world, action.amount);
    case 'buyGear':
      return buyGear(s, world, action.slot);
    case 'buyPack':
      return buyPack(s, world, action.tier);
    default:
      return fail('unknown action');
  }
}

/** Replay a log. Unfinished games, illegal actions, and bad names are rejected. */
export function scoreGame(
  name: string,
  worldId: string,
  seed: number,
  actions: unknown
): ScoreResult | { ok: false; error: string } {
  if (!Array.isArray(actions)) return fail('actions must be a list');
  if (actions.length > MAX_ACTIONS) return fail('too many actions');
  const parsed: Action[] = [];
  for (const raw of actions) {
    const a = parseAction(raw);
    if (!a) return fail('bad action');
    parsed.push(a);
  }
  let state: GameState;
  try {
    state = createGame({ name, worldId, seed });
  } catch (err) {
    return fail(err instanceof Error ? err.message : 'bad game');
  }
  for (const action of parsed) {
    const next = applyAction(state, action);
    if (!next.ok) return next;
    state = next.state;
  }
  if (state.phase !== 'over' || !state.over) return fail('game not finished');
  return { ok: true, state, score: state.over.net };
}

export function carried(state: GameState): number {
  return state.inv.reduce((sum, n) => sum + n, 0);
}

export function capacityOf(state: GameState): number {
  const world = getWorld(state.worldId);
  if (!world) return 0;
  return world.packs[state.packTier]?.capacity ?? 0;
}

export function runChance(state: GameState): number {
  const world = getWorld(state.worldId);
  if (!world) return RUN_BASE;
  let p = RUN_BASE;
  world.gear.forEach((g, i) => {
    if (state.gear[i]) p += g.runBonus;
  });
  return clamp(p, RUN_MIN, RUN_MAX);
}

export function encounterChance(state: GameState): number {
  const world = getWorld(state.worldId);
  if (!world) return ENCOUNTER_BASE;
  const area = world.areas.find((a) => a.id === state.area);
  let p = ENCOUNTER_BASE + ENCOUNTER_PER_20 * Math.floor(carried(state) / 20);
  p += area?.encounterMod ?? 0;
  world.gear.forEach((g, i) => {
    if (state.gear[i]) p += g.encounterMod;
  });
  return clamp(p, ENCOUNTER_MIN, ENCOUNTER_MAX);
}

export function bestWeapon(state: GameState): GearDef | null {
  const world = getWorld(state.worldId);
  if (!world) return null;
  let best: GearDef | null = null;
  world.gear.forEach((g, i) => {
    if (!state.gear[i] || g.shots <= 0) return;
    if (!best || g.hitChance > best.hitChance) best = g;
  });
  return best;
}

export function damageFactor(state: GameState): number {
  const world = getWorld(state.worldId);
  if (!world) return 1;
  let f = 1;
  world.gear.forEach((g, i) => {
    if (state.gear[i] && g.damageFactor != null) f *= g.damageFactor;
  });
  return f;
}

export function areaIndex(world: WorldDef, id: string): number {
  return world.areas.findIndex((a) => a.id === id);
}

function fail(error: string): { ok: false; error: string } {
  return { ok: false, error };
}

function ok(state: GameState): ApplyResult {
  return { ok: true, state };
}

function take(s: GameState): number {
  const n = rngNext(s.rng);
  s.rng = n.state;
  return n.u;
}

function takeInt(s: GameState, n: number): number {
  const r = rngInt(s.rng, n);
  s.rng = r.state;
  return r.value;
}

function view(s: GameState, world: WorldDef, area: string): ApplyResult {
  if (s.phase !== 'play') return fail('not now');
  if (!world.areas.some((a) => a.id === area)) return fail('unknown area');
  s.viewed = area;
  return ok(s);
}

function trade(s: GameState, world: WorldDef, item: number, qty: number, mode: 'buy' | 'sell'): ApplyResult {
  if (s.phase !== 'play') return fail('not now');
  if (item < 0 || item >= world.items.length) return fail('unknown item');
  const ai = areaIndex(world, s.area);
  const buy = s.prices[ai]?.[item];
  if (buy == null) return fail(mode === 'buy' ? 'not in stock' : 'no buyer here');
  if (mode === 'buy') {
    const room = capacityOf(s) - carried(s);
    const afford = Math.floor(s.cash / buy);
    if (qty > room) return fail('bag is full');
    if (qty > afford) return fail('not enough cash');
    s.cash -= buy * qty;
    s.inv[item] += qty;
  } else {
    if (qty > s.inv[item]) return fail('you do not have that many');
    s.inv[item] -= qty;
    s.cash += sellOf(buy) * qty;
  }
  return ok(s);
}

function atHome(s: GameState, world: WorldDef): boolean {
  return s.phase === 'play' && world.areas.some((a) => a.home && a.id === s.area);
}

function atShop(s: GameState, world: WorldDef): boolean {
  return s.phase === 'play' && world.areas.some((a) => a.shop && a.id === s.area);
}

function repay(s: GameState, world: WorldDef, amount: number): ApplyResult {
  if (amount < 1) return fail('set an amount');
  if (!atHome(s, world)) return fail('the shark is in the home area');
  if (amount > s.cash) return fail('not enough cash');
  if (amount > s.debt) return fail('that is more than you owe');
  s.cash -= amount;
  s.debt -= amount;
  return ok(s);
}

function borrow(s: GameState, world: WorldDef, amount: number): ApplyResult {
  if (amount < 1) return fail('set an amount');
  if (!atHome(s, world)) return fail('the shark is in the home area');
  if (s.debt + amount > DEBT_CAP) return fail(world.lines.borrowCap);
  s.debt += amount;
  s.cash += amount;
  return ok(s);
}

function deposit(s: GameState, world: WorldDef, amount: number): ApplyResult {
  if (amount < 1) return fail('set an amount');
  if (!atHome(s, world)) return fail('the bank is in the home area');
  if (amount > s.cash) return fail('not enough cash');
  s.cash -= amount;
  s.bank += amount;
  return ok(s);
}

function withdraw(s: GameState, world: WorldDef, amount: number): ApplyResult {
  if (amount < 1) return fail('set an amount');
  if (!atHome(s, world)) return fail('the bank is in the home area');
  if (amount > s.bank) return fail('not enough in the bank');
  s.bank -= amount;
  s.cash += amount;
  return ok(s);
}

function buyGear(s: GameState, world: WorldDef, slot: number): ApplyResult {
  if (!atShop(s, world)) return fail('the shop is in another area');
  const g = world.gear[slot];
  if (!g) return fail('unknown gear');
  if (s.gear[slot]) return fail('already owned');
  if (s.cash < g.price) return fail('not enough cash');
  s.cash -= g.price;
  s.gear[slot] = true;
  if (g.escapes) s.escapes += g.escapes;
  return ok(s);
}

function buyPack(s: GameState, world: WorldDef, tier: number): ApplyResult {
  if (!atShop(s, world)) return fail('the shop is in another area');
  if (tier !== s.packTier + 1) return fail('buy the next bag first');
  const pack = world.packs[tier];
  if (!pack) return fail('unknown bag');
  if (s.cash < pack.cost) return fail('not enough cash');
  s.cash -= pack.cost;
  s.packTier = tier;
  return ok(s);
}

function finish(s: GameState, world: WorldDef): ApplyResult {
  if (s.phase !== 'play') return fail('not now');
  if (s.day < DAYS) return fail('the month is not over');
  cashOut(s, world);
  return ok(s);
}

function advance(s: GameState, world: WorldDef, dest: string): ApplyResult {
  if (s.phase !== 'play') return fail('not now');
  const to = world.areas.find((a) => a.id === dest);
  if (!to) return fail('unknown area');
  const from = world.areas.find((a) => a.id === s.area)!;
  const dayFrom = s.day;
  const ending = dayFrom >= DAYS;
  const debtBefore = s.debt;
  const bankBefore = s.bank;
  const grown = interestOf(s.debt, s.bank);
  s.debt = grown.debt;
  s.bank = grown.bank;
  s.area = to.id;
  s.viewed = to.id;
  if (ending) s.ending = true;
  else s.day = dayFrom + 1;

  const rolled = rollPrices(s.rng, world);
  s.rng = rolled.rng;
  s.prices = rolled.prices;

  const news: NewsLine[] = [];
  const priceNews = rollPriceEvent(s, world);
  news.push(...priceNews);
  const offer = rollOtherEvent(s, world, news);
  if (news.length === 0) {
    news.push({
      text: ending ? world.lines.monthOver : world.lines.quiet,
      tone: 'mid'
    });
  }
  const queue = rollEncounters(s, world);

  s.queue = queue;
  s.encounter = null;
  s.travel = {
    fromId: from.id,
    toId: to.id,
    dayFrom,
    dayTo: s.day,
    ended: ending,
    debtBefore,
    debtAfter: s.debt,
    bankBefore,
    bankAfter: s.bank,
    news,
    offer
  };
  s.phase = 'travel';
  return ok(s);
}

function declineOffer(s: GameState): ApplyResult {
  if (s.phase !== 'travel' || !s.travel?.offer) return fail('nothing on offer');
  s.travel.offer = null;
  return ok(s);
}

function acceptOffer(s: GameState, _world: WorldDef): ApplyResult {
  if (s.phase !== 'travel' || !s.travel?.offer) return fail('nothing on offer');
  const offer = s.travel.offer;
  if (s.cash < offer.price) return fail('not enough cash');
  if (offer.kind === 'gear') {
    if (s.gear[offer.index]) return fail('already owned');
    s.gear[offer.index] = true;
  } else if (offer.kind === 'pack') {
    if (offer.index !== s.packTier + 1) return fail('wrong bag');
    s.packTier = offer.index;
  } else {
    s.hp = Math.min(START_HP, s.hp + (offer.heal ?? 0));
  }
  s.cash -= offer.price;
  s.travel.offer = null;
  s.travel.news.push({ text: 'YOU TAKE THE DEAL.', tone: 'hi' });
  return ok(s);
}

function continueTravel(s: GameState, world: WorldDef): ApplyResult {
  if (s.phase !== 'travel' || !s.travel) return fail('not traveling');
  if (s.travel.offer) s.travel.offer = null;
  if (s.queue.length > 0) {
    s.encounter = s.queue.shift()!;
    s.phase = 'encounter';
    return ok(s);
  }
  if (s.ending) {
    cashOut(s, world);
    return ok(s);
  }
  s.phase = 'play';
  s.travel = null;
  return ok(s);
}

function doPay(s: GameState): ApplyResult {
  if (s.phase !== 'encounter' || !s.encounter) return fail('no encounter');
  const world = getWorld(s.worldId);
  const sym = world?.currency ?? '$';
  const amt = Math.round((s.cash * 15) / 100);
  s.cash -= amt;
  s.stats.payoffs += amt;
  const line = world?.lines.paid ?? 'YOU PAY {amt}. THEY LET YOU GO.';
  pushLog(s.encounter, say(line, { amt: money(amt, sym) }), 'orange');
  afterEncounter(s);
  return ok(s);
}

function doRun(s: GameState, world: WorldDef): ApplyResult {
  if (s.phase !== 'encounter' || !s.encounter) return fail('no encounter');
  if (s.escapes > 0) {
    s.escapes -= 1;
    pushLog(s.encounter, world.lines.escape, 'hi');
    afterEncounter(s);
    return ok(s);
  }
  const chance = runChance(s);
  const made = take(s) < chance;
  if (made) {
    pushLog(s.encounter, world.lines.runMade, 'hi');
    afterEncounter(s);
    return ok(s);
  }
  pushLog(s.encounter, world.lines.runFail, 'red');
  enemyVolley(s, world);
  if (s.hp <= 0) return ok(s);
  return ok(s);
}

function doFight(s: GameState, world: WorldDef): ApplyResult {
  if (s.phase !== 'encounter' || !s.encounter) return fail('no encounter');
  const weapon = bestWeapon(s);
  if (!weapon) return fail(world.lines.needWeapon);
  const enc = s.encounter;
  let hits = 0;
  for (let i = 0; i < weapon.shots; i++) {
    if (enc.enemies <= 0) break;
    if (take(s) < weapon.hitChance) {
      enc.enemies -= 1;
      hits += 1;
    }
  }
  hits += coverFire(s, world, enc);
  if (hits === 0) pushLog(enc, world.lines.miss, 'mid');
  else if (hits === 1) pushLog(enc, world.lines.dropOne, 'hi');
  else pushLog(enc, say(world.lines.dropMany, { n: hits }), 'hi');

  if (enc.enemies <= 0) {
    if (weapon.loots === false) {
      pushLog(enc, world.lines.noLoot, 'hi');
    } else {
      let loot = 0;
      for (let i = 0; i < enc.enemiesStart; i++) loot += 200 + takeInt(s, 801);
      s.cash += loot;
      pushLog(enc, say(world.lines.loot, { amt: money(loot, world.currency) }), 'hi');
    }
    afterEncounter(s);
    return ok(s);
  }
  pushLog(enc, say(world.lines.stillUp, { n: enc.enemies }), 'mid');
  enemyVolley(s, world);
  return ok(s);
}

function coverFire(s: GameState, world: WorldDef, enc: Encounter): number {
  let hits = 0;
  world.gear.forEach((g, i) => {
    if (!s.gear[i] || !g.coverHit) return;
    const n = g.coverShots ?? 1;
    for (let k = 0; k < n && enc.enemies > 0; k++) {
      if (take(s) < g.coverHit) {
        enc.enemies -= 1;
        hits += 1;
      }
    }
  });
  return hits;
}

function enemyVolley(s: GameState, world: WorldDef): void {
  const enc = s.encounter;
  if (!enc) return;
  let damage = 0;
  const factor = damageFactor(s);
  for (let i = 0; i < enc.enemies; i++) {
    if (take(s) < ENEMY_HIT) {
      const raw = 5 + takeInt(s, 11);
      damage += Math.max(1, Math.round(raw * factor));
    }
  }
  if (damage <= 0) {
    pushLog(enc, world.lines.shotsWide, 'mid');
    return;
  }
  s.hp = Math.max(0, s.hp - damage);
  pushLog(enc, say(world.lines.tookDamage, { n: damage }), 'red');
  if (s.hp <= 0) die(s, world);
}

function afterEncounter(s: GameState): void {
  s.encounter = null;
  if (s.queue.length > 0) {
    s.encounter = s.queue.shift()!;
    s.phase = 'encounter';
    return;
  }
  const world = getWorld(s.worldId);
  if (s.ending && world) {
    cashOut(s, world);
    return;
  }
  s.phase = 'play';
  s.travel = null;
}

function die(s: GameState, _world: WorldDef): void {
  s.died = true;
  s.hp = 0;
  s.ending = true;
  s.encounter = null;
  s.queue = [];
  s.phase = 'over';
  s.over = {
    cash: s.cash,
    sold: 0,
    bank: s.bank,
    debt: s.debt,
    net: s.cash + s.bank - s.debt,
    died: true,
    muggings: s.stats.muggings,
    payoffs: s.stats.payoffs
  };
}

function cashOut(s: GameState, world: WorldDef): void {
  const ai = areaIndex(world, s.area);
  let sold = 0;
  const cashBefore = s.cash;
  for (let i = 0; i < s.inv.length; i++) {
    const qty = s.inv[i];
    if (qty <= 0) continue;
    const buy = s.prices[ai]?.[i];
    const each = buy == null ? fencePrice(i) : sellOf(buy);
    sold += each * qty;
    s.inv[i] = 0;
  }
  s.cash += sold;
  s.phase = 'over';
  s.ending = true;
  s.encounter = null;
  s.queue = [];
  s.travel = null;
  s.over = {
    cash: cashBefore,
    sold,
    bank: s.bank,
    debt: s.debt,
    net: s.cash + s.bank - s.debt,
    died: false,
    muggings: s.stats.muggings,
    payoffs: s.stats.payoffs
  };
}

function rollPrices(rng: number, world: WorldDef): { rng: number; prices: (number | null)[][] } {
  const holder = { rng };
  const prices = world.areas.map((area) => {
    const count = area.stockMin + takeIntHold(holder, area.stockMax - area.stockMin + 1);
    const order = shuffle(holder, world.items.map((_, i) => i));
    const stocked = new Set(order.slice(0, count));
    return world.items.map((item, i) => {
      if (!stocked.has(i)) return null;
      const u = takeHold(holder);
      const bias = area.priceBias + (area.itemBias?.[item.id] ?? 0);
      const f = clamp(biasUnit(u, bias), 0, 1);
      const [lo, hi] = TIERS[i];
      return Math.round(lo + (hi - lo) * f);
    });
  });
  return { rng: holder.rng, prices };
}

function rollPriceEvent(s: GameState, world: WorldDef): NewsLine[] {
  if (take(s) >= PRICE_EVENT_CHANCE) return [];
  const candidates: { a: number; items: number[] }[] = [];
  s.prices.forEach((row, a) => {
    const items = row.map((p, i) => (p == null ? -1 : i)).filter((i) => i >= 0);
    if (items.length) candidates.push({ a, items });
  });
  if (!candidates.length) return [];
  const pick = candidates[takeInt(s, candidates.length)];
  const item = pick.items[takeInt(s, pick.items.length)];
  const before = s.prices[pick.a][item]!;
  const spike = take(s) >= 0.5;
  const mag = spike ? 2.5 + take(s) * 1.5 : 0.25 + take(s) * 0.15;
  const after = Math.max(1, Math.round(before * mag));
  s.prices[pick.a][item] = after;
  const area = world.areas[pick.a].label;
  const itemName = world.items[item].name;
  const sym = world.currency;
  const vars = { area, item: itemName };
  if (spike) {
    return [
      { text: say(world.lines.spikeLead, vars), tone: 'ink' },
      { text: say(world.lines.spikeBang, vars), tone: 'hi' },
      { text: `${itemName}  ${money(before, sym)} > ${money(after, sym)}`, tone: 'orange' }
    ];
  }
  return [
    { text: say(world.lines.crashLead, vars), tone: 'ink' },
    { text: say(world.lines.crashBang, vars), tone: 'hi' },
    { text: `${itemName}  ${money(before, sym)} > ${money(after, sym)}`, tone: 'mid' }
  ];
}

function rollOtherEvent(s: GameState, world: WorldDef, news: NewsLine[]): Offer | null {
  if (take(s) >= OTHER_EVENT_CHANCE) return null;
  const kind = takeInt(s, 4);
  if (kind === 0) return stash(s, world, news);
  if (kind === 1) return mugging(s, world, news);
  if (kind === 2) return gearOffer(s, world, news);
  return clinicOffer(s, world, news);
}

function stash(s: GameState, world: WorldDef, news: NewsLine[]): null {
  const item = takeInt(s, world.items.length);
  const n = 3 + takeInt(s, 10);
  const room = capacityOf(s) - carried(s);
  const got = Math.min(n, Math.max(0, room));
  s.inv[item] += got;
  const itemName = world.items[item].name;
  news.push({
    text: say(got === n ? world.lines.findFull : world.lines.findFit, { n, item: itemName, got }),
    tone: 'hi'
  });
  return null;
}

function mugging(s: GameState, world: WorldDef, news: NewsLine[]): null {
  const pct = 0.1 + take(s) * 0.2;
  const lost = Math.min(s.cash, Math.round(s.cash * pct));
  s.cash -= lost;
  s.stats.muggings += lost;
  news.push({
    text:
      lost > 0
        ? say(world.lines.mugged, { amt: money(lost, world.currency) })
        : world.lines.muggedEmpty,
    tone: 'red'
  });
  return null;
}

function gearOffer(s: GameState, world: WorldDef, news: NewsLine[]): Offer | null {
  const free = world.gear.map((g, i) => (s.gear[i] ? -1 : i)).filter((i) => i >= 0);
  if (free.length) {
    const index = free[takeInt(s, free.length)];
    const g = world.gear[index];
    const price = Math.max(1, Math.round(g.price * (0.7 + take(s) * 0.2)));
    const text = say(world.lines.gearOffer, { name: g.name, amt: money(price, world.currency) });
    news.push({ text, tone: 'orange' });
    return { kind: 'gear', index, price, text };
  }
  if (s.packTier < world.packs.length - 1) {
    const index = s.packTier + 1;
    const pack = world.packs[index];
    const price = Math.max(1, Math.round(pack.cost * (0.7 + take(s) * 0.2)));
    const text = say(world.lines.packOffer, { name: pack.name, amt: money(price, world.currency) });
    news.push({ text, tone: 'orange' });
    return { kind: 'pack', index, price, text };
  }
  const found = 50 + takeInt(s, 151);
  s.cash += found;
  news.push({ text: say(world.lines.foundCash, { amt: money(found, world.currency) }), tone: 'hi' });
  return null;
}

function clinicOffer(s: GameState, world: WorldDef, news: NewsLine[]): Offer | null {
  if (s.hp >= START_HP) {
    const found = 40 + takeInt(s, 80);
    s.cash += found;
    news.push({ text: say(world.lines.clinicTip, { amt: money(found, world.currency) }), tone: 'hi' });
    return null;
  }
  const missing = START_HP - s.hp;
  const heal = Math.min(missing, 20 + takeInt(s, 31));
  const price = heal * CLINIC_PER_HP;
  const text = say(world.lines.clinic, { heal, amt: money(price, world.currency) });
  news.push({ text, tone: 'orange' });
  return { kind: 'clinic', index: 0, price, heal, text };
}

function rollEncounters(s: GameState, world: WorldDef): Encounter[] {
  const queue: Encounter[] = [];
  const chance = encounterChance(s);
  if (take(s) < chance) queue.push(makeEncounter(s, world, 'police'));
  if (s.day > SHARK_DAY && s.debt > DEBT_CAP) queue.push(makeEncounter(s, world, 'shark'));
  return queue;
}

function makeEncounter(s: GameState, world: WorldDef, kind: 'police' | 'shark'): Encounter {
  const nw = s.cash + s.bank - s.debt;
  let max = 1;
  if (nw >= 5_000) max = 2;
  if (nw >= 25_000) max = 3;
  if (nw >= 100_000) max = 4;
  const enemies = 1 + takeInt(s, max);
  return {
    kind,
    enemies,
    enemiesStart: enemies,
    chase: kind === 'shark' ? world.sharkChase(enemies) : world.chase(enemies),
    log: []
  };
}

function pushLog(e: Encounter, text: string, tone: NewsLine['tone']): void {
  e.log.push({ text, tone });
  if (e.log.length > 8) e.log.shift();
}

function takeHold(h: { rng: number }): number {
  const n = rngNext(h.rng);
  h.rng = n.state;
  return n.u;
}

function takeIntHold(h: { rng: number }, n: number): number {
  const r = rngInt(h.rng, n);
  h.rng = r.state;
  return r.value;
}

function say(template: string, vars: Record<string, string | number> = {}): string {
  return template.replace(/\{(\w+)\}/g, (_, key: string) => String(vars[key] ?? ''));
}

function shuffle(h: { rng: number }, arr: number[]): number[] {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = takeIntHold(h, i + 1);
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

export { DEBT_RATE, BANK_RATE, DAYS };
