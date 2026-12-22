// Backlog and Changelog (S-PAGES, 15 Nov 2026; the browser half of check_site_log, moved here in restructure C5, S0):
// rendered from docs/site-log.md alone, every entry in its area and order, newest first on the Changelog. At 320, 390 and
// 1280 px, dark and light: no sideways scroll of the page, a table or a cell; the sentence wraps; on a phone the code
// column at most 72 px and the sentence column at least 110 px. The plain words and private terms: kit/site_check.py.
import { isDeepStrictEqual as same } from 'util';
import { test, expect, routes, go, setTheme } from './lib/site';

const SL_JS = `(pid) => { const p = document.getElementById(pid), w = el => el.getBoundingClientRect().width;
  const areas = [...p.querySelectorAll('section.slarea')];
  return {sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth,
    order: [...p.querySelectorAll('[data-sl="order"] table.sl tbody tr')].map(r => [...r.cells].map(c => c.textContent.trim())),
    areas: areas.map(a => ({name: a.dataset.area, rows: [...a.querySelectorAll('table.sl tbody tr')].map(r => [...r.cells].map(c => c.textContent.trim())),
                             dates: [...a.querySelectorAll('td.c-date .sld')].map(d => d.textContent.trim())})),
    over: [...p.querySelectorAll('.sltbl, td')].filter(e => e.scrollWidth > e.clientWidth + 1).length,
    code: Math.max(0, ...[...p.querySelectorAll('td.c-code')].map(w)),
    text: Math.min(9999, ...[...p.querySelectorAll('td.c-text')].map(w)),
    nowrap: [...p.querySelectorAll('td.c-text')].filter(t => getComputedStyle(t).whiteSpace === 'nowrap').length}; }`;

const WIDTHS = [
  { width: 320, height: 640, mobile: true }, { width: 390, height: 844, mobile: true }, { width: 1280, height: 800, mobile: false },
];
const want = routes.expect.siteLog;
const pages = ['backlog', 'changelog'].filter(p => !routes.omit.includes(p));
const cmp = (a: string[], b: string[]) => (a.join('\u0000') < b.join('\u0000') ? -1 : a.join('\u0000') > b.join('\u0000') ? 1 : 0);

for (const size of WIDTHS) for (const theme of ['dark', 'light'] as const) {
  test(`site log: ${size.width} px ${theme}`, async ({ open }) => {
    test.skip(!want, `edition ${routes.edition} leaves out the Backlog and Changelog pages`);
    const page = await open(size);
    await setTheme(page, theme);
    const where = `${size.width} px ${theme}`, bad: string[] = [];
    for (const pid of pages) {
      await go(page, pid);
      const r: any = await page.evaluate(`(${SL_JS})(${JSON.stringify(pid)})`);
      const names = r.areas.map((a: any) => a.name);
      if (!same(names, want.areas)) bad.push(`site log ${pid} at ${where}: areas ${names}, expected ${want.areas}`);
      if (r.sw > r.cw) bad.push(`site log ${pid} at ${where}: the page scrolls sideways (${r.sw} > ${r.cw})`);
      if (r.over) bad.push(`site log ${pid} at ${where}: ${r.over} table(s) or cell(s) overflow`);
      if (r.nowrap) bad.push(`site log ${pid} at ${where}: ${r.nowrap} sentence cell(s) do not wrap`);
      if (size.mobile && r.code > 72) bad.push(`site log ${pid} at ${where}: the code column is ${r.code.toFixed(0)} px wide (at most 72)`);
      if (size.mobile && r.text < 110) bad.push(`site log ${pid} at ${where}: a sentence column is ${r.text.toFixed(0)} px wide (at least 110)`);
      if (pid === 'backlog') {
        const order = want.next.map(([n, c, a, t]: string[]) => [String(n), c, a, t]);
        if (!same(r.order, order)) bad.push(`site log backlog at ${where}: the order table has ${r.order.length} rows, not the site log's ${order.length} in order`);
        for (const a of r.areas) {
          const rows = want.next.filter((x: string[]) => x[2] === a.name).map((x: string[]) => [x[1], x[3]]);
          if (!same(a.rows, rows)) bad.push(`site log backlog at ${where}: ${a.name} has ${a.rows.length} rows, the site log ${rows.length}`);
        }
      } else {
        const got = r.areas.flatMap((a: any) => a.rows.map((x: string[]) => [...x.slice(1), a.name])).sort(cmp);
        const all = want.done.map(([, c, a, t]: string[]) => [c, t, a]).sort(cmp);
        if (!same(got, all)) bad.push(`site log changelog at ${where}: ${got.length} entries shown, the site log has ${want.done.length}`);
        for (const a of r.areas)
          if (!same(a.dates, want.dates[a.name] || [])) bad.push(`site log changelog at ${where}: ${a.name} is not newest first`);
      }
    }
    expect(bad).toEqual([]);
  });
}
