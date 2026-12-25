// The section separators (P94; check_seps of verify.py, restructure C5, S2). SEP_JS (lib/sep.js, moved as it was) on:
//  - every reading page of the run at 390 px, dark, under reduced motion;
//  - a fixed sample (routes: in each area the shortest and the longest reading page) at 320, 390, 768 and 1280 px, dark
//    and light, under reduced motion and with motion allowed (the move, and the lines inside the frame at five poses).
//    A scoped run gives the full matrix to every page it holds: the changed ones.
// What can slip through: docs/archive/2026-12-22-C5-S2-agreement.md.
import type { Page } from '@playwright/test';
import { test, expect, inRun, go, setTheme, routes } from './lib/site';
import { posed, call, reading, runReports, reports, guardPages, consoleErrors, shards, full, show } from './lib/reading';

const SEP_JS = posed('sep');
const WIDTHS = [['phone320', 320, 640, true], ['phone', 390, 844, true], ['tablet', 768, 1024, true], ['desktop', 1280, 800, false]] as const;
const matrix: string[] = full ? (reading.sample as string[]).filter(inRun) : runReports;
const SHARDS = shards(runReports.length, 8);
const NONE = 'no unit or report changed since the last passed run; left out of this scoped run';

type Tot = { secs: number; seps: number; none: number; poses: number; low: number };
async function look(page: Page, pid: string, name: string, theme: string, motion: boolean, bad: string[], tot: Tot): Promise<void> {
  await page.emulateMedia({ reducedMotion: motion ? 'no-preference' : 'reduce' }); await page.waitForTimeout(20);
  const r = await call(page, SEP_JS, [pid, reading.poses, reading.btime, motion]);
  const tag = `${pid} ${name} ${theme}${motion ? ' motion' : ''}`;
  bad.push(...r.bad.slice(0, 3).map((b: string) => `${tag}: ${b}`));
  if (r.scroll?.[0] > r.scroll?.[1]) bad.push(`${tag}: the page is ${r.scroll[0]} px wide on a ${r.scroll[1]} px screen`);
  if (motion) {
    const phs: number[] = [...r.ph].sort((a, b) => a - b), n = phs.length;
    const close = phs.slice(1).map((b, i) => [phs[i], b]).filter(([a, b]) => b - a < .9 / Math.max(n, 1));
    if (close.length || phs.some(x => x === null || Number.isNaN(x))) bad.push(`${tag}: separators share or lack a phase (${close.slice(0, 3).join(' ')})`);
    if (r.minclear !== undefined) tot.low = Math.min(tot.low, r.minclear);
    tot.poses += r.poses * r.seps;
  }
  tot.secs += r.secs; tot.seps += r.seps; tot.none += r.none;
}
const zero = (): Tot => ({ secs: 0, seps: 0, none: 0, poses: 0, low: 1e9 });
function judge(bad: string[], errs: string[]) {
  expect(bad.slice(0, 30), `${bad.length} faults`).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
}

test('separators: the sample names reading pages, two in each area, or the one that it has', async ({ open }) => {
  const page = await open({ width: 390, height: 844, mobile: true });
  await guardPages(page, reading.sample);
  expect(reading.tracks.length, 'the routes file names no area').toBeGreaterThan(0);
  // backlog 52: an area with one reading page gives that one
  for (const area of reading.tracks) {
    const has: string[] = reading.trackPages[area];
    expect(has.length, `${area}: the routes file names no reading page`).toBeGreaterThan(0);
    expect(new Set(reading.sample.filter((id: string) => has.includes(id))).size, `the sample of ${area}, which has ${has.length} reading pages`).toBe(Math.min(2, has.length));
  }
  expect(new Set(reading.sample).size, 'a page of the sample is in no area').toBe(reading.tracks.reduce((n: number, a: string) => n + Math.min(2, reading.trackPages[a].length), 0));
  expect(reading.poses.length, 'no pose').toBeGreaterThan(0);
});

for (const shard of SHARDS) test(`separators: every page, phone dark ${shard + 1}/${SHARDS.length}`, async ({ open }) => {
  test.setTimeout(600_000);
  const page = await open({ width: 390, height: 844, mobile: true });
  await guardPages(page, runReports);
  test.skip(!runReports.length, NONE);
  const errs = consoleErrors(page), bad: string[] = [], tot = zero();
  const mine = runReports.filter((_, i) => i % SHARDS.length === shard);
  for (const pid of mine) { await show(page, pid, go); await look(page, pid, 'phone', 'dark', false, bad, tot); }
  console.log(`separators ${shard + 1}/${SHARDS.length}: ${mine.length} reading pages at 390 px dark, ${tot.secs} sections, ${tot.seps} separators, ${tot.none} sections without a paragraph`);
  expect(tot.seps, 'no separator measured').toBeGreaterThan(0);
  judge(bad, errs);
  expect(tot.seps + tot.none, 'sections counted neither with nor without a separator').toBe(tot.secs);
});

for (const [name, width, height, mobile] of WIDTHS) test(`separators: the sample, ${name}, dark and light, with and without motion`, async ({ open }) => {
  test.setTimeout(600_000);
  const page = await open({ width, height, mobile, motion: true });
  await guardPages(page, reading.sample);
  expect(routes.run.length).toBeGreaterThan(0);
  if (full) expect(matrix.length, 'the sample is empty').toBeGreaterThan(0);
  test.skip(!matrix.length, NONE);
  expect(matrix.filter(id => !reports.includes(id))).toEqual([]);
  const errs = consoleErrors(page), bad: string[] = [], tot = zero();
  for (const pid of matrix) {
    await show(page, pid, go);
    for (const theme of ['dark', 'light'] as const) {
      if (theme === 'light') await setTheme(page, 'light');
      for (const motion of [false, true]) await look(page, pid, name, theme, motion, bad, tot);
    }
  }
  console.log(`separators ${name}: ${matrix.length} pages, ${tot.seps} separator looks, ${tot.poses} poses with motion, the closest line ${tot.low.toFixed(1)} px from its frame`);
  expect(tot.seps, 'no separator measured').toBeGreaterThan(0);
  expect(tot.poses, 'no separator posed').toBeGreaterThan(0);
  judge(bad, errs);
});
