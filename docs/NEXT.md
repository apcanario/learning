P12 (restructure): the shared pipeline: DONE
Ran in: C-cloud, Opus
Did: template, guard, gate, board and nightly run of apcanario/toolkit 0.26.1; the landing rule is a branch and a pull request. One pull request from restructure/P12. No page changed; nothing under kit/ changed.
Evidence: docs/CHANGELOG.md, 22 Dec 2026, P12.
Not verified: the nightly run on GitHub (it starts only from main); the check `guard` (it reports after the ruleset script); a full verify.py run; Windows; WebKit.
Rulings: in the changelog entry.
Carried from C5 S2: the record on main is from S1 and does not match the kit/ files on main, so the next scoped verify.py is a full run (46 minutes on S1, less the checks that moved). No full run for each slice; the next one is after S6. The `pack` project waits for slice A2.
For Pedro: (1) merge the pull request. (2) On the laptop, once, from a clone of apcanario/toolkit: `sh guard/ruleset.sh --apply learning`. (3) Before the next `verify.py` on the laptop: `pip install -r requirements.txt`, and in kit/ `npm ci` and `npx playwright install chromium`. The other questions: `python3 .agent/board.py next`.
NEXT: C5 slice A0 or S3 of docs/archive/2026-12-22-C5-plan.md (S3: figures on phones), after this pull request is merged. One slice, one session, one pull request.
Where: C-cloud | Model: Sonnet | Other place: none
Paste:
  Read AGENTS.md. Run C5 slice S3 in apcanario/learning, as docs/archive/2026-12-22-C5-plan.md says.
Notes:
