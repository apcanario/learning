// The tablet and desktop blocks of verify.py's main (restructure C5, S4). Tablet, 768 x 1024: wider column, two-column
// cards, the drawer still a drawer, a report through the shell. Desktop, 1280 x 800: the persistent 240 px sidebar, the
// column and measure, the theme fonts, the home's three columns. lib/{tablet_cols,desktop_side}.js moved as they were,
// with their __NAME__ marks filled from the routes file; box.js and target.js as the sweep uses them. A full run only.
import type { Page } from '@playwright/test';
import { test, expect, ready, routes } from './lib/site';
import { js, call, consoleErrors } from './lib/reading';
import { nav, academy, py, fullOnly, guardList, newPage, hash, faultList } from './lib/nav';

const SIDE = 240, GAP = 6;
const BOX_JS = js('box'), TARGET_JS = js('target');
const fill = (name: string, marks: Record<string, unknown>) => Object.entries(marks).reduce((s, [k, v]) => s.split(`__${k}__`).join(typeof v === 'string' ? v : JSON.stringify(v)), js(name));

/** The first reading page of the first markdown course with a unit filed: the report of an edition without history. */
async function mdRead(page: Page): Promise<string | null> {
  const m = [...nav.mdsubs, ...nav.susubs][0];
  if (!m) return null;
  await hash(page, m[0], 50);
  const su = m[0] in nav.suNames;
  if (su) await page.evaluate((c) => document.querySelectorAll<HTMLDetailsElement>(`#${c} details[data-mods]`).forEach(d => d.open = true), m[0]);
  const href: string | null = await page.evaluate(([b, q]) => document.querySelector(`#${b} ${q}`)?.getAttribute('href') ?? null, [m[0], su ? 'details.course.live a.hrow:not(.soon)' : 'a.course.live:not(.pending)']);
  return href && href.slice(1);
}

function guard(name: string) {
  test.setTimeout(600_000);
  const homes = [nav.second?.home, nav.lead?.home].filter(Boolean);
  if (academy) { guardList('the tablet and desktop courses', homes); expect(homes.length, 'Academy has two history courses').toBe(2); }
  fullOnly(name);
}

