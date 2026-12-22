// The tablet and desktop layouts of theme 6.22, the phone unchanged (S-NAV2 step D; check_layouts of verify.py,
// restructure C5, S4): at one size of each layout, dark, on the home, What's new, the Changelog, an area page, a history
// and a markdown course home and the first reading page of every course: the sidebar, the top bar and the outline where
// the spec puts them, no sideways scroll, nothing past the column; at 1024 x 768 and 1280 x 800 the first tiles above the
// fold; at 1024, 1280 and 1920 px the hero bound (P-HK1). lib/{regions,clip,fold,hero_bound}.js moved as they were. A
// full run only.
import { test, expect, ready } from './lib/site';
import { js, call } from './lib/reading';
import { nav, academy, py, sidePx, layoutOf, fullOnly, guardList, guardDom, newPage, hash, faultList } from './lib/nav';

const REGIONS_JS = js('regions'), CLIP_JS = js('clip'), FOLD_JS = js('fold'), HERO_BOUND_JS = js('hero_bound');
const LAYOUTS: [number, number][] = [[390, 844], [800, 1100], [1024, 768], [1280, 800], [1440, 900], [1920, 1080]];
const HERO_AT = [1024, 1280, 1920], FOLD_AT = [[1024, 768], [1280, 800]];

for (const [w, h] of LAYOUTS) test(`layout ${w}x${h}`, async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  const pages: string[] = nav.layoutPages, heroes: string[] = nav.heroPages;
  guardList('layoutPages', pages); guardList('heroPages', heroes);
  fullOnly(`layout ${w}x${h}`);
  const kind = layoutOf(w, h), sp = sidePx(w, h);
  const { page } = await newPage(open, siteUrl, { width: w, height: h, mobile: w < 900 });
  const errs: string[] = [], fails = faultList();
  page.on('console', m => { if (m.type() === 'error') errs.push(`layout ${w}x${h}: ${m.text()}`); });
  page.on('pageerror', e => errs.push(`layout ${w}x${h}: ${e}`));
  if (academy) await guardDom(page, 'the layout and hero pages', [...pages, ...heroes]);
  const reads: string[] = await page.evaluate(() => { const seen: Record<string, number> = {}, out: string[] = []; document.querySelectorAll('.panel[data-kind="report"]').forEach(p => { const c = p.getAttribute('data-ctx')!; if (!seen[c]) { seen[c] = 1; out.push(p.id); } }); return out; });
  expect(reads.length, 'the shell holds no reading page').toBeGreaterThan(0);
  const withReads = [...pages, ...reads];
  let nclip = 0, seen = 0, said = false;
  for (const pid of withReads) {
    if (!await page.evaluate((i) => !!document.getElementById(i), pid)) continue;
    seen++;
    await hash(page, pid, 120);
    const g: any = await call(page, REGIONS_JS, pid);
    const tag = `layout ${w}x${h} (${kind}) #${pid}`;
    let bad: string[] = [];
    const report = g.kind === 'report';
    if (g.scroll[0] > g.scroll[1]) bad.push(`scrolls sideways (${g.scroll[0]} in ${g.scroll[1]} px)`);
    if (kind === 'phone' || kind === 'portrait' || kind === 'landscape') {
      if (g.sidebar || g.drawer[1] > 0 || !g.menu || g.aria !== 'true') bad.push(`expected the drawer off screen with its menu button: drawer ${py(g.drawer)}, menu ${py(g.menu)}, aria-hidden ${g.aria ?? 'None'}`);
      if (g.top[0] !== 0 || Math.abs(g.top[1] - g.W) > 1) bad.push(`the top bar spans ${py(g.top.slice(0, 2))}, expected 0..${g.W}`);
      if (g.mainFixed || g.mainNav[1] > 0) bad.push(`the main nav at ${py(g.mainNav)} (fixed ${py(g.mainFixed)}), expected inside the closed drawer`);
      if (g.outline) bad.push(`an outline at ${py(g.outline)}, none below the desktop`);
    } else if (kind === 'landscape-side') {
      if (!g.sidebar || g.drawer[0] !== 0 || Math.abs(g.drawer[1] - sp) > 1 || g.menu || g.aria !== 'false') bad.push(`expected the ${sp} px sidebar, no menu button: drawer ${py(g.drawer)}, menu ${py(g.menu)}, aria-hidden ${g.aria ?? 'None'}`);
      if (Math.abs(g.top[0] - sp) > 1 || Math.abs(g.top[1] - g.W) > 1) bad.push(`the top bar spans ${py(g.top.slice(0, 2))}, expected ${sp}..${g.W}`);
      if (g.mainFixed || g.mainNav[0] < 0 || g.mainNav[1] > sp + 1) bad.push(`the main nav at ${py(g.mainNav)}, expected in the sidebar`);
      if (!g.subHidden && (g.sub[0] < 0 || g.sub[1] > sp + 1)) bad.push(`the sub-nav at ${py(g.sub)}, expected in the sidebar`);
      if (g.main[0] < sp - 1) bad.push(`the column starts at ${g.main[0]} px, under the sidebar`);
      if (g.outline) bad.push(`an outline at ${py(g.outline)}, none in the tablet landscape layout`);
    } else {   // desktop
      if (g.top[0] !== 0 || Math.abs(g.top[1] - g.W) > 1) bad.push(`the top bar spans ${py(g.top.slice(0, 2))}, expected across the screen 0..${g.W}`);
      if (!g.mainFixed || g.mainNav[2] !== 0 || g.mainNav[3] > g.top[3] + 1 || Math.abs(g.mainNav[0] - sp) > 1 || g.mainVis !== 'visible') bad.push(`the main nav at ${py(g.mainNav)} (fixed ${py(g.mainFixed)}, ${g.mainVis}), expected in the top bar from ${sp.toFixed(0)} px`);
      if (g.menu) bad.push('the menu button is shown');
      if (g.subHidden) {
        if (g.sidebar || g.pad[0]) bad.push(`a sidebar (${py(g.drawer)}, body padded ${g.pad[0]} px) on a page without a sub-nav`);
      } else {
        if (!g.sidebar || g.drawer[0] !== 0 || Math.abs(g.drawer[1] - sp) > 1 || g.aria !== 'false') bad.push(`expected the ${sp.toFixed(0)} px sidebar: drawer ${py(g.drawer)}, aria-hidden ${g.aria ?? 'None'}`);
        if (g.sub[0] < 0 || g.sub[1] > sp + 1 || g.sub[2] < g.top[3] - 1) bad.push(`the sub-nav at ${py(g.sub)}, expected in the sidebar under the bar`);
        if (g.main[0] < sp - 1) bad.push(`the column starts at ${g.main[0]} px, under the sidebar`);
      }
      if (report && g.supports) {
        const o = g.outline;
        if (!o) bad.push('no outline beside the reading page');
        else if (o[0] < g.main[1] - 1 || o[1] > g.W + 1 || o[2] < g.top[3] - 1 || o[3] > g.H + 1) bad.push(`the outline at ${py(o)}, expected right of the column (to ${g.main[1]}) and inside the window`);
      } else if (report && !said) { said = true; console.log('layout: this browser has no ::details-content; the outline is not expected (the section menu stays)'); }
      if (!report && g.outline) bad.push(`an outline at ${py(g.outline)} on a page that is not a unit`);
    }
    const c: any = await call(page, CLIP_JS, [pid, g.sidebar ? sp : 0, g.outline]); nclip += c.n;
    bad = bad.concat(c.bad);
    if (bad.length) fails.push(`${tag}: ` + bad.join('; '));
  }
  expect(seen, 'no page of the list is in the shell').toBeGreaterThan(reads.length);
  expect(nclip, 'no heading, figure or table measured').toBeGreaterThan(0);
  if (FOLD_AT.some(([a, b]) => a === w && b === h)) {   // the first tiles above the fold on a tablet landscape home
    await page.evaluate(() => { location.hash = 'home'; }); await ready(page); await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(120);
    const f: any[] | null = await call(page, FOLD_JS);
    if (!f || !f.length) fails.push(`layout ${w}x${h}: no tiles on the home`);
    else if (nav.multi) {
      const low = f.filter(x => x[1] > h || x[2] > h).map(x => x.slice(0, 3));
      if (low.length) fails.push(`layout ${w}x${h}: the home's first tiles ${py(low)} end their title or stats below the ${h} px fold`);
      else console.log(`layout ${w}x${h}: the home's first row of ${f.length} tiles shows its titles and stats above the fold (lowest stats at ${Math.max(...f.map(x => x[2]))} of ${h} px)`);
    } else {   // an edition of one track: its band's header stands between the hero and the tiles (step D, BUGS 1)
      const low = f.filter(x => x[3] > h - 44);
      if (low.length) fails.push(`layout ${w}x${h}: the home's first tiles ${py(low)} start below the ${h} px fold`);
      else console.log(`layout ${w}x${h}: one track: the home's first row of ${f.length} tiles starts above the fold (at ${Math.min(...f.map(x => x[3]))} px), its titles end at ${Math.max(...f.map(x => x[1]))} and its stats at ${Math.max(...f.map(x => x[2]))} of ${h} px`);
    }
  }
  if (HERO_AT.includes(w)) {   // P-HK1: the hero bound at every width
    const hb: string[] = [];
    for (const pid of heroes) {
      if (!await page.evaluate((i) => !!document.getElementById(i), pid)) continue;
      await hash(page, pid, 60);
      const b: any = await call(page, HERO_BOUND_JS, pid);
      if (!b || !b.topo) continue;
      const W = b.W;
      const [lo, hi] = b.root ? [.4 * W - 22, .54 * W - 22] : b.log ? [.27 * W - 22, null] : [Math.max(370, (w >= 900 ? .4 : .5) * W - 22), null];
      if (b.H < lo - 1 || (hi && b.H > hi + 1)) fails.push(`hero ${w}x${h} #${pid}: ${b.H.toFixed(0)} px tall beside ${W.toFixed(0)} px, expected ${lo.toFixed(0)}` + (hi ? ` to ${hi.toFixed(0)}` : ' or more') + ' (P-HK1)');
      hb.push(`${pid} ${b.H.toFixed(0)}`);
    }
    expect(hb.length, 'no hero with a topography measured').toBeGreaterThan(0);
    console.log(`hero bound ${w}x${h}: ` + hb.join(', '));
  }
  console.log(`layout ${w}x${h} (${kind}): ${withReads.length} pages, ${nclip} headings, figures and tables inside the column` + (sp ? `, sidebar ${sp.toFixed(0)} px` : ''));
  if (errs.length) fails.push('layout: console errors: ' + errs.slice(0, 3).join(' | '));
  expect(fails.slice(0, 40), `${fails.length} faults`).toEqual([]);
});
