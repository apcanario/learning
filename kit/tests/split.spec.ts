// The split (check_split and check_split_md of verify.py, restructure C5, S2): a stub is empty until opened, its file is
// fetched once and kept, a section link into an unopened page loads it and lands on the section, a failed fetch shows the
// retry state and the retry loads it. On a history course with reports 2.3 to 2.5, 5.2 and 5.5; an edition without one
// checks the same on a markdown course's reading pages. It runs in every run, as it did. lib/settle.js moved as it was.
import * as fs from 'fs';
import * as path from 'path';
import type { Page } from '@playwright/test';
import { test, expect, SITE, ready, fresh, lands } from './lib/site';
import { js, reading, reports, guardPages, consoleErrors } from './lib/reading';

const SETTLE_JS = js('settle');
const PHONE = { width: 390, height: 844, mobile: true, allow: '503' };
const split = reading.split;

/** Count every fetched .html, and answer 503 for the file `down` names. */
async function counting(page: Page) {
  const hits: Record<string, number> = {}, down = new Set<string>();
  await page.context().route('**/*.html', route => {
    const u = new URL(route.request().url()).pathname.slice(1);
    hits[u] = (hits[u] || 0) + 1;
    return down.has(u) ? route.fulfill({ status: 503, body: 'down' }) : route.continue();
  });
  return { hits, down };
}
const to = async (page: Page, h: string) => { await page.evaluate((x) => { location.hash = x; }, h); await ready(page); };
const run = <T = any>(page: Page, code: string): Promise<T> => page.evaluate(code);

