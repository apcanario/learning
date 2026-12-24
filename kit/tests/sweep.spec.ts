// The sweep (restructure C5, S1): check_panels, the drawer loop, check_contrast and the phone layout line of verify.py.
//
// Every panel of the run, with "Whole unit" on and every <details> open, at phone dark, phone light, tablet, desktop and
// 1920 px: no horizontal scroll, no boxed elements closer than 6 px, no target under 44 px (inline links exempt), no
// console error; on the phone and the desktop, the figure frames; on the phone, dark, the geometry of every figure.
// The drawer of each context at 390 px: boxes apart, no overflow. Light contrast at 390 px (P90). The measuring code is
// lib/box.js, target.js, frame.js, fig.js and contrast.js, moved here as it was.
import * as fs from 'fs';
import * as path from 'path';
import type { Page } from '@playwright/test';
import { test, expect, routes, inRun, go, setTheme, type Size } from './lib/site';

//
// P44: at phone width every figure draws at its natural size (one SVG unit to one CSS pixel) inside its .viz-scroll
// frame; the frame's scroll reaches the whole drawing (scrolled to the end, the drawing's right edge is inside the frame);
// the cue line under the frame shows exactly when the drawing is wider than the frame, and such a frame starts faded on
// the right (data-more="r"). At desktop width (figures scale to the column) the cue and the fade show only on a figure
// wider than its frame and on no other. Runs on the visible panel after its <details> are opened (two frames for shell.js to mark).
// P90: WCAG contrast of every text against the background it sits on, the light theme's tokens in use. A text's colour
// is composited with its alpha and the opacity of its ancestors; its background is every background colour under it
// (a tint over a card over the page) composited from the page up. SVG text (figures) is left out.
const js = (name: string) => fs.readFileSync(path.join(__dirname, 'lib', name + '.js'), 'utf-8').trim();
const BOX_JS = js('box'), TARGET_JS = js('target'), FRAME_JS = js('frame'), FIG_JS = js('fig'), CONTRAST_JS = js('contrast');
const GAP = 6;
const call = <T = any>(page: Page, fn: string, arg: unknown): Promise<T> => page.evaluate(`(${fn})(${JSON.stringify(arg)})`);

const PHONE: Size = { width: 390, height: 844, mobile: true };
type Pass = { label: string; size: Size; theme: 'dark' | 'light'; frames: boolean; figures: boolean };
const PASSES: Pass[] = [
  { label: 'phone', size: PHONE, theme: 'dark', frames: true, figures: true },
  { label: 'phone light', size: PHONE, theme: 'light', frames: true, figures: false },
  { label: 'tablet', size: { width: 768, height: 1024, mobile: true }, theme: 'dark', frames: false, figures: false },
  { label: 'desktop', size: { width: 1280, height: 800, mobile: false }, theme: 'dark', frames: true, figures: false },
  { label: 'wide1920', size: { width: 1920, height: 1080, mobile: false }, theme: 'dark', frames: false, figures: false },
];
const ids: string[] = routes.all.map((r: any) => r.id).filter(inRun);
const SHARDS = Math.min(8, ids.length);

/** Every running transition or finite animation has ended, then two frames: a colour or a box is at rest. */
async function calm(page: Page): Promise<void> {
  await page.waitForFunction(() => document.getAnimations().every(a => a.playState !== 'running' || a.effect?.getComputedTiming().iterations === Infinity));
  await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
}

/** A reading page is measured whole (its "Whole unit" toggle), so every section is checked; every <details> open. */
async function unfold(page: Page): Promise<void> {
  await page.evaluate(() => {
    document.querySelectorAll<HTMLElement>('.panel:not([hidden]) .stepbar .whole[aria-pressed="false"]').forEach(b => b.click());
    document.querySelectorAll<HTMLDetailsElement>('.panel:not([hidden]) details').forEach(d => d.open = true);
  });
}

test('sweep: the pages of the run are the panels of the shell', async ({ open }) => {
  // a run that names nothing would make no sweep test at all, and pass
  expect(ids.length, 'the run names no panel of the shell').toBeGreaterThan(0);
  expect(routes.run.filter((id: string) => !ids.includes(id)), 'run ids that are no panel').toEqual([]);
  const page = await open(PHONE);
  const dom = await page.$$eval('.panel', ps => ps.map(p => p.id));
  expect(dom, 'a panel the routes file does not name would never be swept').toEqual(routes.all.map((r: any) => r.id));
});

test('sweep: the phone layout', async ({ open }) => {
  const page = await open(PHONE);
  const lay = await page.evaluate(() => [document.documentElement.clientWidth, visualViewport!.scale]);
  expect(lay, 'phone layout [width, scale]; a missing viewport tag?').toEqual([390, 1]);
});

