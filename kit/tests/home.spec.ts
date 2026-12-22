// The home and What's new at every width (restructure C5, S5): check_home and check_new of verify.py, under reduced
// motion, dark and light, and on the desktop the taps on a tile of each family and on the What's new link. A full run
// covers eight viewports; a scoped run 390 and 1280 px. With motion: motion.spec.ts.
import { test, expect, ready } from './lib/site';
import { call, js, full } from './lib/reading';
import { guardList, faultList, newPage } from './lib/nav';
import { H, BASE, HOME_WIDTHS, VIEWPORTS, NEW_VIEWPORTS, guardExpect, checkHome, checkNew, theme } from './lib/homechecks';

const LAND_JS = js('land');

for (const [name, width, height, mobile] of [...VIEWPORTS, ...HOME_WIDTHS, ...NEW_VIEWPORTS]) test(`home and What's new ${name}`, async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  if (!full && !BASE.includes(name)) console.log(`home ${name}: a scoped run checks 390 and 1280 px; not checked`);
  test.skip(!full && !BASE.includes(name), 'a scoped run checks 390 and 1280 px');
  guardExpect();
  const { page } = await newPage(open, siteUrl, { width, height, mobile });
  const fails = faultList();
  if (name === 'phone') {   // from a clean slate
    await page.evaluate(() => localStorage.clear()); await page.goto(siteUrl + '#home'); await page.reload(); await page.waitForTimeout(300);
  }
  await checkHome(page, name, fails);
  await checkNew(page, name, fails);
  await theme(page);
  await checkHome(page, name + ' light', fails);
  if (name === 'desktop') {
    // P92: a tile of each family and the quiet link each open their page
    const taps: [string, string][] = H.taps;
    expect(taps.length, 'no link to tap').toBeGreaterThan(1);
    guardList('the pages of the taps', [...new Set(taps.map(t => t[0]))]);
    for (const [at, sel] of taps) {
      await page.evaluate((h) => { location.hash = h; }, at); await ready(page); await page.waitForTimeout(60);
      const t: string | null = await page.evaluate(([a, s]) => { const e = document.querySelector(`#${a} ${s}`); return e && e.getAttribute('data-target'); }, [at, sel]);
      if (!t) { fails.push(`${at} desktop: no link to tap (${sel})`); continue; }
      await page.click(`#${at} ${sel}`); await page.waitForTimeout(300); await ready(page); await page.waitForTimeout(300);
      const land: any[] = await call(page, LAND_JS, t);
      // an id inside a page stops clear of the 56 px bar
      if (!land[1] || (land[2] !== null && !((land[0] === t ? -5 : 56) <= land[2] && land[2] <= land[4])) || land[3] === false) fails.push(`${at} desktop: tapping ${sel} (#${t}) lands on ${JSON.stringify(land)}`);
      else console.log(`${at} desktop: ${sel} opens #${t} on ${land[0]}, at ${land[2]} px` + (land[3] ? ', its card open' : ''));
    }
  }
  expect(fails).toEqual([]);
});
