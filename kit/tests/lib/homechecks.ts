// The checks of the home, What's new, the topography, the tiles and the area pages (restructure C5, S5): check_home,
// check_harea, hero_contrast, check_new, check_topo, check_tiles, check_area and texts_contrast of verify.py. The
// measuring JavaScript (lib/{home,hero_texts,harea,topo,tiles,area,whats_new,hero_all,pose,swell_lines}.js) moved as it
// was; the comparison with the sources is the same, fault string for fault string. The expected values are read from the
// sources by expected.py (home_values) and come in the routes file.
import type { Page } from '@playwright/test';
import { expect, routes, ready } from './site';
import { js, posed, call, full } from './reading';
import { py, tuples, same } from './nav';
import { png, colours, lum } from './png';

export const H = routes.expect.home;
if (!H) throw new Error('kit/.verify-routes.json holds no home values: write it without --no-home');
export const EX = H.expect;
const HOME_JS = js('home').replace('__SITE__', () => JSON.stringify(H.siteName));
const NEW_JS = js('whats_new').replace('__SITE__', () => JSON.stringify(H.siteName));
const HERO_TEXTS_JS = js('hero_texts'), HAREA_JS = js('harea'), TOPO_JS = js('topo'), TILES_JS = js('tiles'), AREA_JS = js('area');
const HERO_ALL_JS = js('hero_all'), SWELL_LINES_JS = js('swell_lines'), POSE_JS = posed('pose');
export const POSES: number[] = H.poses;
export const PLANNED: string = H.plannedSel;
const SWELL = 'topo-swell';
const MON3 = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
// S-NAV1 step G: the home hero's layer at most 24,148 B; a course home's, an area's and What's new's keep 20 KB
const HOME_TOPO_MAX = 24148;

/** verify.py's viewports, by its names. */
export type View = [string, number, number, boolean];
export const HOME_WIDTHS: View[] = [['phone320', 320, 640, true], ['phone360', 360, 780, true], ['phone430', 430, 932, true]];
export const VIEWPORTS: View[] = [['phone', 390, 844, true], ['tablet', 768, 1024, true], ['desktop', 1280, 800, false]];
export const NEW_VIEWPORTS: View[] = [['tab1024', 1024, 768, false], ['wide1920', 1920, 1080, false]];
/** the two widths of a scoped run, and of the pages outside the full matrix */
export const BASE = ['phone', 'desktop'];

/** Nothing to hold the pages against would pass with nothing measured. */
export function guardExpect(): void {
  expect(Object.keys(EX.courses).length, 'the sources give no course').toBeGreaterThan(0);
  expect(EX.areas.length, 'the sources give no area').toBeGreaterThan(0);
  expect(EX.rows.length, 'the sources give no What\'s new row').toBeGreaterThan(0);
  expect(EX.days.length, 'the sources give no day').toBeGreaterThan(0);
  expect(EX.newest, 'the sources give no newest unit').toBeTruthy();
  if (H.multi) expect(Object.keys(EX.area_pages).length, 'the sources give no area page').toBe(H.areaIds.length);
  expect(H.topoAll.filter((p: string) => p !== 'new' && !EX.courses[p] && !EX.area_pages[p]), 'sampled pages with no expected value').toEqual([]);
}

/** What a full run checks on every page; a scoped run on the home, What's new and its own pages. */
export const scopeOf = (ids: string[]): string[] => ids.filter(id => full || id === 'home' || routes.run.includes(id));

const num = (n: number) => n.toLocaleString('en-US');
/** Python's {x:.1f}: a tie goes to the even digit. */
const fix1 = (x: number) => {
  if (Number.isInteger(x * 4) && !Number.isInteger(x * 2)) { const t = Math.floor(x * 10); return ((t % 2 ? t + 1 : t) / 10).toFixed(1); }
  return x.toFixed(1);
};
const uniq = <T>(l: T[]) => [...new Map(l.map(x => [JSON.stringify(x), x])).values()];
const byValue = (a: any, b: any): number => {
  if (Array.isArray(a)) { for (let i = 0; i < a.length; i++) { const d = byValue(a[i], b[i]); if (d) return d; } return 0; }
  return a < b ? -1 : a > b ? 1 : 0;
};
const sorted = <T>(l: T[]) => [...l].sort(byValue);
const set = (l: string[]) => `{${uniq(l).map(py).join(', ')}}`;

export const theme = (page: Page) => page.evaluate((k) => { localStorage.setItem(k, 'light'); document.documentElement.setAttribute('data-theme', 'light'); }, routes.themeKey);
export const openPlanned = (page: Page, open: boolean) => page.evaluate(([s, o]) => document.querySelectorAll<HTMLDetailsElement>(s as string).forEach(d => d.open = o as boolean), [PLANNED, open]);
export async function hashTo(page: Page, id: string): Promise<void> {
  await page.evaluate((h) => { location.hash = h; }, id);
  await ready(page);
}
/** Every contour drawing paused at the point p of its swell; the area words at ta ms of their cycle. */
export async function pose(page: Page, p: number, ta: number | null = null): Promise<void> {
  await call(page, POSE_JS, [p, ta, H.btime]); await page.waitForTimeout(80);
}
export const play = (page: Page) => page.evaluate(() => document.getAnimations().forEach(a => a.play()));

// ---- the hero's texts against the pixels under them --------------------------------------------------------------

/** The pixels under each text's box. verify.py shot the whole screen (or the whole hero) and cropped each box; this shoots
 * only the rectangle that holds every box, so there is less to encode and decode. The crop is the same: its edges are
 * truncated to device pixels, and a pixel outside the screen is black. page: the height of a full-page shot; else the screen. */
