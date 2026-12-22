# C5 slice S4: navigation and layouts, old and new side by side

22 Dec 2026, cloud session, 4 cores. Old: `check_nav` (5 calls), `check_history`, `check_debug`, `check_topbar`, `check_layouts`, the navigation walk and the tablet and desktop blocks of `main`, `check_frames` of `kit/verify.py` at b0138be. New: `kit/tests/{nav,history,debug,topbar,layouts,walk,columns,frames}.spec.ts`.

## Planted faults

One fault at a time, the same one in two clones, on the committed build (`academy/index.html`). "Equal" means that the two sets of fault strings are the same. The frame rows compare with the numbers taken out: two runs never measure the same milliseconds.

| # | Planted fault | Old finds it | New finds it | Faults (old / new), note |
|---|---|---|---|---|
| N1 | nav: the main nav marks the wrong item | yes | yes | 215 / 215, equal |
| N2 | nav: Escape does not close the drawer | yes | yes | 3 / 3 equal; both then stop on a click timeout, at each of the 3 sizes with a drawer |
| W1 | walk: a Continue button on the home | yes | yes | 5 / 5, equal |
| W2 | walk: the drawer accordion leaves the other unit open | yes | yes | 1 / 1, equal |
| H1 | history: pushState not called | yes | yes | 1 equal; old then stops on an exception, so its iframe part did not run; that part alone gives the second new string, equal |
| H2 | history: a back does not restore the scroll | yes | yes | 5 / 5, equal |
| D1 | debug: the `?debug` panel outside the screen | yes | yes | both stop on a click timeout on "Hide"; old lost its list with it, new also names the panel |
| D2 | debug: the readout built without `?debug` | yes | yes | 5 / 5, equal |
| T1 | top bar: an item cut at 1100 to 1140 px | yes | yes | 24 / 24, equal |
| T2 | top bar: the main nav not fixed from 1280 px | yes | yes | 24 / 24, equal |
| L1 | the sidebar 230 px (layouts, columns and nav) | yes | yes | 21 / 21, equal |
| L2 | layouts: the hero too short from 1024 px | yes | yes | 39 / 39, equal |
| L3 | layouts: a heading past the column on a phone | yes | yes | 14 / 14, equal |
| C1 | tablet: the open drawer 300 px wide | yes | yes | 1 / 1, equal |
| C2 | tablet: drawer items 30 px tall | yes | yes | 1 / 1, equal |
| C3 | desktop: the reading measure 500 px | yes | yes | 1 / 1, equal |
| C4 | desktop: the home cards in two columns | yes | yes | 1 / 1, equal |
| F1 | frames: a 400 ms task every 1.5 s | yes | yes | 4 / 4, equal but for numbers |
| F2 | frames: 45 ms of work each frame | yes | yes | 4 / 4, equal but for numbers |

`smoke.spec.ts` (new) is red on H1.

The plants N2, D1 and H1 changed the new tests: a fault now prints when it is found (`faultList` in `lib/nav.ts`), so a later click that times out does not take it along.

`check_pause` left `verify.py` in this slice: its proof is the S2 agreement. `check_webkit` left too, with no row: WebKit is not installed here and its download is refused by the network rules.

## Guards

Each row is a made-up `.verify-routes.json`; each named spec is red on its own.

| Routes file | Red in |
|---|---|
| main nav empty; no course section; a course home that does not exist | nav |
| area ids empty; an area id that does not exist | topbar, history, debug, nav, smoke, walk |
| layout pages or hero pages empty, or naming no page | layouts |
| frame pages empty, or naming no page | frames |
| no markdown course; a markdown course that does not exist; no home track | walk |
| no history course; a second course that does not exist | walk, columns |
| no theme font | columns |
| mode scoped | green: 32 skipped, each with its line; the smoke runs; frames 1 skipped |

## What differs

- **Scoped runs.** The old `verify.py` ran these checks in every run. They now run in a full run only, as the plan says; a scoped run walks home to unit and back. The gate on GitHub runs them in full when the kit, the shell, the theme or the built site changes, not for a course text.
- `check_nav`'s five calls, the six top bar widths and the six layouts are a test each, so one failure does not stop the others. `check_history` is three tests, `check_debug` three.
- A test fails on any console error (the fixture), also where the old check read page errors only (history, debug).
- `colorScheme`, viewport, scale, touch, waits (30, 60, 80, 100, 120 ms and the rest), timeouts, limits and regexes are the old ones. The walk and the two passes open the home as `new_page` did.
- New guards, stricter than before: a list that is empty or names no page; a top bar with fewer items than the nav holds; a layout run with nothing measured; a walk with no unit to open.
- The tablet pass took its report from the walk. It now reads the same row from the second course's home itself. `--shots` does the same (`shot_targets`).
- `frames` is a Playwright project with 1 worker that `verify.py` runs after the others, in a full run only. It is not a part of the gate (it measures the machine).
- `webkit` is a project that reruns `history` and `pause`. Without WebKit its 6 tests are skipped and a line says so. With WebKit installed but unable to start, they fail; the old check left itself out.
- The measuring code is unchanged: `kit/tests/lib/{nav_panel,nav_foot,nav_drawer,hist_*,dbg*,regions,clip,fold,hero_bound,topbar,walk_state,tablet_cols,desktop_side,frames}.js`, written by a script from the Python values. `tablet_cols` and `desktop_side` hold `__NAME__` marks where Python put a value in. No `//` comment cuts code: each ends at a line break.
- `kit/verify.py`: 2,746 lines to 1,758 (1,026 removed, 38 added). Probe scripts under `out/` that call the removed functions no longer run; they are records.

## Times

| What | Time |
|---|---|
| the old checks of this slice, run one after another (without `check_pause` and `check_webkit`) | 155 s |
| the new specs of this slice with `pause` and the smoke, 4 workers | 53 s |
| `frames`, alone | 28 s |
| `kit/tests/`, full (149 tests: 143 passed, 6 WebKit skipped) | 5.7 min |
| Whole scoped `verify.py`, `viz-examples` changed, after S3 | 690 s |
| Whole scoped `verify.py`, the same, after S4 | 602 s |

One run each. Where the scoped run's time is now (a second run of 603 s with a timer around each function): `check_home` 225 s, `texts_contrast` 128 s, `pose` 41 s, `check_topo` 24 s, `check_swell` 23 s, `kit/tests/` 23 s, `new_page` 11 s, `check_area` 9 s, the rest of `main` 114 s. All but `kit/tests/` is slice S5. No full `verify.py` run: one comes after S6.

## Also checked

`kit/tests/` passed on every page; `python3 check.py --site` passed; the scoped `verify.py` passed. `python3 build.py` on this branch gives the committed site of `main` (`diff -r`, with the clone's `origin/HEAD` at `main`, since the pages link to it). A fresh review agent, given the diff and the claims only, found that `layouts` and `frames` listened for console errors after the first load, so an error naming `fonts.g` at load passed; repaired, and the planted error is red in both.
