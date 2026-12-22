C5 (restructure, lane learning): verify.py, slice S0 (the Playwright harness)
Ran in: C-cloud, Sonnet
Did: kit/tests/ holds Coming next, the Backlog and Changelog layouts and the examples page; their three functions left verify.py. `npm ci` in kit/ once per clone. One pull request, not merged.
Evidence: docs/archive/2026-12-22-C5-S0-agreement.md (22 of 22 planted faults found by old and new; one scoped verify.py run passed, 804 s).
Not verified: a full verify.py run; a run on Windows; a machine that downloads its own Chromium.
Rulings: the `pack` project waits for slice A2. Coming next is also checked at 320 and 1280 px, as the plan's routes say.
Carried: the full verify.py run with its record comes after slice S1 and after S6, not per slice. Until then a landing on main is a full run (kit/verify-hashes.json does not match the new kit/ files).
For Pedro: before the next `verify.py` on your laptop, run `npm ci` and `npx playwright install chromium` in kit/.
NEXT: C5 slice S1 of docs/archive/2026-12-22-C5-plan.md (the every-panel sweep; read "WHAT S1 MUST KNOW" there), after this pull request is merged. One slice, one session, one pull request.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S1 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
