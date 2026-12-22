// Coming next (S-NEXT1, 23 Nov 2026; check_coming, moved here in restructure C5, S0). The expected rows come from the
// sources through kit/expected.py, which says what the page lists and in what order. At 320, 390 and 1280 px, dark and
// light: the sections, order, counts, links and tones; no sideways scroll of the page, a table or a cell; nothing past
// the right edge.
import { isDeepStrictEqual as same } from 'util';
import * as fs from 'fs';
import * as path from 'path';
import { test, expect, routes, go, setTheme, SITE } from './lib/site';

const COMING_JS = String.raw`() => { const p = document.getElementById('coming'), vw = document.documentElement.clientWidth;
  const txt = (r, s) => { const e = r.querySelector(s); return e ? e.textContent.trim() : null; };
  return {sw: document.documentElement.scrollWidth, cw: vw,
    over: [...p.querySelectorAll('.sltbl, table, td, th')].filter(e => e.scrollWidth > e.clientWidth + 1).length,
    past: [...p.querySelectorAll('*')].filter(e => { const b = e.getBoundingClientRect(); return b.width && b.right > vw + 0.5; }).length,
    secs: [...p.querySelectorAll(':scope > section[data-coming]')].map(s => ({key: s.dataset.coming, head: txt(s, 'h2'),
      rows: [...s.querySelectorAll('table.sl tbody tr')].map(r => ({target: (r.querySelector('a[data-target]') || {dataset: {}}).dataset.target,
        name: txt(r, 'a[data-target] strong'), area: txt(r, '.sla'), tone: (r.querySelector('.sla') || {style: {}}).style.getPropertyValue('--c').trim(),
        count: txt(r, '.slc'), note: txt(r, '.sld')}))})),
    done: txt(p, ':scope > [data-coming="done"]'), home: !!p.querySelector(':scope > [data-coming="done"] a[data-target="home"][href="#home"]')}; }`;

const WIDTHS = [
  { width: 320, height: 640, mobile: true }, { width: 390, height: 844, mobile: true }, { width: 1280, height: 800, mobile: false },
];
const HEADS: Record<string, string> = { progress: 'In progress', ready: 'Ready to write', planned: 'Planned' };
const coming = routes.expect.coming;
const omitted = routes.omit.includes('coming');
const shell = () => fs.readFileSync(path.join(SITE, 'index.html'), 'utf-8');

test('coming next: in the shell', () => {
  if (coming.empty) {
    expect(shell(), `edition ${routes.edition} has no course to list, yet the Coming next page or its link is built`).not.toMatch(/id="coming"|href="#coming"/);
    return;
  }
  test.skip(omitted, `edition ${routes.edition} leaves out the Coming next page`);
  expect(/<section class="panel log slog" id="coming"/.test(shell()), 'the Coming next panel (.panel.log.slog#coming) is not in the shell').toBe(true);
});

for (const size of WIDTHS) for (const theme of ['dark', 'light'] as const) {
  test(`coming next: ${size.width} px ${theme}`, async ({ open }) => {
    test.skip(coming.empty || omitted, `edition ${routes.edition} has no Coming next page`);
    const page = await open(size);
    await setTheme(page, theme);
    await go(page, 'coming');
    const r: any = await page.evaluate(`(${COMING_JS})()`);
    const want = coming.want, where = `${size.width} px ${theme}`, bad: string[] = [];
    if (r.sw > r.cw) bad.push(`coming next at ${where}: the page scrolls sideways (${r.sw} > ${r.cw})`);
    if (r.over) bad.push(`coming next at ${where}: ${r.over} table(s) or cell(s) overflow`);
    if (r.past) bad.push(`coming next at ${where}: ${r.past} element(s) stand past the right edge`);
    const keys = ['progress', 'ready', 'planned'].filter(k => want[k].length);
    const got = r.secs.map((s: any) => s.key);
    if (!same(got, keys)) bad.push(`coming next at ${where}: sections ${got}, expected ${keys} (an empty one left out)`);
    const rows = r.secs.flatMap((s: any) => s.rows);
    for (const k of keys) {
      const s = r.secs.find((x: any) => x.key === k);
      if (!s) continue;
      if (s.head !== HEADS[k]) bad.push(`coming next at ${where}: section ${k} is headed '${s.head}', not '${HEADS[k]}'`);
      if (!same(s.rows, want[k])) {
        const miss = want[k].filter((x: any) => !s.rows.some((y: any) => same(x, y))).map((x: any) => x.name);
        const extra = s.rows.filter((x: any) => !want[k].some((y: any) => same(x, y))).map((x: any) => x.name);
        bad.push(`coming next at ${where}: ${HEADS[k]} lists ${s.rows.length} rows, expected ${want[k].length} in order`
          + (miss.length ? `; missing or different ${miss}` : '') + (extra.length ? `; not expected ${extra}` : ''));
      }
    }
    for (const x of ['progress', 'ready', 'planned'].flatMap(k => want[k])) {
      const n = rows.filter((y: any) => y.target === x.target && y.name === x.name).length;
      if (n !== 1) bad.push(`coming next at ${where}: ${x.name} appears ${n} times, expected once`);
    }
    for (const [name, home] of coming.complete)
      if (rows.some((y: any) => y.target === home)) bad.push(`coming next at ${where}: the complete course ${name} is listed as a row`);
    const k = coming.complete.length;
    if (!(r.done || '').startsWith(`${k} course${k !== 1 ? 's are' : ' is'} complete`) || !r.home)
      bad.push(`coming next at ${where}: the closing line reads '${r.done}' (home link ${r.home}), expected ${k} complete and a link to the home`);
    expect(bad).toEqual([]);
  });
}
