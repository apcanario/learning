G4 (restructure): the CSS from the token file: DONE, pull request open
Ran in: C-cloud
Did: `design/tokens.css` is made from `design/tokens.json`; the build joins it into `design/theme.css` (`kit/theme_css.py`). No visible change.
Evidence: computed styles of 10 pages, 2 widths, 2 themes equal before and after; all CSS rules equal with the values put in; a planted 1 px found by both; `verify.py` full run ALL CHECKS PASSED. docs/CHANGELOG.md, 22 Dec 2026, G4.
Not verified: the `data-theme` toggle, hover, focus and print in the dumps (the rules proof covers the toggle); Windows; WebKit; the publish of Academy.
Rulings: the CSS names do not change, the semantic names are recorded in the token file; component variables stay in theme.css; the dead `--side:300px` is removed.
Follow-up, in the vault (the skills are generated from it): `file-unit` and `new-course` still say to copy `design/theme.css` over `kit/shell.css`. The copy is now wrong: `rot_check.py` fails on it and `build.py` repairs it.
For Pedro: (1) merge the pull request. (2) Publish Academy after the merge (docs/method.md section 10, step 6).
NEXT: C5 slice S3 of docs/archive/2026-12-22-C5-plan.md (figures on phones), after this pull request is merged.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S3 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
