// What the reading-page tests share (restructure C5, S2): the measuring JavaScript moved from verify.py, the values of
// the routes file, the panels they may visit, and the guards that keep a test from passing with nothing measured.
import * as fs from 'fs';
import * as path from 'path';
import type { Frame, Page } from '@playwright/test';
import { expect, routes, inRun, setTheme } from './site';

export const js = (name: string) => fs.readFileSync(path.join(__dirname, name + '.js'), 'utf-8').trim();
/** A moved string with the swell's pose function put back where verify.py concatenated it. */
export const posed = (name: string) => js(name).replace('__SWELL_AT__', () => js('swell_at'));
export const call = <T = any>(where: Page | Frame, fn: string, arg?: unknown): Promise<T> =>
  where.evaluate(`(${fn})(${arg === undefined ? '' : JSON.stringify(arg)})`);

export const reading = routes.expect.reading;
/** every unit and report of the shell, and those of this run */
export const reports: string[] = routes.all.filter((r: any) => r.kind === 'unit').map((r: any) => r.id);
export const runReports: string[] = reports.filter(inRun);
export const full = routes.mode === 'full';

/** A run or a routes file that names nothing, or a page the shell does not hold, would pass with nothing measured. */
export async function guardPages(page: Page, ids: string[]): Promise<void> {
  expect(routes.run.length, 'the run names no page').toBeGreaterThan(0);
  expect(routes.run.filter((id: string) => !routes.all.some((r: any) => r.id === id)), 'run ids that are no panel').toEqual([]);
  if (full) expect(ids.length, 'a full run with no page to check').toBeGreaterThan(0);
  const dom: string[] = await page.$$eval('.panel[data-kind="report"]', ps => ps.map(p => p.id));
  expect(dom.length, 'the shell holds no reading page').toBeGreaterThan(0);
  expect(ids.filter(id => !dom.includes(id)), 'ids that are no reading page of the shell').toEqual([]);
  expect(reports, 'the routes file and the shell do not name the same reading pages').toEqual(dom);
}

/** Every console error, the fonts.g ones too: the moved checks filtered none (the fixture's own check filters them). */
export function consoleErrors(page: Page): string[] {
  const errs: string[] = [];
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  page.on('pageerror', e => errs.push(String(e)));
  return errs;
}

export const shards = (n: number, want: number): number[] => Array.from({ length: Math.min(want, Math.max(n, 1)) }, (_, i) => i);

/** verify.py's way in: the theme back to dark, the page by its hash. */
export async function show(page: Page, pid: string, go: (p: Page, id: string) => Promise<void>): Promise<void> {
  await setTheme(page, 'dark');
  await go(page, pid);
}
