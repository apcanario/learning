---
id: 63-c5-verify-py-slice-s6-clean-up-then-the-one-full
type: code
size: M
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the agreement file of the slice is in docs/archive/, and python3 kit/verify.py --full passes
claim:
closed: 2026-12-23
---

# C5 · verify.py, slice S6: clean-up, then the one full run

Slice S6 of `docs/archive/2026-12-22-C5-plan.md`: `verify.py` becomes the runner; `--shots` and `--layout-shots` move unchanged to `kit/shots.py`; the phone identity check returns as one test. Then the one full run, which holds every check of S0 to S5 (it has not run since S0). S0 to S5 are merged when S5's pull request is.
