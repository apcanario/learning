// The weight of a fresh load at 390 px with motion (restructure C5, S5; verify.py, P92): LCP and the longest task, from
// the browser's performance entries, on the home, a course home and What's new. The numbers are printed, not judged: they
// measure the machine. Like frames.spec.ts it runs alone on 1 worker, in verify.py's full run only (project `frames`).
import { test, expect } from './lib/site';
import { guardList, newPage } from './lib/nav';
import { H } from './lib/homechecks';

test('LCP and the longest task on a fresh load', async ({ open, siteUrl }) => {
  test.setTimeout(120_000);
  const pages: string[] = [...new Set<string>(H.perfPages)];
  guardList('the pages of the load measure', pages);
  expect(H.perfPages.length, 'the edition holds no course home to measure').toBe(3);
  expect(H.perfPages[1], 'the edition holds no course home to measure').not.toBe('new');
  const { page } = await newPage(open, siteUrl, { width: 390, height: 844, mobile: true, motion: true });
  for (const pid of pages) {
    await page.evaluate((h) => { localStorage.clear(); location.hash = h; }, pid);
    await page.evaluate(() => { (window as any).__p92 = { lcp: 0, lt: 0, n: 0 }; });
    await page.reload(); await page.waitForTimeout(100);
    await page.evaluate(() => { const p = (window as any).__p92 = { lcp: 0, lt: 0, n: 0 };
      new PerformanceObserver(l => l.getEntries().forEach(e => { p.lcp = Math.max(p.lcp, e.startTime); })).observe({ type: 'largest-contentful-paint', buffered: true });
      new PerformanceObserver(l => l.getEntries().forEach(e => { p.lt = Math.max(p.lt, e.duration); p.n++; })).observe({ type: 'longtask', buffered: true }); });
    await page.waitForTimeout(3000);
    const m: any = await page.evaluate(() => (window as any).__p92);
    expect(m.lcp, `${pid}: no largest-contentful-paint entry: nothing was measured`).toBeGreaterThan(0);
    console.log(`${pid} phone motion: LCP ${m.lcp.toFixed(0)} ms, longest task ${m.lt.toFixed(0)} ms (${m.n} long tasks over 50 ms), on a fresh load from the local server`);
  }
});
