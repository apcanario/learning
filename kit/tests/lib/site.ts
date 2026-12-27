// The one fixture of every Playwright test of the built site (restructure C5, S0). It solves these once:
//  1. fonts and other servers: a request to a server that is not the site's fails the test (PV-9: privacy.html says that there is none).
//     Only for a brand that takes its fonts from Google the two hosts are answered from kit/fonts/
//  2. waiting: go() sets the hash and waits for READY_JS (ready.js, shared with verify.py); never a fixed wait
//  3. themes: a colour scheme is always set (dark, the site's default); setTheme() does what the toggle does
//  4. editions: the site folder, the theme key and the fonts come from .verify-routes.json (EDITION must agree)
//  5. state: a fetched panel stays in the DOM, so start every selector at #<panel>; every open() is a fresh context
//  6. phones and tablets: isMobile, hasTouch, deviceScaleFactor 3
//  7. motion: reduced, unless the test asks for it
//  8. errors: a console error or page error fails the test (but for one naming fonts.g where the brand takes its fonts there, or the text a test allows)
import { test as base, expect, type BrowserContext, type Frame, type Page } from '@playwright/test';
import * as fs from 'fs';
import * as http from 'http';
import * as path from 'path';
import type { AddressInfo } from 'net';

export const KIT = path.resolve(__dirname, '..', '..');
const ROUTES = path.join(KIT, '.verify-routes.json');
if (!fs.existsSync(ROUTES)) throw new Error('kit/.verify-routes.json is missing: run `python3 verify_scope.py --routes` in kit/ (or `python3 verify.py`)');
export const routes = JSON.parse(fs.readFileSync(ROUTES, 'utf-8'));
if (process.env.EDITION && process.env.EDITION !== routes.edition)
  throw new Error(`.verify-routes.json is for edition ${routes.edition}: run \`python3 verify_scope.py --routes --edition ${process.env.EDITION}\``);
export const SITE = path.join(KIT, routes.site);

/** Is this page part of the run? (the scope's own set: all in a full run, else the changed pages, ALWAYS and the area pages) */
export const inRun = (id: string): boolean => routes.run.includes(id);

const READY_JS = fs.readFileSync(path.join(__dirname, 'ready.js'), 'utf-8').trim();
const TYPES: Record<string, string> = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.woff2': 'font/woff2', '.epub': 'application/epub+zip',
};

// allow: console errors with this text are expected (the failed fetch of the split test)
// scheme, scale, before and start (S4): a light system theme; a device scale that is not the phone's 3; a route or init
// script set before the first load; start: false for a test that does its own first load
export type Size = { width: number; height: number; mobile: boolean; motion?: boolean; allow?: string;
  scheme?: 'dark' | 'light'; scale?: number; before?: (ctx: BrowserContext) => Promise<unknown>; start?: false };

/** READY_JS alone, as verify.py's ready(): the visible panel holds its content. For a page or a frame. */
export async function ready(where: Page | Frame): Promise<void> {
  await where.waitForFunction(`(${READY_JS})()`, undefined, { timeout: 15000 });
}

/** [visible panel, anchor found, anchor top, page at its foot] (lib/settle.js); P-DEC11: lands() as verify.py's. */
export type Landing = [string, boolean, number | null, boolean];
export const lands = (s: Landing): boolean => !!s[1] && s[2] !== null && ((s[2] >= -5 && s[2] <= 200) || s[3]);

/** Open URL#h on a fresh load and measure once the anchor has settled; one retry when it has not landed (P56). */
export async function fresh(page: Page, url: string, h: string, settleJs: string, retried: string[]): Promise<Landing> {
  let sec!: Landing;
  for (const attempt of [0, 1]) {
    await page.goto(url + '#' + h); await page.reload(); await ready(page);
    sec = await page.evaluate(`(${settleJs})(${JSON.stringify(h)})`);
    if (lands(sec)) return sec;
    if (!attempt) retried.push(`#${h} (top ${sec[2]})`);
  }
  return sec;
}

