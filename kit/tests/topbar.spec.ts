// The desktop top bar's main nav (S-NAV2 step E; check_topbar of verify.py, restructure C5, S4): at 1100, 1120, 1140 and
// 1280 x 900, 1440 x 900 and 1920 x 1080, dark and light, on the home and the first area page, with the edition's areas
// and with a probe copy of the bar holding 8: fixed in the top bar, not scrolling, every item whole and not cut, ending
// left of the buttons. lib/topbar.js moved as it was. A full run only.
import { test, expect, routes, ready } from './lib/site';
import { js, call } from './lib/reading';
import { nav, academy, fullOnly, guardList, guardDom, faultList } from './lib/nav';

const TOPBAR_JS = js('topbar'), PROBE = 8;
const AT: [number, number][] = [[1100, 900], [1120, 900], [1140, 900], [1280, 900], [1440, 900], [1920, 1080]];

for (const [w, h] of AT) for (const th of ['dark', 'light'] as const) test(`top bar ${w}x${h} ${th}`, async ({ open, siteUrl }) => {
  test.setTimeout(300_000);
  const pages: string[] = ['home', ...nav.areaIds.slice(0, 1)];
  guardList('the top bar pages', pages);
  if (academy) expect(pages.length, 'Academy has an area page').toBe(2);
  expect(nav.main.length, 'the main nav holds no area').toBeGreaterThan(1);
  fullOnly(`top bar ${w}x${h} ${th}`);
  const page = await open({ width: w, height: h, mobile: false, scale: 1, scheme: th, start: false });
  const errs: string[] = [], fails = faultList(), out: string[] = [];
  page.on('console', m => { if (m.type() === 'error') errs.push(`topbar ${w}x${h}: ${m.text()}`); });
  await page.goto(siteUrl + '#home'); await page.waitForTimeout(150);
  await page.evaluate(([k, t]) => localStorage.setItem(k, t), [routes.themeKey, th]);
  await guardDom(page, 'the top bar pages', pages);
  for (const pid of pages) for (const probe of [0, PROBE]) {
    await page.goto(siteUrl + '#' + pid); await page.reload(); await ready(page); await page.waitForTimeout(100);
    const g: any = await call(page, TOPBAR_JS, probe);
    const tag = `topbar ${w}x${h} ${th} #${pid}` + (probe ? ` (probe: ${PROBE} areas)` : ''), bad: string[] = [];
    if (g.items.length !== (probe ? Math.max(PROBE + 1, nav.main.length) : nav.main.length)) bad.push(`the main nav holds ${g.items.length} items to measure`);
    if (!g.fixed) bad.push('the main nav is not in the top bar (not the desktop layout)');
    if (g.sw > g.cw + 1) bad.push(`the main nav overflows: ${g.sw} px of items in ${g.cw}`);
    const cut = g.items.filter(([, a, b, c]: any[]) => a < g.lo - 1 || b > g.hi + 1 || c).map(([t, a, b]: any[]) => `${t} ${a}..${b}`);
    if (cut.length) bad.push(`items cut or past the bar ${g.lo}..${g.hi}: ${cut.join(', ')}`);
    if (g.btn !== null && g.hi > g.btn + 1) bad.push(`the main nav runs to ${g.hi}, under the buttons from ${g.btn}`);
    if (bad.length) fails.push(`${tag}: ` + bad.join('; '));
    if (pid === 'home' && g.items.length) out.push(`${g.items.length - 1} areas ${g.items[g.items.length - 1][2] - g.lo + 8} of ${g.cw} px`);
  }
  if (errs.length) fails.push('topbar: console errors: ' + errs.slice(0, 3).join(' | '));
  console.log(`top bar ${w}x${h} ${th} (the home and an area page; real and a probe of ${PROBE} areas): ` + out.join('; '));
  expect(fails).toEqual([]);
});
