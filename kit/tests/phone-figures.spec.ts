// The figures on phones (restructure C5, S3): check_phone_figures (P97, P98), check_matrix_320 (C1), check_phone_lines
// (P123) and check_phone_scatters (P124) of verify.py. The measuring JavaScript is lib/{cmp,mtx,line,scatter}.js, moved
// as it was; the limits are the old ones. The pages are every built page that holds the figure (expected.py
// phone_figure_pages), all of them in a full run, the run's own in a scoped one.
import { test, expect, routes, inRun, go } from './lib/site';
import { js, call, full, shards, consoleErrors } from './lib/reading';

type Kind = 'compare' | 'matrix' | 'line' | 'scatter';
type Size = readonly [string, number, number];
const PHONES: Size[] = [['phone320', 320, 640], ['phone', 390, 844]];
const pages: Record<Kind, string[]> = routes.expect.phoneFigures;

/** The drawing a phone shows is no wider than its frame, opens unscrolled, and every part of it is whole inside. */
function whole(f: any, where: string, bad: string[]): void {
  const [fl, fr] = f.frame;
  if (!f.alt) bad.push(`${where}: shows its wide drawing, not its phone drawing`);
  if (f.open > 0.5) bad.push(`${where}: the frame opens scrolled`);
  if (f.svg[1] - f.svg[0] > fr - fl + 0.5) bad.push(`${where}: the phone drawing is wider than its frame and scrolls`);
  const out = f.parts.filter((b: number[]) => b[0] < fl - 0.5 || b[1] > fr + 0.5);
  if (out.length) bad.push(`${where}: ${out.length} part(s) of the drawing outside the frame (${fl.toFixed(0)} to ${fr.toFixed(0)})`);
}

const CHECKS: { kind: Kind; script: string; sizes: Size[]; shards: number; judge: (f: any, pid: string, w: number, bad: string[]) => void }[] = [
  { kind: 'compare', script: 'cmp', sizes: [...PHONES, ['desktop', 1280, 800]], shards: 2, judge: (f, pid, w, bad) => {
    const where = `${pid} figure ${f.n} (${f.kind}) at ${w} px`;
    for (const [vl, vr, tr] of f.cross) bad.push(`${where}: a value (${vl.toFixed(0)} to ${vr.toFixed(0)}) sits across the end of its track (${tr.toFixed(0)})`);
    if (w >= 768) return;
    const [fl, fr] = f.frame;
    if (!f.alt) bad.push(`${where}: shows its wide drawing, not its phone drawing`);
    if (f.open > 0.5) bad.push(`${where}: the frame opens scrolled`);
    const out = f.bars.filter((b: number[]) => b[0] < fl - 0.5 || b[1] > fr + 0.5);
    if (out.length) bad.push(`${where}: ${out.length} bar(s) not whole in the opening frame (${fl.toFixed(0)} to ${fr.toFixed(0)})`);
    const vout = f.vals.filter((v: number[]) => v[0] < fl - 0.5 || v[1] > fr + 0.5);
    if (vout.length) bad.push(`${where}: ${vout.length} value(s) run past the frame`);
  } },
  { kind: 'matrix', script: 'mtx', sizes: [PHONES[0]], shards: 4, judge: (f, pid, w, bad) => {
    const where = `${pid} matrix ${f.n} at 320 px`;
    if (f.none) { bad.push(`${where}: no drawing shown`); return; }
    if (!f.over) return;
    if (!f.stick) { bad.push(`${where}: scrolls with no label column in view`); return; }
    if (f.stick > 0.45 * f.frame + 0.5) bad.push(`${where}: label column ${f.stick.toFixed(0)} px of a ${f.frame} px frame (over 45%)`);
    if ((f.edge || 0) > 1) bad.push(`${where}: label column ${f.edge.toFixed(0)} px from the frame edge when scrolled to the end`);
    if ((f.tall || 0) > 1) bad.push(`${where}: label column not as tall as the drawing`);
  } },
  { kind: 'line', script: 'line', sizes: PHONES, shards: 1, judge: (f, pid, w, bad) => whole(f, `${pid} line figure ${f.n} at ${w} px`, bad) },
  { kind: 'scatter', script: 'scatter', sizes: PHONES, shards: 1, judge: (f, pid, w, bad) => whole(f, `${pid} scatter figure ${f.n} at ${w} px`, bad) },
];

for (const check of CHECKS) {
  const all = pages[check.kind] || [];
  const mine = all.filter(inRun);
  const SHARDS = shards(mine.length, check.shards);
  for (const [name, width, height] of check.sizes) for (const shard of SHARDS) test(`phone figures: ${check.kind} ${name} ${shard + 1}/${SHARDS.length}`, async ({ open }) => {
    test.setTimeout(600_000);
    // the guards, before any skip: a list that is empty or names no page would pass with nothing measured. Academy holds
    // every kind; another edition may hold none of one.
    if (routes.edition === 'academy') expect(all.length, `the routes file names no page with a ${check.kind} figure`).toBeGreaterThan(0);
    expect(all.filter(id => !routes.all.some((r: any) => r.id === id)), 'ids that are no page of the site').toEqual([]);
    expect(routes.run.length, 'the run names no page').toBeGreaterThan(0);
    if (full) expect(mine.length).toBe(all.length);
    const none = `no page with a ${check.kind} figure in this run (of ${all.length}); nothing to measure`;
    if (!mine.length) console.log(`phone figures: ${check.kind} ${name}: ${none}`);
    test.skip(!mine.length, none);
    const page = await open({ width, height, mobile: width < 768 });
    const dom: string[] = await page.$$eval('.panel', ps => ps.map(p => p.id));
    expect(all.filter(id => !dom.includes(id)), 'ids that are no panel of the shell').toEqual([]);
    const errs = consoleErrors(page), bad: string[] = [];
    const ids = mine.filter((_, i) => i % SHARDS.length === shard);
    let n = 0;
    for (const pid of ids) {
      await go(page, pid); await page.waitForTimeout(120);
      const figs: any[] = await call(page, js(check.script), pid);
      expect(figs.length, `${pid}: listed with a ${check.kind} figure, none measured`).toBeGreaterThan(0);
      for (const f of figs) { n++; check.judge(f, pid, width, bad); }
    }
    console.log(`phone figures: ${check.kind} ${name} ${shard + 1}/${SHARDS.length}: ${n} figures on ${ids.length} pages (of ${all.length}); ${bad.length} faults`);
    expect(bad.slice(0, 30), `${bad.length} faults`).toEqual([]);
    expect(errs, 'console errors').toEqual([]);
  });
}
