// The reading layout (P68; check_reading of verify.py, restructure C5, S2): on every unit and report of the run, at phone
// width, STEP_JS (content first, process last, the stepper) and SRC_JS (the links into Sources); then, on one page of
// each course, a deep link to a section, to Sources and to the opening note on a fresh load, and Continue and a reload
// resuming at the section. The measuring code is lib/step.js, src.js and settle.js, moved here as it was. At the end: what the ear and the keyboard find (backlog 67).
import type { Page } from '@playwright/test';
import { test, expect, routes, go, ready, fresh, lands } from './lib/site';
import { js, call, runReports, reports, guardPages, consoleErrors, shards, full } from './lib/reading';

const STEP_JS = js('step'), SRC_JS = js('src'), SETTLE_JS = js('settle');
const PHONE = { width: 390, height: 844, mobile: true };
const SHARDS = shards(runReports.length, 8);
/** Backlog 67: the name of each frame begins with what it is, and goes on with the title, the caption or the first row with words, from its first letter. */
const NAMES = (id: string): string[] => {
  const clean = (e?: Element | null) => (e?.textContent ?? '').replace(/[\s\u2060]+/g, ' ').trim();
  return [...document.querySelectorAll<HTMLElement>(`#${id} .report :is(.viz-scroll, .tbl)`)].flatMap(f => {
    const table = f.matches('.tbl'), fig = f.closest('figure');
    const from = table ? [...f.querySelectorAll('tr')].map(r => [...r.children].map(clean).filter(Boolean).join(', ')).find(Boolean) ?? '' : clean(fig?.querySelector('.viz-title')) || clean(fig?.querySelector('figcaption'));
    const name = f.ariaLabel ?? '', words = name.replace(/^(Table|Figure): /, '').replace(/…$/, '');
    return name.startsWith(table ? 'Table: ' : 'Figure: ') && words.length > 1 && from.startsWith(words) && !(from[words.length] === '.' && /[\s(](c|[A-Z])$/.test(words)) ? [] : [`the name of a frame is "${name}", its words are "${from.slice(0, 80)}"`];
  });
};
const NONE = 'no unit or report changed since the last passed run; left out of this scoped run';

for (const shard of SHARDS) test(`reading: the stepper ${shard + 1}/${SHARDS.length}`, async ({ open }) => {
  test.setTimeout(600_000);
  const page = await open(PHONE);
  await guardPages(page, runReports);
  test.skip(!runReports.length, NONE);
  const errs = consoleErrors(page);
  await page.evaluate(() => localStorage.clear());
  const bad: string[] = [];
  let sections = 0;
  const mine = runReports.filter((_, i) => i % SHARDS.length === shard);
  for (const pid of mine) {
    await go(page, pid);
    const res = await call(page, STEP_JS, pid);
    sections += res.n;
    bad.push(...res.bad.slice(0, 4).map((b: string) => `${pid}: ${b}`));
    bad.push(...(await page.evaluate(NAMES, pid)).slice(0, 4).map(b => `${pid}: ${b}`));
    bad.push(...(await call<string[]>(page, SRC_JS, pid)).map(b => `${pid}: ${b}`));
  }
  console.log(`reading ${shard + 1}/${SHARDS.length}: ${mine.length} units and reports, ${sections} sections`);
  expect(sections, 'no section reached').toBeGreaterThan(0);
  expect(bad.slice(0, 20), `${bad.length} faults`).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});

test('reading: deep links and Continue, one page of each course', async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  const page = await open(PHONE);
  await guardPages(page, runReports);
  test.skip(!runReports.length, NONE);
  const errs = consoleErrors(page);
  const ctxOf: Record<string, string> = await page.evaluate(() => Object.fromEntries([...document.querySelectorAll<HTMLElement>('.panel[data-kind="report"]')].map(p => [p.id, p.dataset.ctx!])));
  const contexts: string[] = routes.expect.reading.contexts;
  expect(contexts.length, 'the routes file names no course').toBeGreaterThan(0);
  expect(Object.values(ctxOf).filter(c => !contexts.includes(c)), 'reading pages of a course the routes file does not name').toEqual([]);
  if (full) expect(contexts.filter(c => !Object.values(ctxOf).includes(c) && !routes.all.some((r: any) => r.id === c)), 'contexts that are no panel').toEqual([]);
  const sample: [string, string][] = [];
  for (const cx of contexts) {
    const rs = runReports.filter(id => ctxOf[id] === cx);
    if (rs.length) sample.push([cx, rs[Math.floor(rs.length / 2)]]);
  }
  expect(sample.length, 'no course has a page to open').toBeGreaterThan(0);
  const count = (pid: string) => page.evaluate(id => [...document.querySelectorAll<HTMLElement>(`#${id} .report.steps > .sec`)].findIndex(s => s.offsetHeight > 0), pid);
  const state = async (pid: string) => [await page.evaluate(id => +document.getElementById(id)!.dataset.at! - 1, pid), await count(pid)];
  const settled = (id: string) => call(page, SETTLE_JS, id);
  const load = async (hash: string) => { await page.goto(siteUrl + '#' + hash); await page.reload(); await ready(page); };
  const retried: string[] = [], bad: string[] = [];
  let landed = 0, notes = 0;
  for (const [cx, pid] of sample) {
    await page.evaluate((h) => { location.hash = h; }, pid); await ready(page);
    const n = await page.evaluate(id => document.querySelectorAll(`#${id} .report.steps > .sec`).length, pid);
    if (n < 2) continue;
    const k = Math.min(2, n - 1);
    const sid = await page.evaluate(([id, i]) => document.querySelectorAll(`#${id} .report.steps > .sec`)[i as number].querySelector('h2')!.id, [pid, k] as const);
    await page.evaluate(() => localStorage.clear());
    let sec = await fresh(page, siteUrl, sid, SETTLE_JS, retried);
    let st = [await page.evaluate(id => +document.getElementById(id)!.dataset.at! - 1, pid),
      await page.evaluate(id => [...document.querySelectorAll<HTMLElement>(`#${id} .report.steps > .sec`)].filter(s => s.offsetHeight > 0).length, pid)];
    if (sec[0] !== pid || !lands(sec) || st[0] !== k || st[1] !== 1) bad.push(`reading: deep link #${sid} gave panel ${sec[0]}, top ${sec[2]}, step and sections shown ${st}, expected ${pid} at section ${k + 1}`);
    else landed++;
    // the accordion is at the page's end, so on a short section it lands in view rather than at the top
    await load(`${pid}-sources`); sec = await settled(`${pid}-sources`);
    let op = await page.evaluate(id => !!document.getElementById(id) && (document.getElementById(id) as HTMLDetailsElement).open, `${pid}-sources`);
    if (sec[0] !== pid || !op || sec[2] === null || !(sec[2] >= -5 && sec[2] <= 844 - 60)) bad.push(`reading: deep link #${pid}-sources gave panel ${sec[0]}, top ${sec[2]}, the accordion open ${op}`);
    // P73: the writer's opening note, where the page has one, is closed until a link opens it, and a deep link lands
    const isOpen = () => page.evaluate(id => (document.getElementById(id) as HTMLDetailsElement).open, `${pid}-note`);
    if (await page.evaluate(id => !!document.getElementById(id), `${pid}-note`)) {
      await load(pid);
      if (await isOpen()) bad.push(`reading: #${pid}-note is open before any link opens it`);
      await load(`${pid}-note`); sec = await settled(`${pid}-note`);
      op = await isOpen();
      if (sec[0] !== pid || !op || sec[2] === null || !(sec[2] >= -5 && sec[2] <= 844 - 60)) bad.push(`reading: deep link #${pid}-note gave panel ${sec[0]}, top ${sec[2]}, the note open ${op}`);
      else notes++;
    }
    // Continue: read to section n, leave for the course home, come back through its Continue button; then a reload
    const j = n - 1;
    await page.evaluate((h) => { location.hash = h; }, pid); await ready(page);
    await page.evaluate(([id, i]) => [...document.querySelectorAll<HTMLElement>(`#${id} .seclist a`)][i as number].click(), [pid, j] as const);
    await page.evaluate((h) => { location.hash = h; }, cx); await ready(page); await page.waitForTimeout(50);
    await page.click(`#${cx} .hbtn.cont`); await ready(page); await page.waitForTimeout(50);
    const at = [await page.evaluate(() => [...document.querySelectorAll<HTMLElement>('.panel')].find(p => !p.hidden)!.id), ...await state(pid)];
    if (at[0] !== pid || at[1] !== j || at[2] !== j) bad.push(`reading: Continue on ${cx} after reading section ${j + 1} of ${pid} gave (panel, step, section shown) ${at}`);
    await load(pid); await page.waitForTimeout(50);
    st = await state(pid);
    if (st[0] !== j || st[1] !== j) bad.push(`reading: reloading #${pid} after section ${j + 1} gave (step, section shown) ${st}`);
  }
  if (retried.length) console.log(`reading: fresh-load anchors that landed only on the retry: ${retried.join(', ')}`);
  console.log(`reading: deep links to a section (${landed} of ${sample.length}), to Sources and to the opening note (${notes}), and Continue and a reload, on ${sample.map(s => s[1]).join(', ')}`);
  expect(landed + bad.length, 'no deep link tried').toBeGreaterThan(0);
  expect(bad).toEqual([]);
  expect(errs, 'console errors').toEqual([]);
});

