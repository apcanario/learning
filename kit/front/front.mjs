#!/usr/bin/env node
// The proof that a change changes nothing that a reader sees, hears or does (row LEARN-1). Two built sites, side by side in one browser: no stored pictures.
//   npm run front                        the site of this folder against the one of the commit in known.json
//   npm run front -- --old <folder> --new <folder>     two built folders, an edition for example
//   npm run front -- twice               the old one against itself: 0 differences
//   npm run front -- plant               the planted faults of plants.mjs: each one must be found
//   npm run front -- --only "reader"     the stills, cases or walk with this in the name (address: the walk alone)
//   npm run front -- all                 each difference, not the first 40
// 3 minutes on 4 cores, 2 for the faults. A browser of the machine: CHROMIUM_PATH.
// Parts: files (byte for byte), stills (each kind of page, 6 sizes, 2 modes: picture, text, tree, styles), cases (cases.mjs), walk (every address, one time), script (no script).
// A difference that is meant is a line in known.json, with its reason. Exit 0: none but those, and each of those is there.
//   is: words that the new one has. back: [pattern, words]: with that taken back in the new one, the old one is there, letter for letter; for a change that is on many pages.
import { AsyncLocalStorage } from 'node:async_hooks';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { availableParallelism, tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { CASES } from './cases.mjs';
import { KIT, SIZES, open, serve, tree } from './site.mjs';

const { png } = await import('../tests/lib/png.ts');
const { chromium } = createRequire(join(KIT, 'package.json'))('@playwright/test');
const args = process.argv.slice(2), flag = n => { const i = args.indexOf(n); return i < 0 ? undefined : args[i + 1]; };
// what this run looks at, and what it found: planted faults run beside each other
const now_ = new AsyncLocalStorage(), wants = name => !now_.getStore().only || name.includes(now_.getStore().only);
const KNOWN = JSON.parse(readFileSync(new URL('known.json', import.meta.url), 'utf8'));
const OUT = join(tmpdir(), 'academy-front');
const HANDS = Math.max(2, Math.min(6, availableParallelism()));

function base() {
  const to = join(OUT, KNOWN.base);
  if (!existsSync(join(to, 'kit/academy/index.html'))) { mkdirSync(to, { recursive: true }); execFileSync('sh', ['-c', 'git archive "$1" kit/academy | tar -x -C "$2"', 'sh', KNOWN.base, to], { cwd: join(KIT, '..') }); }
  return join(to, 'kit/academy');
}
async function pool(jobs, n = HANDS) { const out = []; let i = 0; await Promise.all(Array.from({ length: n }, async () => { while (i < jobs.length) { const k = i++; out[k] = await jobs[k](); } })); return out.flat(); }
const sha = b => createHash('sha256').update(b).digest('hex').slice(0, 12);

// ---- what is compared ----
const meant = (where, what) => now_.getStore().meant.filter(k => where.includes(k.where) && what.includes(k.what));
const back = (k, text) => String(text).replace(new RegExp(k.back[0], 'gm'), k.back[1]);
function tell(where, what, a, b, known = meant(where, what).find(k => k.back ? back(k, b) === String(a) : !k.is || String(b).includes(k.is))) {
  if (known) known.used = (known.used ?? 0) + 1;
  now_.getStore().found.push({ where, what, a, b, known });
}
function differ(where, a, b) {
  const lists = Array.isArray(a) && Array.isArray(b);
  if (lists && a.length === b.length || !lists && a && b && typeof a === 'object' && typeof b === 'object') { for (const k of new Set([...Object.keys(a), ...Object.keys(b)])) differ2(where, k, a[k], b[k]); return; }
  if (JSON.stringify(a) !== JSON.stringify(b)) tell(where, 'all', a, b);
}
const differ2 = (where, k, a, b) => { if (JSON.stringify(a) !== JSON.stringify(b)) tell(where, String(k), JSON.stringify(a), JSON.stringify(b)); };
const lines = (where, what, a, b) => {
  if (a.join('\n') === b.join('\n')) return;
  // what is meant is taken back in all the lines first: what is left is compared line by line
  for (const k of meant(where, what).filter(k => k.back)) { const was = b.join('\n'), now = back(k, was); if (now !== was) { b = now.split('\n'); tell(where, what, k.back[1], k.back[0], k); } }
  if (a.join('\n') === b.join('\n')) return;
  if (a.length === b.length) return a.forEach((l, n) => { if (l !== b[n]) tell(where, what, l, b[n]); }); const i = a.findIndex((l, n) => l !== b[n]); tell(where, what, a[i < 0 ? b.length : i] ?? '(nothing)', b[i < 0 ? a.length : i] ?? '(nothing)');
};
// the browser draws the edge of a curve a hair lighter or darker from one time to the next (seen: 8 of 255): that is no difference
const HAIR = 12;
function alike(a, b) {
  if (a.equals(b)) return true;
  const x = png(a), y = png(b);
  if (x.width !== y.width || x.height !== y.height) return false;
  for (let v = 0; v < x.height; v++) for (let u = 0; u < x.width; u++) { const p = x.at(u, v), q = y.at(u, v); if (p !== q && [16, 8, 0].some(s => Math.abs((p >> s & 255) - (q >> s & 255)) > HAIR)) return false; }
  return true;
}
function picture(where, a, b) {
  if (alike(a, b)) return;
  mkdirSync(OUT, { recursive: true });
  const file = join(OUT, where.replace(/[^\w]+/g, '-'));
  writeFileSync(`${file}-old.png`, a); writeFileSync(`${file}-new.png`, b);
  tell(where, 'picture', `${file}-old.png`, `${file}-new.png`);
}
// on a busy machine the browser sometimes never gives a picture (seen two times in about twenty runs): it is asked again, and the third time it is an error
async function once(page, fullPage) { for (let i = 1; ; i++) try { return await page.screenshot({ fullPage, animations: 'disabled', caret: 'hide' }); } catch (e) { if (i === 3) throw e; } }
/** A picture of a page at rest: two in a row are the same. */
async function shot(page, fullPage) { let a = await once(page, fullPage); for (let i = 0; i < 6; i++) { if (fullPage) return a; const b = await once(page); if (a.equals(b)) break; a = b; await page.waitForTimeout(80); } return a; }

// ---- the parts ----
function files(a, b) {
  const list = f => readdirSync(f, { recursive: true, withFileTypes: true }).filter(e => e.isFile()).map(e => join(e.parentPath, e.name).slice(f.length + 1)).sort();
  const x = list(a), y = list(b); let same = 0;
  for (const f of new Set([...x, ...y])) { const p = [a, b].map(d => existsSync(join(d, f)) ? sha(readFileSync(join(d, f))) : '(not there)'); if (p[0] === p[1]) same++; else tell('files', f, ...p); }
  return `files: ${same} of ${new Set([...x, ...y]).size} equal, byte for byte`;
}
const KINDS = { home: 'home', area: 'track-history', 'course, history': 'greece', 'course, units': 'ux-ia', unit: 'm73', 'long unit': 'read-dd-sp3', figures: 'viz-examples', syllabus: 'syllabus', new: 'new', 'no such page': 'nothing-here' };
async function look(s, long) { await s.page.waitForTimeout(80); return { text: (await s.page.evaluate(() => __front.text())).split('\n'), tree: await tree(s.page), styles: await s.page.evaluate(() => __front.styles()), picture: await shot(s.page, long), state: await s.page.evaluate(() => __front.state()) }; }
async function compare(where, a, b, sa, sb) {
  lines(where, 'text', a.text, b.text); lines(where, 'tree', a.tree, b.tree); differ(where, a.state, b.state);
  const n = a.styles.findIndex((s, i) => String(s) !== String(b.styles[i]));
  if (n >= 0 || a.styles.length !== b.styles.length) { const [x, y] = await Promise.all([sa, sb].map(s => s.page.evaluate(i => __front.styles(true)[i], n < 0 ? 0 : n))); const k = x?.[2]?.findIndex((p, i) => p !== y?.[2]?.[i]); tell(where, 'styles', `${x?.[0]} ${x?.[1]} ${x?.[2]?.[k]}`, `${y?.[0]} ${y?.[1]} ${y?.[2]?.[k]}`); }
  // a full picture that is not equal is taken a second time, in both
  picture(where, ...alike(a.picture, b.picture) ? [a.picture, b.picture] : await Promise.all([sa, sb].map(async s => { await s.page.waitForTimeout(200); return once(s.page, true); })));
}
const kinds = Object.entries(KINDS);
function stills(browser, urls) {
  const jobs = Object.keys(SIZES).filter(s => !['mouse', 'turned'].includes(s)).flatMap(size => [false, true].map(light => async () => {
    const all = kinds.filter(([k]) => wants(`${k}, ${size}, ${light ? 'light' : 'dark'}`));
    if (!all.length) return 0;
    const both = await Promise.all(urls.map(u => open(browser, u, { size, light, at: 'home' })));
    for (const [kind, id] of all) {
      const got = await Promise.all(both.map(async s => { await s.page.evaluate(h => { location.hash = h; }, id); await s.page.waitForTimeout(60); await s.settle(); return look(s, true); }));
      await compare(`${kind}, ${size}, ${light ? 'light' : 'dark'}`, ...got, ...both);
    }
    differ(`errors, ${size}`, both[0].errors, both[1].errors);
    await Promise.all(both.map(s => s.close()));
    return all.length;
  }));
  return jobs;
}
async function hand(browser, url, c) {
  let s = await open(browser, url, c.want); const log = [], { page } = s, touch = SIZES[c.want.size].hasTouch;
  // the page waits for itself, on its own clock: a frame, so that a scroll is heard, and more than the 200 ms after which the site writes down a place
  const rest = () => page.evaluate(() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(() => requestAnimationFrame(() => setTimeout(done, 0)), 230)))));
  const note = async (what, more) => { await rest(); log.push({ what, ...await page.evaluate(() => __front.state()), ...more }); };
  const settle = async () => { await page.waitForTimeout(40); await s.settle(); };
  const h = {
    note, async look(what) { await note(what); Object.assign(log.at(-1), { tree: await tree(page), picture: await shot(page, false), styles: await page.evaluate(() => __front.styles()) }); },
    async tap(on, { first, optional, list } = {}) { if (list) await h.tap(list); const el = typeof on === 'string' ? page.locator(on).filter({ visible: true }).first() : on; if (optional && !await el.count()) return note(`nothing to tap: ${on}`); touch ? await el.tap() : await el.click(); await settle(); await note(`tap ${on}`); },
    async beside() { const { width, height } = page.viewportSize(); touch ? await page.touchscreen.tap(width - 8, height / 2) : await page.mouse.click(width - 8, height / 2); await settle(); await note('a tap beside it'); },
    async key(k) { await page.keyboard.press(k); await settle(); await note(`key ${k}`); }, async focus(on) { await page.locator(on).first().focus(); },
    async scroll(y) { await page.evaluate(v => scrollTo(0, v), y); await note(`scroll ${y}`); },
    async across(on, x) { await page.locator(on).filter({ visible: true }).first().evaluate((f, v) => { f.scrollLeft = v; }, x); await note(`${on} at ${x}`); },
    async address(to) { await page.evaluate(v => { location.hash = v; }, to); await settle(); await note(`#${to}`); }, async way(way) { await page.evaluate(w => history[w](), way); await page.waitForTimeout(150); await settle(); await note(way); },
    async reload() { await page.reload(); await s.settle(); await note('reload'); }, async size(width, height) { await page.setViewportSize({ width, height }); await settle(); await note(`${width} x ${height}`); },
    async paper() { const pdf = await page.pdf({ width: '390px', height: '844px', printBackground: true }); log.push({ what: 'on paper', pdf: sha(pdf.toString('latin1').replace(/\(D:[^)]*\)|\/ID ?\[.*?\]/g, '')) }); }, async system(colorScheme) { await page.emulateMedia({ colorScheme }); await note(`the system is ${colorScheme}`); }, pause: ms => page.waitForTimeout(ms), first: async on => page.locator(on).filter({ visible: true }).first(),
    async comes() { s.failing.on = false; }, async copied() { log.push({ what: 'copied', texts: await page.evaluate(() => window.__copied) }); },
    async moves(what, on) { touch ? await page.locator(on).filter({ visible: true }).first().tap() : await page.click(on); await h.pause(300); log.push({ what, moves: await page.evaluate(() => __front.moves.splice(0).sort()) }); },
  };
  try { await c.go(h); } catch (e) { log.push({ what: `stopped: ${e.message.split('\n').slice(0, 4).join(' ')}` }); }
  log.push({ what: 'errors', errors: s.errors }); await s.close();
  return log;
}
function hold(c, a, b) {
  const bad = a.find(s => s.what.startsWith('stopped')); if (bad) tell(c.name, 'the case itself does not run', bad.what, '');
  for (let i = 0; i < Math.max(a.length, b.length); i++) {
    const x = a[i], y = b[i], where = `${c.name}, step ${i + 1} (${x?.what ?? y?.what})`;
    if (!x || !y || x.what !== y.what) { tell(where, 'step', x?.what, y?.what); break; }
    if (x.picture) picture(where, x.picture, y.picture);
    if (x.tree) lines(where, 'tree', x.tree, y.tree);
    const { picture: p, tree: t, ...m } = x, { picture: q, tree: u, ...n } = y;
    differ(where, m, n);
  }
}
// A case that differs runs a second time: a slow machine is not a difference, and one that is real is there again. What was there one time only is counted.
const cases = (browser, urls, list) => list.map(c => async () => {
  const outer = now_.getStore(), once_ = async () => { const own = { ...outer, found: [] }; await now_.run(own, async () => { const got = await Promise.all(urls.map(u => hand(browser, u, c))); hold(c, ...got); own.steps = got[0].length; }); return own; };
  const one = await once_();
  if (one.found.some(f => !f.known)) { const two = await once_(), again = two.found.filter(f => one.found.some(g => g.where === f.where && g.what === f.what)); outer.unsteady += one.found.length - again.length; outer.found.push(...again); }
  else outer.found.push(...one.found);
  return one.steps;
});
function walk(browser, urls, ids) {
  const parts = 4;
  return Array.from({ length: parts }, (_, k) => async () => {
    const mine = ids.filter((_, i) => i % parts === k);
    if (!mine.length) return 0;
    const both = await Promise.all(urls.map(u => open(browser, u, { size: 'phone', at: 'home' })));
    for (const id of mine) {
      const [a, b] = await Promise.all(both.map(async s => { await s.page.evaluate(h => { location.hash = h; }, id); await s.page.waitForFunction(h => __front.panel()?.id === h, id); await s.settle(); return s.page.evaluate(() => __front.count()); }));
      differ(`address #${id}`, a, b); for (const n of ['pictures', 'links', 'dead']) now_.getStore().total[n] += b[n];
      if (!b.long) tell(`address #${id}`, 'empty', a.long, 0);
    }
    differ('errors, walk', both[0].errors, both[1].errors); await Promise.all(both.map(s => s.close()));
    return mine.length;
  });
}
async function noScript(browser, urls) {
  const got = await Promise.all(urls.map(async u => { const s = await open(browser, u, { size: 'phone', script: false }); const r = { tree: await tree(s.page), picture: await shot(s.page, false), text: (await s.page.locator('body').innerText()).split('\n') }; await s.close(); return r; }));
  lines('no script', 'text', got[0].text, got[1].text); lines('no script', 'tree', got[0].tree, got[1].tree); picture('no script', got[0].picture, got[1].picture);
  return 1;
}

