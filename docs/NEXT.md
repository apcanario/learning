C5 (restructure, lane learning): verify.py, slice S1 (the sweep)
Ran in: C-cloud, Sonnet
Did: kit/tests/sweep.spec.ts holds the every-panel sweep, the drawer loop, the light contrast and the phone layout line; they left verify.py. One pull request, not merged.
Evidence: docs/archive/2026-12-22-C5-S1-agreement.md (18 of 18 planted faults found by old and new; scoped verify.py passed, 824 s; full verify.py passed, 2762 s, its record committed).
Not verified: a run on Windows; WebKit.
Rulings: the desktop font check now reads the run's pages first (it relied on the old sweep).
Carried: the record matches this branch's kit/ files, so after the merge a landing is scoped again. No full run per slice; the next one is after S6. The `pack` project waits for slice A2.
For Pedro: before the next `verify.py` on your laptop, run `npm ci` and `npx playwright install chromium` in kit/.
NEXT: C5 slice A0 or S2 of docs/archive/2026-12-22-C5-plan.md (S2: reading pages), after this pull request is merged. One slice, one session, one pull request.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S2 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