// Backlog 67: what the ear and the keyboard find. On the built pages of the site, in every run: the script of the page does it, for each page.
const kinds = (page: Page, kind: string): Promise<string[]> => page.$$eval(`.panel[data-kind="${kind}"]`, ps => ps.map(p => p.id));
const focused = (page: Page) => page.evaluate(() => { const a = document.activeElement!; return a === document.body ? 'nothing' : a.id || a.tagName; });

for (const [answer, words] of [['takes it', 'copied'], ['refuses', 'selected, copy manually']] as const) test(`ear: a screen reader hears "${words}" when the browser ${answer}`, async ({ open }) => {
  const page = await open({ ...PHONE, before: ctx => ctx.addInitScript(no => Object.defineProperty(navigator, 'clipboard', { configurable: true, value: { writeText: () => no ? Promise.reject(new Error('no')) : Promise.resolve() } }), answer === 'refuses') });
  let box = page.locator('nothing');
  for (const id of [...await kinds(page, 'syllabus'), ...await kinds(page, 'report')]) {
    await go(page, id); await page.$$eval(`#${id} details:has(.pbox)`, ds => ds.forEach(d => { (d as HTMLDetailsElement).open = true; }));
    box = page.locator(`#${id} .pbox`).filter({ visible: true }).first(); if (await box.count()) break;
  }
  test.skip(!await box.count(), 'this edition has no prompt to copy');
  // a live region is heard only when it was there, and empty, before its words come
  const said = box.getByRole('status');
  await expect(said).toHaveCount(1);
  await expect(said).toHaveText('');
  await box.locator('.copy').tap();
  await expect(said).toHaveText(words);
  const seen = (await said.boundingBox())!;
  expect(Math.max(seen.width, seen.height), 'the eye has the words of the button').toBeLessThanOrEqual(1);
  await expect(said).toHaveText('', { timeout: 10_000 });
});