async function textShot(page: Page, items: { x: number; y: number; w: number; h: number }[], pageHeight?: number) {
  const [vw, vh, k]: number[] = await page.evaluate(() => [innerWidth, innerHeight, devicePixelRatio]);
  const x = Math.max(0, Math.floor(Math.min(...items.map(i => i.x)))), y = Math.max(0, Math.floor(Math.min(...items.map(i => i.y))));
  const width = Math.min(vw, Math.ceil(Math.max(...items.map(i => i.x + i.w)))) - x, height = Math.min(pageHeight ?? vh, Math.ceil(Math.max(...items.map(i => i.y + i.h)))) - y;
  const img = png(await page.screenshot({ fullPage: pageHeight !== undefined, clip: { x, y, width, height } }));
  expect(img.width, 'the shot is not at the device scale').toBe(width * k);
  return { box: (it: { x: number; y: number; w: number; h: number }) =>
    colours(img, Math.trunc(it.x * k) - x * k, Math.trunc(it.y * k) - y * k, Math.trunc((it.x + it.w) * k) - x * k, Math.trunc((it.y + it.h) * k) - y * k) };
}

async function heroContrast(page: Page, label: string, fails: string[], motion: boolean): Promise<void> {
  if (!motion) return heroOnce(page, label, fails);
  const names: string[] = await page.evaluate(() => [...document.querySelectorAll('#home .harea-w')].map(w => w.textContent!));
  expect(names.length, `home ${label}: no area word to measure`).toBeGreaterThan(0);
  for (const p of POSES) for (const [k, nm] of names.entries()) {
    await pose(page, p, k * 3000 + 1500);
    await heroOnce(page, `${label} (pose ${p} of the sweep, ${nm} shown)`, fails, k);
  }
  await play(page);
}

async function heroOnce(page: Page, label: string, fails: string[], only: number | null = null): Promise<void> {
  await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(60);
  let items: any[] = await call(page, HERO_TEXTS_JS);
  if (only !== null) {   // the cycling words: only the one shown at this moment
    const ws = items.filter(i => i.what.startsWith('harea-w'));
    items = [...items.filter(i => !i.what.startsWith('harea-w')), ...ws.slice(only, only + 1)];
  }
  expect(items.length, `home ${label}: no hero text to measure`).toBeGreaterThan(0);
  await page.evaluate(() => { const s = document.createElement('style'); s.id = 'p92hide'; s.textContent = '#home .hcopy, #home .hcopy * {color: transparent !important; border-color: transparent !important; transition: none !important}'; document.head.appendChild(s); });
  await page.waitForTimeout(60);
  const img = await textShot(page, items);
  await page.evaluate(() => document.getElementById('p92hide')!.remove());
  let worst: [number, string] = [99, ''];
  const each: string[] = [];
  for (const it of items) {
    const lf = lum((it.color.match(/[\d.]+/g) || []).slice(0, 3).map(Number));
    let lo = 99;
    for (const c of img.box(it)) {
      const lb = lum(c);
      lo = Math.min(lo, (Math.max(lf, lb) + .05) / (Math.min(lf, lb) + .05));
    }
    const need = it.large ? 3 : 4.5;
    if (lo < worst[0]) worst = [Math.round(lo * 100) / 100, it.what];
    each.push(`${it.what.includes('"') ? it.what.split('"')[1] : it.what} ${lo.toFixed(2)}/${need}`);
    if (lo < need - .005) fails.push(`home ${label}: ${it.what} reaches ${lo.toFixed(2)}:1 over the contours under it (needs ${need}:1)`);
  }
  console.log(`home ${label} (${await page.evaluate(() => innerWidth)} px): hero texts over the contours, ${items.length} measured pixel by pixel, lowest ${worst[0]}:1 (${worst[1]}); each (lowest/needed): ` + each.join('; '));
}

/** A hero's texts as texts_contrast of verify.py: every text made transparent, the hero shot. */
export async function textsContrast(page: Page, pid: string, label: string, fails: string[], tag = ''): Promise<number> {
  await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(40);
  const items: any[] = await call(page, HERO_ALL_JS, pid);
  expect(items.length, `${pid} ${label}${tag}: no hero text to measure`).toBeGreaterThan(0);
  await page.evaluate((p) => { const s = document.createElement('style'); s.id = 'p93hide'; s.textContent = '#' + p + ' > header.hero *:not(.topo):not(.topo *) {color: transparent !important; text-decoration-color: transparent !important; transition: none !important}'; document.head.appendChild(s); }, pid);
  await page.waitForTimeout(50);
  const hb: number = await page.evaluate((p) => Math.ceil(document.querySelector('#' + p + ' > header.hero')!.getBoundingClientRect().bottom + scrollY), pid);
  const img = await textShot(page, items, hb);   // past the screen's foot on a short phone
  await page.evaluate(() => document.getElementById('p93hide')!.remove());
  let worst: [number, string] = [99, ''];
  for (const it of items) {
    const nums: number[] = (it.color.match(/[\d.]+/g) || []).map(Number);
    const fg = it.color.startsWith('color(') ? nums.slice(0, 3).map(v => v * 255) : nums.slice(0, 3);   // a color-mix() computes as color(srgb r g b), 0 to 1
    const a = it.op * (nums.length > 3 ? nums[3] : 1);
    let lo = 99;
    for (const c of img.box(it)) {
      const col = [0, 1, 2].map(i => fg[i] * a + c[i] * (1 - a));
      const l1 = lum(col), l2 = lum(c);
      lo = Math.min(lo, (Math.max(l1, l2) + .05) / (Math.min(l1, l2) + .05));
    }
    const need = it.large ? 3 : 4.5;
    if (lo < worst[0]) worst = [Math.round(lo * 100) / 100, it.what];
    if (lo < need - .005) fails.push(`${pid} ${label}${tag}: ${it.what} reaches ${lo.toFixed(2)}:1 over the contours under it (needs ${need}:1)`);
  }
  console.log(`${pid} ${label}${tag} (${await page.evaluate(() => innerWidth)} px): hero texts over the contours, ${items.length} measured pixel by pixel, lowest ${worst[0]}:1 (${worst[1]})`);
  return worst[0];
}

