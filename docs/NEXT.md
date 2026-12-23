C5 slice S5 (restructure): home, What's new, topography, tiles, motion: DONE, pull request open
Ran in: C-cloud
Did: these checks moved from `kit/verify.py` to `kit/tests/{home,topo,motion,swell,perf}.spec.ts`; `verify.py` is 598 lines and runs no check of its own. A scoped run checks the pages at rest at 390 and 1280 px; motion, swell and the load measure run in a full run. No visible change.
Evidence: `docs/archive/2026-12-23-C5-S5-agreement.md`: 27 planted faults red on both sides; `kit/tests/` 194 passed, 6 skipped; `check.py --site` passed; scoped `verify.py` 51 s (before 602 s); the built site equal to main; the gate on GitHub 8 min 33 s.
Not verified: a full `verify.py` run (it comes after S6); WebKit; other editions; Windows.
Rulings: the plan's sample for the full matrix; a scoped run leaves motion out; LCP runs beside the frame test.
For Pedro: merge the pull request. Nothing to publish.
NEXT: C5 slice S6 of docs/archive/2026-12-22-C5-plan.md (clean-up), then the one full run, after this pull request is merged.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S6 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
