---
id: 34-p-lean2
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the shared lines stand once in kit/viz.py, and the built site is the same byte for byte
claim:
closed: 2027-01-02
---

# P-LEAN2 · one function for the shared checks of the bars

*Proposed (lean report, 22 Dec 2026).* Put the shared checks of `_bars_wide` and `_bars_phone` in one function.

Why: About 45 repeated lines in two places that can drift apart. ⚠ The built figures must stay byte for byte; a full `verify.py` run.

Place: `kit/viz.py`, with P-LEAN1
