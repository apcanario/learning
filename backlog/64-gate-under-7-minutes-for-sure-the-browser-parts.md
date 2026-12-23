---
id: 64-gate-under-7-minutes-for-sure-the-browser-parts
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: three gate runs in a row on a change of the kit take under 7 minutes with the same checks
claim:
---

# Gate under 7 minutes for sure: the browser parts in a matrix in gate.yml (from apcanario/toolkit)

*From C5 S6 (23 Dec 2026).* The gate runs all browser parts in one Playwright run (`tools/gate_part.py`). On GitHub the
job took 419 to 514 s: the tests are bound by the 4 processors of the runner (about 1,650 s of test time). More workers
(6) were slower; Chromium without the GPU gave no time. Missing: a change of `.github/workflows/gate.yml`, a guard file:
the browser parts as a matrix of two jobs (or a larger runner).

*23 Dec 2026, later.* Guard v0.28.0 (pull request 17) changed `gate.yml`: the check `gate` can now run on several machines.
No change of the kit has run since, so its time is not measured.
