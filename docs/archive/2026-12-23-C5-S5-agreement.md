# C5 slice S5: home, What's new, topography, tiles, motion, old and new side by side

23 Dec 2026, cloud session, 4 cores. Old: `check_home`, `check_new`, `check_harea`, `hero_contrast`, `check_topo`, `check_tiles`, `check_area`, `texts_contrast`, `check_swell`, the tap test and the swell speed check of `main`, of `kit/verify.py` at 8558ec9. New: `kit/tests/{home,topo,motion,swell,perf}.spec.ts` with `lib/homechecks.ts`.

## Planted faults

One fault at a time, the same one in two clones, on the committed build. Old: a driver imports `main`'s `verify.py` and runs its blocks. New: the spec of the block. "Equal" means that the two sets of fault strings are the same. Both sides ran at 390 and 1280 px only (motion: 390 px), to keep each plant to minutes; the other viewports are the same code.

| # | Planted fault | Old finds it | New finds it | Faults (old / new), note |
|---|---|---|---|---|
| H1 | home: an area word misspelt | yes | yes | 4 / 4, equal |
| H2 | home: the What's new link filled | yes | yes | 8 / 8, equal |
| H3 | home: a tile with a wrong word count | yes | yes | 4 / 4, equal |
| HC1 | hero contrast: a dim lede on the home | yes | yes | 4 / 4, equal |
| HC2 | hero contrast: one area word dim, with motion | yes | yes | 12 / 12, equal |
| N1 | What's new: two rows swapped | yes | yes | 2 / 2, equal |
| N2 | What's new: a row gone | yes | yes | 2 / 2, equal |
| TAP1 | taps: the What's new link does nothing | yes | yes | 1 / 1, equal |
| TAP2 | taps: the Greece tile lands down the page | yes | yes | 1 / 1, equal |
| HA1 | area line: a 9 s cycle | yes | yes | 52 / 52, equal |
| HA2 | area line: a shown word not at rest | yes | yes | 4 / 4, equal |
| T1 | topography: no layout shown behind Greece | yes | yes | 4 / 4, equal |
| T2 | topography: a day of What's new in the wrong tone | yes | yes | 4 / 4, equal |
| T3 | topography with motion: Greece does not swell | yes | yes | 12 / 12, equal |
| T4 | topography with motion: the swell too large | yes | yes | 588 / 277: old also visits eight pages outside the sample; on the pages both visit, 277 / 277, equal but for numbers (the swell is running when it is read) |
| TI1 | tiles: a line over two lines | yes | yes | 48 / 48, equal |
| TI2 | tiles: a wrong stat | yes | yes | 4 / 4, equal |
| AR1 | area page: the lede changed | yes | yes | 4 / 4, equal |
| AR2 | area page: it scrolls sideways | yes | yes | 12 / 12, equal |
| TC1 | hero texts: a dim lede on Greece | yes | yes | 5 / 5, equal |
| TC2 | hero texts: a dim title on What's new | yes | yes | 5 / 5, equal |
| SW1 | swell: a reading page whose drawings do not swell | yes | yes | 16 / 16, equal |
| SW2 | swell: lines move under reduced motion | yes | yes | 12 / 12, equal |
| SW3 | swell: a `--d` outside 0 to 1 | yes | yes | 2 / 2, equal |
| SP1 | speed: a swell too slow to see | yes | yes | 1 / 1, equal |
| SP2 | speed: the outer lines do not move | yes | yes | 1 / 1, equal |
| C1 | a console error at the first load | yes | yes | both report the console error (each in its own words) |

LCP and the longest task have no planted row: they print numbers and judge nothing, old and new. Their one fault (no course home to measure) is in the guards. Plants that changed nothing on either side were replaced and do not count.

## The review

A fresh agent, given the diff and the claims only, proved one claim false: `texts_contrast` had run on every sampled course home and area page (in the motion passes), and the new specs measured only the four pages of the full matrix, so Rome, Brand + AI (two) and five area pages had no hero contrast check. `topo.spec.ts` now measures them at rest at 390 and 1280 px, dark, and a scoped run does so for its own pages.