for (const pass of PASSES) for (let shard = 0; shard < SHARDS; shard++) {
  test(`sweep: ${pass.label} ${shard + 1}/${SHARDS}`, async ({ open }) => {
    test.setTimeout(600_000);
    const page = await open(pass.size);
    if (pass.theme === 'light') await setTheme(page, 'light');
    const bad: string[] = [], frames = [0, 0];
    let tight = [1e9, ''] as [number, string], figures = 0, at = '';
    page.on('console', m => { if (m.type() === 'error' && !m.text().includes('fonts.g')) bad.push(`${pass.label} ${at}: console: ${m.text()}`); });
    for (const pid of ids.filter((_, i) => i % SHARDS === shard)) {
      at = pid;
      try { await go(page, pid); } catch (e) { bad.push(`${pass.label} ${pid}: the page did not settle: ${String(e).split('\n')[0]}`); continue; }
      if (await page.evaluate(id => document.getElementById(id)!.hasAttribute('data-failed'), pid)) bad.push(`${pass.label} ${pid}: the report did not load`);
      await unfold(page);
      const sw: number[] = await page.evaluate(() => [document.documentElement.scrollWidth, document.documentElement.clientWidth]);
      if (sw[0] > sw[1]) bad.push(`${pass.label} ${pid}: horizontal scroll ${sw}`);
      const box = await call(page, BOX_JS, [`#${pid}`, GAP]);
      if (box.nbad) bad.push(`${pass.label} ${pid}: ${box.nbad} boxes closer than ${GAP}px: ${box.bad.join('; ')}`);
      if (pass.frames) {
        const fr = await call(page, FRAME_JS, [`#${pid}`, pass.size.mobile]);
        frames[0] += fr.n; frames[1] += fr.over;
        if (fr.bad.length) bad.push(`${pass.label} ${pid}: figure frames: ${fr.bad.join('; ')}`);
      }
      if (pass.figures) {
        const fg = await call(page, FIG_JS, `#${pid}`);
        figures += fg.n;
        if (fg.bad.length) bad.push(`${pass.label} ${pid}: figure geometry: ${fg.bad.slice(0, 8).join('; ')}`);
      }
      const small: string[] = await call(page, TARGET_JS, `#${pid}`);
      if (small.length) bad.push(`${pass.label} ${pid}: ${small.length} targets under 44px: ${small.slice(0, 6).join('; ')}`);
      if (box.min < tight[0]) tight = [box.min, pid];
    }
    console.log(`${pass.label} ${shard + 1}/${SHARDS}: tightest stacked gap ${tight[0]}px (${tight[1]})` + (pass.frames ? `; ${frames[0]} figure frames, ${frames[1]} wider than their frame` : '') + (pass.figures ? `; geometry of ${figures} figures` : ''));
    expect(bad.slice(0, 40), `${bad.length} faults`).toEqual([]);
  });
}

async function drawer(page: Page, open: boolean): Promise<void> {
  await page.click(open ? '#menuB' : '#closeB');
  await page.waitForFunction(o => { const r = document.getElementById('drawer')!.getBoundingClientRect(); return o ? r.left === 0 : r.right <= 0; }, open);
  await calm(page);
}

test('sweep: the drawer in each context', async ({ open }) => {
  expect(routes.drawers).toContain('home');
  test.setTimeout(300_000);
  const page = await open(PHONE);
  const bad: string[] = [];
  for (const pid of routes.drawers as string[]) {
    if (!await page.evaluate(id => !!document.getElementById(id), pid)) continue;   // P70: not in this edition
    await go(page, pid);
    await drawer(page, true);
    await page.evaluate(() => document.querySelectorAll('.dunit').forEach(u => u.querySelector('.duh')!.setAttribute('aria-expanded', 'true')));
    await calm(page);
    const box = await call(page, BOX_JS, ['#drawer', GAP]);
    if (box.nbad) bad.push(`drawer@${pid}: ${box.bad.join('; ')}`);
    if (!await page.evaluate(() => { const d = document.getElementById('drawer')!; return d.scrollWidth <= d.clientWidth; })) bad.push(`drawer@${pid}: horizontal overflow`);
    await drawer(page, false);
  }
  expect(bad).toEqual([]);
});

// P90: the light theme's contrast on the home, What's new, the site pages, the area pages, the drawer, each course home
// and the first reading page of each course, at phone width, every <details> open
test('sweep: light contrast', async ({ open }) => {
  test.setTimeout(300_000);
  const page = await open(PHONE);
  await setTheme(page, 'light');
  await calm(page);
  const firsts: string[] = await page.evaluate(() => {
    const seen: Record<string, number> = {}, out: string[] = [];
    document.querySelectorAll('.panel[data-kind="report"]').forEach(p => { const c = p.getAttribute('data-ctx')!; if (!seen[c]) { seen[c] = 1; out.push(p.id); } });
    return out;
  });
  const homes: string[] = await page.$$eval('.panel[data-kind="course"]', ps => ps.map(p => p.id));
  const site = ['home', 'new', 'changelog', 'backlog', 'coming'].filter(x => !routes.omit.includes(x));
  const areas: string[] = routes.all.filter((r: any) => r.kind === 'site' && r.id.startsWith('track-')).map((r: any) => r.id);
  const pids = [...site, ...areas, ...homes, ...firsts].filter(inRun);
  const bad: string[] = [];
  let worst: [number, string] = [99, ''], total = 0;
  const measure = async (name: string, scope: string) => {
    const r = await call(page, CONTRAST_JS, scope);
    total += r.n;
    if (r.min < worst[0]) worst = [r.min, `${name} ${r.minAt}`];
    if (r.nbad) bad.push(`contrast light ${name}: ${r.nbad} texts under 4.5:1 (3:1 large): ${r.bad.join('; ')}`);
  };
  for (const pid of pids) {
    await go(page, pid);
    await unfold(page);
    await calm(page);
    await measure(pid, `#${pid}`);
  }
  await drawer(page, true);
  // S-NAV1 step C: every group of the sub-nav shown at once (each area's, each course's), so every nav text is measured
  await page.evaluate(() => {
    document.querySelectorAll('.dunit').forEach(u => u.querySelector('.duh')!.setAttribute('aria-expanded', 'true'));
    document.querySelectorAll<HTMLDetailsElement>('#drawer details').forEach(d => d.open = true);
    document.querySelectorAll<HTMLElement>('#drawer .sub-nav, #drawer .sub-nav [data-navctx]').forEach(n => n.hidden = false);
  });
  await calm(page);
  await measure('drawer', '#drawer');
  console.log(`contrast (light, phone): ${total} texts on ${pids.length} panels and the drawer, lowest ${worst[0]}:1 (${worst[1]})`);
  expect(bad).toEqual([]);
});
