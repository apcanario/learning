// The smoke of every run, scoped or full (restructure C5, S4; about 10 s): at 390 px, home -> area -> course -> unit by
// the links a reader taps, then back to the home, one level at a time. PV-9: and the privacy page, from the foot of a page.
import * as fs from 'fs';
import * as path from 'path';
import { test, expect, go, settle, routes, SITE } from './lib/site';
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

// PV-9 (27 Dec 2026): from the foot of a home and of a unit to the privacy page and back; the page alone at five sizes in both modes
const PRIVACY = fs.existsSync(path.join(SITE, 'privacy.html'));
test('smoke: every page reaches the privacy page, and it leads back', async ({ open }) => {
  test.skip(!PRIVACY, 'this edition has no privacy page');
  const page = await open({ width: 390, height: 844, mobile: true });
  const unit = routes.all.find((p: any) => p.kind === 'unit').id;
  for (const id of ['home', unit]) {
    if (id !== 'home') await go(page, id);
    const link = page.locator('main > .foot a');
    await expect(link).toBeVisible();
    expect((await link.boundingBox())!.height, 'a target of 44 px').toBeGreaterThanOrEqual(44);
    await link.click();
    await expect(page).toHaveURL(/\/privacy\.html$/);
    await expect(page.locator('h1')).toHaveText('Privacy');
    await page.goBack(); await settle(page, id);
  }
  await page.locator('main > .foot a').click();
  await page.locator('.crumbs a').click();
  await settle(page, 'home');
});

for (const [width, height, mobile] of [[390, 844, true], [360, 740, true], [768, 1024, true], [1280, 800, false], [1440, 900, false]] as const)
  for (const scheme of ['dark', 'light'] as const)
    test(`smoke: the privacy page ${width} ${scheme}`, async ({ open, siteUrl }) => {
      test.skip(!PRIVACY, 'this edition has no privacy page');
      const page = await open({ width, height, mobile, scheme, start: false });
      await page.goto(siteUrl.replace('index.html', 'privacy.html'));
      const at = await page.evaluate(async () => {
        await document.fonts.ready;
        const r = (s: string) => { const b = document.querySelector(s)!.getBoundingClientRect(); return [b.left, innerWidth - b.right].map(Math.round); };
        return { wide: document.documentElement.scrollWidth - innerWidth, main: r('main'), bar: r('.top'), inner: r('.top-in'),
          top: document.querySelector('h1')!.getBoundingClientRect().top, h2: document.querySelectorAll('.report h2').length,
          fonts: [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family.replace(/"/g, '')),
          small: [...document.querySelectorAll('a')].filter(a => { const b = a.getBoundingClientRect(); return b.height < 44; }).length };
      });
      expect(at.wide, 'nothing wider than the screen').toBeLessThanOrEqual(0);
      expect(at.main[0], 'equal margins').toBe(at.main[1]);
      expect(at.inner[0], 'the bar is centred').toBe(at.inner[1]);
      expect(at.bar, 'no place left for a sidebar').toEqual([0, 0]);
      expect(at.top, 'the title is clear of the bar').toBeGreaterThan(56);
      expect(at.h2).toBe(4);
      expect(at.small, 'each link is a target of 44 px').toBe(0);
      expect(at.fonts).toEqual(expect.arrayContaining(['DM Sans', 'Space Mono']));
    });
