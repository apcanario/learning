// A built site on a server of its own, and a page of it in a browser that is the same for each: size, mode, motion, fonts, storage, clipboard.
import { readFileSync, existsSync, statSync } from 'node:fs';
import { createServer } from 'node:http';
import { extname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

export const KIT = resolve(fileURLToPath(new URL('..', import.meta.url)));
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2' };
const PROBE = readFileSync(new URL('probe.js', import.meta.url), 'utf8');
const FONTS = readFileSync(join(KIT, 'fonts', 'fonts.css'), 'utf8');

/** change(file, text): what a planted fault does to a file as it is served. folder(other): the files of another site, at the same address. */
export async function serve(folder, change) {
  let root = resolve(folder);
  const server = createServer((req, res) => {
    const name = decodeURIComponent(new URL(req.url, 'http://x').pathname).slice(1) || 'index.html', file = join(root, name);
    if (!file.startsWith(root + sep) || !existsSync(file) || !statSync(file).isFile()) return res.writeHead(404).end();
    const body = readFileSync(file);
    res.writeHead(200, { 'Content-Type': TYPES[extname(file)] ?? 'application/octet-stream' }).end(change ? change(name, body.toString()) : body);
  });
  await new Promise(done => server.listen(0, '127.0.0.1', done));
  return { url: `http://127.0.0.1:${server.address().port}/index.html`, folder: other => { root = resolve(other); }, stop: () => { server.closeAllConnections(); return new Promise(done => server.close(done)); } };
}

export const SIZES = {
  phone: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true },
  small: { viewport: { width: 360, height: 740 }, isMobile: true, hasTouch: true },
  tablet: { viewport: { width: 820, height: 1180 }, isMobile: true, hasTouch: true },
  side: { viewport: { width: 1180, height: 820 }, isMobile: true, hasTouch: true },
  laptop: { viewport: { width: 1366, height: 768 } },
  wide: { viewport: { width: 1440, height: 900 } },
};
/** want: { size, light, motion, script: false, storage: 'blocked' | 'full' | {key: value}, clipboard: 'refused' | 'none', without: a method of an element that the browser does not have, fail: a file that does not come, query } */
export async function open(browser, url, want = {}) {
  const ctx = await browser.newContext({ ...SIZES[want.size ?? 'phone'], colorScheme: want.light ? 'light' : 'dark', reducedMotion: want.motion ? 'no-preference' : 'reduce', javaScriptEnabled: want.script !== false });
  await ctx.route('**/fonts.googleapis.com/**', r => r.fulfill({ status: 200, contentType: 'text/css', body: FONTS }));
  await ctx.route('**/fonts.gstatic.com/**', r => {
    const file = join(KIT, 'fonts', new URL(r.request().url()).pathname.split('/').at(-1));
    return existsSync(file) ? r.fulfill({ status: 200, contentType: 'font/woff2', body: readFileSync(file), headers: { 'Access-Control-Allow-Origin': '*' } }) : r.abort();
  });
  const failing = { on: !!want.fail };
  if (want.fail) await ctx.route(`**/${want.fail}`, r => failing.on ? r.abort() : r.continue());
  await ctx.addInitScript(({ storage, clipboard }) => {
    if (storage === 'blocked') Object.defineProperty(window, 'localStorage', { get() { throw new DOMException('blocked', 'SecurityError'); } });
    else if (storage === 'full') Storage.prototype.setItem = () => { throw new DOMException('full', 'QuotaExceededError'); };
    else if (storage && !sessionStorage.getItem('put')) { sessionStorage.setItem('put', 1); for (const [k, v] of Object.entries(storage)) localStorage.setItem(k, v); }
    window.__copied = [];
    Object.defineProperty(navigator, 'clipboard', { configurable: true, value: clipboard === 'none' ? undefined : { writeText: t => clipboard === 'refused' ? Promise.reject(new DOMException('no', 'NotAllowedError')) : (window.__copied.push(t), Promise.resolve()) } });
  }, { storage: want.storage, clipboard: want.clipboard });
  if (want.without) await ctx.addInitScript(name => { delete Element.prototype[name]; }, want.without);
  if (want.script !== false) await ctx.addInitScript(PROBE);
  const page = await ctx.newPage(), errors = [];
  page.setDefaultTimeout(15000);
  page.on('pageerror', e => errors.push(`error: ${e.message}`));
  page.on('console', m => { if (m.type() === 'error') errors.push(`console: ${m.text().replace(/127\.0\.0\.1:\d+/g, 'site')}`); });
  await page.goto(url + (want.query ?? '') + (want.at ? '#' + want.at : ''));
  const settle = async () => {
    if (want.script === false) return;
    await page.waitForFunction(() => __front.ready());
    await page.evaluate(async () => { await document.fonts.ready; await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); });
  };
  await settle();
  return { page, ctx, errors, settle, failing, close: () => ctx.close() };
}
/** What a screen reader finds: role, name, value and states, in the order of the page. */
export async function tree(page) {
  const cdp = await page.context().newCDPSession(page);
  const { nodes } = await cdp.send('Accessibility.getFullAXTree');
  await cdp.detach();
  // Chromium gives them level by level: from the root down, each one with what is in it
  const by = new Map(nodes.map(n => [n.nodeId, n])), inOrder = [], walk = n => { inOrder.push(n); for (const id of n.childIds ?? []) if (by.has(id)) walk(by.get(id)); };
  nodes.filter(n => !by.has(n.parentId)).forEach(walk);
  return inOrder.filter(n => !n.ignored && !['InlineTextBox', 'none'].includes(n.role?.value)).map(n => [n.role?.value, n.name?.value, n.value?.value, ...(n.properties ?? []).filter(p => p.name !== 'url').map(p => `${p.name}=${p.value.value ?? (p.value.relatedNodes ?? []).length}`)].filter(x => x !== undefined && x !== '').join(' | '));
}
