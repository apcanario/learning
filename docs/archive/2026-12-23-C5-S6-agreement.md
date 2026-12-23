# C5 slice S6: clean-up, the gate's time, the one full run

23 Dec 2026, cloud session, 4 cores. Main at ead2f1c.

## The clean-up

| What | Now | Proof |
|---|---|---|
| `kit/verify.py` | the runner, 87 lines (598 before) | the full run below |
| `--shots`, `--layout-shots` | `kit/shots.py`, cut from `verify.py` by script; `verify.py --shots` runs the checks, then `shots.py` | main's `verify.py` (checks stubbed) and `shots.py`, `--shots --page m23`: 612 files each, the same names, all 612 byte-equal |
| the phone identity | `kit/tests/phone.spec.ts`, `lib/phone_dump.js` (the old string) | the table below |
| the old docstring of `verify.py` | `docs/checks.md` | |

## Planted faults: the phone identity

The same fault in two clones (the inlined theme and `kit/shell.css`). Old: `check_phone_identity` of 6984b53e^, with
`PHONE_REF` set to the merge base. New: `phone.spec.ts`.

| # | Planted fault | Old finds it | New finds it | Views named (old / new), note |
|---|---|---|---|---|
| PF1 | a pill 1 px wider in padding | yes | yes | 24 / 24, the same views |
| PF2 | a light-theme token changed | yes | yes | 6 / 6 (390 px light only), the same |
| PF3 | 17 px of left padding under 340 px | yes | yes | 6 / 6 (320 px only), the same |
| PF4 | the drawer 84vw in place of 86vw | yes | yes | 24 / 24, the same |
| PF3 with `PHONE_CHANGE=P-NAV8` | | | passes, prints the differences | |

Two plants changed nothing on either side (a later rule won) and were replaced; they do not count.

Guards, made-up routes files: an area page that does not exist, and no reading page: red; a scoped run: skipped with a
line; a `PHONE_BASE` that does not exist: red. A route that never serves the old theme is red (added after the review).

## The gate on GitHub

| Head | What ran | Job, s | Playwright |
|---|---|---|---|
| main after S5 (PR of S5) | one run per part | 548 | parts sum 523 s |
| e8aefa8 | one run for 23 parts, 4 workers | 481 | 7.0 min |
| de77676 | the same, 6 workers | 514 | 7.7 min |
| 8fb312b | 4 workers, Chromium without the GPU | 465 | 7.0 min |
| af3054f | 4 workers (the GPU flags taken out again) | 419 | 6.2 min |
| 296b96c | the same, records only since af3054f | 578 | 8.6 min |
| ed9edbd | after the review | 468 | 7.0 min |

`e8aefa8` holds the first commit only. The GPU flags also moved one printed contrast (What's new, 5.62 to 5.32), so they
went. **7 minutes is not reached for sure:** the same setup gave 419 to 578 s. The tests are bound by the processors, and the runners
differ (test time summed over the workers: 1,433 to 2,022 s for the same tests).
Missing: a change of `gate.yml` (a guard file): the browser parts as a matrix, or a larger runner (backlog item 64).

Seconds of test time per part on 8fb312b: sweep 471, motion 349, reliefs 187, phone-figures 166, reading 125, seps 112,
topo 50, layouts 35, nav 28, swell 26, topbar 22, home 16, debug 13, walk 13, history 12, pause 9, site-log 5, split 5,
columns 4, smoke 3, coming 3, harness 0.3, figures 0.3.

The single run can never pass a part with nothing run (`outcomes` of `tools/gate_part.py`), shown with made-up reports:
empty report, a part with no test, an error of the run, a bad exit with no failed test, a test with no result, a part
that does not exist: each gives FAIL.

## The one full run

`python3 kit/verify.py --full` on af3054f, idle machine: **ALL CHECKS PASSED, 569 s**. `kit/tests/` 195 passed, 6 WebKit
skipped, 511 s; frames and load alone, 2 passed, 39 s; the rest (site_check, routes, index, rot) about 19 s. No fault
found. Test time per file, s: sweep 670, motion 367, reliefs 191, phone-figures 178, reading 136, seps 120, topo 62,
phone 60, layouts 40, nav 32, swell 31, topbar 28, frames 27, home 17, walk 15, debug 13, history 12, perf 10,
pause 9, split 5, site-log 5, columns 4, smoke 3, coming 3.

The run was repeated after the repairs of the review, on the final code (84769b7f and after): ALL CHECKS PASSED,
455 s; 195 passed, 6 skipped, 398 s; frames and load 38 s. A scoped `verify.py` with no page changed: 39 s.

## What differs from the old phone identity

- The reference is the merge base with `origin/main` (`PHONE_BASE` for another), not a pinned commit. On main the two
  themes are equal and the line says so.
- Boxes and computed styles only, no pixel hashes: a change that shows in pixels alone now slips.
- `PHONE_CHANGE=<row>` prints the differences and passes. A full run only. The test took 60 s, not the 30 s of the plan.
- The views, the widths and themes, the waits (200, 500, 500 ms) and the three tries are the old ones.

## The review

A fresh agent, given the diff and the claims only, found no way for the gate on GitHub to pass wrongly (failing test,
exit in a test, timeout, hook errors, load error, empty spec, stale result files). Repaired after it: a gate run on a
machine with `GATE_BATCH` could report a verdict from before an edit (the switch is gone: the single run is on GitHub
only); a part whose tests were all skipped counted as passed; the phone test did not assert that the old theme was
served; one line of `docs/checks.md` said "this file". Not repaired, known: the gate's 35 minutes per step now cover all
browser parts together (the run takes under 10); two gate runs in one checkout on GitHub would share `.gate/`.
It found C2 (no check of `verify.py` lost) and C3 (the shot code equal by syntax tree) true.
