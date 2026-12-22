C5 slice S4 (restructure): navigation and layouts: DONE, pull request open
Ran in: C-cloud
Did: the navigation and layout checks, the walk of `main` and the tablet and desktop passes moved from `kit/verify.py` to nine specs in `kit/tests/`; `check_webkit` is now the Playwright project `webkit`; the frame test runs alone, in a full run only. A scoped run walks home to unit and back in their place. No visible change.
Evidence: `docs/archive/2026-12-22-C5-S4-agreement.md`: 19 planted faults red on both sides; `kit/tests/` 143 passed, 6 skipped; `check.py --site` passed; scoped `verify.py` passed (602 s, before 690 s); the built site equal to main.
Not verified: a full `verify.py` run (it comes after S6); WebKit (not installable here); `--shots`; other editions; Windows.
Rulings: the moved checks run in a full run only, as the plan says; `check_webkit` left with no old and new proof.
For Pedro: merge the pull request. Nothing to publish.
NEXT: C5 slice S5 of docs/archive/2026-12-22-C5-plan.md (home, What's new, topography, tiles, motion), after this pull request is merged.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S5 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