// ---- the area line -----------------------------------------------------------------------------------------------

// S-NAV2 step A: the area line's cycle, read from the running animations (the reasons: lib/harea.js's caller in git
// history, verify.py check_harea); ms: the sampling step, a word's share of the cycle, the cross-fade
const HAREA_STEP = 50, HAREA_WORD = 3000, HAREA_CROSS = 360, HAREA_PROBES = [3, 4, 8];

export async function checkHarea(page: Page, label: string, fails: string[]): Promise<void> {
  await hashTo(page, 'home'); await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(60);
  const rows: string[] = [];
  for (const probe of [null, ...HAREA_PROBES]) {
    const r: any = await call(page, HAREA_JS, [probe, HAREA_STEP, HAREA_WORD, HAREA_CROSS]);
    const tag = `home ${label}: the area line` + (probe ? ` (probe of ${probe} words)` : ` (${py(r.n)} areas)`);
    fails.push(...r.bad.map((b: string) => `${tag}: ${b}`));
    if (r.samples === undefined) continue;
    const n = r.n;
    if (r.multi.length) fails.push(`${tag}: two or more words above opacity .5 at ${r.multi.length} sampled times, the first ${py(r.multi.slice(0, 2))}`);
    if (r.zero) fails.push(`${tag}: no word shown at ${r.zero} sampled times`);
    if (r.three.length) fails.push(`${tag}: three or more words drawn at once at ${r.three.length} sampled times, the first ${py(r.three.slice(0, 2))}`);
    if (r.overlapMax > HAREA_CROSS + HAREA_STEP) fails.push(`${tag}: two words drawn together for ${r.overlapMax} ms, over the ${HAREA_CROSS} ms cross-fade`);
    if (r.shown.some((x: number) => Math.abs(x - HAREA_WORD) > 2 * HAREA_STEP)) fails.push(`${tag}: the words are shown ${py(r.shown)} ms in a cycle, expected ${HAREA_WORD} each`);
    const want = r.order.map((_: number, k: number) => (k + (r.order.length ? r.order[0] : 0)) % n);
    if (!same(r.order, want) || r.order.length < n) fails.push(`${tag}: the words show in the order ${py(r.order)}, expected each in turn`);
    if (r.moved.length) fails.push(`${tag}: a fully shown word is not at rest at ${r.moved.length} sampled times, the first ${py(r.moved.slice(0, 2))}`);
    rows.push(`${n} words: ${r.samples} samples, shown ${py(sorted(uniq(r.shown as number[])))} ms each, overlap at most ${r.overlapMax} ms`);
  }
  console.log(`home ${label}: the area line cycles one word at a time (step ${HAREA_STEP} ms, cross-fade ${HAREA_CROSS} ms): ` + rows.join('; '));
}

// ---- the home ----------------------------------------------------------------------------------------------------

