# S-HIST1 · the record of the length review, 17 Dec 2026

Row S-HIST1 of `docs/BACKLOG.md` (closed 17 Dec 2026). Model: Fable 5.2, one chat, no agents.

- `owner-prompt.txt`: the owner's prompt, as pasted.
- `syllabus-review-HIST-1-as-written.md`: the review as this row wrote it (the live copy is `docs/syllabus-review-HIST-1.md`).
- The working scripts and their data, as they ran on commit 66c1eee8f. They were run from a folder outside the repo and hold that folder's paths; to run one again, change `ROOT` and the `/home/claude/work` paths.
  - `count.py` → `counts.json`: words by part of each of the 17 modules (review 3.1).
  - `apparatus.py` → `apparatus.json`: citations, grade tags and source-status sentences in each body.
  - `digest.py`: the paragraph-level digest that the review read (each paragraph's first 20 words and its count).
  - `briefs.py`, `width.py` → `brief-width.json`: words, items and deliverable of every brief; the Greek and Roman prompts measured the same way.
  - `cuts.py` → `cuts.json`: the cut lists as data, each saving counted from the filed text (review 3.4).
  - `weights.py` → `old-briefs.json`: the ten `Weight:` lines and the old text of each brief.
  - `gen.py`, `review.py`: the tables and the review document.
  - `backlog.py`: the four correction rows and their prompts.
