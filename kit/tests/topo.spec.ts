// The topography and the tiles at rest (restructure C5, S5): check_topo, check_tiles and check_area of verify.py, under
// reduced motion. The full matrix (eight viewports, dark and light) on the home, What's new, one history home, one
// markdown home and one area page, and the pages without a topography; every other course home, area page and reading
// page at 390 and 1280 px, dark, where the other course homes and area pages also have their hero texts measured against
// the contours (texts_contrast). A scoped run: 390 and 1280 px, its own pages with the home and What's new.
import { test, expect } from './lib/site';
import { full } from './lib/reading';
import { guardList, faultList, newPage } from './lib/nav';
import { H, BASE, HOME_WIDTHS, VIEWPORTS, NEW_VIEWPORTS, guardExpect, scopeOf, checkTopo, checkTiles, checkArea, textsContrast, hashTo, openPlanned, theme } from './lib/homechecks';

for (const [name, width, height, mobile] of [...HOME_WIDTHS, ...VIEWPORTS, ...NEW_VIEWPORTS]) test(`topography and tiles ${name}`, async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  if (!full && !BASE.includes(name)) console.log(`topography ${name}: a scoped run checks 390 and 1280 px; not checked`);
  test.skip(!full && !BASE.includes(name), 'a scoped run checks 390 and 1280 px');
  guardExpect();
  guardList('the sampled topography pages', H.topoAll);
  guardList('the pages of the full matrix', H.fullMatrix);
  expect(H.fullMatrix.length, 'the full matrix holds the home, What\'s new, a history home, a markdown home and an area page').toBe(H.multi ? 5 : 4);
  guardList('the pages without a topography', H.nonePages);
  const { page } = await newPage(open, siteUrl, { width, height, mobile });
  const fails = faultList();
  // the first reading page of each context
  const reads: string[] = await page.evaluate(() => { const seen: Record<string, number> = {}, out: string[] = []; document.querySelectorAll('.panel[data-kind="report"]').forEach(p => { const c = p.getAttribute('data-ctx')!; if (!seen[c]) { seen[c] = 1; out.push(p.id); } }); return out; });
  expect(reads.length, 'the shell holds no reading page').toBeGreaterThan(0);
  const topoPages = scopeOf(H.topoAll), nonePages = scopeOf(H.nonePages);
  let heroes = 0, contrasts = 0;
  for (const th of ['dark', 'light'] as const) {
    if (th === 'light') await theme(page);
    const matrix = (pid: string) => H.fullMatrix.includes(pid) || H.nonePages.includes(pid) || (th === 'dark' && BASE.includes(name));
    await hashTo(page, 'home'); await page.waitForTimeout(120);
    await openPlanned(page, true); await page.waitForTimeout(60);
    await checkTopo(page, 'home', `${name} ${th}`, fails); await checkTiles(page, 'home', `${name} ${th}`, fails);
    await openPlanned(page, false);
    for (const pid of [...topoPages, ...nonePages, ...scopeOf(reads)].filter(matrix)) {
      await page.evaluate((h) => { location.hash = h; }, pid); await hashTo(page, pid); await page.waitForTimeout(120);
      if (H.areaIds.includes(pid)) {   // an area page whole (check_area), its planned courses opened for the tile checks
        await checkArea(page, pid, `${name} ${th}`, fails);
        await openPlanned(page, true); await page.waitForTimeout(60);
      }
      const t = await checkTopo(page, pid, `${name} ${th}`, fails);
      if (t.hero) heroes++;
      // the hero's texts against the contours under them, at rest, on every page that gets no motion pass (verify.py
      // measured every sampled course home and area page; motion.spec.ts measures the four of the full matrix)
      if (th === 'dark' && BASE.includes(name) && topoPages.includes(pid) && !(full && H.fullMatrix.includes(pid))) {
        await textsContrast(page, pid, `${name} ${th}`, fails);
        contrasts++;
      }
      if (topoPages.includes(pid) && pid !== 'new') {
        await page.evaluate((p) => document.querySelectorAll<HTMLDetailsElement>(`#${p} details[data-mods]`).forEach((d, k) => d.open = k < 2), pid); await page.waitForTimeout(60);
        const tl = await checkTiles(page, pid, `${name} ${th}`, fails);
        await page.evaluate((p) => document.querySelectorAll<HTMLDetailsElement>(`#${p} details[data-mods]`).forEach(d => d.open = false), pid);
        if (H.areaIds.includes(pid)) await openPlanned(page, false);
        if (th === 'dark') console.log(`${pid} ${name}: layer ${t.hero && t.hero.bytes} B, layout ${t.hero && t.hero.shown}; ${tl.tiles.length} tiles, ${t.patches.length} patches`);
      }
    }
  }
  expect(heroes, 'no hero topography was measured').toBeGreaterThan(0);
  if (full && BASE.includes(name)) expect(contrasts, 'every sampled page outside the full matrix has its hero texts measured').toBe(H.topoAll.filter((p: string) => !H.fullMatrix.includes(p)).length);
  expect(fails).toEqual([]);
});
