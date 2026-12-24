#!/usr/bin/env node
// The parts that came out of this site, each alone: its first example as a person copies it, and its bare markup in a shadow root, as the pages of the library show it.
//   npm run parts      in kit/. Exit 0: each line is as it must be.
import { existsSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { KIT } from './site.mjs';

const { chromium } = createRequire(join(KIT, 'package.json'))('@playwright/test');
const FROM = join(KIT, '..', 'docs/plans/learn-1/lib'), TYPES = { js: 'text/javascript', css: 'text/css' };
const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
let bad = 0, good = 0;
const is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) good++; else { bad++; console.log(`WRONG  ${what}\n     is   ${JSON.stringify(got)}\n     must ${JSON.stringify(want)}`); } };

async function page(body, { width = 390, height = 640, light, refuse } = {}) {
  const ctx = await browser.newContext({ viewport: { width, height }, colorScheme: light ? 'light' : 'dark' }), p = await ctx.newPage();
  p.on('pageerror', e => is('no error', e.message, ''));
  await p.addInitScript(no => { window.copied = []; Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: t => no ? Promise.reject(new Error('no')) : (window.copied.push(t), Promise.resolve()) } }); }, refuse);
  await p.route('http://copy.test/**', r => {
    const name = new URL(r.request().url()).pathname.slice(1), file = [join(FROM, name.slice(4)), join(KIT, name)].find(existsSync);
    return name === 'page.html' ? r.fulfill({ contentType: 'text/html', body: `<!doctype html><html lang="en"><meta charset="utf-8"><title>part</title>${body}</html>` }) : name.startsWith('lib/') && file ? r.fulfill({ contentType: TYPES[name.split('.').pop()], body: readFileSync(file) }) : r.fulfill({ status: 404 });
  });
  await p.goto('http://copy.test/page.html');
  const get = (fn, arg) => p.evaluate(fn, arg);
  return { p, get, rest: () => get(() => new Promise(done => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(done, 60))))), close: () => ctx.close() };
}
const file = name => readFileSync(join(FROM, 'parts', name), 'utf8');
/** The bare markup in a shadow root, with the look of nothing. */
const shadow = (name, parts, style = '') => `<div id="host"></div><script type="module">${parts.map(n => `import './lib/${n}.js';`).join('')}import { mount } from './lib/core.js';
const root = document.getElementById('host').attachShadow({ mode: 'open' }); root.innerHTML = ${JSON.stringify(`<style>${style}</style>${file(name)}`)}; window.root = root; window.heard = []; root.addEventListener('partchange', e => heard.push({ ...e.detail, group: e.detail.group && 1, link: undefined, closes: e.detail.closes?.length })); window.stop = mount(root);</script>`;

