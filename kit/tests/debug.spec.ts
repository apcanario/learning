// The ?debug history readout (S-NAV2 step B, Fix 2; check_debug of verify.py, restructure C5, S4): without ?debug nothing
// of it exists; with it the panel sits inside the screen and logs the walk, the pushState fallback and the frame.
// lib/dbg*.js moved as they were. A full run only.
import type { Page } from '@playwright/test';
import { test, expect, ready } from './lib/site';
import { js, call } from './lib/reading';
import { nav, academy, py, tuples, fullOnly, guardList, faultList } from './lib/nav';
import { histWalk, histReady, levelsText, REFUSE_PUSH } from './lib/walk';

const DBG_JS = js('dbg'), DBG_BODY_JS = js('dbg_body');
const dbg = (w: any) => call<any>(w, DBG_JS);
const errorsOf = (page: Page) => { const errs: string[] = []; page.on('pageerror', e => errs.push(String(e))); return errs; };
const PHONE = { width: 390, height: 844, mobile: true, scale: 1, start: false as const };

function guard() {
  test.setTimeout(300_000);
  if (academy) guardList('the area pages', nav.areaIds);
  fullOnly('debug readout');
}
/** The event types listened for on the window and the document (CDP DOMDebugger.getEventListeners). */
async function listeners(page: Page): Promise<Record<string, string[]>> {
  const cdp = await page.context().newCDPSession(page), out: Record<string, string[]> = {};
  for (const name of ['window', 'document']) {
    const oid = (await cdp.send('Runtime.evaluate', { expression: name })).result.objectId!;
    out[name] = (await cdp.send('DOMDebugger.getEventListeners', { objectId: oid })).listeners.map(l => l.type).sort();
  }
  await cdp.detach(); return out;
}
const same = (a: unknown, b: unknown) => JSON.stringify(a) === JSON.stringify(b);

