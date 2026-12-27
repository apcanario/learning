LE-5 (C-NS-LEN, backlog 03: Norse, the length correction): DONE, the pull request is open
Ran in: C-cloud
Did: NS1 to NS4 are under 5,000 reading words, with a Reference page for the course; the cut text is in `courses/norse/notes/records-<code>.md`, the checks in `audits/norse/`. Proof: `python3 kit/length_check.py --course norse` prints OK four times.
State: 269 units filed. 17 courses: 9 finished (252 units), 4 begun (Egypt 4, Persia 5, Norse 4, Celts 4), 4 not begun. W-EG5, W-PE6 and W-NS5 are free; W-CE5 waits for its own length row (backlog 04).
Not verified: the facts of the four modules against their sources (the row only cut; the old text was the measure).
For Pedro: flags F69 (Egypt), F105 (Persia) and F68 (Norse), one question: does outcome 1 of the course mean the short table of dates in the module or the full table of the Reference page (31, 32 and 38 dates)? Say yes or no to the five lines of `.claude/skills/` (LE-2); until then a fresh checker stops. Merge the pull request of LE-5, then publish Academy (`docs/method.md` section 10, step 6): the publish also carries LE-3 and LE-4 if they are not published yet.
Open: backlog 04 (Celts, the length correction), 73 (cases that need a source), 25 to 29 (one layout job, pictures before a publication), 24 (a person with an iPhone).
NEXT: 12-w-eg-next-bundle: Egypt, the next bundle, W-EG5 to W-EG8.
Where: C-cloud | Model: Opus 5.6, effort medium | Other place: none
Paste:
  Clone apcanario/learning (shallow, push access).
  Egyptian history and mythology, next bundle. Thin main chat; the chat and every agent (each a fresh one) on Opus 5.6, effort medium. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended.
Notes:
