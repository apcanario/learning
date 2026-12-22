C5 (restructure, lane learning): verify.py, slice S2 (reading pages)
Ran in: C-cloud, Sonnet
Did: the reading-page checks are Playwright tests (kit/tests/reading, split, seps, reliefs, pause.spec.ts); they left verify.py. One pull request, not merged.
Evidence: docs/archive/2026-12-22-C5-S2-agreement.md (17 of 18 planted faults found by old and new; the 18th is the separator sample's planned slip; scoped verify.py passed, 684 s against 824 s; kit/tests/ 96 of 96; built site equal to main).
Not verified: a full verify.py run; a run on Windows; WebKit.
Rulings: "course family" = the 6 areas; a scoped run gives the full separator matrix to every changed reading page; check_pause stays in verify.py for the WebKit rerun until S4.
Carried: the record on main is from S1. It does not match this branch's kit/ files, so after the merge the next landing runs verify.py in full (46 minutes on S1, less the checks moved here). No full run per slice; the next one is after S6. The `pack` project waits for slice A2.
Found, not changed: in kit/tests/lib/relief.js line 18 a comment swallows one check (the old code had the same).
For Pedro: before the next `verify.py` on your laptop, run `npm ci` and `npx playwright install chromium` in kit/.
NEXT: C5 slice A0 or S3 of docs/archive/2026-12-22-C5-plan.md (S3: figures on phones), after this pull request is merged. One slice, one session, one pull request.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S3 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
