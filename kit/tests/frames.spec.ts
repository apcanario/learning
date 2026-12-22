// The 4x CPU throttle frame test (S-NAV2 step D; check_frames of verify.py, restructure C5, S4): at 1280 x 800 with
// motion allowed, 5 s of requestAnimationFrame on the home, the first area page and a history and a markdown course home:
// the median frame at most 22 ms (the home 32) and no long task over 250 ms. It measures the machine, so it is a project
// of its own (`frames`, 1 worker), which verify.py runs alone after the others, in a full run only: FRAMES=1
// npx playwright test --project=frames. lib/frames.js moved as it was.
import { test, expect } from './lib/site';
import { js, call } from './lib/reading';
import { nav, academy, fullOnly, guardList, newPage, hash, faultList } from './lib/nav';

const FRAMES_JS = js('frames'), P50_MAX = [22, 32], LONGTASK_MAX = 250, W = 1280, H = 800;

test('frames: 4x CPU throttle, motion, 5 s a page', async ({ open, siteUrl }) => {
  test.setTimeout(300_000);
  const pages: string[] = nav.framePages;
  guardList('framePages', pages);
  if (academy) expect(pages.length, 'Academy has the home, an area page and two course homes').toBe(4);
  fullOnly('frames');
  const fails = faultList(), out: string[] = [];
  for (const pid of pages) {
    const { page } = await newPage(open, siteUrl, { width: W, height: H, mobile: false, motion: true });
    const errs: string[] = [];
    page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
    page.on('pageerror', e => errs.push(String(e)));
    expect(await page.evaluate((i) => !!document.getElementById(i), pid), `${pid} is no panel of the shell`).toBe(true);
    await hash(page, pid, 800);
    const cdp = await page.context().newCDPSession(page); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 }); await page.waitForTimeout(300);
    const r: any = await call(page, FRAMES_JS, 5000);
    await page.context().close();
    out.push(`${pid} ${r.n} frames, p50 ${r.p50.toFixed(1)} ms, p95 ${r.p95.toFixed(1)} ms, longest task ${r.lt.toFixed(0)} ms`);
    const top = P50_MAX[pid === 'home' ? 1 : 0];
    if (r.p50 > top || r.lt > LONGTASK_MAX) fails.push(`frames ${W}x${H} 4x throttle #${pid}: p50 ${r.p50.toFixed(1)} ms (at most ${top}), longest task ${r.lt.toFixed(0)} ms (at most ${LONGTASK_MAX})`);
    if (errs.length) fails.push(`frames #${pid}: console errors ` + errs.slice(0, 3).join(' | '));
  }
  console.log(`frames ${W}x${H}, 4x CPU throttle, motion, 5 s: ` + out.join('; '));
  expect(fails).toEqual([]);
});
