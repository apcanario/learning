#!/usr/bin/env node
// What a reader has on the device stays: the old site is read for a while, then the new one comes at the same address, in the same browser. And the other way round.
//   npm run kept                   the site of the commit in known.json, then this folder
//   npm run kept -- <folder>       another old site
// Exit 0: the stored data and the place, the menu, the mode and the way to go on are what the old site left.
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { KIT, open, serve } from './site.mjs';

const { chromium } = createRequire(join(KIT, 'package.json'))('@playwright/test');
const { base } = JSON.parse(readFileSync(new URL('known.json', import.meta.url), 'utf8')), to = join(tmpdir(), 'academy-front', base);
if (!process.argv[2] && !existsSync(join(to, 'kit/academy/index.html'))) { mkdirSync(to, { recursive: true }); execFileSync('sh', ['-c', 'git archive "$1" kit/academy | tar -x -C "$2"', 'sh', base, to], { cwd: join(KIT, '..') }); }
const OLD = process.argv[2] ?? join(to, 'kit/academy'), NEW = join(KIT, 'academy');
const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
let bad = 0, good = 0;
const is = (what, got, want) => { if (JSON.stringify(got) === JSON.stringify(want)) good++; else { bad++; console.log(`WRONG  ${what}\n     is   ${JSON.stringify(got)}\n     must ${JSON.stringify(want)}`); } };

/** Read in `first`, then the files of `then` come to the same address. */
async function change(name, first, then, size) {
  const site = await serve(first), s = await open(browser, site.url, { size, at: 'greece' }), { page } = s;
  const go = async id => { await page.evaluate(h => { location.hash = h; }, id); await s.settle(); };
  const tap = async on => { await page.locator(on).filter({ visible: true }).first().click(); await s.settle(); await page.waitForTimeout(300); };
  const menu = async () => { if (size === 'phone') await tap('#menuB'); };
  await menu(); await tap(':nth-match(#drawer [data-navctx]:not([hidden]) .duh, 3)'); if (size === 'phone') await tap('#closeB');
  await go('m73-3'); await go('read-dd-sp3'); await tap('#read-dd-sp3 .stepbar summary'); await tap('#read-dd-sp3 .seclist li:nth-child(5) a');
  await go('brand-a'); await menu(); await tap(':nth-match(#drawer [data-navctx]:not([hidden]) .duh, 2)'); if (size === 'phone') await tap('#closeB');
  await tap('#themeB');
  // all that a reader finds again: each place after a new load
  const found = async () => {
    const out = { store: await page.evaluate(() => Object.fromEntries(Object.keys(localStorage).sort().map(k => [k, localStorage.getItem(k)]))) };
    for (const id of ['greece', 'brand-a', 'read-dd-sp3', 'm73']) {
      await page.goto('about:blank'); await page.goto(`${site.url}#${id}`); await s.settle();
      const { y, panel, theme, groups, bar, sections, buttons, here } = await page.evaluate(() => __front.state());
      out[id] = { y, panel, theme, groups, bar, sections, buttons, here };
    }
    return out;
  };
  const before = await found(), keys = Object.keys(before.store);
  is(`${name}: there is something to keep`, ['hellas-theme', 'hellas-units-open', 'hellas-reports-tab', 'pm-sec-m73', 'pm-sec-read-dd-sp3'].filter(k => !keys.includes(k)), []);
  is(`${name}: the places are not the first ones`, [before.m73.sections, before['read-dd-sp3'].sections, before.store['hellas-theme']], ['4', '5', 'light']);
  // the last look is a visit too: the data as it is now
  const now = () => page.evaluate(() => Object.fromEntries(Object.keys(localStorage).sort().map(k => [k, localStorage.getItem(k)])));
  const left = await now(); site.folder(then);
  await page.goto('about:blank'); await page.goto(`${site.url}#home`); await s.settle();
  is(`${name}: the other site is there`, await page.evaluate(() => document.documentElement.outerHTML.length > 0 && fetch('index.html').then(r => r.text()).then(t => t.length)), readFileSync(join(then, 'index.html'), 'utf8').length);
  is(`${name}: the data, one visit later`, await now(), left);
  const after = await found(); for (const k of ['greece', 'brand-a', 'read-dd-sp3', 'm73']) is(`${name}: ${k}`, after[k], before[k]);
  is(`${name}: the data after each place`, await now(), left); is(`${name}: no error`, s.errors, []);
  await s.close(); await site.stop();
}
await Promise.all(['phone', 'laptop'].flatMap(size => [change(`old then new, ${size}`, OLD, NEW, size), change(`new then old, ${size}`, NEW, OLD, size)]).map(p => p.catch(e => { bad++; console.log(`WRONG  stopped: ${e.message.split('\n').slice(0, 4).join(' ')}`); })));
/** A browser from before checkVisibility() (Safari has it since 17.4): the menu gives the focus back, and "Whole unit" goes on and off. */
async function before() {
  const site = await serve(NEW), s = await open(browser, site.url, { size: 'phone', at: 'greece', without: 'checkVisibility' }), { page } = s;
  const tap = async on => { await page.locator(on).first().click(); await s.settle(); await page.waitForTimeout(300); }, U = '#m73';
  await tap('#menuB'); await tap('#closeB'); is('an older browser: the focus after the menu', await page.evaluate(() => document.activeElement.id), 'menuB');
  await page.evaluate(() => { location.hash = 'm73-3'; }); await s.settle(); const at = () => page.evaluate(() => { const h = document.querySelector('#m73 .sec[data-on] h2'); return [document.querySelectorAll('#m73 .sec[data-on]').length, h.getBoundingClientRect().top >= 0 && h.getBoundingClientRect().top < 300]; });
  for (let i = 0; i < 2; i++) { await tap(`${U} .stepbar summary`); await tap(`${U} .stepbar .whole`); }
  is('an older browser: the whole on and off', await at(), [1, true]); is('an older browser: no error', s.errors, []);
  await s.close(); await site.stop();
}
await before().catch(e => { bad++; console.log(`WRONG  stopped: ${e.message.split('\n').slice(0, 4).join(' ')}`); });
await browser.close();
console.log(`${good} right, ${bad} wrong`);
process.exit(bad ? 1 : 0);
