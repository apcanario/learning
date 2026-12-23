// The home and the topography with motion allowed (restructure C5, S5): the motion passes of verify.py. Six viewports,
// dark and light: the home at rest and at the five poses of the swell, its texts over the contours, the area line's
// cycle; What's new, a history home, a markdown home, an area page and the pages without a topography at the same poses.
// At 1024 and 1920 px the home only. At 390 px the speed of the swell. A full run only.
import { test, expect } from './lib/site';
import { call, js, full } from './lib/reading';
import { guardList, faultList, newPage } from './lib/nav';
import { H, HOME_WIDTHS, VIEWPORTS, NEW_VIEWPORTS, POSES, guardExpect, checkTopo, checkHome, checkHarea, textsContrast, pose, play, hashTo, theme } from './lib/homechecks';

const SWELL_AMP_JS = js('swell_amp').replace('__LINES__', () => js('lines'));
const only = (what: string) => {
  if (!full) console.log(`${what}: a scoped run; not checked`);
  test.skip(!full, 'a scoped run leaves the motion passes out');
  guardExpect();
};

for (const [name, width, height, mobile] of [...HOME_WIDTHS, ...VIEWPORTS]) for (const th of ['dark', 'light'] as const) {
  test(`home with motion ${name} ${th}`, async ({ open, siteUrl }) => {
    test.setTimeout(900_000);
    only(`home with motion ${name} ${th}`);
    const { page } = await newPage(open, siteUrl, { width, height, mobile, motion: true });
    const fails = faultList();
    if (th === 'light') await theme(page);
    await hashTo(page, 'new'); await hashTo(page, 'home'); await page.waitForTimeout(200);   // the home shown afresh, each drawing at its own phase, before any pose
    await checkTopo(page, 'home', `${name} motion ${th}`, fails, true);
    await checkHome(page, name + (th === 'dark' ? ' motion' : ' motion light'), fails, true);
    if (th === 'dark') await checkHarea(page, name + ' motion', fails);   // one area word at a time, at every viewport
    for (const p of POSES) {
      await pose(page, p, 1500);
      await checkTopo(page, 'home', `${name} motion ${th} pose ${p}`, fails, true, false);
    }
    await play(page);
    expect(fails).toEqual([]);
  });

  test(`pages with motion ${name} ${th}`, async ({ open, siteUrl }) => {
    test.setTimeout(900_000);
    only(`pages with motion ${name} ${th}`);
    const topoPages: string[] = H.fullMatrix.filter((p: string) => p !== 'home');
    guardList('the pages of the motion passes', topoPages);
    expect(topoPages.length, 'What\'s new, a history home, a markdown home and an area page').toBe(H.multi ? 4 : 3);
    guardList('the pages without a topography', H.nonePages);
    const { page } = await newPage(open, siteUrl, { width, height, mobile, motion: true });
    const fails = faultList();
    if (th === 'light') await theme(page);
    for (const pid of [...topoPages, ...H.nonePages]) {
      await hashTo(page, pid); await page.waitForTimeout(250);
      await checkTopo(page, pid, `${name} motion ${th}`, fails, true);
      if (topoPages.includes(pid)) {
        for (const p of POSES) {
          await pose(page, p);
          await checkTopo(page, pid, `${name} motion ${th} pose ${p}`, fails, true, false);
          await textsContrast(page, pid, `${name} motion ${th}`, fails, ` pose ${p}`);
        }
        await play(page);
      }
    }
    expect(fails).toEqual([]);
  });
}

// S-NAV2 step D: at 1024 x 768 and 1920 x 1080 the home with motion allowed (its layer, its texts, the area line's cycle)
for (const [name, width, height, mobile] of NEW_VIEWPORTS) test(`home with motion ${name}`, async ({ open, siteUrl }) => {
  test.setTimeout(900_000);
  only(`home with motion ${name}`);
  const { page } = await newPage(open, siteUrl, { width, height, mobile, motion: true });
  const fails = faultList();
  await hashTo(page, 'new'); await hashTo(page, 'home'); await page.waitForTimeout(200);
  await checkTopo(page, 'home', `${name} motion`, fails, true);
  await checkHome(page, name + ' motion', fails, true);
  await checkHarea(page, name + ' motion', fails);
  expect(fails).toEqual([]);
});

// P93 follow-up: the move must be seen and still be slow. The peak speed of the furthest-moving point of a line in the
// home's frame at 390 px between 2 and 12 px/s, and an outer line moved between two reads 2 s apart
test('the speed of the swell on a phone', async ({ open, siteUrl }) => {
  only('the speed of the swell');
  const { page } = await newPage(open, siteUrl, { width: 390, height: 844, mobile: true, motion: true });
  const fails = faultList();
  await hashTo(page, 'home');
  const [amp, fw, fh] = await call<number[]>(page, SWELL_AMP_JS, '#home .hhome > .topo');
  const v = 1.6 * amp / (H.btime / 1000);
  const sel = "[...document.querySelectorAll('#home .hhome > .topo .topo-tall path')].find(p => +getComputedStyle(p).getPropertyValue('--d') === 1)";
  const m0 = await page.evaluate(`getComputedStyle(${sel}).transform`); await page.waitForTimeout(2000);
  const m1 = await page.evaluate(`getComputedStyle(${sel}).transform`);
  console.log(`home phone motion: the swell peaks at ${v.toFixed(1)} px/s at its furthest-moving point in the frame (${fw} x ${fh} px frame, ${amp.toFixed(1)} px each way, the outermost lines to ${1 + H.grow} over ${H.btime / 1000} s); an outer line moved in 2 s: ${m0 !== m1}`);
  if (!(v >= 2 && v <= 12)) fails.push(`home phone motion: the swell peaks at ${v.toFixed(1)} px/s, outside 2 to 12 px/s (seen, and still slow; Pedro, 5 Nov 2026: "it could be faster")`);
  if (m0 === m1) fails.push('home phone motion: the outer lines did not move in 2 s');
  expect(fails).toEqual([]);
});
