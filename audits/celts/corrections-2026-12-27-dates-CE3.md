Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 27 December 2026.

# Corrections check: outcome 1 names the short table of CE3 (row LE-dates, flag F87)

**Verdict: pass.** The change is right in both places. Beside it: 0 errors, 0 should-fix, 1 minor, in text that the change does not touch.

The change: "the anchor-date table of CE3 from memory" becomes "the short anchor-date table of CE3 from memory". The decision is the owner's (27 December 2026, 09:01 UTC, "Yes and ten dates"); the wording is the builder's.

| Place | Verdict |
|---|---|
| `courses/celts/course.toml`, `outcomes`, outcome 1 | pass |
| `docs/celts-syllabus.md`, outcomes table, row 1 | pass |

## The four checks

1. **Only that part changed: yes.** The old words occur once in each file at the base `8e561409`. Putting in the one word "short" gives the new syllabus file exactly, and the new `course.toml` exactly but for the changelog repair below. Both places say the same.
2. **The meaning is clear: yes.** The module says "Thirty-three anchors ... stand with a timeline on the Reference page of the course. Nine of them are below, with their numbers there". Its intro says "gives nine of its thirty-three anchor dates; the Reference page has all of them". The Reference page says that the section of CE3 "keeps nine of them". Both sections have the title "The anchor-date table", and the brief of CE3 calls the table of about 30 dates "the anchor-date table"; so the word is needed. With "short" and "of CE3" together, only the nine rows printed in CE3 fit. A reader of the course home who does not know the two tables yet still understands it: a short table, in CE3, to know from memory. No smaller or better form is needed.
3. **The counts: 9 rows in the module, 33 on the Reference page.** Each of the 9 rows stands word for word in the full table. The changed text gives no number, so none is false. The owner said "ten dates"; this table has nine. "short" gives no number, so it stays true. "ten" would be false here.
4. **Contradictions: none from the change.**
   - Brief of CE49: names no anchor-date table. **It needs no change.**
   - Brief of CE3: its deliverable, a table of about 30 dates, stays true of the full table on the Reference page; no change.
   - Unwritten briefs: none names the table or asks for it from memory. In the course map they take the dates and the convention from CE3.
   - Filed modules: CE1, CE2 and CE4 point to CE3 for the convention or for single dates, never for the table. No question of the Self-test of CE3 asks for the table, and its Carry forward does not name it.
   - `docs/celts-prompts.md`: speaks of the convention of CE3, and of an anchor-date table only as an example of what goes to the Reference page; no conflict.

## Findings beside the change

1. [minor] `courses/celts/CE3-the-timeline-spine-and-how-the-dates-are-made.md`, line 184; Current: "Nine of them are below, with their numbers there."; Problem: The outcome asks for these rows from memory, but the module never says that they are the ones to learn. EG3 and PE3 say it. Not a contradiction. The module goes from 4,987 to 4,989 reading words, under the limit. Fix: "Nine of them are below, to memorise, with their numbers there."

## The changelog repair in the same diff

`records-<code>.md` became `records-&lt;code&gt;.md` in one changelog line. It changes what a reader sees, for the better: the browser took the raw form as a tag and showed "records-.md"; now the placeholder shows. No other word changes. It is judged here for that only.

## Not checked

- The site was not built and no gate was run. No date in the tables was checked against its source.
