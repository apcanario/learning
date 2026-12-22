// A drawing out of view holds still (S-NAV1 step G; check_pause of verify.py, restructure C5, S2): at 390 px with motion
// allowed, on the home and a course home (top and foot), back through history, top level and in a sandboxed iframe; and
// under reduced motion no swell at all. It runs in every run, as it did. lib/pause.js and pause_last.js moved as they
// were.
import type { Frame, Page } from '@playwright/test';
import { test, expect, routes, ready } from './lib/site';
import { js, call, reading, consoleErrors } from './lib/reading';
import { needsWebkit } from './lib/nav';

const PAUSE_JS = js('pause'), PAUSE_LAST_JS = js('pause_last');
needsWebkit();   // it runs again in WebKit (project `webkit`) where WebKit is installed

const W = 390, H = 844;
const course: string = reading.pause;

/** Two looks at the page 300 ms apart: every drawing in view is not .off, its swells running and moving; every one out of
 * view .off, its swells paused and still; no drawing of a hidden panel unmarked. Returns [in view, out of view]. */
async function probe(fr: Page | Frame, pid: string, label: string, bad: string[], need = ['on', 'off']): Promise<[number, number]> {
  await fr.waitForTimeout(400);   // the observer's callbacks after the last scroll or route
  const a = await call(fr, PAUSE_JS, pid); await fr.waitForTimeout(300); const b = await call(fr, PAUSE_JS, pid);
  const bi = new Map<number, any>(b.draws.map((d: any) => [d.i, d]));
  let on = 0, off = 0;
  for (const d of a.draws) {
    const e = bi.get(d.i);
    if (!e || e.view !== d.view || !d.n) continue;
    const still = JSON.stringify(e.ct) === JSON.stringify(d.ct);
    const is = `${d.off ? 'off' : 'on'}, its swells ${d.st}, ${still ? 'still' : 'moving'}`;
    if (d.view) { on++; if (d.off || d.st !== 'running' || still) bad.push(`pause ${label} ${pid}: a ${d.kind} in view is ${is}; expected on, running, moving`); }
    else { off++; if (!d.off || d.st !== 'paused' || !still) bad.push(`pause ${label} ${pid}: a ${d.kind} out of view is ${is}; expected off, paused, still`); }
  }
  if (b.hiddenOn) bad.push(`pause ${label} ${pid}: ${b.hiddenOn} drawings of hidden panels are not marked off`);
  if (need.includes('on') && !on) bad.push(`pause ${label} ${pid}: no drawing in view to check`);
  if (need.includes('off') && !off) bad.push(`pause ${label} ${pid}: no drawing out of view to check`);
  return [on, off];
}

async function walk(fr: Page | Frame, label: string, bad: string[], seen: [number, number][]) {
  await fr.evaluate((h) => { location.hash = h; }, course); await ready(fr);
  await fr.evaluate(() => window.scrollTo(0, 0)); seen.push(await probe(fr, course, label, bad));
  await call(fr, PAUSE_LAST_JS, course); seen.push(await probe(fr, course, label + ' at its last drawing', bad));
  await fr.evaluate(() => history.back()); await ready(fr);
  await fr.evaluate(() => window.scrollTo(0, 0)); seen.push(await probe(fr, 'home', label + ' back home', bad, ['on']));
}

function guard() { expect(course && routes.all.some((r: any) => r.id === course), `the course home to check (${course}) is no panel`).toBe(true); }

test('pause: top level, the home and a course home, and back through history', async ({ open }) => {
  guard();
  const page = await open({ width: W, height: H, mobile: true, motion: true });
  const errs = consoleErrors(page), bad: string[] = [], seen: [number, number][] = [];
  seen.push(await probe(page, 'home', `${W} dark`, bad, ['on']));
  await walk(page, `${W} dark`, bad, seen);
  console.log(`pause: ${course} and the home at ${W} px, in and out of view per look: ${seen.map(s => s.join('/')).join(' ')}`);
  expect(bad).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});

test('pause: no swell under reduced motion', async ({ open }) => {
  guard();
  const page = await open({ width: W, height: H, mobile: true });
  const errs = consoleErrors(page), bad: string[] = [];
  await page.evaluate((h) => { location.hash = h; }, course); await ready(page);
  for (const y of ['0', 'document.documentElement.scrollHeight']) {
    await page.evaluate(`window.scrollTo(0, ${y})`); await page.waitForTimeout(400);
    const r = await call(page, PAUSE_JS, course);
    expect(r.draws.length, `${course}: no drawing on the page to hold still`).toBeGreaterThan(0);
    if (r.swells) bad.push(`pause reduced ${course}: ${r.swells} swells exist under reduced motion`);
  }
  expect(bad).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});

test('pause: inside a sandboxed iframe', async ({ open, siteUrl }) => {
  guard();
  const page = await open({ width: W + 30, height: H + 56, mobile: false, motion: true });
  const errs = consoleErrors(page), bad: string[] = [], seen: [number, number][] = [];
  const host = siteUrl.replace('index.html', '__frame_pause.html');
  await page.context().route(host, r => r.fulfill({ status: 200, contentType: 'text/html',
    body: `<!DOCTYPE html><iframe sandbox="allow-scripts allow-same-origin" src="index.html#home" style="width:${W}px;height:${H}px;border:0"></iframe>` }));
  await page.goto(host); await page.waitForTimeout(300);
  const fr = page.frames()[1];
  await ready(fr);
  seen.push(await probe(fr, 'home', `${W} dark iframe`, bad, ['on']));
  await walk(fr, `${W} dark iframe`, bad, seen);
  console.log(`pause iframe: in and out of view per look: ${seen.map(s => s.join('/')).join(' ')}`);
  expect(bad).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});