test('debug: off, then on with the walk, a back, Hide, a reload and Clear', async ({ open, siteUrl }) => {
  guard();
  const bad = faultList();
  // 1 · without ?debug: nothing of the readout exists
  let page = await open(PHONE), errs = errorsOf(page);
  await page.goto(siteUrl + '#home'); await histReady(page);
  const l0 = await listeners(page), body: string[] = await call(page, DBG_BODY_JS);
  let st = await dbg(page);
  if (st.n) bad.push(`debug off: ${st.n} readout elements without ?debug`);
  if (body[0] !== body[1]) bad.push(`debug off: the body's children ${body[1]} are not the built shell's ${body[0]}`);
  if (l0.window.some(t => t === 'pagehide' || t === 'pageshow')) bad.push(`debug off: the window listens for ${py(l0.window)}`);
  const base = await histWalk(page, 'debug off', bad);
  const l1 = await listeners(page); st = await dbg(page);
  const nOff: number = await page.evaluate(() => history.length);
  if (!same(l1, l0)) bad.push(`debug off: the listeners changed during the walk: ${py(l0)} -> ${py(l1)}`);
  if (st.n || st.keys.length) bad.push(`debug off: after the walk ${st.n} readout elements, storage keys ${py(st.keys)}`);
  if (errs.length) bad.push('debug off: page errors ' + errs.slice(0, 3).join(' | '));
  await page.context().close();
  // 2 · with ?debug: the panel, the walk and a back
  page = await open(PHONE); errs = errorsOf(page);
  await page.goto(siteUrl + '?debug#home'); await histReady(page);
  st = await dbg(page);
  const n0: number = await page.evaluate(() => history.length), l2 = await listeners(page);
  if (!st.shown || st.pos !== 'fixed') bad.push(`debug on: the panel shown ${py(st.shown)}, position ${st.pos ?? 'None'}`);
  else if (st.box[0] < 0 || st.box[2] > st.vw || st.box[1] < 0 || st.box[3] > st.vh) bad.push(`debug on: the panel ${py(st.box)} leaves the ${st.vw} x ${st.vh} screen`);
  if (st.sw > st.vw) bad.push(`debug on: the page scrolls sideways (${st.sw} > ${st.vw})`);
  if (!same(st.btns.map((b: any[]) => b[0]), ['Copy', 'Clear', 'Hide']) || st.btns.some((b: any[]) => b[1] < 44)) bad.push(`debug on: buttons ${py(st.btns)}`);
  const extra = [...new Set(l2.window.filter(t => !l0.window.includes(t)))].sort();
  if (!same(extra, ['pagehide', 'pageshow'])) bad.push(`debug on: the readout adds window listeners ${py(extra)}, expected pagehide and pageshow`);
  if (!st.log.includes('load: top level')) bad.push('debug on: the log does not say the page loaded at the top level');
  const lv = await histWalk(page, 'debug on', bad);
  if (lv && base) {
    if (!same(lv, base)) bad.push(`debug on: the walk ${levelsText(lv)} differs from the walk without ?debug ${levelsText(base)}`);
    if (await page.evaluate(() => history.length) - n0 !== nOff - n0) bad.push('debug on: the walk added a different number of history entries than without ?debug');
    const log: string = (await dbg(page)).log;
    const gos = [...log.matchAll(/go (\S+): pushState \(length was (\d+)\)\s+\[length (\d+)/g)].map(m => [m[1], m[2], m[3]]);
    const want = lv.slice(1).map(l => l[0]);
    if (!same(gos.map(g => g[0]), want)) bad.push(`debug on: the log's go() lines ${py(gos.map(g => g[0]))}, expected ${py(want)}`);
    else if (gos.some(([, was, length]) => Number(length) !== Number(was) + 1)) bad.push(`debug on: a go() line's length did not rise by one: ${tuples(gos)}`);
    await page.evaluate(() => history.back()); await histReady(page);
    st = await dbg(page);
    const tail: string[] = st.log.split('\n').slice(-3), back = lv[lv.length - 2][0];
    const re = new RegExp(String.raw`popstate, state \{"y":\d+\}.*hash #` + back.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + String.raw`\]`);
    if (!tail.some(x => re.test(x))) bad.push(`debug on: no popstate to #${back} after history.back(): ${py(tail)}`);
    if (!st.sum.includes('pushState threw no') || !st.sum.includes(`history.length ${n0 + lv.length - 1}`)) bad.push(`debug on: the summary reads ${py(st.sum)}`);
    console.log(`debug: with ?debug ${lv.map(l => l[0]).join(' -> ')} the same walk, ${gos.length} pushState lines; summary: ${st.sum}`);
  }
  await page.click('.dbg .dbg-b:text("Hide")'); st = await dbg(page);
  if (st.logShown || st.btns.map((b: any[]) => b[0])[2] !== 'Show') bad.push('debug on: Hide does not fold the log');
  await page.reload(); await histReady(page); st = await dbg(page);
  if (!st.log.includes('--- a new load ---') || !st.log.split('--- a new load ---')[0].includes('go ')) bad.push("debug on: a reload does not keep the earlier load's lines");
  await page.click('.dbg .dbg-b:text("Clear")'); st = await dbg(page);
  if (st.log.includes('go ') || !st.log.trim().endsWith(']') || !st.log.includes('cleared')) bad.push(`debug on: Clear left ${py(st.log)}`);
  if (errs.length) bad.push('debug on: page errors ' + errs.slice(0, 3).join(' | '));
  expect(bad).toEqual([]);
});

test('debug: pushState refused, the fallback named on every level', async ({ open, siteUrl }) => {
  guard();
  const bad = faultList();
  const page = await open({ ...PHONE, before: ctx => ctx.addInitScript(REFUSE_PUSH) }), errs = errorsOf(page);
  await page.goto(siteUrl + '?debug#home'); await histReady(page);
  const lv = await histWalk(page, 'debug, pushState refused', bad, false);
  if (lv) {
    const st = await dbg(page), k = lv.length - 1;
    const got = (st.log.match(/: pushState threw SecurityError, replaceState fallback/g) || []).length;
    if (got !== k || !st.sum.includes(`pushState threw yes (${k})`)) bad.push(`debug, pushState refused: ${got} fallback lines, summary ${py(st.sum)}; expected ${k}`);
    else console.log(`debug, pushState refused: ${got} fallback lines; summary: ${st.sum}`);
  }
  if (errs.length) bad.push('debug, pushState refused: page errors ' + errs.slice(0, 3).join(' | '));
  expect(bad).toEqual([]);
});

test('debug: inside a sandboxed iframe, and at 1280 x 800', async ({ open, siteUrl }) => {
  guard();
  const bad = faultList();
  const host = siteUrl.replace('index.html', '__frame_test.html');
  let page = await open({ width: 420, height: 900, mobile: false, start: false,
    before: ctx => ctx.route(host, r => r.fulfill({ status: 200, contentType: 'text/html',
      body: '<!DOCTYPE html><iframe sandbox="allow-scripts allow-same-origin" src="index.html?debug#home" style="width:390px;height:844px;border:0"></iframe>' })) });
  await page.goto(host); await page.waitForTimeout(300);
  const fr = page.frames()[1];
  await histReady(fr);
  if (!(await dbg(fr)).log.includes('load: in a frame')) bad.push('debug, iframe: the log does not say the page is in a frame');
  await page.context().close();
  page = await open({ width: 1280, height: 800, mobile: false, start: false });
  const errs = errorsOf(page);
  await page.goto(siteUrl + '?debug#home'); await histReady(page);
  const st = await dbg(page);
  if (!st.shown || st.box[0] < 0 || st.box[2] > st.vw || st.box[3] > st.vh || st.sw > st.vw) bad.push(`debug, 1280 x 800: the panel ${py(st.box)}, page width ${st.sw}`);
  if (errs.length) bad.push('debug, 1280: page errors ' + errs.slice(0, 3).join(' | '));
  expect(bad).toEqual([]);
});
