// The examples page (V1; check_figures, moved here in restructure C5, S0): through the shell, one figure per kind, then
// one hard case per drawing fault P55 fixed, and the geometry of each (lib/fig.js, the same code verify.py runs on every
// panel). That the blocks that must stop the build do so is checked by kit/site_check.py.
import * as fs from 'fs';
import * as path from 'path';
import { test, expect, routes, inRun, go } from './lib/site';

const FIG_JS = fs.readFileSync(path.join(__dirname, 'lib', 'fig.js'), 'utf-8').trim();

test('figures: the examples page', async ({ open }) => {
  test.skip(routes.omit.includes('figures'), `edition ${routes.edition} leaves out the examples page; the figure blocks are still checked (figure keys)`);
  test.skip(!inRun('viz-examples'), 'the examples page is unchanged since the last passed run; left out of this scoped run');
  const { kinds, figures } = routes.expect.figures;
  const page = await open({ width: 390, height: 844, mobile: true });
  await go(page, 'viz-examples');
  const res: any = await page.evaluate(`(${FIG_JS})('#viz-examples')`);
  const bad: string[] = [];
  if (res.n !== figures) bad.push(`viz-examples: ${res.n} figures in the panel, expected ${figures}`);
  if (new Set(res.kinds.slice(0, kinds)).size !== kinds) bad.push(`viz-examples: a kind appears twice among the kinds: ${res.kinds.slice(0, kinds)}`);
  bad.push(...res.bad.slice(0, 12).map((b: string) => 'viz-examples: ' + b));
  console.log(`figures: ${kinds} kinds and ${res.n - kinds} hard cases on the examples page; ${res.bad.length} geometry faults`);
  expect(bad).toEqual([]);
});