test('tablet 768: the drawer a drawer, two columns, a report', async ({ open, siteUrl }) => {
  guard('tablet');
  const { page, lay } = await newPage(open, siteUrl, { width: 768, height: 1024, mobile: true });
  const fails = faultList(), errs = consoleErrors(page);
  const { second: SECOND, lead: LEAD, mdsubs: MDSUBS } = nav;
  const TAB: string = SECOND ? SECOND.home : (LEAD ? LEAD.home : (MDSUBS.length ? MDSUBS[0][0] : 'home'));   // P70
  const tabGrid = (SECOND || LEAD) ? `#${TAB} .part .cgrid` : `#${TAB} .cgrid`;   // a markdown course home has no parts
  // verify.py took the report from the walk: the second course's 4th report row
  let reps: string[] = [];
  if (SECOND) { await hash(page, SECOND.home, 50); reps = await page.$$eval(`#${SECOND.home} a.hrow`, as => as.map(a => (a as HTMLElement).dataset.target!)); expect(reps.length, `${SECOND.home}: no report row`).toBeGreaterThan(0); }
  const rp: string | null = reps.length > 3 ? reps[3] : (reps.length ? reps[0] : (SECOND ? SECOND.syl : (LEAD ? LEAD.r['5.5'] : await mdRead(page))));
  if (rp === null) fails.push('tablet and desktop: the edition holds no history course with reports ' + nav.splitMods.join(', ') + ' and no markdown course with a unit filed; their report checks have no page to open');
  await hash(page, 'home', 50);
  if (lay[0] !== 768) fails.push(`tablet layout ${py(lay)}: expected width 768`);
  await hash(page, TAB, 50);
  const t: any = await call(page, fill('tablet_cols', { TAB_GRID: JSON.stringify(tabGrid), HOME_GRID: JSON.stringify(nav.homeGrid) }));
  if (!t.off) fails.push('tablet: drawer is on screen before the menu button is pressed');
  if (!t.menu) fails.push('tablet: menu button hidden');
  if (!(t.main >= 740 && t.main <= 768)) fails.push(`tablet: main column ${t.main}px, expected about 760`);
  if (t.cols !== 2) fails.push(`tablet: unit cards in ${t.cols} column(s), expected 2`);
  if (t.home !== 2) fails.push(`tablet: course cards in ${t.home} column(s), expected 2`);
  await page.click('#menuB'); await page.waitForTimeout(300);
  const d: any = await page.evaluate(() => { const d = document.getElementById('drawer')!, r = d.getBoundingClientRect();
    return { left: r.left, w: r.width, backdrop: getComputedStyle(document.getElementById('backdrop')!).opacity }; });
  if (d.left !== 0 || !(d.w >= 340 && d.w <= 360)) fails.push(`tablet: open drawer at ${py(d)}`);
  if (parseFloat(d.backdrop) < 0.9) fails.push('tablet: backdrop not shown behind the open drawer');
  await page.evaluate(() => document.querySelectorAll('.dunit').forEach(u => u.querySelector('.duh')!.setAttribute('aria-expanded', 'true')));
  const res: any = await call(page, BOX_JS, ['#drawer', GAP]);
  if (res.nbad) fails.push('tablet drawer: ' + res.bad.join('; '));
  const small: string[] = await call(page, TARGET_JS, '#' + TAB);
  if (small.length) fails.push('tablet drawer targets: ' + small.slice(0, 6).join('; '));
  await page.click('#closeB'); await page.waitForTimeout(300);
  if (!await page.evaluate(() => document.getElementById('drawer')!.getBoundingClientRect().right <= 0)) fails.push('tablet: drawer did not close');
  if (rp) {
    await hash(page, rp, 50);
    const tr: any = await page.evaluate((id) => ({ loaded: document.getElementById(id)!.hasAttribute('data-loaded'),
      main: document.querySelector('main')!.getBoundingClientRect().width,
      sw: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      ps: document.querySelectorAll(`#${id} .report p`).length }), rp);
    if (!tr.loaded || !tr.ps) fails.push(`tablet: report ${rp} not loaded through the shell: ${py(tr)}`);
    if (!(tr.main >= 740 && tr.main <= 768) || tr.sw > 0) fails.push(`tablet: report ${rp} column ${tr.main}px, horizontal scroll ${tr.sw}px`);
    console.log('tablet: drawer is a drawer (off screen, 360 px with backdrop when open); column', t.main, 'px; report', rp, 'loaded through the shell,', tr.ps, 'paragraphs');
  }
  if (errs.length) fails.push('console errors: ' + errs.slice(0, 5).join(' | '));
  expect(fails).toEqual([]);
});

