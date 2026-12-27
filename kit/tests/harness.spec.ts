// The harness itself (restructure C5, S0 review): one test for each fault the review of the slice found.
import { execFileSync } from 'child_process';
import config from '../playwright.config';
import { test, expect, routes, inRun, setTheme, KIT } from './lib/site';

/** write_routes on a made-up scoped run of the greece edition; verify.py names its own Python in PYTHON. */
function scopedRoutes(): any {
  const code = `
import json, pathlib, tempfile, types, verify_scope as v
ids = ['home', 'track-history', 'm23']
scope = types.SimpleNamespace(site=v.ROOT / 'kit' / 'editions' / 'greece', full=False, pages={'home', 'track-history'}, changed=[],
                              pages_now=dict.fromkeys(ids, ''), kind=dict.fromkeys(ids, 'site'), ctx=dict.fromkeys(ids, 'root'))
expect = dict(edition='greece', themeKey='k', omit=[], fontCss='', fontsHref='', figures={}, siteLog=None, coming={}, reading={}, phoneFigures={}, nav={}, home={}, areas=['track-history'], coursePages=['m'])
out = pathlib.Path(tempfile.mkdtemp()) / 'routes.json'
v.write_routes(scope, expect, out)
print(out.read_text(encoding='utf-8'))
`;
  return JSON.parse(execFileSync(process.env.PYTHON || 'python3', ['-c', code], { cwd: KIT, encoding: 'utf-8' }));
}

test('harness: an edition in a subfolder keeps its folder', () => {
  expect(scopedRoutes().site).toBe('editions/greece');
});

test('harness: the run set is the scope\'s, the area pages included', () => {
  expect(scopedRoutes().run).toEqual(['home', 'track-history']);
  // inRun reads that list: a page that is only there is in the run
  routes.run.push('only-in-run');
  expect(inRun('only-in-run')).toBe(true);
  routes.run.pop();
});

test('harness: setTheme goes back to dark', async ({ open }) => {
  const page = await open({ width: 390, height: 844, mobile: true });
  const state = () => page.evaluate((key) => [document.documentElement.getAttribute('data-theme'), localStorage.getItem(key)], routes.themeKey);
  await setTheme(page, 'light');
  expect(await state()).toEqual(['light', 'light']);
  await setTheme(page, 'dark');
  expect(await state()).toEqual([null, null]);
});

test('harness: a test.only left in a spec fails the run', () => {
  expect(config.forbidOnly).toBe(true);
});