export async function checkHome(page: Page, label: string, fails: string[], motion = false): Promise<any> {
  await hashTo(page, 'home'); await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(160);
  // a theme switched by the test fades the tiles' colours: read the page once they are done
  await page.waitForFunction(() => !document.getAnimations().some(a => typeof CSSTransition !== 'undefined' && a instanceof CSSTransition && a.playState === 'running'), undefined, { timeout: 5000 });
  const omit: string[] = routes.omit;
  const r: any = await call(page, HOME_JS, [EX.areas.map((a: any) => a.color), {
    planned: !omit.includes('planned'), site: ['backlog', 'coming', 'figures', 'changelog'].some(k => !omit.includes(k)),
    tracks: Object.fromEntries(H.themes.map((t: any) => [t.id, { extra: t.extra, plan: t.planned.length ? (t.anchor ?? 'planned-' + t.id) : null }])), areas: H.multi }]);
  fails.push(...r.bad.map((b: string) => `home ${label}: ${b}`));
  const names: string[] = EX.areas.map((a: any) => a.name), words: any[] = r.words ?? [], tones = r.tones ?? null;
  if (!same(words.map(x => x[0]), names)) fails.push(`home ${label}: the area line reads ${py(words.map(x => x[0]))}, THEMES gives ${py(names)}`);
  if (!same(words.map(x => x[1]), tones)) fails.push(`home ${label}: the area words are coloured ${py(words.map(x => x[1]))}, their tones are ${py(tones)}`);
  if (r.static !== names.join('\u00a0· ')) fails.push(`home ${label}: the static line reads ${py(r.static)}`);
  if (!same(r.staticTones ?? null, tones)) fails.push(`home ${label}: the static line's words are coloured ${py(r.staticTones)}, not their tones`);
  if (!same(r.staticSr ?? null, Array.from({ length: names.length - 1 }, () => [1, ',']))) fails.push(`home ${label}: the static line's dots are not aria-hidden with a comma for a screen reader: ${py(r.staticSr)}`);
  if ((r.staticAria ?? null) !== null) fails.push(`home ${label}: the static line is hidden from a screen reader (${py(r.staticAria)})`);
  if (motion && (!r.lineShown || r.staticShown)) fails.push(`home ${label}: with motion allowed the cycling line shows ${py(r.lineShown)} and the static line ${py(r.staticShown)}, expected the cycling line only`);
  if (!motion && (r.lineShown || !r.staticShown)) fails.push(`home ${label}: under reduced motion the cycling line shows ${py(r.lineShown)} and the static line ${py(r.staticShown)}, expected the static line only`);
  if ((r.lede ?? null) !== H.lede) fails.push(`home ${label}: the lede reads ${py(r.lede)}`);
  const nw = EX.newest;
  const wantLink = nw ? `What's new · ${nw.code} · ${+nw.date.slice(8)} ${MON3[+nw.date.slice(5, 7) - 1]}` : null;
  if (r.link && r.link[0] !== wantLink) fails.push(`home ${label}: the What's new link reads ${py(r.link[0])}, expected ${py(wantLink)}`);
  if ((r.topoBytes || 0) > HOME_TOPO_MAX) fails.push(`home ${label}: the hero's contour SVG is ${r.topoBytes} bytes, over ${num(HOME_TOPO_MAX)}`);
  for (const [name, rs] of (r.layouts ?? []) as [string, any[]][]) {
    const got = rs.map(x => [x[0], x[1]]), want = EX.areas.map((a: any) => [a.name, a.words || null]);
    if (!same(got, want)) fails.push(`home ${label}: the ${name} contours give the rises ${tuples(got)}, the sources give ${tuples(want)}`);
    const rings = rs.filter(x => x[1]).map(x => x[2]);
    const byw = sorted(rs.filter(x => x[1]).map(x => [x[1], x[2]])).map(x => x[1]);
    for (const [l, w, k, , z] of rs)   // P92 check: every rise reads as a rise, its own top rings closed, not only a stretch of another's
      if (w && z < Math.min(2, k)) fails.push(`home ${label}: the ${name} rise ${l} closes ${z} ring(s) of its own, under ${Math.min(2, k)}`);
    if (!same(byw, sorted(byw))) fails.push(`home ${label}: the ${name} rises stand ${py(rings)} levels high, not in the order of their words`);
    if (!same(rs.map(x => x[3]), tones)) fails.push(`home ${label}: the ${name} rises are drawn in ${py(rs.map(x => x[3]))}, not their areas' tones`);
  }
  const got = new Map<string, any>((r.cards ?? []).map((c: any) => [c.home, c]));
  // S-NAV1 step B: with area pages the home's tiles are the areas, each its courses as rises, each the link to its area page
  const tilesWant: Record<string, any> = H.multi ? Object.fromEntries(Object.entries<any>(EX.area_pages).map(([a, e]) => [a, { short: e.name, units: e.rises }])) : EX.courses;
  expect(Object.keys(tilesWant).length, 'the sources give no tile').toBeGreaterThan(0);
  if (!same([...got.keys()], Object.keys(tilesWant))) fails.push(`home ${label}: the tiles are ${py([...got.keys()])}, the sources give ${py(Object.keys(tilesWant))}`);
  for (const [home, e] of Object.entries(tilesWant)) {
    const c = got.get(home);
    if (!c) continue;
    const wantR = e.units.filter((u: any) => u[1]).map((u: any) => [u[0], u[1]]);
    if (!same(c.rises || [], wantR)) fails.push(`home ${label}: ${e.short}'s patch has the rises ${py(c.rises)}, the sources give its written units ${tuples(wantR)}`);
    const flat = e.units.filter((u: any) => !u[1]).map((u: any) => u[0]);
    if (!same(c.plan || [], flat)) fails.push(`home ${label}: ${e.short}'s patch marks ${py(c.plan)} planned, the sources ${py(flat)}`);
    if (c.aria !== 'true') fails.push(`home ${label}: ${e.short}'s patch is not aria-hidden`);
    const byw = sorted((c.rings || []) as any[]).map((x: any) => x[1]);
    if (!same(byw, sorted(byw))) fails.push(`home ${label}: ${e.short}'s patch rises stand ${py((c.rings || []).map((x: any) => x[1]))} levels high, not in the order of their words`);
    if (c.href !== '#' + home) fails.push(`home ${label}: ${e.short}'s tile links to ${c.href}`);
  }
  const wantRows = EX.rows.slice(0, 6).map((x: any) => [x.kind, x.pid]);
  if (!same(r.rows ?? null, wantRows)) fails.push(`home ${label}: New since lists ${py(r.rows)}, What's new leads with ${py(wantRows)}`);
  const old6 = EX.rows.length ? EX.rows.slice(0, 6).at(-1) : null;   // S-DEC4: the oldest of the (at most) six rows, as build.py's RECENT[-1]
  if (old6 && r.since !== `New since ${+old6.date.slice(8)} ${MON3[+old6.date.slice(5, 7) - 1]}`)
    fails.push(`home ${label}: New since's heading reads ${py(r.since)}, its oldest row is ${old6.date}`);
  const wantSite = [['#backlog', 'backlog'], ['#coming', 'coming'], ['#viz-examples', 'figures'], ['#changelog', 'changelog']].filter(([, k]) => !omit.includes(k)).map(x => x[0]);   // S-NEXT1: Coming next beside the Backlog
  if (!same(r.site ?? null, wantSite)) fails.push(`home ${label}: the site links above New since are ${py(r.site)}, expected ${py(wantSite)}`);
  const an: any[] = r.anims ?? [];
  if (motion) {
    const wide = an.filter(a => a[1].some((p: string) => p !== 'transform' && p !== 'opacity'));
    if (wide.length) fails.push(`home ${label}: an animation runs on more than transform and opacity: ${py(wide)}`);
    // S-NAV1 step D: every line of the shown contour layout and of every tile's patch swells, and besides them only the area words
    const sw = an.filter(a => a[4] === SWELL), other = an.filter(a => a[4] !== SWELL);
    const nlines: number = await call(page, SWELL_LINES_JS, '#home');
    // S-NAV2 step A: two animations a word, harea (opacity) and harea-y (transform)
    if (!same(sorted(uniq(other.map(a => a[0].trim().split(/\s+/)[0]))), ['harea-w']) || !same(sorted(other.map(a => a[4])), sorted(names.flatMap(() => ['harea', 'harea-y']))) || sw.length !== nlines || sw.some(a => a[0] !== 'path'))
      fails.push(`home ${label}: with motion allowed the animations are ${other.length} others (${tuples(sorted(uniq(other.map(a => [a[0], a[4]]))).slice(0, 4))}) and ${sw.length} swells on ${py(sorted(uniq(sw.map(a => a[0]))))}, expected harea and harea-y on each of the ${names.length} area words and one swell on each of the ${nlines} lines of the shown contour layout and every tile's patch (S-NAV1 step D)`);
  } else if (an.length) fails.push(`home ${label}: under reduced motion ${an.length} animations run: ${py(an.slice(0, 3))}`);
  console.log(`home ${label}: hero ${py(r.heroH)} (px, screen, %), copy ${py(r.copy)}; area line ${py(words.map(x => x[0]))}, shown ${py(r.lineShown)}, static shown ${py(r.staticShown)}; `
    + `link ${py(r.link && r.link.slice(0, 4))}; contours ${py(r.topoBytes)} B, layout ${py(r.layout)}; tiles ${(r.cards ?? []).length}; first area at ${py(r.first)} px; New since ${(r.rows || []).length} rows; animations ${an.length}; page ${py(r.scroll)}`);
  await heroContrast(page, label, fails, motion);
  return r;
}

// ---- topography, tiles, area pages -------------------------------------------------------------------------------

const newInterval = (top: number) => top >= 10 * H.interval ? H.interval : Math.max(1, Math.floor(Math.trunc(top) / 10));
let newSaid = false;

/** One page's topography against the sources (check_topo of verify.py, P93). Returns the layer's info. */
export async function checkTopo(page: Page, pid: string, label: string, fails: string[], motion = false, phase = true): Promise<any> {
  const r: any = await call(page, TOPO_JS, pid);
  const w: number = await page.evaluate(() => innerWidth);
  const desk = w >= 900;   // S-NAV2 step D: every hero's contours the wide layout from 900 px
  const h = r.hero;
  let want: any[] | null = null;
  if (pid === 'new') want = EX.days.map((d: any) => [d[0], d[1]]);
  else if (EX.courses[pid]) want = EX.courses[pid].units.map((u: any) => [u[0], u[1]]);
  else if (EX.area_pages?.[pid] && EX.area_pages[pid].rises.some((x: any) => x[1])) want = EX.area_pages[pid].rises;   // S-NAV1 step B: an area page, one rise per course of the track
  if (want !== null) {
    if (!h) fails.push(`${pid} ${label}: no topography behind the hero`);
    else {
      if (h.aria !== 'true') fails.push(`${pid} ${label}: the hero's layer is not aria-hidden`);
      if (h.text) fails.push(`${pid} ${label}: the hero's layer holds text`);
      if (h.bytes > 20 * 1024) fails.push(`${pid} ${label}: the hero's layer is ${h.bytes} bytes, over 20 KB`);
      if (!same(h.shown, desk ? ['wide'] : ['tall'])) fails.push(`${pid} ${label}: the layout shown is ${py(h.shown)}, expected ${desk ? 'wide' : 'tall'}`);
      for (const [name, rs] of h.layouts as [string, any[]][]) {
        const got = rs.map(x => [x[0], x[1]]);
        if (!same(got, want)) fails.push(`${pid} ${label}: the ${name} layout gives the rises ${tuples(got.slice(0, 4))}..., the sources ${tuples(want.slice(0, 4))}...`);
        for (const [l, wd, k, , z] of rs) if (wd && z < Math.min(2, k)) fails.push(`${pid} ${label}: the ${name} rise ${l} closes ${z} ring(s) of its own, under ${Math.min(2, k)}`);
        const strokes: string[] = rs.map(x => x[3]);
        const wantT: string[] | null = pid === 'new' ? EX.day_tones : null;
        if (pid !== 'new' && uniq(strokes).length !== 1) fails.push(`${pid} ${label}: the ${name} rises are drawn in ${set(strokes)}, not the course's one tone`);
        if (pid === 'new' && strokes.length === wantT!.length) {
          const computed: string[] = await page.evaluate((cs) => cs.map(c => { const e = document.createElement('i'); e.style.color = c; document.body.appendChild(e); const v = getComputedStyle(e).color; e.remove(); return v; }), wantT!);
          if (computed.some((c, i) => c !== strokes[i])) fails.push(`${pid} ${label}: the days are drawn in ${py(strokes)}, not each in the tone of the course that filed the most words that day (${py(wantT)})`);
        }
        if (pid === 'new') {
          const top = rs.reduce((m, x) => (x[1] || 0) > (m[1] || 0) ? x : m);
          let iv: number | null = newInterval(top[1] || 0);
          if ((top[1] || 0) >= 10 && !(top[2] >= 10 && top[2] <= 25)) fails.push(`${pid} ${label}: its largest day (${top[0]}) stands ${py(top[2])} levels, not 10 to 25`);   // P93's 10 to 25 levels; P-DEC15: every edition, at its own scale
          if ((top[1] || 0) >= 10 * H.interval) iv = null;   // P-HK2: the interval is derived from a byte budget (build.py new_fit), between NEW_INTERVAL and a tenth of the largest day
          if (iv === null) {
            if (top[2] > Math.floor((top[1] || 0) / H.interval)) fails.push(`${pid} ${label}: its largest day stands ${py(top[2])} levels, more than NEW_INTERVAL allows`);
          } else if (top[2] !== Math.floor((top[1] || 0) / iv)) fails.push(`${pid} ${label}: its largest day (${top[0]}, ${py(top[1])} words) stands ${py(top[2])} levels, not ${Math.floor((top[1] || 0) / iv)} (a level every ${num(iv)} words, build.py new_interval)`);
          if (iv !== null && iv !== H.interval && !newSaid) {
            newSaid = true;
            console.log(`What's new: edition ${routes.edition}'s largest day (${top[0]}, ${num(top[1] || 0)} words) is under ${num(10 * H.interval)} words, so it is drawn at its own scale, a level every ${num(iv)} words (build.py new_interval, not NEW_INTERVAL's ${num(H.interval)}), ${Math.floor((top[1] || 0) / iv)} levels`);
          }
        }
      }
      const c = h.cover || {};
      if (c.bad?.length) fails.push(`${pid} ${label}: the frame's corners ${py(c.bad)} fall outside the layout ${py(c.size)}: an edge of the drawing shows`);
      if (h.outside?.length && w >= 390) fails.push(`${pid} ${label}: the rises ${py(h.outside)} have rings outside the frame or in its fade`);
      else if (h.outside?.length && !motion) console.log(`${pid} ${label}: below 390 px the rises ${py(h.outside)} reach past the narrower window (the row sets 390 px)`);
    }
  }
  for (const [k, pt] of (r.patches as any[]).entries()) {
    if (pt.aria !== 'true' || pt.text) fails.push(`${pid} ${label}: patch ${k + 1} is not aria-hidden or holds text`);
    if (pt.lines?.length && Math.min(...pt.lines) < -.5) fails.push(`${pid} ${label}: patch ${k + 1}'s lines leave its frame by ${py(pt.lines.filter((x: number) => x < 0).map((x: number) => -x))} px`);
    if (pt.ratio && Math.abs(pt.ratio - 4) > .05) fails.push(`${pid} ${label}: patch ${k + 1} is ${pt.ratio}:1, not 4:1`);
  }
  const an: any[] = r.anims;
  if (motion) {
    const odd = an.filter(a => a[1].some((x: string) => x !== 'transform' && x !== 'opacity'));
    if (odd.length) fails.push(`${pid} ${label}: an animation runs on more than transform and opacity: ${py(odd.slice(0, 3))}`);
    const nt = (h ? 1 : 0) + r.allPatches;
    const sw = an.filter(a => a[3] === SWELL);   // S-NAV1 step D: one swell on each line of each drawing, nothing else moving there
    if (sw.length !== r.lines || sw.some(a => a[0] !== 'path')) fails.push(`${pid} ${label}: ${sw.length} lines swell, the page's ${nt} contour drawings have ${r.lines} lines`);
    const others = an.filter(a => ![SWELL, 'harea', 'harea-y'].includes(a[3]));
    if (others.length) fails.push(`${pid} ${label}: other animations run: ${py(others.slice(0, 3))}`);
    // each drawing at its own point of the cycle: the phases build.py gives (--ph), at least 0.9 / n apart
    const phs = [h ? h : null, ...r.patches].filter(x => x && x.ph).map(x => parseFloat(x.ph)).sort((a, b) => a - b);
    const close = phs.slice(1).map((b, i) => [phs[i], b]).filter(([a, b]) => b - a < .9 / Math.max(nt, 1));
    if (phase && (close.length || phs.length < r.patches.length + (h ? 1 : 0))) fails.push(`${pid} ${label}: drawings share or lack a phase (${tuples(close.slice(0, 3))}; ${phs.length} phases)`);
  } else if (an.length) fails.push(`${pid} ${label}: under reduced motion ${an.length} animations run: ${py(an.slice(0, 2))}`);
  if (want === null && pid !== 'home' && !H.areaIds.includes(pid) && r.anyTopo) fails.push(`${pid} ${label}: a topography on a page that has none`);
  return r;
}

/** Every tile of a page against the sources (check_tiles of verify.py, P93). */
export async function checkTiles(page: Page, pid: string, label: string, fails: string[]): Promise<any> {
  const r: any = await call(page, TILES_JS, pid);
  const w: number = await page.evaluate(() => innerWidth);
  fails.push(...r.bad.map((b: string) => `${pid} ${label}: ${b}`));
  if (r.scroll[0] > r.scroll[1]) fails.push(`${pid} ${label}: the page scrolls sideways ${py(r.scroll)}`);
  const ts: any[] = r.tiles;
  if (uniq(ts.map(t => t.cls)).length > 1) fails.push(`${pid} ${label}: the tiles are not one style: ${py(sorted(uniq(ts.map(t => t.cls))))}`);
  for (const t of ts) {
    const nm = t.name;
    const basis = 'div.ctop span.ctitle p' + (t.kind === 'ghost' ? '' : ' div.cstats') + ' div.topo.topo-patch' + (['disc', 'ghost'].includes(t.kind) ? ' svg.chev' : '');
    if (t.kids !== basis) fails.push(`${pid} ${label}: ${nm}: the tile holds ${t.kids}, expected ${basis}`);
    if (t.chip.length !== 2) fails.push(`${pid} ${label}: ${nm}: its chip has ${t.chip.length} parts`);
    if (t.kind !== 'ghost' && !t.pill) fails.push(`${pid} ${label}: ${nm}: no status pill`);
    if (t.kind !== 'ghost' && t.stats.length !== 3) fails.push(`${pid} ${label}: ${nm}: ${t.stats.length} stats, expected 3`);
    if (!t.open && t.lines > 2) fails.push(`${pid} ${label}: ${nm}: its line runs to ${t.lines} lines`);
    if (t.open && t.clipped) fails.push(`${pid} ${label}: ${nm}: opened, its line is still cut short`);
    if (t.aria !== 'true') fails.push(`${pid} ${label}: ${nm}: its patch is not aria-hidden`);
    if (!t.pin || Math.abs(t.pw / Math.max(t.ph, 1) - 4) > .06) fails.push(`${pid} ${label}: ${nm}: its patch is ${t.pw} x ${t.ph}, not 4:1 inside the tile`);
    if (t.sw) fails.push(`${pid} ${label}: ${nm}: the tile scrolls sideways`);
    if (t.unseen?.length) fails.push(`${pid} ${label}: ${nm}: the written parts ${py(t.unseen)} draw no ring of their own (P93 check: a part under one level takes a spot ring)`);
    if ((t.kind === 'ghost') !== t.mods.includes('ghost')) fails.push(`${pid} ${label}: ${nm}: a ghost tile without the ghost class, or the reverse`);
  }
  const want = await page.evaluate(() => { const s = getComputedStyle(document.body); return document.body.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight); }) >= 960 ? 3 : 2;   // S-NAV2 step C
  for (const [cols, , lone, half] of r.grids) {
    if (w < 768 && cols !== 1) fails.push(`${pid} ${label}: a tile grid in ${cols} columns below 768 px`);
    if (w >= 768 && cols !== want) fails.push(`${pid} ${label}: a tile grid in ${cols} column(s) from 768 px, expected ${want}`);
    if (w >= 768 && lone !== null && Math.abs(lone - half) > 2) fails.push(`${pid} ${label}: a lone tile ${lone} px wide, half the grid is ${half}`);
  }
  const e = EX.courses[pid];
  if (e) {
    const units = ts.filter(t => ['disc', 'link', 'other'].includes(t.kind));
    if (units.length !== e.tiles.length) fails.push(`${pid} ${label}: ${units.length} unit tiles, the sources give ${e.tiles.length} units`);
    for (let i = 0; i < Math.min(units.length, e.tiles.length); i++) {
      const t = units[i], [code, parts] = e.tiles[i];
      let wantR: any[], wantP: string[];
      if (e.family === 'history') {
        wantR = parts.filter((p: any) => p[1]).map((p: any) => [p[0], p[1]]);
        wantP = parts.filter((p: any) => p[1] === null).map((p: any) => p[0]);
        if (t.kind !== 'disc') fails.push(`${pid} ${label}: ${code}: a history unit tile that is not a disclosure`);
        if (t.rows !== parts.length) fails.push(`${pid} ${label}: ${code}: ${py(t.rows)} module rows, ${parts.length} modules`);
        if (!same(t.stats.map((x: any) => x[0]), [String(wantR.length), String(parts.length), fix1(wantR.reduce((s, x) => s + x[1], 0) / 250 / 60)])) fails.push(`${pid} ${label}: ${code}: its stats read ${py(t.stats)}`);
      } else {
        wantR = (parts || []).map((wd: number, j: number) => [`${code} §${j + 1}`, wd]);
        wantP = parts?.length ? [] : [code];
        const href = '#' + (parts?.length ? e.pages[code] : e.briefs[code]);
        if (t.kind !== 'link' || t.href !== href) fails.push(`${pid} ${label}: ${code}: the tile links to ${t.href ?? 'None'}, expected ${href}`);
        const ww = (parts || []).reduce((s: number, x: number) => s + x, 0);
        if (!same(t.stats.map((x: any) => x[0]), [String((parts || []).length), num(ww), fix1(ww / 250 / 60)])) fails.push(`${pid} ${label}: ${code}: its stats read ${py(t.stats)}`);
      }
      if (!same(t.rises || [], wantR)) fails.push(`${pid} ${label}: ${code}: its patch gives ${py(t.rises)}, the sources ${tuples(wantR)}`);
      if (t.mods.includes('pending') !== !wantR.length) fails.push(`${pid} ${label}: ${code}: marked pending ${py(t.mods.includes('pending'))}, but ${wantR.length} of its parts are written`);
      if (!same(t.plan || [], wantP)) fails.push(`${pid} ${label}: ${code}: its patch marks ${py(t.plan)} planned, the sources ${py(wantP)}`);
    }
  }
  if (pid === 'home' || H.areaIds.includes(pid)) {   // S-NAV1 step B: each area page holds its track's planned courses and the home none
    const gh = ts.filter(t => t.kind === 'ghost');
    let plans: string[] = H.themes.filter((t: any) => pid === 'home' || pid === 'track-' + t.id).flatMap((t: any) => t.planned);
    if ((H.multi && pid === 'home') || routes.omit.includes('planned')) plans = [];
    const names = gh.map(t => t.name);
    if ((gh.length || H.areaIds.includes(pid)) && !same(names, plans)) fails.push(`${pid} ${label}: the ghost tiles are ${py(names)}, courses.py plans ${py(plans)}`);
    for (const t of gh) if (t.stats.length || t.rises?.length || (t.plan || []).length !== 1) fails.push(`home ${label}: the ghost ${t.name} shows stats ${py(t.stats)} or rises, or not one dashed ring (${py(t.plan)})`);
  }
  return r;
}

/** An area page against catalog.toml and the sources, and the home's tile for it (check_area of verify.py). */
export async function checkArea(page: Page, pid: string, label: string, fails: string[]): Promise<any> {
  await hashTo(page, pid); await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(80);
  const e = EX.area_pages[pid], t = H.themes.find((x: any) => 'track-' + x.id === pid);
  const r: any = await call(page, AREA_JS, pid);
  fails.push(...r.bad.map((b: string) => `${pid} ${label}: ${b}`));
  if (!same(r.crumbs ?? null, [[H.siteName, '#home'], [e.name, null]])) fails.push(`${pid} ${label}: the breadcrumbs are ${py(r.crumbs)}, expected ${H.siteName} › ${e.name}`);
  if (r.eyebrow !== 'AREA' || r.h1 !== e.name || r.lede !== e.lede) fails.push(`${pid} ${label}: the hero reads ${py(r.eyebrow)}, ${py(r.h1)}, ${py((r.lede || '').slice(0, 40))}; expected AREA, its name and its lede`);
  if (r.kids !== 'header.hero.has-topo section.track') fails.push(`${pid} ${label}: the page holds ${r.kids ?? 'None'}, expected the hero and the track's band`);
  const tiles: any[] = r.tiles ?? [], got = tiles.map(x => x[0]);
  if (!same(got, e.courses.map((c: string) => '#' + c)) || tiles.some(x => x[0] !== '#' + x[1])) fails.push(`${pid} ${label}: the course tiles link to ${py(got)}, the sources give ${py(e.courses)}`);
  if (t.extra && !r.extra) fails.push(`${pid} ${label}: lost its own copy (${t.extra})`);
  const wantPlan = t.planned.length && !routes.omit.includes('planned') ? [t.anchor ?? 'planned-' + t.id] : [];
  if (!same(r.plan ?? null, wantPlan)) fails.push(`${pid} ${label}: its folded planned lists are ${py(r.plan)}, expected ${py(wantPlan)}`);
  const sums = [String(tiles.length), String(tiles.reduce((s, x) => s + parseInt(x[2][0], 10), 0)), String(tiles.reduce((s, x) => s + parseInt(x[2][1], 10), 0))];
  if (!same(r.homeTile ?? null, sums)) fails.push(`${pid} ${label}: the home's tile counts ${py(r.homeTile)}, its band holds ${py(sums)} (courses, units written, in all)`);
  if (!same((r.stats?.length ? r.stats : [null]).slice(0, 2), sums.slice(0, 2))) fails.push(`${pid} ${label}: the hero's stats read ${py(r.stats)}, its band holds ${py(sums.slice(0, 2))} (courses, units written)`);
  console.log(`${pid} ${label}: crumbs ${(r.crumbs || []).map((x: any) => x[0]).join(' › ')}; ${got.length} course tiles; copy ${py(r.extra)}; planned ${py(r.plan)}; home tile ${py(r.homeTile)}; stats ${py(r.stats)}`);
  return r;
}

