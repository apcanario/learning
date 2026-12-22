# C5 slice S1: the sweep, old and new side by side

22 Dec 2026, cloud session, 4 cores. Old: `check_panels` (five passes), the drawer loop, `check_contrast` and the phone layout line of `kit/verify.py` at 254880d. New: `kit/tests/sweep.spec.ts`.

## Planted faults

One fault at a time, the same one in two clones, on the committed build, both sides limited to seven pages (`home`, `track-history`, `greece`, `m23`, `rm01`, `viz-examples`, `changelog`). On the clean tree both find nothing. "Where" is the passes that found it.

| # | Planted fault | Old finds it | New finds it | Where (old and new the same) |
|---|---|---|---|---|
| 1 | a 900 px table in one unit fragment | yes | yes | phone, phone light, tablet, desktop |
| 2 | two boxes 4 px apart | yes | yes | all five |
| 3 | a 40 px button | yes | yes | all five |
| 4 | `#999` text on the paper in light | yes | yes | light contrast |
| 5 | pure white text in light | yes | yes | light contrast |
| 6 | a fragment that answers 404 | yes | yes | all five |
| 7 | the viewport meta removed | yes | yes | phone layout, phone, phone light |
| 8 | a figure frame wider than the phone without its cue | yes | yes | phone, phone light, desktop |
| 9 | a label outside its figure in a unit | yes | yes | phone |
| 10 | `console.error` in the shell script | yes | yes | console (new: the layout test too) |
| 11 | a wide heading in phone light only | yes | yes | phone light |
| 12 | a wide block on the tablet only | yes | yes | tablet |
| 13 | a wide block from 1800 px only | yes | yes | 1920 px |
| 14 | a wide block at 1280 px only | yes | yes | desktop |
| 15 | drawer items touching | yes | yes | drawer |
| 16 | drawer wider than itself | yes | yes | drawer |
| 17 | a 30 px target in the sidebar | yes | yes | desktop, 1920 px |
| 18 | pale drawer text in light | yes | yes | light contrast |

Rows 2 and 16: the first plant changed nothing on screen and both sides found nothing; the rows are the second plant.

## Times

| What | Time |
|---|---|
| New sweep, full (386 pages, all of `kit/tests/`, 62 tests, 4 workers) | 2.1 to 2.2 min |
| `kit/tests/` in the scoped run | 13 s |
| Whole scoped `verify.py`, one changed page, before S1 (S0 code) | 804 s |
| Whole scoped `verify.py`, the same, after S1 | 824 s |
| Whole full `verify.py`, after S1 and the review | 2762 s (46 min), `kit/tests/` 142 s of it |

One run each. A scoped run is no faster: its time is in the checks not yet moved. The old sweep was not timed alone here; the plan's figures for it sum to about 6 minutes. The plan's target was 2 minutes full and 15 s scoped.

## Proof run

The first scoped run failed: `desktop: theme fonts not loaded from fonts/: ['Gentium Book Plus']`. That check had relied on the desktop sweep, which loaded the pages that draw with the face. It now reads the run's pages first, until the theme fonts are loaded. The second run: exit 0, ALL CHECKS PASSED. It ran in a scratch clone with a seeded record and `viz-examples` marked as changed; that record is not committed.

The full run on the reviewed head (07828ae): exit 0, ALL CHECKS PASSED, 62 tests; its record is in `kit/verify-hashes.json`.

## What is the same and what differs

- The measuring code is unchanged: `kit/tests/lib/box.js`, `target.js`, `frame.js`, `fig.js`, `contrast.js`, moved by script. `verify.py` still reads `box.js` and `target.js` for the tablet and desktop drawers.
- Each pass runs in up to 8 shards, each shard one page, hash by hash. The old passes used one page for all panels.
- No fixed waits: the named panel, `READY_JS`, two frames; for colours and the drawer, the end of running animations.
- A test holds that the pages of the routes file are the panels of the shell, so no panel is left out of the sweep in silence.

## After the review of the pull request

A fresh review said `FIX FIRST`, one finding: with `run: []` (or ids that are no panel) in the routes file no sweep test was made and the result was "4 passed"; with `drawers: []` the drawer test passed on nothing. Both were reproduced. The first test now holds that the run names panels and nothing else, and the drawer test that the list holds `home`; the three made-up cases now fail. The reviewer planted six further faults: old and new both find all six.

## The built site

`python3 build.py` at 254880d and at this branch give equal folders (`diff -r`). The committed build is not changed.