test('split: stubs, fetches, links into unopened pages, failed fetch and retry', async ({ open, siteUrl }) => {
  test.setTimeout(600_000);
  const page = await open(PHONE);
  await guardPages(page, reports.slice(0, 1));
  const errs = consoleErrors(page);
  const { hits, down } = await counting(page);
  const bad: string[] = [], retried: string[] = [];
  const has = (id: string) => run<boolean>(page, `!!document.getElementById('${id}')`);
  if (split.lead) await history(); else await markdown();
  if (retried.length) console.log(`split: fresh-load anchors that landed only on the retry: ${retried.join(', ')}`);
  expect(bad).toEqual([]);
  expect(errs.filter(e => !e.includes('fonts.g') && !e.includes('503')), 'console errors').toEqual([]);

  async function history() {
    const L = split.lead, S = split.second;
    const r23 = L.r['2.3'], r24 = L.r['2.4'], r25 = L.r['2.5'];
    for (const id of [r23, r24, r25, L.home, L.syl]) expect(await has(id), `${id} is no panel`).toBe(true);
    if (S) for (const id of [S.home, S.syl]) expect(await has(id), `${id} is no panel`).toBe(true);
    const [f23, f24, f25] = ['2.3', '2.4', '2.5'].map(m => `${L.home}/r-${m}.html`);
    const stub = await run<any[]>(page, `(() => { const p = document.getElementById('${r23}'); return [p.getAttribute('data-src'), p.innerHTML.length, p.hasAttribute('data-loaded')]; })()`);
    if (stub[0] !== f23 || stub[1] !== 0 || stub[2] !== false) bad.push(`split: #${r23} before opening is ${stub}, expected an empty stub fetching ${f23}`);
    await to(page, r23);
    let got = await run<any[]>(page, `[document.getElementById('${r23}').hasAttribute('data-loaded'), document.querySelectorAll('#${r23} .report h2').length, document.querySelector('#${r23} .pager').children.length]`);
    if (!(got[0] && got[1] && got[2] === 2)) bad.push(`split: #${r23} after opening (loaded, sections, pager links) = ${got}`);
    await to(page, L.home); await to(page, r23);
    if (hits[f23] !== 1) bad.push(`split: ${f23} fetched ${hits[f23]} times, expected once`);
    await page.waitForTimeout(700);   // the next report is fetched in the background
    if (!await run(page, `document.getElementById('${r24}').hasAttribute('data-loaded')`)) bad.push(`split: the next report (#${r24}) was not prefetched`);
    await run(page, `document.querySelector('#${r23} .pager a.next').click()`); await ready(page);   // P68: the cards show after the last section; clicked as a link
    if (await run(page, 'location.hash') !== `#${r24}` || hits[f24] !== 1) bad.push(`split: pager to #${r24}: hash ${await run(page, 'location.hash')}, fetched ${hits[f24]} times`);
    // a section link into a report not yet opened, on a fresh load
    const [deep, dpan] = S ? [S.r['1.2'] + '-2', S.r['1.2']] : [L.r['5.2'] + '-2', L.r['5.2']];   // P70: an edition without a second history course checks one of LEAD's
    let sec = await fresh(page, siteUrl, deep, SETTLE_JS, retried);
    if (sec[0] !== dpan || !lands(sec)) bad.push(`split: #${deep} on a fresh load gave panel ${sec[0]}, section found ${sec[1]}, top ${sec[2]}`);
    // a syllabus is a stub too (P20): empty until opened, fetched once, its prompts and copy buttons present
    const Y = S || L, sy = Y.syl, sc = Y.home, sa = `${Y.sylAnchor}-u3`;
    const s2 = await run<any[]>(page, `(() => { const p = document.getElementById('${sy}'); return [p.getAttribute('data-src'), p.innerHTML.length, (p.getAttribute('data-anchors') || '').split(' ').includes('${sa}')]; })()`);
    if (s2[0] !== `${sc}/syllabus.html` || s2[1] !== 0 || s2[2] !== true) bad.push(`split: #${sy} before opening is ${s2}, expected an empty stub fetching ${sc}/syllabus.html with its anchors`);
    await to(page, sy);
    got = await run<any[]>(page, `[document.getElementById('${sy}').hasAttribute('data-loaded'), document.querySelectorAll('#${sy} article.smod pre').length, document.querySelectorAll('#${sy} button.copy').length]`);
    if (!(got[0] && got[1] >= 80 && got[1] === got[2])) bad.push(`split: #${sy} after opening (loaded, prompts, copy buttons) = ${got}`);
    await to(page, sc); await to(page, sy);
    if (hits[`${sc}/syllabus.html`] !== 1) bad.push(`split: ${sc}/syllabus.html fetched ${hits[`${sc}/syllabus.html`]} times, expected once`);
    // a link into an unopened syllabus (a unit anchor) and into unopened briefs (a brief's card), on a fresh load
    const links: [string, string][] = [
      ...(S ? [[`${S.sylAnchor}-u3`, S.syl] as [string, string]] : []), [`${L.sylAnchor}-${r23}`, L.syl], ...split.briefs,
      [`${L.home}-u3`, L.home], ...(S ? [[`${S.home}-u1`, S.home] as [string, string]] : [])];
    let tried = 0;
    for (const [h, want] of links) {
      if (!await has(want)) continue;   // P70: a page the edition does not hold
      tried++;
      sec = await fresh(page, siteUrl, h, SETTLE_JS, retried);
      if (sec[0] !== want || !lands(sec)) bad.push(`split: #${h} on a fresh load gave panel ${sec[0]}, element found ${sec[1]}, top ${sec[2]}`);
    }
    expect(tried, 'no link into an unopened page tried').toBeGreaterThan(0);
    // a failed fetch, then the retry
    down.add(f25);
    await to(page, r25);
    const st = await run<any[]>(page, `[document.getElementById('${r25}').hasAttribute('data-failed'), !!document.querySelector('#${r25} a.hbtn[data-target="${r25}"]'), document.querySelector('#${r25} h1') && document.querySelector('#${r25} h1').textContent]`);
    if (!(st[0] && st[1] && st[2])) bad.push(`split: failed fetch state (failed, retry button, title) = ${st}`);
    down.delete(f25);
    await page.click(`#${r25} a.hbtn[data-target="${r25}"]`).catch(() => bad.push(`split: no retry button to click: ${`#${r25} a.hbtn[data-target="${r25}"]`}`)); await ready(page);
    if (!await run(page, `document.getElementById('${r25}').hasAttribute('data-loaded') && !!document.querySelector('#${r25} .report')`)) bad.push('split: retry after a failed fetch did not load the report');
    // a course home is a stub too (P22): its continue button and unit cards arrive with the fetch, and a failed fetch is retried
    if (S) {
      const s3 = await run<any[]>(page, `(() => { const p = document.getElementById('${S.home}'); return p && [p.getAttribute('data-src'), (p.getAttribute('data-anchors') || '').split(' ').includes('${S.home}-u3')]; })()`);
      if (!s3 || s3[0] !== `${S.home}/home.html` || s3[1] !== true) bad.push(`split: #${S.home} stub is ${s3}, expected ${S.home}/home.html with its unit-card anchors`);
    }
    const H = L.home;
    await run(page, 'localStorage.clear()'); await page.goto(siteUrl + '#' + H); await page.reload(); await ready(page); await page.waitForTimeout(100);
    let hm = await run<any[]>(page, `[document.getElementById('${H}').hasAttribute('data-loaded'), document.querySelectorAll('#${H} details[data-mods]').length, document.querySelectorAll('#${H} details[data-mods][open]').length, document.querySelector('#${H} .hbtn.cont').hidden, document.querySelector('#${H} .hbtn.start').hidden]`);
    if (!(hm[0] && hm[1] >= 10 && hm[2] === 1 && hm[3] && !hm[4])) bad.push(`split: #${H} on a fresh load (loaded, cards, cards open, continue hidden, start shown) = ${hm}`);
    const n0 = hits[`${H}/home.html`] || 0;   // fetched once on this load (earlier fresh loads fetched it too)
    await to(page, r23); await to(page, H); await page.waitForTimeout(50);
    hm = await run<any[]>(page, `[document.querySelector('#${H} .hbtn.cont').hidden, document.querySelector('#${H} .hbtn.cont b').textContent, document.querySelector('#${H} .hbtn.start').hidden]`);
    if (hm[0] || !hm[1].startsWith('2.3 ') || !hm[2]) bad.push(`split: #${H} continue after reading 2.3 (continue hidden, label, start hidden) = ${hm}`);
    if ((hits[`${H}/home.html`] || 0) !== n0) bad.push(`split: ${H}/home.html fetched again on a second visit (${hits[`${H}/home.html`]} in all)`);
    if (!S) console.log('split: no unopened course home in this edition; the failed course-home fetch is not tried');
    else {   // P70: the failed course-home fetch is tried on the second history course's home, unopened until here
      down.add(`${S.home}/home.html`);
      await to(page, S.home);
      const s4 = await run<any[]>(page, `[document.getElementById('${S.home}').hasAttribute('data-failed'), !!document.querySelector('#${S.home} a.hbtn[data-target="${S.home}"]')]`);
      if (s4[0] !== true || s4[1] !== true) bad.push(`split: failed course-home fetch state (failed, retry button) = ${s4}`);
      down.delete(`${S.home}/home.html`);
      await page.click(`#${S.home} a.hbtn[data-target="${S.home}"]`).catch(() => bad.push(`split: no retry button to click: ${`#${S.home} a.hbtn[data-target="${S.home}"]`}`)); await ready(page); await page.waitForTimeout(50);
      if (!await run(page, `document.getElementById('${S.home}').hasAttribute('data-loaded') && document.querySelectorAll('#${S.home} details[data-mods]').length > 5`)) bad.push('split: retry after a failed course-home fetch did not load the home');
    }
    console.log(`split: stubs empty until opened; fetched once, kept and the next report prefetched; ${tried} links into unopened pages; failed fetch and retry; the course home's continue button`);
  }

  // S-DEC4: on the first markdown course with two reading pages in one sub-course
  async function markdown() {
    console.log(`split: no history course with reports ${split.mods.join(', ')} in this edition; the history split checks are left out and the stub checks run on a markdown course`);
    const shell = fs.readFileSync(path.join(SITE, 'index.html'), 'utf-8');
    const all = (re: RegExp) => [...shell.matchAll(re)].map(m => m.slice(1));
    const reads = all(/<section class="panel" id="([^"]+)" data-ctx="([^"]+)" data-kind="report"[^>]* data-src="([^"]+)"/g);
    const cx = [...new Set(reads.map(x => x[1]))].find(c => reads.filter(x => x[1] === c).length >= 2);
    expect(cx, 'no course in this edition has two reading pages; the split is not checked').toBeTruthy();
    const esc = cx!.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const mine = reads.filter(x => x[1] === cx);
    const [r1, , f1] = mine[0], [r2, , f2] = mine[1];
    // the failed fetch: the course's third reading page, or (a course of two) another of its fetched pages, unopened until then
    const other = all(new RegExp(`<section class="panel[^"]*" id="([^"]+)" data-ctx="${esc}" data-kind="build"[^>]* data-src="([^"]+)"`, 'g')).find(x => x[0] !== r1 && x[0] !== r2);
    const [r3, f3] = mine.length > 2 ? [mine[2][0], mine[2][2]] : other ? [other[0], other[1]] : [null, null];
    const homes: Record<string, string> = Object.fromEntries(all(/<section class="panel home" id="([^"]+)"[^>]* data-src="([^"]+)"/g));
    const otherHome = Object.keys(homes).find(h => h !== cx);
    for (const [pid, f] of [[cx!, homes[cx!]], [r1, f1]]) {
      const stub = await run<any[]>(page, `(() => { const p = document.getElementById('${pid}'); return [p.getAttribute('data-src'), p.innerHTML.length, p.hasAttribute('data-loaded')]; })()`);
      if (stub[0] !== f || stub[1] !== 0 || stub[2] !== false) bad.push(`split: #${pid} before opening is ${stub}, expected an empty stub fetching ${f}`);
    }
    await to(page, cx!);
    if (!await run(page, `document.getElementById('${cx}').hasAttribute('data-loaded') && !!document.querySelector('#${cx} a.course')`)) bad.push(`split: #${cx} after opening holds no unit tiles`);
    await to(page, r1);
    const got = await run<any[]>(page, `[document.getElementById('${r1}').hasAttribute('data-loaded'), document.querySelectorAll('#${r1} .report .sec').length]`);
    if (!(got[0] && got[1])) bad.push(`split: #${r1} after opening (loaded, sections) = ${got}`);
    await to(page, cx!); await to(page, r1);
    if (hits[f1] !== 1) bad.push(`split: ${f1} fetched ${hits[f1]} times, expected once`);
    if (hits[homes[cx!]] !== 1) bad.push(`split: ${homes[cx!]} fetched ${hits[homes[cx!]]} times, expected once`);
    await page.waitForTimeout(700);   // the next page is fetched in the background
    if (!await run(page, `document.getElementById('${r2}').hasAttribute('data-loaded')`)) bad.push(`split: the next reading page (#${r2}) was not prefetched`);
    const nx = await run(page, `(() => { const a = document.querySelector('#${r1} .pager a.next'); return a && a.getAttribute('href'); })()`);
    if (nx !== `#${r2}`) bad.push(`split: #${r1}'s pager links ${nx}, expected #${r2}`);
    else {
      await run(page, `document.querySelector('#${r1} .pager a.next').click()`); await ready(page);
      if (await run(page, 'location.hash') !== `#${r2}` || hits[f2] !== 1) bad.push(`split: pager to #${r2}: hash ${await run(page, 'location.hash')}, fetched ${hits[f2]} times`);
    }
    // a link into an unopened briefs page, on a fresh load: its first anchor
    const bm = shell.match(new RegExp(`<section class="panel stack" id="([^"]+)" data-ctx="${esc}"[^>]* data-anchors="([^" ]+)`));
    if (bm) {
      const sec = await fresh(page, siteUrl, bm[2], SETTLE_JS, retried);
      if (sec[0] !== bm[1] || !lands(sec)) bad.push(`split: #${bm[2]} on a fresh load gave panel ${sec[0]}, element found ${sec[1]}, top ${sec[2]}`);
    } else console.log(`split: ${cx} has no fetched page with anchors; the link into an unopened page is not tried`);
    if (r3 === null) bad.push(`split: ${cx} has no third reading page and no other fetched page; the failed fetch is not tried`);
    else {
      await page.goto(siteUrl + '#home'); await page.reload(); await ready(page);   // a fresh load: nothing of the course opened or prefetched
      down.add(f3!);
      await to(page, r3);
      const st = await run<any[]>(page, `[document.getElementById('${r3}').hasAttribute('data-failed'), !!document.querySelector('#${r3} a.hbtn[data-target="${r3}"]')]`);
      if (st[0] !== true || st[1] !== true) bad.push(`split: failed fetch state of #${r3} (failed, retry button) = ${st}`);
      down.delete(f3!);
      await page.click(`#${r3} a.hbtn[data-target="${r3}"]`).catch(() => bad.push(`split: no retry button to click: ${`#${r3} a.hbtn[data-target="${r3}"]`}`)); await ready(page);
      if (!await run(page, `document.getElementById('${r3}').hasAttribute('data-loaded') && !document.getElementById('${r3}').hasAttribute('data-failed')`)) bad.push(`split: retry after a failed fetch did not load #${r3}`);
    }
    if (otherHome) {
      down.add(homes[otherHome]);
      await to(page, otherHome);
      const st = await run<any[]>(page, `[document.getElementById('${otherHome}').hasAttribute('data-failed'), !!document.querySelector('#${otherHome} a.hbtn[data-target="${otherHome}"]')]`);
      if (st[0] !== true || st[1] !== true) bad.push(`split: failed course-home fetch state (failed, retry button) = ${st}`);
      down.delete(homes[otherHome]);
      await page.click(`#${otherHome} a.hbtn[data-target="${otherHome}"]`).catch(() => bad.push(`split: no retry button to click: ${`#${otherHome} a.hbtn[data-target="${otherHome}"]`}`)); await ready(page); await page.waitForTimeout(50);
      if (!await run(page, `document.getElementById('${otherHome}').hasAttribute('data-loaded') && !!document.querySelector('#${otherHome} a.course')`)) bad.push('split: retry after a failed course-home fetch did not load the home');
    } else console.log('split: no second course home in this edition; the failed course-home fetch is not tried');
    console.log(`split (markdown, ${cx}): stubs empty until opened; course home and reading page fetched once and kept, the next page prefetched and its pager link; failed fetch and retry`);
  }
});
