// The one fixture of every Playwright test of the built site (restructure C5, S0). It solves these once:
//  1. fonts: the two Google hosts are answered from kit/fonts/, as verify.py does
//  2. waiting: go() sets the hash and waits for READY_JS (ready.js, shared with verify.py); never a fixed wait
//  3. themes: a colour scheme is always set (dark, the site's default); setTheme() does what the toggle does
//  4. editions: the site folder, the theme key and the fonts come from .verify-routes.json (EDITION must agree)
//  5. state: a fetched panel stays in the DOM, so start every selector at #<panel>; every open() is a fresh context
//  6. phones and tablets: isMobile, hasTouch, deviceScaleFactor 3
//  7. motion: reduced, unless the test asks for it
//  8. errors: a console error or page error fails the test (but for one naming fonts.g)
import { test as base, expect, type BrowserContext, type Page } from '@playwright/test';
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

export type Size = { width: number; height: number; mobile: boolean; motion?: boolean };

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
    const errors: string[] = [];
    await use(async ({ width, height, mobile, motion }: Size) => {
      const ctx = await browser.newContext({
        viewport: { width, height }, deviceScaleFactor: mobile ? 3 : 1, isMobile: mobile, hasTouch: mobile,
        colorScheme: 'dark', reducedMotion: motion ? 'no-preference' : 'reduce',
      });
      contexts.push(ctx);
      await ctx.route('**/fonts.googleapis.com/**', r => r.fulfill({ status: 200, contentType: 'text/css', body: routes.fontCss }));
      await ctx.route('**/fonts.gstatic.com/**', r => {
        const url = r.request().url(), file = path.join(KIT, 'fonts', url.slice(url.lastIndexOf('/') + 1));
        if (url.includes('/learning-vendored/') && file.endsWith('.woff2') && fs.existsSync(file))
          return r.fulfill({ status: 200, contentType: 'font/woff2', body: fs.readFileSync(file), headers: { 'Access-Control-Allow-Origin': '*' } });
        return r.abort();
      });
      const page = await ctx.newPage();
      page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
      page.on('pageerror', e => errors.push(String(e)));
      await page.goto(siteUrl + '#home');
      await settle(page, 'home');
      return page;
    });
    for (const c of contexts) await c.close();
    expect(errors.filter(e => !e.includes('fonts.g')), 'console errors').toEqual([]);
  },
});

export { expect };
