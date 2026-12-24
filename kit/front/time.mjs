#!/usr/bin/env node
// What a move from page to page costs, the old site beside the new one: a phone, the processor 6 times slower, after 40 units. The two take turns, so a busy machine is in both.
//   npm run time -- <folder of the old site>
import { createRequire } from 'node:module';
import { join } from 'node:path';
import { KIT, open, serve } from './site.mjs';

const { chromium } = createRequire(join(KIT, 'package.json'))('@playwright/test');
const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const sites = [];
for (const [name, folder] of [['old', process.argv[2]], ['new', join(KIT, 'academy')]]) {
  const s = await open(browser, (await serve(folder)).url, { size: 'phone', at: 'home' }), cdp = await s.ctx.newCDPSession(s.page);
  const ids = await s.page.evaluate(() => [...document.querySelectorAll('.panel[data-kind="report"]')].slice(0, 40).map(p => p.id));
  for (const id of ids) { await s.page.evaluate(h => { location.hash = h; }, id); await s.settle(); }
  await cdp.send('Performance.enable'); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 6 });
  sites.push({ name, s, cdp, ids, all: [], script: 0, style: 0 });
}
const read = async o => Object.fromEntries((await o.cdp.send('Performance.getMetrics')).metrics.map(m => [m.name, m.value * 1000]));
const MOVES = 24;
for (let i = 0; i < MOVES; i++) for (const o of i % 2 ? sites : [...sites].reverse()) {
  const a = await read(o);
  o.all.push(await o.s.page.evaluate(id => new Promise(done => { const t = performance.now(); location.hash = id; requestAnimationFrame(() => setTimeout(() => done(performance.now() - t))); }), o.ids[(i * 7) % 39]));
  const b = await read(o); o.script += b.ScriptDuration - a.ScriptDuration; o.style += b.RecalcStyleDuration - a.RecalcStyleDuration;
  await o.s.page.waitForTimeout(250);
}
for (const o of sites) console.log(`${o.name}: ${o.all.sort((x, y) => x - y)[MOVES / 2].toFixed(0)} ms a move (median of ${MOVES}), script ${(o.script / MOVES).toFixed(0)}, style ${(o.style / MOVES).toFixed(0)}`);
process.exit();