test('keyboard: the focus goes to the heading of the section', async ({ open }) => {
  const page = await open({ width: 600, height: 900, mobile: false });
  const pid = reports[0], sec = (n: number) => `#${pid} .report.steps > .sec:nth-child(${n})`, head = (n: number) => page.locator(`${sec(n)} h2`).first().getAttribute('id');
  await go(page, pid);
  expect(await page.locator(`#${pid} .report.steps > .sec`).count()).toBeGreaterThan(2);
  const lands_ = async (n: number, how: string) => {
    expect(await focused(page), `${how}: the focus`).toBe(await head(n));
    const { top, high } = await page.locator(`${sec(n)} h2`).first().evaluate(h => ({ top: h.getBoundingClientRect().top, high: innerHeight }));
    expect(top >= 0 && top < high, `${how}: the heading is in view (${top})`).toBe(true);
  };
  await page.locator(`${sec(1)} .snext`).focus(); await page.keyboard.press('Enter'); await lands_(2, 'next, with a key');
  // the ring is the one of the site
  expect(await page.evaluate(() => { const s = getComputedStyle(document.activeElement!); return `${s.outlineStyle} ${s.outlineWidth}`; }), 'a mark on it').toBe('solid 2px');
  await page.keyboard.press('Tab');
  expect(await page.evaluate(n => !!document.activeElement!.closest(n), sec(2)), 'the next Tab goes on in this section, or to what is after it').toBe(true);
  await page.locator(`${sec(2)} .snext`).click(); await lands_(3, 'next, with the mouse');
  await page.locator(`#${pid} .secmenu > summary`).click(); await page.locator(`#${pid} .seclist li:nth-child(2) a`).click(); await lands_(2, 'from the list');
  await page.locator(`${sec(2)} .sprev`).click(); await lands_(1, 'back to the first');
  expect(await page.evaluate(() => scrollY), 'the first section begins at the top of the page').toBe(0);
});

test('keyboard: a wide figure and a wide table are a stop, with a name, and the arrows scroll them', async ({ open }) => {
  const page = await open(PHONE), found: Record<string, number> = { figure: 0, table: 0 }, bad: string[] = [];
  for (const pid of reports) {
    await go(page, pid);
    await page.evaluate(id => document.querySelector<HTMLElement>(`#${id} .stepbar .whole`)!.click(), pid);
    await page.evaluate(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))));
    for (const f of await page.$$eval(`#${pid} :is(.viz-scroll, .report .tbl)`, fs => (fs as HTMLElement[]).filter(f => f.clientWidth).map((f, i) => ({ i, what: f.matches('.tbl') ? 'table' : 'figure', wide: f.scrollWidth > f.clientWidth + 1, stop: f.tabIndex === 0, role: f.getAttribute('role') })))) {
      if (f.wide) found[f.what]++;
      if (f.stop !== f.wide || f.role !== 'group') bad.push(`${pid}, frame ${f.i + 1}: ${JSON.stringify(f)}`);
    }
    if (found.figure && found.table) break;
  }
  // an edition can have one of the two
  expect(found.figure + found.table, 'no wide figure and no wide table on any page').toBeGreaterThan(0);
  expect(bad.slice(0, 10), `${bad.length} faults`).toEqual([]);
  const frame = page.locator('.panel:not([hidden]) :is(.viz-scroll, .report .tbl)[tabindex="0"]').first(), left = () => frame.evaluate(f => f.scrollLeft);
  await frame.evaluate(f => { f.scrollLeft = 0; }); await frame.focus();
  await page.keyboard.press('ArrowRight');
  await expect.poll(left, { message: 'the arrow scrolls it' }).toBeGreaterThan(0);
  expect(await frame.evaluate(f => { const s = getComputedStyle(f); return `${s.outlineStyle} ${s.outlineWidth} ${s.maskImage}`; }), 'a mark on it, on each side').toBe('solid 2px none');
});
