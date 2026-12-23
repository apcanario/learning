// The swell (restructure C5, S5): check_swell of verify.py (S-NAV1 step D). The home, an area page, a course home,
// What's new and a reading page with a relief and separators at 320, 390, 768 and 1280 px, dark and light, with motion
// allowed and under reduced motion. lib/swell.js moved as it was. A full run only.
import { test, expect } from './lib/site';
import { call, js, full } from './lib/reading';
import { guardList, faultList, newPage } from './lib/nav';
import { H, POSES, hashTo, openPlanned, theme } from './lib/homechecks';

const SWELL_JS = js('swell').replace('__SWELL_AT__', () => js('swell_at')).replace('__LINES__', () => js('lines'));
const WIDTHS: [string, number, number, boolean][] = [['phone320', 320, 640, true], ['phone', 390, 844, true], ['tablet', 768, 1024, true], ['desktop', 1280, 800, false]];

for (const [name, width, height, mobile] of WIDTHS) for (const motion of [true, false]) test(`swell ${name} ${motion ? 'motion' : 'reduced'}`, async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  if (!full) console.log(`swell ${name}: a scoped run; not checked`);
  test.skip(!full, 'a scoped run leaves the swell out');
  const pages: string[] = H.swellPages;
  guardList('the swell pages', pages);
  expect(pages.length, 'the home, an area page, a course home, What\'s new and a reading page with a relief').toBe(H.multi ? 5 : 4);
  const { page, errs } = await newPage(open, siteUrl, { width, height, mobile, motion });
  const fails = faultList(), rows: Record<string, { drawings: number; lines: number; joins: number }> = {};
  for (const th of ['dark', 'light'] as const) {
    if (th === 'light') await theme(page);
    for (const pid of pages) {
      await hashTo(page, pid); await page.waitForTimeout(150);
      const planned = H.areaIds.includes(pid) || pid === 'home';
      if (planned) { await openPlanned(page, true); await page.waitForTimeout(60); }
      const r: any = await call(page, SWELL_JS, [pid, POSES, H.btime, motion, width < 390]);
      const tag = `${pid} ${name} ${th}${motion ? ' motion' : ' reduced'}`;
      fails.push(...r.bad.slice(0, 4).map((b: string) => `swell ${tag}: ${b}`));
      // a page with no contour drawing would pass the reduced-motion half with nothing to hold still
      expect(await page.locator(`#${pid} .topo svg.topo-l`).count(), `swell ${tag}: no drawing on the page`).toBeGreaterThan(0);
      if (motion) {
        rows[pid] = { drawings: r.drawings, lines: r.lines, joins: r.joins };
        expect(r.drawings, `swell ${tag}: no drawing measured`).toBeGreaterThan(0);
        expect(r.lines, `swell ${tag}: no line measured`).toBeGreaterThan(0);
      }
      if (planned) await openPlanned(page, false);
    }
  }
  if (errs.length) fails.push('swell: console errors: ' + errs.slice(0, 3).join(' | '));
  for (const [pid, r] of Object.entries(rows)) console.log(`swell ${pid} ${name}: ${r.drawings} drawings, ${r.lines} lines, ${r.joins} joins`);
  expect(fails).toEqual([]);
});