export async function settle(page: Page, id?: string): Promise<void> {
  // the panel named is the one shown (the hash change is a later task), then READY_JS
  if (id) await page.waitForFunction((want) => [...document.querySelectorAll<HTMLElement>('.panel')].find(p => !p.hidden)?.id === want, id, { timeout: 15000 });
  await page.waitForFunction(`(${READY_JS})()`, undefined, { timeout: 15000 });
  await page.evaluate(async () => { await document.fonts.ready; await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); });
}

export async function go(page: Page, id: string): Promise<void> {
  await page.evaluate((h) => { location.hash = h; }, id);
  await settle(page, id);
}

export async function setTheme(page: Page, theme: 'dark' | 'light'): Promise<void> {
  await page.evaluate(([key, t]) => { if (t === 'light') { localStorage.setItem(key, 'light'); document.documentElement.setAttribute('data-theme', 'light'); } else { localStorage.removeItem(key); document.documentElement.removeAttribute('data-theme'); } }, [routes.themeKey, theme]);
}

export const test = base.extend<{ open: (size: Size) => Promise<Page> }, { siteUrl: string }>({
  // the site over local HTTP, as the artifact and Pages serve it: one server a worker
  siteUrl: [async ({}, use) => {
    const server = http.createServer((req, res) => {
      const file = path.join(SITE, decodeURIComponent(new URL(req.url!, 'http://x').pathname));
      if (!file.startsWith(SITE + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404); res.end(); return; }
      res.writeHead(200, { 'Content-Type': TYPES[path.extname(file)] || 'application/octet-stream' });
      res.end(fs.readFileSync(file));
    });
    await new Promise<void>(done => server.listen(0, '127.0.0.1', done));
    await use(`http://127.0.0.1:${(server.address() as AddressInfo).port}/index.html`);
    server.closeAllConnections();
    await new Promise(done => server.close(done));
  }, { scope: 'worker' }],

  open: async ({ browser, siteUrl }, use) => {
    const contexts: BrowserContext[] = [];
    const fontsElsewhere = routes.fontsHref.includes('//'), own = new URL(siteUrl).origin + '/';
    const errors: string[] = [], allowed: string[] = fontsElsewhere ? ['fonts.g'] : [], asked = new Set<string>();
    await use(async ({ width, height, mobile, motion, allow, scheme, scale, before, start }: Size) => {
      if (allow) allowed.push(allow);
      const ctx = await browser.newContext({
        viewport: { width, height }, deviceScaleFactor: scale ?? (mobile ? 3 : 1), isMobile: mobile, hasTouch: mobile,
        colorScheme: scheme ?? 'dark', reducedMotion: motion ? 'no-preference' : 'reduce',
      });
      contexts.push(ctx);
      ctx.on('request', r => { if (/^(https?|wss?):/.test(r.url()) && !r.url().startsWith(own)) asked.add(new URL(r.url()).origin); });
      if (fontsElsewhere) await ctx.route('**/fonts.googleapis.com/**', r => r.fulfill({ status: 200, contentType: 'text/css', body: routes.fontCss }));
      if (fontsElsewhere) await ctx.route('**/fonts.gstatic.com/**', r => {
        const url = r.request().url(), file = path.join(KIT, 'fonts', url.slice(url.lastIndexOf('/') + 1));
        if (url.includes('/learning-vendored/') && file.endsWith('.woff2') && fs.existsSync(file))
          return r.fulfill({ status: 200, contentType: 'font/woff2', body: fs.readFileSync(file), headers: { 'Access-Control-Allow-Origin': '*' } });
        return r.abort();
      });
      if (before) await before(ctx);
      const page = await ctx.newPage();
      page.setDefaultTimeout(30000);   // Python Playwright's default, as verify.py ran (Node has none: a click would wait out the test)
      page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', e => errors.push(String(e)));
      if (start !== false) {
        await page.goto(siteUrl + '#home');
        await settle(page, 'home');
      }
      return page;
    });
    for (const c of contexts) await c.close();
    if (!fontsElsewhere) expect([...asked], 'servers asked that are not the site').toEqual([]);
    expect(errors.filter(e => !allowed.some(a => e.includes(a))), 'console errors').toEqual([]);
  },
});

export { expect };
