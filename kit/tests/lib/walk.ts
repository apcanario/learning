// The walk of check_history and check_debug: home -> (area) -> course -> unit by the links a reader taps.
import type { Frame, Page } from '@playwright/test';
import { ready } from './site';
import { js, call } from './reading';
import { nav, py, tuples } from './nav';

export const HIST_PATH_JS = js('hist_path'), HIST_UNIT_JS = js('hist_unit'), HIST_AT_JS = js('hist_at');
export type At = { id: string; y: number; max: number; n: number; hash: string };
export type Level = [string, number];
export const levelsText = tuples;

/** The fetch landed and the restore ran. */
export async function histReady(fr: Page | Frame): Promise<void> {
  await ready(fr); await fr.waitForTimeout(350);
}
export const histAt = (fr: Page | Frame) => call<At>(fr, HIST_AT_JS);

/** Returns [panel, y] per level, home first; null when a level is wrong (the fault is in `fails`). */
export async function histWalk(fr: Page | Frame, label: string, fails: string[], scroll = true): Promise<Level[] | null> {
  await histReady(fr);
  let at = await histAt(fr);
  if (at.id !== 'home') { fails.push(`history ${label}: the fresh load shows ${at.id}, not the home`); return null; }
  const links = await call<[string, string][]>(fr, HIST_PATH_JS);
  // S-NAV1 step B: with area pages two levels, home -> area -> course -> unit; an edition of one track keeps one
  if (nav.multi && links.length !== 2) { fails.push(`history ${label}: the walk found ${py(links)}, expected the home's area tile, then the area's course tile`); return null; }
  if (!links.length) { fails.push(`history ${label}: no course tile on the home`); return null; }
  const levels: Level[] = [];
  async function leave(sel: string, want: string): Promise<boolean> {
    let at = await histAt(fr);
    if (scroll) {   // 40% of the page's height; a page with less than 250 px to scroll to its foot
      await fr.evaluate(`window.scrollTo(0, ${at.max * .4 >= 100 ? Math.trunc(at.max * .4) : at.max})`); await fr.waitForTimeout(350);   // past the save's 200 ms debounce
      at = await histAt(fr);
      if (at.y < 30) fails.push(`history ${label}: ${at.id} scrolls only ${at.max} px, too short to test its restore`);
    }
    levels.push([at.id, at.y]);
    await call(fr, '(s) => document.querySelector(s).click()', sel);   // a tap, without Playwright scrolling the link into view
    await histReady(fr);
    const now = await histAt(fr);
    if (now.id !== want) { fails.push(`history ${label}: ${sel} opened ${now.id}, expected ${want}`); return false; }
    if (now.y !== 0) fails.push(`history ${label}: ${want} opened at y=${now.y}, expected the top`);
    return true;
  }
  for (const [sel, want] of links) if (!await leave(sel, want)) return null;
  const cid = links[links.length - 1][1];
  const unit = await call<string | null>(fr, HIST_UNIT_JS, cid);
  if (!unit) { fails.push(`history ${label}: no unit link on ${cid}`); return null; }
  if (!await leave(`#${cid} a[data-target="${unit}"]`, unit)) return null;
  at = await histAt(fr);
  if (scroll) { await fr.evaluate(`window.scrollTo(0, ${Math.trunc(at.max * .4)})`); await fr.waitForTimeout(350); at = await histAt(fr); }
  levels.push([at.id, at.y]);
  return levels;
}

export const REFUSE_PUSH = "history.pushState = function(){ throw new DOMException('refused', 'SecurityError'); };";
