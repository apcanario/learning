// The smoke of every run, scoped or full (restructure C5, S4; about 10 s): at 390 px, home -> area -> course -> unit by
// the links a reader taps, then back to the home, one level at a time.
import { test, expect } from './lib/site';
import { nav, academy, guardList, faultList } from './lib/nav';
import { histWalk, histReady, histAt } from './lib/walk';

test('smoke: home to unit and back', async ({ open, siteUrl }) => {
  test.setTimeout(120_000);
  if (academy) guardList('the area pages', nav.areaIds);
  const page = await open({ width: 390, height: 844, mobile: true, start: false });
  await page.goto(siteUrl + '#home');
  const fails = faultList();
  const levels = await histWalk(page, 'smoke', fails, false);
  if (levels) {
    expect(levels.length, 'home, course and unit at least').toBeGreaterThan(nav.multi ? 3 : 2);
    for (const [want] of levels.slice(0, -1).reverse()) {
      await page.evaluate(() => history.back()); await histReady(page);
      const at = await histAt(page);
      if (at.id !== want) fails.push(`smoke back: ${at.id}, expected ${want}`);
    }
    console.log('smoke: ' + levels.map(l => l[0]).join(' -> ') + ' and back');
  }
  expect(fails).toEqual([]);
});