/** What's new against the sources' rows (check_new of verify.py, P91). */
export async function checkNew(page: Page, label: string, fails: string[]): Promise<void> {
  await hashTo(page, 'new'); await page.waitForTimeout(80);
  const r: any = await call(page, NEW_JS);
  fails.push(...r.bad.map((b: string) => `what's new ${label}: ${b}`));
  const got = r.rows.map((x: any[]) => [x[0], x[1]]), want = EX.rows.map((x: any) => [x.kind, x.pid]);
  if (uniq(got).length !== got.length) fails.push(`what's new ${label}: a row appears twice`);
  if (!same(got, want)) fails.push(`what's new ${label}: ${got.length} rows, first ${tuples(got.slice(0, 4))}; the sources give ${want.length}, first ${tuples(want.slice(0, 4))}`);
  const approx = (kind: string) => new Set(EX.rows.filter((x: any) => x.approx && x.kind === kind).map((x: any) => x.pid));
  const ap = approx('unit'), apc = approx('course');
  for (const [k, t, , da, mark, hr] of r.rows) {
    if ((k === 'unit' ? ap : apc).has(t) !== da) fails.push(`what's new ${label}: #${t} (${k}) marked approximate ${py(da)}, the sources say ${py(!da)}`);
    if (da !== mark) fails.push(`what's new ${label}: #${t} carries data-approx ${py(da)} but its ≈ mark ${py(mark)}`);
    if (!hr) fails.push(`what's new ${label}: #${t}'s href is not its target`);
  }
  console.log(`what's new ${label}: ${r.rows.filter((x: any) => x[0] === 'unit').length} unit rows, ${r.rows.filter((x: any) => x[0] === 'course').length} course rows, `
    + `${r.rows.filter((x: any) => x[3]).length} approximate, on ${r.days.length} days`);
}
