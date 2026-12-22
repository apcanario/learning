// What the navigation and layout tests share (restructure C5, S4): the expected values of the routes file, the measured
// strings moved from verify.py, the guards that keep a test from passing with nothing measured, and Python's way of
// printing a value, so a fault reads as it did in verify.py.
import * as fs from 'fs';
import { webkit, type Frame, type Page } from '@playwright/test';
import { test, expect, routes, ready, type Size } from './site';
import { full } from './reading';

export const nav = routes.expect.nav;
export const omit: string[] = routes.omit;
export const academy = routes.edition === 'academy';
export const allIds: string[] = routes.all.map((r: any) => r.id);
export const sel = (s: unknown) => JSON.stringify(s);

/** repr() of a Python value, for the parts of a fault string that verify.py built with an f-string. */
export function py(v: any): string {
  if (v === null || v === undefined) return 'None';
  if (v === true) return 'True';
  if (v === false) return 'False';
  if (typeof v === 'string') {
    const q = v.includes("'") && !v.includes('"') ? '"' : "'";
    return q + v.replace(/\\/g, '\\\\').replace(/\n/g, '\\n').replace(new RegExp(q, 'g'), '\\' + q) + q;
  }
  if (Array.isArray(v)) return `[${v.map(py).join(', ')}]`;
  if (typeof v === 'object') return `{${Object.entries(v).map(([k, x]) => `${py(k)}: ${py(x)}`).join(', ')}}`;
  return String(v);
}
/** A list of Python tuples. */
export const tuples = (l: any[][]) => `[${l.map(t => `(${t.map(py).join(', ')})`).join(', ')}]`;
export const same = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);
export const active = (where: Page | Frame) => where.evaluate(() => [...document.querySelectorAll<HTMLElement>('.panel')].find(p => !p.hidden)!.id);

/** These checks open a fixed set of pages; verify.py's scoped run leaves them to smoke.spec.ts. */
export function fullOnly(what: string): void {
  if (!full) console.log(`${what}: a scoped run; not checked (smoke.spec.ts walks home to unit and back)`);
  test.skip(!full, 'a scoped run: smoke.spec.ts walks home to unit and back');
}

/** A list that is empty, or that names what is no page of the site, would pass with nothing measured. */
export function guardList(name: string, ids: string[]): void {
  expect(ids?.length, `the routes file names no page in ${name}`).toBeGreaterThan(0);
  expect(ids.filter(id => !allIds.includes(id)), `${name}: ids that are no page of the site`).toEqual([]);
}

/** The same, held against the shell itself. */
export async function guardDom(page: Page, name: string, ids: string[]): Promise<void> {
  const dom: string[] = await page.$$eval('.panel', ps => ps.map(p => p.id));
  expect(ids.filter(id => !dom.includes(id)), `${name}: ids that are no panel of the shell`).toEqual([]);
}

/** verify.py's new_page: the home loaded, 300 ms, then [clientWidth, scale]; every console and page error from before
 * the load on, none filtered. */
export async function newPage(open: (s: Size) => Promise<Page>, url: string, size: Size): Promise<{ page: Page; lay: number[]; errs: string[] }> {
  const page = await open({ ...size, start: false });
  const errs: string[] = [];
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  page.on('pageerror', e => errs.push(String(e)));
  await page.goto(url + '#home'); await page.waitForTimeout(300);
  return { page, errs, lay: await page.evaluate(() => [document.documentElement.clientWidth, visualViewport!.scale]) };
}

/** verify.py's way to a panel in these checks: the hash, READY_JS, then its own wait. */
export async function hash(page: Page, id: string, wait = 0): Promise<void> {
  await page.evaluate((h) => { location.hash = h; }, id);
  await ready(page);
  if (wait) await page.waitForTimeout(wait);
}

/** The sidebar's width in px: 240 in the tablet landscape layout from 1100 px, clamp(240px, 18vw, 300px) on a desktop. */
export function layoutOf(w: number, h: number): string {
  if (w < 768) return 'phone';
  if (w < 900) return 'portrait';
  if (w < 1100) return 'landscape';   // the drawer (step C, NEEDS PEDRO 1)
  return h < 860 ? 'landscape-side' : 'desktop';
}
export function sidePx(w: number, h: number): number {
  const k = layoutOf(w, h);
  return k === 'landscape-side' ? 240 : k === 'desktop' ? Math.min(300, Math.max(240, .18 * w)) : 0;
}

/** A list of faults that prints each one as it is found: a later step that throws (a click on a button the fault hid)
 * does not take the fault with it. */
export function faultList(): string[] {
  const list: string[] = [], push = list.push.bind(list);
  // not enumerable: toEqual([]) would see an own property and call an empty list unequal
  Object.defineProperty(list, 'push', { value: (...found: string[]) => { for (const f of found) console.log('fault: ' + f); return push(...found); } });
  return list;
}

export const webkitHere = () => fs.existsSync(webkit.executablePath());
/** history.spec.ts and pause.spec.ts run again in WebKit (project `webkit`); without WebKit that rerun is skipped, never passed. */
export function needsWebkit(): void {
  test.skip(({ browserName }) => browserName === 'webkit' && !webkitHere(), 'webkit is not installed here: left to an iPhone (P-NAV3)');
}