SIZES.mouse = { viewport: { width: 600, height: 900 } };
SIZES.turned = { viewport: { width: 740, height: 360 }, isMobile: true, hasTouch: true };
/** Both sites, all parts or what `only` names. Most of the time is waiting, so the parts run beside each other. */
export function run(browser, urls, { only, folders, meant = KNOWN.meant } = {}) {
  const store = { only, meant, found: [], total: { pictures: 0, links: 0, dead: 0 }, did: [], unsteady: 0 };
  return now_.run(store, async () => {
    const part = async (name, jobs, n) => { const t0 = Date.now(), k = (await pool(jobs, n)).reduce((x, y) => x + y, 0); if (k) store.did.push(`${name}: ${k} in ${((Date.now() - t0) / 1000).toFixed(0)} s`); };
    if (folders) store.did.push(files(...folders));
    const there = [...(await (await fetch(urls[1])).text()).matchAll(/<section class="panel[^"]*" id="([^"]+)"/g)].map(m => m[1]), ids = there.filter(id => !only || `address #${id}` === only || only === 'address');
    // an edition has some of the courses: a case of a page that it lacks is left out, and said
    const list = CASES.filter(c => wants(c.name) && [c.want.at.replace(/-\d+$/, ''), c.needs ?? 'home'].every(id => there.includes(id))), out = CASES.filter(c => wants(c.name)).length - list.length;
    if (out) store.did.push(`${out} cases left out: their page is not in this site`);
    await Promise.all([part('stills', stills(browser, urls), 4), part('steps', cases(browser, urls, list), HANDS), part('addresses', walk(browser, urls, ids), 2), wants('no script') && part('no script', [() => noScript(browser, urls)], 1)]);
    return store;
  });
}
const print = f => console.log(`${f.known ? 'meant' : 'DIFFERENT'}  ${f.where}  ${f.what}\n     old ${String(f.a).slice(0, 220)}\n     new ${String(f.b).slice(0, 220)}`);

if (process.argv[1] && resolve(process.argv[1]) === resolve(new URL(import.meta.url).pathname)) {
  const old = flag('--old') ?? base(), now = args.includes('twice') ? old : flag('--new') ?? join(KIT, 'academy');
  const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
  if (args.includes('plant')) { const { plant } = await import('./plants.mjs'); process.exitCode = await plant({ browser, folder: now, run, print, only: flag('--only') }); }
  else {
    const sites = await Promise.all([old, now].map(f => serve(f))), { found, did, total, unsteady } = await run(browser, sites.map(s => s.url), { only: flag('--only'), folders: [old, now] });
    const new_ = found.filter(f => !f.known);
    new_.slice(0, args.includes('all') ? undefined : 40).forEach(print);
    for (const k of KNOWN.meant) console.log(`meant (${k.used ?? 0} times): ${k.where} ${k.what}: ${k.why}`);
    console.log(did.join('\n'));
    // a line of a whole run that meets nothing: what was meant is not there any more
    const idle = flag('--only') || args.includes('twice') || flag('--old') ? [] : KNOWN.meant.filter(k => !k.used);
    idle.forEach(k => console.log(`NOT THERE  meant, and not seen: ${k.where} ${k.what}`));
    if (total.links) console.log(`${total.pictures} pictures, ${total.links} links, ${total.dead} of them to nowhere`);
    if (unsteady) console.log(`${unsteady} seen one time and not the second`);
    console.log(new_.length ? `${new_.length} differences` : `0 differences${found.length ? ` but ${found.length} that are meant` : ''}`);
    process.exitCode = new_.length || idle.length ? 1 : 0;
    await Promise.all(sites.map(s => s.stop()));
  }
  await browser.close();
}
