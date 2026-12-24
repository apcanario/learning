// The inline walk of verify.py's main (restructure C5, S4), at 390 x 844, one page throughout, as it was: the home, the
// Changelog, the second history course (report, next, last report, prev), every "How it was built" page, the first
// history course, each markdown sub-course (drawer groups, a reading page, its pages, resume), the main nav on the home,
// the drawer accordion, the Backlog, the home's tiles and titles. lib/walk_state.js moved as it was. A full run only.
import { test, expect, ready } from './lib/site';
import { js, call, consoleErrors } from './lib/reading';
import { nav, omit, academy, py, same, fullOnly, guardList, newPage, faultList } from './lib/nav';

type State = { id: string; nav: string; u: string; t: string; arrows: boolean; prev: boolean; next: boolean; cont: string };
const STATE_JS = js('walk_state');

test('walk: the navigation context, the drawers and the home', async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  const MDSUBS: string[][] = nav.mdsubs, SUSUBS: string[][] = nav.susubs, HIST: any[] = nav.hist, LEAD = nav.lead, SECOND = nav.second;
  const THEMES: [string, string][] = nav.themes, AREA_IDS: string[] = nav.areaIds, SU_NAMES: Record<string, string[]> = nav.suNames;
  const built = omit.includes('build') ? [] : HIST.map(c => c.home);
  const listed = [...HIST.map(c => c.home), ...MDSUBS.map(m => m[0]), ...SUSUBS.map(m => m[0]), ...AREA_IDS, ...built.map(h => h + '-built')];
  guardList('the courses, areas and built pages of the walk', listed);
  if (academy) {
    for (const [name, v] of [['mdsubs', MDSUBS], ['susubs', SUSUBS], ['hist', HIST], ['areaIds', AREA_IDS]] as const) expect(v.length, `the routes file names no ${name}`).toBeGreaterThan(0);
    expect(!!LEAD && !!SECOND, 'Academy has two history courses to walk').toBe(true);
  }
  expect(nav.homeTracks.length, 'the home lists no track').toBeGreaterThan(0);
  fullOnly('walk');
  const { page } = await newPage(open, siteUrl, { width: 390, height: 844, mobile: true });
  const fails = faultList(), errs = consoleErrors(page), log: [string, State][] = [];
  await page.evaluate(() => localStorage.clear()); await page.goto(siteUrl + '#home'); await page.reload(); await page.waitForTimeout(300);
  const click = async (s: string, wait: number) => { await page.click(s); await page.waitForTimeout(wait); };
  const to = async (id: string) => { await page.evaluate((h) => { location.hash = h; }, id); await page.waitForTimeout(50); };
  const rows = (s: string) => page.$$eval(s, as => as.map(a => (a as HTMLElement).dataset.target!));
  const openMods = (cid: string) => page.evaluate((c) => document.querySelectorAll<HTMLDetailsElement>(`#${c} details[data-mods]`).forEach(d => d.open = true), cid);
  const drawerTop = () => page.evaluate(() => [...document.querySelectorAll('[data-navctx]:not([hidden]) .dtop .ditem .t')].map(t => t.textContent));
  async function step(label: string, want: Partial<Record<keyof State, any>>) {
    await ready(page);
    const s: State = await call(page, STATE_JS);
    log.push([label, s]);
    for (const [k, v] of Object.entries(want)) {
      const got = s[k as keyof State];
      const ok = typeof v === 'function' ? v(got) : got === v;
      if (!ok) fails.push(`nav ${label}: ${k} = ${py(got)}, expected ${typeof v === 'function' ? 'check' : typeof v === 'boolean' ? py(v) : v}`);
    }
  }
  /** S-NAV1 step B: open a course page from the home as a reader does: with area pages, by way of the course's area. */
  async function tapCourse(target: string) {
    if (nav.multi) {
      const aid = 'track-' + nav.areaOf[target];
      await click(`#home a.course[href="#${aid}"]`, 80);
      await step(`${aid} area`, { id: aid, nav: aid, u: 'AREA', t: THEMES.find(x => 'track-' + x[0] === aid)![1], arrows: false });
      await click(`#${aid} a.course[href="#${target}"]`, 80);
    } else await click(`#home a.course[href="#${target}"]`, 80);
  }
  await step('home', { id: 'home', nav: 'none', u: 'HOME', arrows: false });
  if (!omit.includes('changelog')) {
    await click('#home a.hbtn[href="#changelog"]', 80);
    await step('changelog', { id: 'changelog', nav: 'none', u: nav.siteName.toUpperCase(), t: 'Changelog', arrows: false });
    await click('#homeB', 80);
  } else if (await page.evaluate(() => !!document.querySelector('a[href="#changelog"], #changelog, a[href="#backlog"], #backlog')))
    fails.push(`edition ${nav.title}: a changelog or backlog page or link is built`);
  let romeReps: string[] = [], first = '', S = '';
  if (SECOND) {
    S = SECOND.home;
    await tapCourse(S);
    await step(`${S} home`, { id: S, nav: S, u: `COURSE ${SECOND.num}`, t: SECOND.short, arrows: true, prev: false, next: true });
    romeReps = await rows(`#${S} a.hrow`);
    expect(romeReps.length, `${S}: no report row on the course home`).toBeGreaterThan(0);
  } else console.log('nav: no second history course in this edition; its course home, report, next, last report, prev and resume steps are left out');
  if (romeReps.length) {
    await openMods(S);
    first = romeReps[Math.min(4, romeReps.length - 1)];
    await click(`#${S} a.hrow[data-target="${first}"]`, 80);
    await step(`${S} report`, { id: first, nav: S, u: (u: string) => u.startsWith(SECOND.label + ' · UNIT ') && u.split(' · ').length === 3, arrows: true });
    await click('#nextB', 50);
    await step(`${S} next`, { nav: S, id: (i: string) => (i.startsWith(SECOND.prefix) && /\d/.test(i.charAt(SECOND.prefix.length))) || i === S || i === SECOND.syl });
    const romeLast = (await rows(`.sub-nav [data-navctx="${S}"] .dunit a.ditem[data-target]`)).at(-1)!;
    await to(romeLast);
    await step(`${S} last report`, { id: romeLast, nav: S, next: false });
    await to(romeReps[0]);
    await click('#prevB', 50);
    await step(`${S} prev from first report`, { id: SECOND.syl, nav: S, u: SECOND.label, t: 'Syllabus and prompts' });
    await to(first);
  }
  // A4: each history course's "How it was built" page, fetched through the shell, one row per written report
  for (const cid of built) {
    await to(`${cid}-built`);
    await step(`${cid} how it was built`, { id: `${cid}-built`, nav: cid, t: 'How it was built', arrows: true });
    const nrow: number = await page.evaluate((c) => document.querySelectorAll(`#${c}-built tr[data-mod]`).length, cid);
    const nrep: number = await page.evaluate((c) => document.querySelectorAll(`.sub-nav [data-navctx="${c}"] .dunit a.ditem[data-target]`).length, cid);
    if (nrow !== nrep || !nrow) fails.push(`${cid}-built: ${nrow} report rows for ${nrep} written reports`);
  }
  if (omit.includes('build') && await page.evaluate(() => !!document.querySelector('[id$="-built"], a[href$="-built"]'))) fails.push(`edition ${nav.title}: a "How it was built" page or link is built`);
  await to(romeReps.length ? first : (SECOND ? SECOND.home : 'home'));
  await click('#homeB', 80);
  await step('home again', { id: 'home', nav: 'none', arrows: false, cont: '' });   // P91: no Continue on the home
  if (LEAD) {
    const L = LEAD.home, r23 = LEAD.r['2.3'], r24 = LEAD.r['2.4'];
    await tapCourse(L);
    await step(`${L} home`, { id: L, nav: L, u: `COURSE ${LEAD.num}`, t: LEAD.short, prev: false, cont: '(hidden)' });
    await openMods(L);
    await click(`#${L} a.hrow[data-target="${r23}"]`, 80);
    await step(`${L} report`, { id: r23, nav: L, u: `${LEAD.label} · UNIT 2 · 2.3`, arrows: true, prev: true, next: true });
    await click('#nextB', 50);
    await step(`${L} next`, { id: r24, nav: L });
    const greekLast = (await rows(`.sub-nav [data-navctx="${L}"] .dunit a.ditem[data-target]`)).at(-1)!;
    await to(greekLast);
    await step(`${L} last`, { id: greekLast, nav: L, next: false });
    await to(r24);
    await click('#homeB', 80);
    await step('home last', { id: 'home', cont: '' });
  } else console.log('nav: no history course with reports ' + nav.splitMods.join(', ') + ' in this edition; its course home, report, next and last steps are left out');
  if (romeReps.length) {
    await tapCourse(SECOND.home);
    await step(`${SECOND.home} home resumes ${SECOND.home}`, { id: SECOND.home, cont: (c: string) => c.startsWith('Continue ') && !c.includes(LEAD.short) && c !== '(hidden)' });
  }
  await click('#menuB', 250);
  let dr = await drawerTop();
  if (romeReps.length && !same(dr.slice(0, 2), [`${SECOND.short}: course home`, 'Syllabus and prompts'])) fails.push(`${SECOND.home} drawer top: ${py(dr)}`);
  await click('#closeB', 200);
  // the Brand + AI courses: each its own drawer context; written units open reading pages inside the site
  if (!MDSUBS.length) console.log('nav: no markdown course with a unit filed in this edition; the markdown course steps are left out');
  for (const [bid, short, key, briefsId] of [...MDSUBS, ...SUSUBS]) {
    await click('#homeB', 80);
    await tapCourse(bid);
    await step(`${bid} home`, { id: bid, nav: bid, u: `COURSE ${key}`, t: short, arrows: true, prev: false });
    await click('#menuB', 250);
    const gr: string[] = await page.evaluate(() => [...document.querySelectorAll('[data-navctx]:not([hidden]) .dunit')].map(u => u.querySelector('.ut')!.textContent + (u.querySelector('.duh')!.getAttribute('aria-expanded') !== 'true' ? ':closed' : ':open')));
    const su = bid in SU_NAMES;
    if (!same(gr, su ? [...SU_NAMES[bid].map(n => n + ':closed'), 'How it is built:closed'] : ['Units:open', 'How it is built:closed'])) fails.push(`${bid} drawer groups on arrival: ${py(gr)}`);
    if (su && !await page.evaluate((b) => document.querySelector(`[data-navctx="${b}"]`)!.hasAttribute('data-accordion') && [...document.querySelectorAll(`[data-navctx="${b}"] .dunit .un`)].every(u => /^UNIT \d+$/.test(u.textContent!)), bid)) fails.push(`${bid} drawer: not an accordion of UNIT groups`);
    await click('#closeB', 200);
    if (su) await openMods(bid);
    const ba: string[] = await page.evaluate(([b, q]) => [...document.querySelectorAll(`#${b} ${q}`)].map(a => a.getAttribute('href')!), [bid, su ? 'details.course.live a.hrow:not(.soon)' : 'a.course.live:not(.pending)']);
    if (!ba.length || !ba.every(h => h.startsWith('#read-'))) fails.push(`${bid} written units do not open reading pages: ${py(ba.slice(0, 3))}`);
    expect(ba.length, `${bid}: no written unit to open`).toBeGreaterThan(0);
    const ext: string[] = await page.evaluate((b) => [...document.querySelectorAll<HTMLAnchorElement>(`.panel[data-ctx="${b}"] .hero a, .panel[data-ctx="${b}"] .hlinks a, .panel[data-ctx="${b}"] .hrows a.hrow:not([target]), [data-navctx="${b}"] a`)].filter(a => a.getAttribute('href')!.startsWith('http')).map(a => a.href), bid);
    if (ext.length) fails.push(`${bid} navigation links out of the site: ${py(ext.slice(0, 3))}`);
    await click(`#${bid} ` + (su ? 'a.hrow' : 'a.course.live') + `[href="${ba[0]}"]`, 80);
    await step(`${bid} reading`, { id: ba[0].slice(1), nav: bid, u: (u: string) => u.startsWith(short.toUpperCase() + (su ? ' · UNIT ' : ' · ')), arrows: true, prev: true });
    for (const [pid, t] of [[`${bid}-build`, 'How it is built'], [`${bid}-order`, 'Build order'], [briefsId, 'Briefs'], [`${bid}-bibliography`, 'Bibliography'], [`${bid}-changelog`, 'Changelog']]) {
      await to(pid);
      await step(`${bid} ${t}`, { id: pid, nav: bid, t });
    }
    // A4: the course's "How it was built" page: one row per written unit, read from the front matter
    await to(`${bid}-built`);
    await step(`${bid} How it was built`, { id: `${bid}-built`, nav: bid, t: 'How it was built' });
    const nrow: number = await page.evaluate((b) => document.querySelectorAll(`#${b}-built tr[data-unit]`).length, bid);
    if (nrow !== ba.length || !await page.evaluate((b) => document.getElementById(`${b}-built`)!.hasAttribute('data-loaded'), bid))
      fails.push(`${bid}-built: ${nrow} unit rows for ${ba.length} written units, or not fetched through the shell`);
    await click('#homeB', 80);
    await step(`home after ${bid}`, { id: 'home', cont: '' });
    await tapCourse(bid);
    await step(`${bid} home resumes`, { id: bid, cont: (c: string) => c.startsWith('Continue ') && c !== '(hidden)' });
    await click('#menuB', 250);
    dr = await drawerTop();
    if (!same(dr.slice(0, 1), [`${short}: course home`])) fails.push(`${bid} drawer top: ${py(dr)}`);
    await click('#closeB', 200);
  }
  // S-NAV1 step C: the drawer on the home holds the main nav alone, Home and the areas
  await click('#homeB', 80);
  await click('#menuB', 250);
  dr = await page.evaluate(() => [...document.querySelectorAll('#drawer nav.main-nav .ditem .t')].map(t => t.textContent));
  const wantTop = ['Home', ...THEMES.map(t => t[1])];
  if (!same(dr, wantTop)) fails.push(`main nav on the home: ${py(dr)}, expected ${py(wantTop)}`);
  if (!await page.evaluate(() => (document.querySelector('#drawer nav.sub-nav') as HTMLElement).hidden)) fails.push('the sub-nav is shown on the home');
  await click('#closeB', 200);
  // a course drawer is an accordion: opening a second unit closes the first
  const AC = HIST[0];
  if (AC) {
    const ac = AC.home, unit = (n: string) => AC.unitKey.replace('{id}', AC.id).replace('{unit}', n);
    await to(ac);
    await click('#menuB', 250);
    await click(`[data-navctx="${ac}"] .dunit[data-unit="${unit('1')}"] .duh`, 30);
    await click(`[data-navctx="${ac}"] .dunit[data-unit="${unit('2')}"] .duh`, 30);
    const op: string[] = await page.evaluate((c) => [...document.querySelectorAll<HTMLElement>(`[data-navctx="${c}"] .dunit:has(>.duh[aria-expanded="true"])`)].map(u => u.dataset.unit!), ac);
    if (!same(op, [unit('2')])) fails.push(`${ac} drawer accordion: open units ${py(op)}, expected [${py(unit('2'))}]`);
    await click('#closeB', 200);
  } else console.log("nav: no history course in this edition; the course drawer accordion is not tried");
  if (!omit.includes('backlog')) {   // the backlog page (S-PAGES): kit/tests/site-log.spec.ts checks the rest
    await to('backlog');
    await step('backlog', { id: 'backlog', nav: 'none', u: nav.siteName.toUpperCase(), t: 'Backlog', arrows: false });
    const nt: number = await page.evaluate(() => document.querySelectorAll('#backlog [data-sl="order"] table.sl').length);
    if (nt !== 1) fails.push(`backlog page: ${nt} order tables, expected one (S-PAGES; kit/tests/site-log.spec.ts checks the rest)`);
  }
  // the home lists every live course under its track, in courses.py order
  await click('#homeB', 80);
  let tr: string[];
  if (nav.multi) {   // S-NAV1 step B: the home holds one tile per track, each area page its live courses
    const ht: string[] = await page.evaluate(() => [...document.querySelectorAll('#home > .cgrid.areas > a.course')].map(a => a.getAttribute('href')!));
    const wantTiles = AREA_IDS.map(a => '#' + a);
    if (!same(ht, wantTiles)) fails.push(`home area tiles: ${py(ht)}, catalog.toml gives ${py(wantTiles)}`);
    tr = await page.evaluate(() => [...document.querySelectorAll('.panel[data-kind="area"]')].map(p => p.querySelector('.hero h1')!.textContent + ':' + [...p.querySelectorAll(':scope > .track > .cgrid > a.course')].map(a => a.getAttribute('href')).join(',')));
  } else tr = await page.evaluate(() => [...document.querySelectorAll('#home .track')].map(t => t.querySelector('h2')!.textContent + ':' + [...t.querySelectorAll('.cgrid a.course')].map(a => a.getAttribute('href')).join(',')));
  if (!same(tr, nav.homeTracks)) fails.push(`home tracks: ${py(tr)}, courses.py gives ${py(nav.homeTracks)}`);
  const h1: string[] = await page.evaluate(() => [...document.querySelectorAll('.panel[data-kind="course"] h1, #home h1')].map(h => h.textContent!));
  if (h1.some(t => t.includes(' in the order') || t.startsWith('The courses'))) fails.push(`course titles not self-evident: ${py(h1)}`);
  const title = await page.title();
  if (title !== nav.title) fails.push(`page title ${py(title)}, expected ${nav.title}`);
  for (const [label, s] of log) console.log(`  ${label.padEnd(28)} ${s.id.padEnd(14)} nav=${s.nav.padEnd(7)} ${s.u} | ${s.t.slice(0, 40)} | arrows=${py(s.arrows)} prev=${py(s.prev)} next=${py(s.next)} | ${s.cont.slice(0, 60)}`);
  if (errs.length) fails.push('console errors: ' + errs.slice(0, 5).join(' | '));
  expect(fails.slice(0, 40), `${fails.length} faults`).toEqual([]);
});