| # | Planted fault | Old finds it | New finds it | Note |
|---|---|---|---|---|
| RV1 | a dim lede on Rome and on the Marketing area page | yes (1.09:1, 1.05:1, the reviewer's run) | yes (1.07:1, 1.05:1), red at 390 and 1280 px | the old ratios are from the motion poses, so the two do not compare as strings |

It also found: the reduced-motion half of the swell asserted no drawing (now it does; red with a page that has none); the load measure asserted nothing (now an LCP of 0 is red); one docstring of `verify_scope.py` was out of date. Its other attempts found the claims true: the 14 JavaScript strings equal the old ones, and 152 old fault strings from its own plants all appear in the new output.

## Guards

Each row is a made-up `.verify-routes.json`.

| Routes file | Red in |
|---|---|
| no course, no area, or no What's new row in the sources | home, topo, motion |
| sampled pages empty, or one that does not exist | topo |
| full matrix empty, or naming no page | topo, motion |
| pages without a topography empty | topo, motion |
| swell pages empty, or one that does not exist | swell |
| load pages empty, or one that does not exist | perf |
| no taps; a tap on no page; a tap on a link that does not exist | home |
| mode scoped | green: home and topo run 2 and skip 6 with a line; motion (27) and swell (8) skip with a line |

## What differs

- **The full matrix** (eight viewports, dark and light; with motion the five poses) is on the home, What's new, one history home (Greece), one markdown home (Information architecture), one area page (History) and the pages without a topography. Every other course home, area page and reading page: 390 and 1280 px, dark, at rest, with the hero's texts measured on the course homes and area pages. They get no motion pass. This is what the plan says; a fault of width, light theme or motion on such a page now slips.
- **A scoped run** checks at rest, at 390 and 1280 px, the home, What's new and its own pages; the motion passes, the swell and the load measure are in a full run only. The old scoped run ran them. The gate on GitHub runs all of them except the load measure when the built site, the kit or the theme changes.
- **LCP and the longest task** run with the frame test (project `frames`, 1 worker, full run only). Not in the gate, where they never were.
- **The contrast screenshot** covers only the rectangle that holds the text boxes; the old one covered the screen (or the whole hero) and cropped. The crop arithmetic is the same. Two whole shots of one paused page already differ in the colours of 119 of 2,020 boxes; a clipped and a whole shot differ in 128.
- New guards, stricter than before: an empty or unknown list is red; a tap whose link is not there is red (the old loop went past it); a swell page with no drawing or line is red; a hero with no text to measure is red.
- A test fails on any console error (the fixture), as before the old run failed at its end.
- The measuring code is unchanged: `kit/tests/lib/{home,hero_texts,harea,topo,tiles,area,whats_new,land,swell_lines,hero_all,pose,lines,swell_amp,swell}.js`, written by a script from the Python values; `__SITE__`, `__SWELL_AT__` and `__LINES__` mark where Python put a value in. PNG pixels are read by `lib/png.ts` (PIL before).
- `home_expect` moved to `kit/expected.py`. It takes 11 s, so `tools/gate_part.py` on GitHub writes the routes file once per run and the later parts read it.
- `kit/verify.py`: 1,758 lines to 598 (1,177 removed, 17 added). `--shots` and `--layout-shots` stay for S6. Probe scripts under `out/` that call the removed functions no longer run; they are records.

## Times

| What | Time |
|---|---|
| Whole scoped `verify.py`, `viz-examples` marked as changed, after S4 | 602 s |
| The same, after S5 and the repair | 55 s (of it `kit/tests/` 34 s; the rest is the no-browser checks and the routes file) |
| `kit/tests/`, full (200 tests: 194 passed, 6 WebKit skipped), 4 workers | 7.4 min |

One run each. No full `verify.py` run: one comes after S6.

## Also checked

`kit/tests/` passed; `python3 check.py --site` passed; the scoped `verify.py` passed; `python3 build.py` on this branch gives the committed site of `main` (no change in `git status`); `--shots` ran at 390 px (134 files) with the browser path set by the driver.
