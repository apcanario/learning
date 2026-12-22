# C5 slice S0: old and new side by side

22 Dec 2026, cloud session, 4 cores, Node 22.24.0, `@playwright/test` 1.63.0 and Python Playwright 1.63.0, both on Chromium revision 1243. Old: `kit/verify.py` at 890225d (`check_coming`, `check_site_log`, `check_figures`). New: `kit/tests/coming.spec.ts`, `site-log.spec.ts`, `figures.spec.ts`.

## Planted faults

One fault at a time, the same one in two clones of the repo, on the committed build. "Finds it" means the old function added a failure, or a test of the new spec file failed. On the clean tree both find nothing.

| # | Planted fault | Old check | Old finds it | New finds it |
|---|---|---|---|---|
| 1 | one row of the Backlog order table dropped | `check_site_log` | yes | yes |
| 2 | two areas of the Changelog swapped | `check_site_log` | yes | yes |
| 3 | 2000 px wide element in `changelog.html` | `check_site_log` | yes | yes |
| 4 | `white-space: nowrap` on `td.c-text` | `check_site_log` | yes | yes |
| 5 | the same at 1280 px only | `check_site_log` | yes | yes |
| 6 | code column 120 px wide | `check_site_log` | yes | yes |
| 7 | sentence column under 110 px | `check_site_log` | yes | yes |
| 8 | one Changelog entry dropped | `check_site_log` | yes | yes |
| 9 | Changelog not newest first | `check_site_log` | yes | yes |
| 10 | one figure of `viz-examples.html` removed | `check_figures` | yes | yes |
| 11 | one figure kind repeated | `check_figures` | yes | yes |
| 12 | a label outside its drawing | `check_figures` | yes | yes |
| 13 | `console.error` in the shell script | all three | yes | yes |
| 14 | Coming next: one row dropped | `check_coming` | yes | yes |
| 15 | Coming next: two rows swapped | `check_coming` | yes | yes |
| 16 | Coming next: a wrong count | `check_coming` | yes | yes |
| 17 | Coming next: a wrong tone | `check_coming` | yes | yes |
| 18 | Coming next: a wrong section heading | `check_coming` | yes | yes |
| 19 | Coming next: a wrong closing count | `check_coming` | yes | yes |
| 20 | Coming next: a wide element | `check_coming` | yes | yes |
| 21 | Coming next: a wide area label, light theme only | `check_coming` | yes | yes |
| 22 | Coming next: the panel's class lost | `check_coming` | yes | yes |

The first try at rows 6 and 7 changed nothing on screen (the table has a fixed layout); both sides found nothing. The rows above are the second try.

## After the review of the pull request

A fresh review said `fix`: four faults of the harness and one nit. `kit/tests/harness.spec.ts` holds one test for each fault; all four failed on the code before the fix (18 tests now). The 22 rows above were run again on the fixed code (36706d0): old yes, new yes on every row.

## The proof run

`python3 verify.py`, scoped to one changed page (`viz-examples`): exit 0, 804 s, ALL CHECKS PASSED, the 18 tests in 4 s. No record matched the new `kit/` files, so the run was made in a scratch clone with a record seeded from the current sources and that one page marked as changed. That record is not committed. No full run was finished for this slice (ruling of the restructure run: the full run with its record comes after S1 and after S6).

## Times

| | Old (three functions) | New (18 tests, 4 workers) |
|---|---|---|
| Clean tree, with the browser start | 8.2 to 8.6 s | 3.9 to 5.3 s |

Target of the plan: 10 s.

## What is the same and what differs

- The measuring code is unchanged: `SL_JS` and `COMING_JS` moved as they were; `FIG_JS` is now `kit/tests/lib/fig.js`, one copy, which `verify.py` still reads for every panel.
- The expected values come from the same Python code (`kit/expected.py`), through `kit/.verify-routes.json`.
- Coming next is now also checked at 320 and 1280 px (old: 390 px only).
- The tests wait for the named panel and `READY_JS`, then two frames. The old code waited a fixed 80 or 200 ms.

## The built site

`python3 build.py` at 890225d and at this branch give equal folders (`diff -r`). Both differ from the committed build in the same way on this machine (non-breaking spaces and the like: the installed Python `markdown` is 3.11.4). The committed build is not changed.
