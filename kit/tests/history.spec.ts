// History (S-NAV1 step A; check_history of verify.py, restructure C5, S4): every move is a real history entry. At 390 px
// the walk home -> area -> course -> unit, a back once per level with its scroll restored, a forward to the end; with
// pushState refused the replaceState fallback; inside a sandboxed iframe the walk and one back. lib/hist_*.js moved as
// they were. It runs again in WebKit (project `webkit`) where WebKit is installed. A full run only.
import { test, expect, ready } from './lib/site';
import { consoleErrors } from './lib/reading';
import { nav, academy, fullOnly, guardList, guardDom, needsWebkit, faultList } from './lib/nav';
import { histWalk, histReady, histAt, REFUSE_PUSH } from './lib/walk';

needsWebkit();

async function start(page: import('@playwright/test').Page) {
  await histReady(page);
  if (academy) { expect(nav.areaIds.length, 'Academy has area pages').toBeGreaterThan(0); guardList('the area pages', nav.areaIds); }
  await guardDom(page, 'the home and the area pages', ['home', ...nav.areaIds]);
}

test('history: the walk, the backs and a forward', async ({ open, siteUrl }) => {
  test.setTimeout(300_000);
  fullOnly('history');
  const blank = siteUrl.replace('index.html', '__blank_test.html');   // a page with no script: the entries a plain first load holds
  const page = await open({ width: 390, height: 844, mobile: true, start: false,
    before: ctx => ctx.route(blank, r => r.fulfill({ status: 200, contentType: 'text/html', body: '<!DOCTYPE html><title>x</title>' })) });
  const pb = await page.context().newPage(); await pb.goto(blank); const base = await pb.evaluate(() => history.length); await pb.close();
  const fails = faultList(), lines: string[] = [];
  await page.goto(siteUrl + '#home');
  await start(page);
  const n0 = await page.evaluate(() => history.length);
  if (n0 !== base) fails.push(`history: the first load holds ${n0} entries, a plain page ${base} (it must replace, never push)`);
  const lv = await histWalk(page, 'top', fails);
  if (lv) {
    const n = await page.evaluate(() => history.length);
    if (n !== n0 + lv.length - 1) fails.push(`history: ${lv.length} pages walked left ${n} entries, expected ${n0 + lv.length - 1}`);
    for (const [want, y] of lv.slice(0, -1).reverse()) {
      await page.evaluate(() => history.back()); await histReady(page);
      const at = await histAt(page);
      const ok = at.id === want && Math.abs(at.y - y) <= 2;
      if (!ok) fails.push(`history back: ${at.id} at y=${at.y}, expected ${want} at y=${y}`);
      lines.push(`back -> ${at.id} y=${at.y} (kept ${y})` + (ok ? '' : ' FAIL'));
    }
    for (let i = 1; i < lv.length - 1; i++) { await page.evaluate(() => history.forward()); await histReady(page); }
    await page.evaluate(() => history.forward()); await histReady(page);
    const at = await histAt(page), [want, y] = lv[lv.length - 1];
    const ok = at.id === want && Math.abs(at.y - y) <= 2;
    if (!ok) fails.push(`history forward: ${at.id} at y=${at.y}, expected ${want} at y=${y}`);
    lines.push(`forward to the end -> ${at.id} y=${at.y} (kept ${y})` + (ok ? '' : ' FAIL'));
    console.log('history: ' + lv.map(([i, y]) => `${i} (y=${y})`).join(' -> ') + '; ' + lines.join('; '));
  }
  expect(fails).toEqual([]);
});

test('history: pushState refused, the replaceState fallback', async ({ open, siteUrl }) => {
  test.setTimeout(300_000);
  fullOnly('history, pushState refused');
  const page = await open({ width: 390, height: 844, mobile: true, scale: 1, start: false, before: ctx => ctx.addInitScript(REFUSE_PUSH) });
  const errs: string[] = []; page.on('pageerror', e => errs.push(String(e)));
  const fails = faultList();
  await page.goto(siteUrl + '#home'); await start(page);
  const n0 = await page.evaluate(() => history.length);
  const lv = await histWalk(page, 'pushState refused', fails, false);
  if (lv) {
    const at = await histAt(page), last = lv[lv.length - 1][0];
    if (at.n !== n0 || at.hash !== '#' + last) fails.push(`history pushState refused: ${at.n} entries, address ${at.hash}; expected ${n0} (as loaded) and #${last}`);
    else console.log(`history, pushState refused: replaceState fallback, ${lv.map(l => l[0]).join(' -> ')} shown, no entry added (${n0}), address ${at.hash}`);
  }
  if (errs.length) fails.push('history pushState refused: page errors ' + errs.slice(0, 3).join(' | '));
  expect(fails).toEqual([]);
});

test('history: inside a sandboxed iframe', async ({ open, siteUrl }) => {
  test.setTimeout(300_000);
  fullOnly('history, iframe');
  const host = siteUrl.replace('index.html', '__frame_test.html');
  const page = await open({ width: 420, height: 900, mobile: false, start: false,
    before: ctx => ctx.route(host, r => r.fulfill({ status: 200, contentType: 'text/html',
      body: '<!DOCTYPE html><iframe sandbox="allow-scripts allow-same-origin" src="index.html#home" style="width:390px;height:844px;border:0"></iframe>' })) });
  const errs = consoleErrors(page), fails = faultList();
  await page.goto(host); await page.waitForTimeout(300);
  const fr = page.frames()[1];
  await ready(fr);
  const lv = await histWalk(fr, 'iframe', fails);
  if (lv) {
    await fr.evaluate(() => history.back()); await histReady(fr);
    const at = await histAt(fr), [want, y] = lv[lv.length - 2];
    if (at.id !== want || Math.abs(at.y - y) > 2) fails.push(`history iframe back: ${at.id} at y=${at.y}, expected ${want} at y=${y}`);
    else console.log(`history, sandboxed iframe: ${lv.map(l => l[0]).join(' -> ')}, back -> ${at.id} y=${at.y} (kept ${y})`);
  }
  expect(fails).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});
