---
id: 33-p-lean1
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: grep -n "def _box" kit/viz.py prints nothing, and the built site is the same
claim:
---

# P-LEAN1 · delete _box in viz.py

*Proposed (lean report, 22 Dec 2026).* Delete `_box` in `kit/viz.py`.

Why: No caller in the repo (`docs/lean-report.md`). ⚠ A change to `kit/viz.py` makes the next `verify.py` a full run.

Place: `kit/viz.py`, with any other kit row