const cases = {
  async drawer() {
    const { p, get, rest, close } = await page(file('drawer.manual.html'), { width: 390 }), state = () => get(() => { const d = document.getElementById('menu'); return [d.hasAttribute('data-open'), d.getAttribute('aria-hidden'), document.querySelector('[data-drawer]').getAttribute('aria-expanded'), getComputedStyle(document.documentElement).overflowY]; });
    is('drawer: closed', await state(), [false, 'true', 'false', 'visible']);
    await p.click('[data-drawer]'); is('drawer: open', await state(), [true, 'false', 'true', 'hidden']);
    is('drawer: the focus is on its close button', await get(() => document.activeElement.dataset.el), 'close');
    await p.click('[data-el="head"] >> nth=1'); is('drawer: one group at a time', await get(() => [...document.querySelectorAll('[data-el="head"]')].map(h => h.getAttribute('aria-expanded'))), ['false', 'true']);
    await p.click('a[href="#looks"]'); is('drawer: a link closes it', await state(), [false, 'true', 'false', 'visible']); is('drawer: and is followed', await get(() => location.hash), '#looks');
    await p.click('[data-drawer]'); await p.mouse.click(380, 300); is('drawer: a tap beside it', [await state(), await get(() => 'drawer' in document.activeElement.dataset)], [[false, 'true', 'false', 'visible'], true]);
    await p.click('[data-drawer]'); await p.setViewportSize({ width: 900, height: 640 }); await rest(); is('drawer: at the side', await state(), [false, 'false', 'false', 'visible']);
    await p.setViewportSize({ width: 390, height: 640 }); await rest(); is('drawer: narrow again', await state(), [false, 'true', 'false', 'visible']); await close();
    const s = await page(shadow('drawer.html', ['drawer'], 'aside:not([data-open]){visibility:hidden}')); await s.p.click('[data-drawer]'); await s.p.keyboard.press('Escape');
    is('drawer, shadow root: says it before', await s.get(() => heard), [{ open: true, group: null }, { open: false, group: null }]);
    await s.get(() => root.addEventListener('partchange', e => e.preventDefault())); await s.p.click('[data-drawer]'); is('drawer: the app can refuse', await s.get(() => root.querySelector('aside').hasAttribute('data-open')), false); await s.close();
  },
  async contents() {
    const { get, rest, close } = await page(file('contents.on-this-page.html')), at = () => get(() => [...document.querySelectorAll('nav a')].map(a => a.getAttribute('aria-current')).join());
    is('contents: the first', await at(), 'true,,'); await get(() => document.getElementById('draw').scrollIntoView()); await rest(); is('contents: it follows', await at(), ',,true'); await get(() => scrollTo(0, 0)); await rest(); is('contents: and back', await at(), 'true,,'); await close();
    const s = await page(shadow('contents.html', ['contents'], '[data-el="pane"]{height:80px;overflow:auto;position:absolute;top:0}h3{margin:0}p{height:200px}'));
    await s.get(() => { root.querySelector('[data-el="pane"]').scrollTop = 230; }); await s.rest(); is('contents, shadow root: a pane that scrolls', await s.get(() => [root.querySelector('nav').dataset.at, heard.at(-1)?.by]), ['2', 'scroll']); await s.close();
  },
  async reader() {
    const { p, get, rest, close } = await page(file('reader.three-steps.html')), state = () => get(() => { const r = document.getElementById('text'); return [r.dataset.at, [...r.querySelectorAll('[data-el="step"]')].filter(s => s.checkVisibility()).length, r.querySelector('[data-el="number"]').textContent, r.querySelector('[data-el="title"]').textContent, r.querySelector('i').style.getPropertyValue('--at'), r.querySelector('[data-el="end"]').checkVisibility(), r.querySelector('details').open]; });
    is('reader: the first step', await state(), ['1', 1, '1', 'The land', '0.3333', false, false]);
    await p.click('section[data-on] a'); is('reader: next', await state(), ['2', 1, '2', 'The river', '0.6667', false, false]);
    await p.click('summary'); await p.click('ol li:nth-child(3) a'); is('reader: from the list', await state(), ['3', 1, '3', 'The city', '1.0000', true, false]);
    await p.reload(); await rest(); is('reader: where I was', (await state())[0], '3');
    await p.click('summary'); await p.click('[data-el="whole"]'); is('reader: all of it', await state(), ['3', 3, '3', 'The city', '1.0000', true, false]);
    await get(() => scrollTo(0, 0)); await rest(); await p.click('summary'); is('reader: the whole is on', await get(() => document.querySelector('[data-el="whole"]').getAttribute('aria-pressed')), 'true'); await p.click('[data-el="whole"]'); is('reader: one step again', (await state())[1], 1); await close();
    const s = await page(shadow('reader.html', ['button', 'contents', 'reader'])); await s.p.click('section a'); is('reader, shadow root', await s.get(() => [root.querySelector('article').dataset.at, heard]), ['2', [{ at: 2, count: 3, by: 'link' }]]);
    await s.get(() => root.addEventListener('partchange', e => e.preventDefault(), { once: true })); await s.p.click('section[data-on] a >> nth=1'); is('reader: the app can refuse', await s.get(() => root.querySelector('article').dataset.at), '2');
    await s.get(() => root.querySelector('section:last-of-type').remove()); await s.rest(); await s.p.click('section[data-on] a >> nth=0'); is('reader: a step is gone', await s.get(() => root.querySelector('i').style.getPropertyValue('--at')), '0.5000'); await s.close();
  },
  async wide() {
    const { get, rest, close } = await page(file('wide.table.html')), state = () => get(() => { const f = document.querySelector('[data-part]'); return [f.dataset.more ?? '', f.nextElementSibling.hidden]; });
    await rest(); is('wide: more at the right', await state(), ['r', false]); await get(() => { document.querySelector('[data-part]').scrollLeft = 50; }); await rest(); is('wide: on both sides', await state(), ['lr', false]);
    await get(() => { document.querySelector('[data-part]').scrollLeft = 9999; }); await rest(); is('wide: at the end', await state(), ['l', false]); await get(() => { document.querySelector('[data-part]').style.maxWidth = '2000px'; document.querySelector('[data-part]').style.width = '1200px'; }); await rest(); is('wide: all in view', await state(), ['', true]);
    await get(() => { const f = document.querySelector('[data-part]'); f.style.display = 'none'; }); await rest(); await get(() => { const f = document.querySelector('[data-part]'); f.style.cssText = 'width:300px'; }); await rest(); is('wide: hidden, then small', (await state())[1], false); await close();
  },
  async copy() {
    const { p, get, close } = await page(file('copy.command.html')); await p.click('button'); await p.click('button'); is('copy: one time, all of it', await get(() => [copied, document.querySelector('button').textContent]), [['python3 toolkit/ui/take.py copy --into lib'], 'Copied']); await p.waitForTimeout(1750); is('copy: its own words again', await get(() => [document.querySelector('button').textContent, document.querySelector('button').dataset.state ?? '']), ['Copy command', '']); await close();
    const s = await page(file('copy.command.html'), { refuse: true }); await s.p.click('button'); await s.rest(); is('copy: refused', await s.get(() => [String(getSelection()), document.querySelector('button').textContent]), ['python3 toolkit/ui/take.py copy --into lib', 'Selected: copy it by hand']); await s.close();
  },
  async more() {
    // what a fresh reader of the parts found, each one time
    const c = await page(`<div data-part="copy"><pre data-el="text">x</pre><button data-el="button">\n <svg width="9" height="9"></svg> <span>Copy it</span></button></div><script type="module">import './lib/copy.js'; import { mount } from './lib/core.js'; mount(document);</script>`), words = () => c.get(() => document.querySelector('button').innerText.trim());
    await c.p.click('button'); is('copy: a sign beside the words', await words(), 'Copied'); await c.p.waitForTimeout(1750); is('copy: and back', await words(), 'Copy it'); await c.close();
    const r = await page(file('reader.html') + `<script type="module">import './lib/reader.js'; import { mount } from './lib/core.js'; mount(document);</script>`); await r.get(() => { document.querySelector('article').dataset.at = '2.5'; }); await r.rest(); is('reader: a place that is no number of a step', await r.get(() => [document.querySelector('article').dataset.at, document.querySelectorAll('[data-on]').length]), ['2', 1]); await r.close();
    const w = await page(file('wide.table.html').replace('<div data-part', '<div dir="rtl" data-part')), side = () => w.get(() => document.querySelector('[data-part]').dataset.more); await w.rest(); is('wide, from right to left', await side(), 'l'); await w.get(() => { document.querySelector('[data-part]').scrollLeft = -9999; }); await w.rest(); is('wide, from right to left, the end', await side(), 'r'); await w.close();
    const d = await page(file('drawer.manual.html')); await d.get(() => { document.body.insertAdjacentHTML('beforeend', '<button data-drawer="menu" id="late">Menu</button>'); }); await d.rest(); is('drawer: an opener that comes later', await d.get(() => document.getElementById('late').getAttribute('aria-expanded')), 'false'); await d.close();
  },
  async theme() {
    for (const light of [false, true]) { const { p, get, close } = await page(file('theme.kept.html'), { light }), now = () => get(() => document.documentElement.dataset.theme ?? ''); is('theme: the system says it', await now(), ''); await p.click('button'); is('theme: the other one', await now(), light ? 'dark' : 'light'); await p.reload(); is('theme: kept', await now(), light ? 'dark' : 'light'); await p.click('button'); is('theme: and back', await now(), light ? 'light' : 'dark'); await close(); }
    const s = await page(shadow('theme.html', ['theme'])); await s.get(() => { root.querySelector('button').dataset.for = 'tile'; root.append(Object.assign(document.createElement('p'), { id: 'tile' })); }); await s.p.click('button'); is('theme, shadow root: one element', await s.get(() => [root.getElementById('tile').dataset.theme, document.documentElement.dataset.theme ?? '']), ['light', '']); await s.close();
  },
  async continue() {
    const { p, get, close } = await page(file('continue.course.html')), seen = () => get(() => [...document.querySelectorAll('#go a')].filter(a => a.checkVisibility()).map(a => a.textContent + ' ' + a.getAttribute('href'))); is('continue: begin', await seen(), ['Begin: 1 The land #u1']); await p.click('#u2 a'); await p.reload(); is('continue: a place', await seen(), ['Continue: 2 The river #u2']); await close();
  },
};
await Promise.all(Object.entries(cases).map(async ([name, run]) => { try { await run(); } catch (e) { bad++; console.log(`WRONG  ${name} stopped: ${e.message.split('\n').slice(0, 3).join(' ')}`); } }));
await browser.close();
console.log(`${good} right, ${bad} wrong`);
process.exitCode = bad ? 1 : 0;
