// The phone identity (check_phone_identity of verify.py, restructure C5, S6): at 320, 360 and 390 px the phone's views with
// the built site's inlined CSS, and again with the CSS of the merge base with origin/main swapped in by route: every
// element's box and computed style (lib/phone_dump.js, moved here as it was) must be equal. No pixels. The old check held
// them against one pinned commit; this one holds a branch against what it started from, so on main itself the two are the
// same. PHONE_CHANGE=<row> names a row that changes the phone on purpose: the differences are printed, not failed.
// PHONE_BASE=<ref> compares against another ref than origin/main. A full run only.
import { execFileSync } from 'child_process';
import * as fs from 'fs';
import * as path from 'path';
import { test, expect, routes, ready, KIT, SITE } from './lib/site';
import { js, call, full } from './lib/reading';

const DUMP_JS = js('phone_dump');
const VIEWS = [[320, 640, 'dark'], [360, 780, 'dark'], [390, 844, 'dark'], [390, 844, 'light']] as const;
const git = (...args: string[]) => execFileSync('git', args, { cwd: KIT, encoding: 'utf-8', maxBuffer: 1 << 26 });
const stripped = (css: string) => css.replace(/\/\*[\s\S]*?\*\//g, '');

/** The CSS the built shell holds and the same file at the merge base, the latter treated as the build treats it. */
function sheets(shell: string): { base: string; now: string; ref: string } {
  const want = process.env.PHONE_BASE || 'origin/main';
  const base = git('merge-base', 'HEAD', want).trim();
  const raw = fs.readFileSync(path.join(KIT, 'shell.css'), 'utf-8'), old = git('show', `${base}:kit/shell.css`)
    .replace(/^@import url\("https:\/\/fonts\.googleapis\.com[^\n]*\n/m, '');   // PV-9: a base before it asked Google for the faces that the shell links; no box depends on it
  for (const as of [stripped, (c: string) => c]) if (shell.includes(as(raw))) return { base, now: as(raw), ref: as(old) };
  throw new Error('the built shell does not inline kit/shell.css as build.py does (rebuild first)');
}

test('phone identity: boxes and styles as with the theme of the merge base', async ({ open, siteUrl }) => {
  if (!full) console.log('phone identity: a scoped run; not checked');
  test.skip(!full, 'a scoped run leaves the phone identity out');
  test.setTimeout(600_000);
  const shell = fs.readFileSync(path.join(SITE, 'index.html'), 'utf-8');
  const css = sheets(shell);
  expect(css.now.length, 'kit/shell.css is empty').toBeGreaterThan(1000);
  expect(css.ref.length, 'the merge base\'s shell.css is empty').toBeGreaterThan(1000);
  const old = shell.replace(css.now, () => css.ref);
  const nav = routes.expect.nav;
  const unit: string | undefined = nav.lead?.r['2.3'] ?? /<section class="panel[^"]*" id="(read-[^"]+)"/.exec(shell)?.[1];
  // the home, the first area page, a course home, a reading page and What's new; the reading page's drawer open too
  const pages: string[] = [...new Set<string>(['home', ...nav.areaIds.slice(0, 1), ...nav.framePages.slice(1 + Math.min(1, nav.areaIds.length)).slice(0, 1), ...(unit ? [unit] : []), 'new'])];
  expect(unit, 'the shell holds no reading page').toBeTruthy();
  expect(pages.filter(p => !shell.includes(`id="${p}"`)), 'views that are no panel of the shell').toEqual([]);
  expect(pages.length, 'fewer than three views to compare').toBeGreaterThan(2);

  let swapped = 0;   // a route that never answers would compare the built site with itself
  async function measure(swap: boolean, width: number, height: number, theme: 'dark' | 'light'): Promise<Record<string, string>> {
    const page = await open({ width, height, mobile: true, scale: 1, scheme: theme, start: false,
      before: async ctx => { if (swap) await ctx.route(siteUrl, r => { swapped++; return r.fulfill({ status: 200, contentType: 'text/html; charset=utf-8', body: old }); }); } });
    await page.goto(siteUrl + '#home'); await page.waitForTimeout(200);
    await page.evaluate(([k, t]) => localStorage.setItem(k, t), [routes.themeKey, theme]);
    const got: Record<string, string> = {};
    const dump = async (name: string) => {
      const d = await call<[number, number, unknown[]]>(page, DUMP_JS);
      expect(d[2].length, `${name}: nothing measured`).toBeGreaterThan(10);
      got[name] = JSON.stringify(d);
    };
    for (const pid of pages) {
      await page.goto(siteUrl + '#' + pid); await page.reload(); await ready(page); await page.waitForTimeout(500);
      await dump(pid);
      if (pid === unit) {
        await page.evaluate(() => document.getElementById('menuB')!.click()); await page.waitForTimeout(500);
        await dump(pid + ' drawer');
      }
    }
    await page.context().close();
    return got;
  }

  const bad: string[] = [];
  let n = 0, retried = 0;
  for (const [width, height, theme] of VIEWS) {
    let a: Record<string, string> = {}, b: Record<string, string> = {}, diff: string[] = [];
    for (let k = 0; k < 3; k++) {   // as before: a difference must show in three tries
      const before = swapped;
      a = await measure(true, width, height, theme);
      expect(swapped, 'the merge base\'s theme was never swapped in').toBeGreaterThan(before);
      b = await measure(false, width, height, theme);
      diff = Object.keys(a).filter(p => a[p] !== b[p]);
      if (!diff.length) break;
      retried++;
    }
    expect(Object.keys(a).length, 'no view compared').toBe(pages.length + 1);
    n += Object.keys(a).length;
    for (const p of diff) {
      const la = JSON.parse(a[p]), lb = JSON.parse(b[p]);
      const i = la[2].findIndex((x: unknown, j: number) => JSON.stringify(x) !== JSON.stringify(lb[2][j]));
      const first = i >= 0 ? `${JSON.stringify(la[2][i])} -> ${JSON.stringify(lb[2][i])}` : la[2].length !== lb[2].length ? `${la[2].length} -> ${lb[2].length} elements` : `the page ${la.slice(0, 2)} -> ${lb.slice(0, 2)}`;
      bad.push(`phone identity ${width}x${height} ${theme} #${p}: the layout differs from the merge base (${css.base.slice(0, 7)}) in three tries; first: ${first.slice(0, 300)}`);
    }
  }
  console.log(`phone identity: ${n} views (${pages.join(', ')}, a reading page's drawer open; ${VIEWS.map(v => `${v[0]}x${v[1]} ${v[2]}`).join(', ')}), merge base ${css.base.slice(0, 7)}, `
    + `${css.now === css.ref ? 'its theme is the built one, so nothing can differ' : 'its theme differs from the built one'}: ${bad.length} differ; ${retried} retries`);
  if (process.env.PHONE_CHANGE && bad.length) return console.log(`phone identity: ${process.env.PHONE_CHANGE} changes the phone on purpose:\n` + bad.join('\n'));
  expect(bad).toEqual([]);
});
