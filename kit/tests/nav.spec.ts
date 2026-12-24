// The two levels of navigation (S-NAV1 step C; check_nav of verify.py, restructure C5, S4): nav.main-nav and nav.sub-nav
// once in the page, in the drawer's list, main before sub, in no panel; the main nav Home and the areas in catalog
// order, marking where the reader is; the sub-nav per section; the site links at the home's foot; then the drawer, the
// sidebar or the top bar, an area entry and a back. At 390 x 844 (dark and light), 1280 x 800, 1024 x 768 and
// 1920 x 1080. Every page error and console error fails. lib/nav*.js moved as they were. A full run only.
import { test, expect, ready } from './lib/site';
import { js, call, consoleErrors } from './lib/reading';
import { nav, omit, academy, py, same, hash, active, fullOnly, guardList, guardDom, sidePx, faultList } from './lib/nav';

const NAV_JS = js('nav_panel'), NAV_FOOT_JS = js('nav_foot'), NAV_DRAWER_JS = js('nav_drawer');
const RUNS: [number, number, 'dark' | 'light'][] = [[390, 844, 'dark'], [390, 844, 'light'], [1280, 800, 'dark'], [1024, 768, 'dark'], [1920, 1080, 'dark']];

for (const [w, h, theme] of RUNS) test(`nav ${w}x${h} ${theme}`, async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  const main: [string, string][] = nav.main, area: Record<string, string[]> = nav.area, sec: Record<string, [string, string]> = nav.sec;
  expect(main.length, 'the main nav holds no area').toBeGreaterThan(1);
  expect(Object.keys(sec).length, 'the routes file names no course section').toBeGreaterThan(0);
  const roots = ['home', 'new', ...['changelog', 'backlog', 'coming'].filter(x => !omit.includes(x)), ...(omit.includes('figures') ? [] : ['viz-examples'])];
  guardList('the site pages', roots);
  if (nav.multi) guardList('the area pages', nav.areaIds);
  if (academy) {   // every section of Academy has a page; another edition may hold a course not yet live
    guardList('the course sections', Object.values(sec).map(s => s[1]));
    expect(nav.areaIds.length, 'Academy has area pages').toBeGreaterThan(0);
  }
  fullOnly(`nav ${w}x${h} ${theme}`);
  const label = `${w}x${h} ${theme}`;
  const page = await open({ width: w, height: h, mobile: w < 1100, scale: 1, scheme: theme, start: false });
  const errs = consoleErrors(page), fails = faultList();
  await page.goto(siteUrl + '#home'); await ready(page);
  await guardDom(page, 'the site and area pages', [...roots, ...nav.areaIds]);
  if (academy) await guardDom(page, 'the course homes', Object.values(sec).map(s => s[1]));
  const firsts: Record<string, string> = await page.evaluate(() => { const o: Record<string, string> = {}; document.querySelectorAll('.panel[data-kind="report"]').forEach(p => { const c = p.getAttribute('data-ctx')!; if (!o[c]) o[c] = p.id; }); return o; });
  const has = (id: string) => page.evaluate((i) => !!document.getElementById(i), id);
  const pages: [string, string][] = [...roots.map(x => [x, 'root'] as [string, string]), ...nav.areaIds.map((a: string) => [a, 'area'] as [string, string])];
  let sections = 0;
  for (const [cx, [, home]] of Object.entries(sec)) {
    if (!await has(home)) continue;
    sections++;
    pages.push([home, cx]);
    if (nav.syls[cx] && await has(nav.syls[cx])) pages.push([nav.syls[cx], cx]);
    if (firsts[cx]) pages.push([firsts[cx], cx]);
  }
  expect(sections, 'no course section has a page').toBeGreaterThan(0);
  for (const [pid, kind] of pages) {
    await hash(page, pid, 30);
    const r: any = await call(page, NAV_JS);
    const bad: string[] = [];
    if (!(r.nMain === 1 && r.nSub === 1 && r.inPanels === 0) || !r.inDrawer || !r.order) bad.push(`${r.nMain} main-nav, ${r.nSub} sub-nav, ${r.inPanels} in a panel, in the drawer's list ${py(r.inDrawer)}, main first ${py(r.order)}`);
    const got = r.main.map((x: any[]) => x.slice(0, 2));
    if (!same(got, main) || r.mainOther) bad.push(`main nav ${py(got)} (+${r.mainOther} other), expected ${py(main)}`);
    const want = kind === 'root' ? 'home' : kind === 'area' ? pid : 'track-' + sec[kind][0];
    const cur = want === pid ? 'page' : 'true';
    const act = r.main.filter((x: any[]) => x[2]).map((x: any[]) => [x[0], x[3]]);
    if (!same(act, [[want, cur]])) bad.push(`main nav marks ${py(act)}, expected ${py([[want, cur]])}`);
    if (r.siteInNav.length) bad.push(`links to ${py(r.siteInNav)} in the navs`);
    if (kind === 'root') {
      if (!r.subHidden || r.groups.length) bad.push(`sub-nav shown (${py(r.groups)}) on a page of the home`);
    } else if (kind === 'area') {
      if (r.subHidden || !same(r.groups, [pid]) || !same(r.subLinks, area[pid])) bad.push(`sub-nav ${py(r.groups)} ${py(r.subLinks)}, expected [${pid}] ${py(area[pid])}`);
    } else if (r.subHidden || !same(r.groups, [kind]) || !r.subLinks.length || r.subLinks[0] !== sec[kind][1] || !same(r.subActive, [pid]))
      bad.push(`sub-nav ${py(r.groups)}, first ${py(r.subLinks.slice(0, 1))}, marked ${py(r.subActive)}, expected [${kind}], first ${sec[kind][1]}, marked [${pid}]`);
    if (bad.length) fails.push(`nav ${label} #${pid}: ` + bad.join('; '));
  }
  await hash(page, 'home');
  const foot: any = await call(page, NAV_FOOT_JS);
  const want = { new: true, changelog: omit.includes('changelog') ? null : true, backlog: omit.includes('backlog') ? null : true };
  if (!same(foot, want)) fails.push(`nav ${label}: the home's links to What's new, the Changelog and the Backlog ${py(foot)}, expected at its foot ${py(want)}`);
  // the drawer, from the first course's first reading page (or its home)
  const cx = Object.keys(firsts)[0] ?? Object.keys(sec)[0];
  expect(sec[cx], `${cx}: the first reading page's course is no section`).toBeTruthy();
  const start = firsts[cx] ?? sec[cx][1], tr = 'track-' + sec[cx][0];
  await hash(page, start, 60);
  const wait = 120;
  const drawer = () => call<any>(page, NAV_DRAWER_JS);
  if (w < 1100) {
    await page.click('#menuB'); await page.waitForTimeout(wait);
    let d = await drawer();
    if (!(d.on && d.locked && d.focus === 'closeB' && d.hidden === 'false' && d.expanded === 'true')) fails.push(`nav ${label}: the menu does not open the drawer as before: ${py(d)}`);
    if (!d.main || !d.sub || d.main[0] < 0 || d.sub[0] < 0 || Math.max(d.main[1], d.sub[1]) > d.vw || !d.main[3] || !d.sub[3]) fails.push(`nav ${label}: open drawer, main nav ${py(d.main)}, sub-nav ${py(d.sub)}, not both on screen`);
    if (d.actIn === false) fails.push(`nav ${label}: the current item is not scrolled into the drawer's list`);
    await page.keyboard.press('Escape'); await page.waitForTimeout(wait);
    d = await drawer();
    if (d.on || d.locked || d.focus !== 'menuB' || d.hidden !== 'true') fails.push(`nav ${label}: Escape leaves the drawer ${py(d)}`);
    // backlog 66: Tab from the menu button goes through the top bar and into the page, never into the closed drawer
    const stops: string[] = [];
    for (let k = 0; k < 8; k++) {
      await page.keyboard.press('Tab');
      stops.push(await page.evaluate(() => (document.activeElement!.closest('#drawer') ? 'in the closed drawer: ' : '') + (document.activeElement!.id || document.activeElement!.tagName)));
    }
    if (stops.some(s => s.startsWith('in the closed'))) fails.push(`nav ${label}: Tab lands ${py(stops)}`);
    if (new Set(stops).size < 3) fails.push(`nav ${label}: Tab reaches only ${py([...new Set(stops)])}`);
    await page.focus('#menuB');
    await page.click('#menuB'); await page.waitForTimeout(wait);
  } else if (h < 860) {   // S-NAV2 step C: the tablet landscape layout, both navs in the 240 px sidebar
    const d = await drawer();
    if (!d.main || !d.sub || d.main[0] < 0 || d.hidden !== 'false' || !d.sub[3]) fails.push(`nav ${label}: the sidebar does not show both navs: ${py(d)}`);
    if (d.main && d.main[1] > sidePx(w, h) + 1) fails.push(`nav ${label}: the main nav runs ${py(d.main.slice(0, 2))}, outside the ${sidePx(w, h).toFixed(0)} px sidebar`);
  } else {   // S-NAV2 step D: a desktop: the main nav in the top bar, fixed beside the brand; the sub-nav in the sidebar
    const d = await drawer();
    const bar: number = await page.evaluate(() => Math.round(document.querySelector('.top')!.getBoundingClientRect().height));
    const sp = sidePx(w, h);
    if (!d.main || d.main[2] !== 0 || d.main[3] > bar + 1 || Math.abs(d.main[0] - sp) > 1 || d.main[1] > w) fails.push(`nav ${label}: the main nav at ${py(d.main)}, expected in the top bar (top 0, at most ${bar} px tall) from the ${sp.toFixed(0)} px sidebar's edge`);
    if (!d.sub || d.sub[0] < 0 || d.sub[1] > sp + 1 || d.sub[2] < bar - 1 || d.hidden !== 'false' || !d.sub[3]) fails.push(`nav ${label}: the sub-nav at ${py(d.sub)} (aria-hidden ${d.hidden ?? 'None'}), expected in the ${sp.toFixed(0)} px sidebar under the ${bar} px bar`);
  }
  await page.click(`#drawer nav.main-nav a.ditem[data-target="${tr}"]`); await page.waitForTimeout(wait); await ready(page);
  const landed = () => page.evaluate(() => [[...document.querySelectorAll<HTMLElement>('.panel')].find(p => !p.hidden)!.id, location.hash, document.getElementById('drawer')!.hasAttribute('data-open')]);
  if (w < 1100) {   // backlog 66: the drawer closed under the link, so the focus is on its button again
    const f: string = await page.evaluate(() => document.activeElement!.id);
    if (f !== 'menuB') fails.push(`nav ${label}: after a page from the menu the focus is on ${f || 'the body'}, expected menuB`);
  }
  const at = await landed(), expectAt = [nav.multi ? tr : 'home', '#' + tr, false];
  if (!same(at, expectAt)) fails.push(`nav ${label}: the main nav's ${tr} lands on ${py(at)}, expected ${py(expectAt)}`);
  await page.evaluate(() => history.back()); await page.waitForTimeout(120); await ready(page);
  const back = await active(page);
  if (back !== start) fails.push(`nav ${label}: back from the area lands on ${back}, expected ${start}`);
  if (!nav.multi) {   // S-NAV1 step G: on the home, the area entry (its band, on the home) adds no entry
    await hash(page, 'home', 60);
    const n0h: number = await page.evaluate(() => history.length);
    if (w < 1100) { await page.click('#menuB'); await page.waitForTimeout(wait); }
    await page.click(`#drawer nav.main-nav a.ditem[data-target="${tr}"]`); await page.waitForTimeout(wait); await ready(page);
    const got = await page.evaluate(() => [[...document.querySelectorAll<HTMLElement>('.panel')].find(p => !p.hidden)!.id, location.hash, history.length]);
    if (!same(got, ['home', '#' + tr, n0h])) fails.push(`nav ${label}: on the home the main nav's ${tr} gives ${py(got)}, expected the home at #${tr} with no new entry (${n0h})`);
  }
  if (errs.length) fails.push(`nav ${label}: console errors ` + errs.slice(0, 3).join(' | '));
  console.log(`nav ${label}: ${pages.length} pages, main nav ${main.map(x => x[1]).join(' · ')}; drawer from ${start} -> ${tr} and back; ${fails.length} faults`);
  expect(fails.slice(0, 40), `${fails.length} faults`).toEqual([]);
});