test('desktop 1280: the persistent sidebar, the column, the fonts', async ({ open, siteUrl }) => {
  guard('desktop');
  const { page, lay } = await newPage(open, siteUrl, { width: 1280, height: 800, mobile: false });
  const fails = faultList(), errs = consoleErrors(page);
  if (lay[0] !== 1280) fails.push(`desktop layout ${py(lay)}: expected width 1280`);
  const fonts: string[] = nav.themeFonts;
  expect(fonts.length, 'the routes file names no theme font').toBeGreaterThan(0);
  const DESK: string | null = nav.lead ? nav.lead.r['2.3'] : await mdRead(page);
  if (DESK === null) fails.push('tablet and desktop: the edition holds no history course with reports ' + nav.splitMods.join(', ') + ' and no markdown course with a unit filed; their report checks have no page to open');
  // the font check below holds after every page was read whole: a face loads only where a page draws with it
  const missing = () => page.evaluate((f) => f.some(n => ![...document.fonts].some(x => x.family.replace(/"/g, '') === n && x.status === 'loaded')), fonts);
  const ids: string[] = await page.$$eval('.panel', ps => ps.map(p => p.id));
  expect(routes.run.filter((id: string) => !ids.includes(id)), 'run ids that are no panel').toEqual([]);
  for (const pid of ids.filter(i => routes.run.includes(i))) {
    if (!await missing()) break;
    await hash(page, pid);
    await page.evaluate(() => document.querySelectorAll<HTMLElement>('.panel:not([hidden]) .stepbar .whole[aria-pressed="false"]').forEach(b => b.click()));
    await page.evaluate(() => document.querySelectorAll<HTMLDetailsElement>('.panel:not([hidden]) details').forEach(d => d.open = true)); await page.waitForTimeout(30);
  }
  if (DESK) {
    await hash(page, DESK, 80);
    const s: any = await call(page, fill('desktop_side', { DESK, THEME_FONTS: fonts, HOME_GRID: JSON.stringify(nav.homeGrid), ML_GRID: JSON.stringify(nav.multi ? '.ml-grid' : '#home .ml-grid') }));
    if (s.left !== 0 || s.w !== SIDE || s.h < s.vh - 1) fails.push(`desktop: sidebar not at the left edge, ${SIDE} px, full height: ${py(s)}`);
    if (s.hidden !== 'false') fails.push(`desktop: sidebar aria-hidden=${s.hidden ?? 'None'}`);
    if (s.menu !== 'none' || s.close !== 'none') fails.push(`desktop: menu/close buttons shown (${s.menu}, ${s.close})`);
    if (s.backdrop !== 'none') fails.push('desktop: backdrop present');
    if (s.mainLeft < SIDE) fails.push(`desktop: content starts at ${s.mainLeft}px, under the sidebar`);
    if (!(s.mainW >= 740 && s.mainW <= 768)) fails.push(`desktop: main column ${s.mainW}px, expected about 760`);
    if (s.topLeft !== SIDE || s.topRight !== 1280) fails.push(`desktop: top bar spans ${s.topLeft}..${s.topRight}, expected ${SIDE}..1280`);
    if (s.active !== DESK) fails.push(`desktop: sidebar does not highlight the current report (${s.active ?? 'None'})`);
    if (s.listScroll !== 'auto') fails.push(`desktop: sidebar list overflow-y ${s.listScroll ?? 'None'}, expected auto`);
    // P39, P-DEC5: the measure is 68ch of the report's own font and fits the 760 px column; at least the floor
    const mw = s.measure.endsWith('px') ? parseFloat(s.measure) : 0;
    if (Math.abs(mw - s.ch68) > 2 || !(nav.measureFloor <= mw && mw <= s.mainW)) fails.push(`desktop: report measure ${s.measure}, expected 68ch (${s.ch68.toFixed(0)} px) inside the ${s.mainW.toFixed(0)} px column`);
    if (s.fonts.length) fails.push(`desktop: theme fonts not loaded from fonts/: ${py(s.fonts)}`);
    if (nav.unserved.length) console.log(`desktop: the brand names ${py(nav.unserved)}, not in fonts/ (only ${py(nav.vendored)} is served); its fallback is drawn and measured, and its loading is not checked`);
    if (s.home !== 3 || (nav.hist.length && s.ml !== 2)) fails.push(`desktop: home course cards ${s.home} col, mythos/logos ${s.ml} col, expected 3 and 2`);   // S-NAV2 step C: three across at 1280 x 800
    if (!nav.hist.length) console.log("desktop: no history course in this edition; the home's mythos/logos block (History's) is not measured");
    await page.evaluate(() => document.querySelectorAll('.dunit').forEach(u => u.querySelector('.duh')!.setAttribute('aria-expanded', 'true')));
    const res: any = await call(page, BOX_JS, ['#drawer', GAP]);
    if (res.nbad) fails.push('desktop sidebar: ' + res.bad.join('; '));
    if (!await page.evaluate(() => document.getElementById('drawer')!.scrollWidth <= document.getElementById('drawer')!.clientWidth)) fails.push('desktop sidebar: horizontal overflow');
    console.log(`desktop: sidebar ${s.w} px at the left, content column ${s.mainW} px from ${s.mainLeft} px, current item ${s.active}, measure ${s.measure}`);
  }
  if (errs.length) fails.push('console errors: ' + errs.slice(0, 5).join(' | '));
  expect(fails).toEqual([]);
});
