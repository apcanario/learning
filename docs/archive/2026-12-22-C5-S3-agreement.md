# C5 slice S3: the figures on phones, old and new side by side

22 Dec 2026, cloud session, 4 cores. Old: `check_phone_figures`, `check_matrix_320`, `check_phone_lines` and `check_phone_scatters` of `kit/verify.py` at d791639. New: `kit/tests/phone-figures.spec.ts`.

## Planted faults

One fault at a time, the same one in two clones, on the committed build. Both sides were limited to `m13`, `m22`, `read-dd-a1` and `read-b2`. On the clean tree both find nothing. "Equal" means that the two sets of fault strings are the same, not only that both are red.

| # | Planted fault | Old finds it | New finds it | Faults |
|---|---|---|---|---|
| C1 | compare: a bar past the frame, phone drawing | yes | yes | 1, equal |
| C2 | compare: a value across the end of its track, phone drawing | yes | yes | 2, equal |
| C3 | compare: the same in the wide drawing (seen at 1280 px only) | yes | yes | 1, equal |
| C4 | compare: the phone shows the wide drawing | yes | yes | 6, equal |
| M1 | matrix: the label column not sticky | yes | yes | 2, equal |
| M2 | matrix: the label column over 45% of the frame | yes | yes | 2, equal |
| M3 | matrix: no label column | yes | yes | 2, equal |
| L1 | line: a point outside the frame | yes | yes | 2, equal |
| L2 | line: the drawing wider than its frame | yes | yes | 4, equal |
| X1 | scatter: a point outside the frame | yes | yes | 1, equal |
| X2 | scatter: the drawing wider than its frame | yes | yes | 4, equal |

A figure that shows no drawing at all makes `CMP_JS` throw, in the old check and in the new test alike (the code is unchanged); both are then red.

## Guards

Each row is a made-up `.verify-routes.json`.

| Routes file | Result |
|---|---|
| the four lists empty, full or scoped | red: "names no page with a ... figure" |
| a list holds an id that is no page, full, or scoped with no figure page in the run | red |
| a list holds an id that is in `all` but no panel of the shell | red |
| a listed page on which no figure is measured | red |
| the run names no page | red |
| scoped, no figure page in the run | green, 8 skipped, one line each: "no page with a ... figure in this run; nothing to measure" |

The empty-list guard holds for academy. Another edition may hold none of one kind; its tests of that kind then say so and are skipped.

## Times

| What | Time |
|---|---|
| the four old checks (measured for the plan) | 171 s |
| `kit/tests/phone-figures.spec.ts`, full (14 tests, 4 workers) | 49 s |
| `kit/tests/`, full (110 tests) | 5.0 min |
| Whole scoped `verify.py`, `viz-examples` changed, after S2 | 684 s |
| Whole scoped `verify.py`, the same, after S3 | 690 s |

One run each. The scoped run is no faster: the old checks looked only at the pages of the run, here one page. The plan's target for S3 was 45 s full. No full `verify.py` run: one comes after S6.

## What is the same and what differs

- The measuring code is unchanged: `kit/tests/lib/{cmp,mtx,line,scatter}.js`, moved by a script that held each file equal to the old string.
- The pages are the same rule as before (a panel of the shell whose fetched file matches the kind's pattern; the four patterns are equal). `expected.py` `phone_figure_pages` computes them: compare and bars 89, matrix 109, line 5, scatter 4. A scoped run takes those in its own run set, as `SCOPE.has` did.
- A page is reached by `go()` (the named panel, `READY_JS`, fonts, two frames), then 120 ms as before.
- The old checks ran one page per width. The new tests split compare into 2 shards and matrix into 4, each a fresh context.
- The limits and the fault strings are equal. New: a listed page with no measured figure is a fault.
- One difference in console errors: an error that names `fonts.g` during the first load of the home is not reported (the fixture's rule, as in S0 to S2). From then on every error is caught.
- `verify.py`: 2,956 lines to 2,746 (211 removed, 1 added).
- `kit/reviews/p98/negative-test.py` calls `check_phone_figures` and no longer runs. It is the record of P98 and is not changed.

## The relief check (repaired first, a commit of its own)

The comment on line 18 of `kit/tests/lib/relief.js` held `out.bad.push`. With the line break, all 8 relief tests pass on the clean site, so the site needs no correction. Planted `aria-hidden="false"` on the relief of `read-a1`: the old line passes, the new one reports 4 faults (dark and light, with and without motion).

The comment also made the next line, the "drawing holds text" check, the body of the `if`: it ran only on a relief whose class or aria-hidden was already wrong. It now runs on every relief. Planted text inside the same relief: the old line passes, the new one reports 4 faults.

## The built site

`python3 build.py` at d791639 and at this branch give equal folders (`diff -r`).
