// The object reliefs (P95, P96; the browser half of check_reliefs of verify.py, restructure C5, S2): every page uses.json
// maps (in this edition) at 320, 390, 768 and 1280 px, dark and light, with and without motion. REL_JS is lib/relief.js,
// moved as it was. The library and that no other page holds a relief: kit/site_check.py check_relief_library.
import { test, expect, inRun, go, setTheme } from './lib/site';
import { posed, call, reading, guardPages, consoleErrors, shards, full, show } from './lib/reading';

const REL_JS = posed('relief').replaceAll('__REL_MAX__', String(reading.relMax));
const WIDTHS = [['phone320', 320, 640, true], ['phone', 390, 844, true], ['tablet', 768, 1024, true], ['desktop', 1280, 800, false]] as const;
const mapped: string[] = Object.keys(reading.reliefs);
const mine = mapped.filter(inRun);
const SHARDS = shards(mine.length, 2);

for (const [name, width, height, mobile] of WIDTHS) for (const shard of SHARDS) test(`reliefs: ${name} ${shard + 1}/${SHARDS.length}`, async ({ open }) => {
  test.setTimeout(600_000);
  const page = await open({ width, height, mobile, motion: true });
  await guardPages(page, mapped);
  expect(mapped.length, 'the routes file maps no relief').toBeGreaterThan(0);
  expect(reading.relMax, 'no byte budget').toBeGreaterThan(0);
  if (full) expect(mine.length).toBe(mapped.length);
  test.skip(!mine.length, 'no page with a relief changed since the last passed run; left out of this scoped run');
  const errs = consoleErrors(page), bad: string[] = [];
  let low = 1e9, poses = 0, looks = 0;
  const ids = mine.filter((_, i) => i % SHARDS.length === shard);
  for (const pid of ids) {
    await show(page, pid, go);
    for (const theme of ['dark', 'light'] as const) {
      if (theme === 'light') await setTheme(page, 'light');
      for (const motion of [false, true]) {
        await page.emulateMedia({ reducedMotion: motion ? 'no-preference' : 'reduce' }); await page.waitForTimeout(20);
        const r = await call(page, REL_JS, [pid, reading.poses, reading.btime, motion, reading.reliefs[pid]]);
        const tag = `${pid} ${name} ${theme}${motion ? ' motion' : ''}`;
        looks++;
        bad.push(...r.bad.slice(0, 4).map((b: string) => `${tag}: ${b}`));
        if (r.scroll && r.scroll[0] > r.scroll[1]) bad.push(`${tag}: the page is ${r.scroll[0]} px wide on a ${r.scroll[1]} px screen`);
        if (motion && r.minclear !== undefined) {
          low = Math.min(low, r.minclear); poses += r.poses;
          if (r.sepph.some((x: number) => Math.abs(r.ph - x) < 1e-6)) bad.push(`${tag}: the relief shares a phase with a separator`);
        }
        if (!r.bad.length) expect(r.w, `${tag}: no frame measured`).toBeGreaterThan(0);
      }
    }
  }
  console.log(`reliefs ${name} ${shard + 1}/${SHARDS.length}: ${ids.length} pages of ${mapped.length} mapped, ${looks} looks, the closest line ${low.toFixed(1)} px from its frame`);
  expect(bad.slice(0, 30), `${bad.length} faults`).toEqual([]);
  expect(poses, 'no relief posed').toBeGreaterThan(0);
  expect(errs, 'console errors').toEqual([]);
});
