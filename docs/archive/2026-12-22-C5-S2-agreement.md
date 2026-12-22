# C5 slice S2: the reading pages, old and new side by side

22 Dec 2026, cloud session, 4 cores. Old: `check_reading`, `check_split`, `check_split_md`, `check_seps`, the browser half of `check_reliefs` and `check_pause` of `kit/verify.py` at 77b1acf. New: `kit/tests/{reading,split,seps,reliefs,pause}.spec.ts`.

## Planted faults

One fault at a time, the same one in two clones, on the committed build. The old side was limited to `m23`, `m01`, `read-pe4` and `read-a1` (its scoped form, which gives the full matrix to each of them). The new side ran as a full run. `read-pe4` is in the separator sample; `m23`, `m01` and `read-a1` are not. On the clean tree both find nothing.

| # | Planted fault | Old finds it | New finds it |
|---|---|---|---|
| R1 | reading: the scope line removed | yes | yes |
| R2 | reading: Sources open by default | yes | yes |
| R3 | reading: the section read is not saved | yes | yes |
| P1 | split: a stub with content before it is opened | yes | yes |
| P2 | split: the next report is not prefetched | yes | yes |
| P3 | split: no retry button after a failed fetch | yes (then crashed on the click) | yes |
| P1m | markdown split: a stub with content | yes | yes |
| P2m | markdown split: no prefetch | yes | yes |
| S1 | separators: a rise with the wrong word count, page outside the sample | yes | yes |
| S2 | separators: a separator missing, page in the sample | yes | yes |
| S3 | separators: every separator over the buttons, at 320 px only | yes | yes (sample) |
| S4 | separators: the same on `m23` only, at 320 px only | yes | **no** (the sample, as planned) |
| S5 | separators: no line moves | yes | yes (sample) |
| L1 | reliefs: a caption changed | yes | yes |
| L2 | reliefs: a drawing over `viz.REL_MAX` bytes | yes | yes |
| L3 | reliefs: the layer opaque, desktop light only | yes | yes |
| U1 | pause: no drawing is marked `.off` | yes | yes |
| U2 | pause: an `.off` drawing keeps moving | yes | yes |

The markdown split is forced by `LEAD = None` on academy. It then picks `egypt-eg`, a markdown course with syllabus units, and old and new both report the same 2 faults on the clean tree (no `a.course` tile on its home; the retry of a course home). P1m and P2m add one fault to those 2 on each side. No edition of today takes this branch.

## What can slip through the separator sample

`check_seps` looked at every reading page at 320, 390, 768 and 1280 px, dark and light, with and without motion. Now every page is looked at at 390 px, dark, under reduced motion. The full matrix runs on 12 pages: in each of the 6 areas, the shortest and the longest reading page by words.

In a full run, on a page outside the 12, these are not seen:

- a separator fault that shows only at 320, 768 or 1280 px (proven: S4);
- one that shows only in the light theme (tone, visibility);
- one that shows only with motion: a line that does not swell, moves by more than `transform`, shares a phase, or leaves its frame at one of the five poses;
- a console error that only such a look raises.

The separators come from the same `viz.py` code on every page, so a fault of the code is likely to show on the sample. A fault that depends on one page's own paragraphs (their number or length) at another width or with motion is the real gap.

A scoped run gives the full matrix to every reading page it holds (the changed ones). That is more than the plan asked and closes the gap for a page whose content changed. It does not close it for a change to `viz.py`, `shell.css` or the theme, which is a full run.

## Guards

Each row is a made-up `.verify-routes.json`. Every one turned the named tests red: run empty; run naming no panel; a reading page that does not exist; sample empty; a sample id that does not exist; no course in `contexts`; no relief mapped; a relief id that does not exist; no pose; a pause course that does not exist; a split history course that does not exist.

A scoped run with no changed reading page skips `reading`, `seps` and `reliefs` with a message; it does not pass them.

## Times

| What | Time |
|---|---|
| `kit/tests/`, full (96 tests, 4 workers) | 3.6 min |
| the five S2 files alone (34 tests) | 1.5 min |
| `kit/tests/` in the scoped run | 15 s (16 s with a reading page, `m23`, changed) |
| Whole scoped `verify.py`, `viz-examples` changed, after S1 | 824 s |
| Whole scoped `verify.py`, the same, after S2 | 684 s |

One run each. The plan's target was 2.5 minutes full for S2. No full `verify.py` run: one comes after S6.

## What is the same and what differs

- The measuring code is unchanged: `kit/tests/lib/{step,src,settle,sep,relief,pause,pause_last,swell_at}.js`, moved by a script that held each rebuilt string equal to the old value. `sep.js` and `relief.js` hold `__SWELL_AT__` where `verify.py` concatenated `SWELL_AT_JS`; `relief.js` keeps `__REL_MAX__`.
- A page is reached by `go()`: the named panel, `READY_JS`, fonts, two frames. The old passes waited `READY_JS` and 20 ms. The other fixed waits are kept as they were (split 700, 50 and 100 ms; Continue 50 ms; pause 400 and 300 ms; theme and motion 20 ms).
- A click has 30 s, Python Playwright's default. Node has none, so it is now set in `lib/site.ts`, for the sweep too.
- A missing retry button is a reported fault. The old check crashed on the click.
- Each check ran on one page. Now `reading`, `seps` and `reliefs` run in shards, each a fresh context.
- The limits, regexes and stop conditions are equal. The one reduction is the separator sample above.
- `check_pause` stays defined in `verify.py`: `check_webkit` calls it. Only its Chromium call left. It goes with the `webkit` project (S4). `PAUSE_JS` has one copy, read by both.
- The values both sides need (`LEAD`, `SECOND`, `MDNAV`, `SAMPLE`, the poses and the sweep time) moved from `verify.py` to `expected.py`; `verify.py` imports them.
- `verify.py`: 3,572 lines to 2,956 (626 removed, 10 added).

## Found in the old code, not changed

In `REL_JS` a `//` comment holds the rest of its line, `out.bad.push(...)` included. So the class and `aria-hidden` check of a relief reports nothing, and "the drawing holds text" is reported only when that class check is already false. The code moved unchanged (`kit/tests/lib/relief.js`, line 18). The repair is one line break, in a change of its own.

## The built site

`python3 build.py` at 77b1acf and at this branch give equal folders (`diff -r`). The committed build is not changed.
