Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 27 December 2026.

# Corrections check: outcome 1 names the short table of NS3 (row LE-dates, flag F68)

**Verdict: pass.** The change is right in both places. Beside it: 0 errors, 0 should-fix, 1 minor, in text that the change does not touch.

The change: "the anchor-date table of NS3 from memory" becomes "the short anchor-date table of NS3 from memory". The decision is the owner's (27 December 2026, 09:01 UTC, "Yes and ten dates"); the wording is the builder's.

| Place | Verdict |
|---|---|
| `courses/norse/course.toml`, `outcomes`, outcome 1 | pass |
| `docs/norse-syllabus.md`, outcomes table, row 1 | pass |

## The four checks

1. **Only that part changed: yes.** The old words occur once in each file at the base `8e561409`. Putting in the one word "short" gives the new syllabus file exactly, and the new `course.toml` exactly but for the changelog repair below. Both places say the same.
2. **The meaning is clear: yes.** The module says "Thirty-eight dates ... stand with a timeline on the Reference page of the course. Twelve of them are below". The intro puts "the anchor-date table" on the Reference page, so without "short" the old words could be read as the full table. The Reference page says "Module NS3 keeps twelve of them". Both sections have the title "The anchor-date table", and the brief of NS3 calls the table of about 30 dates "the anchor-date table"; so the word is needed. With "short" and "of NS3" together, only the twelve rows printed in NS3 fit. A reader of the course home who does not know the two tables yet still understands it: a short table, in NS3, to know from memory. No smaller or better form is needed.
3. **The counts: 12 rows in the module, 38 on the Reference page.** Each of the 12 rows stands word for word in the full table. The changed text gives no number, so none is false. The owner said "ten dates"; this table has twelve. "short" gives no number, so it stays true. "ten" would be false here.
4. **Contradictions: none from the change.**
   - Brief of NS55: names no anchor-date table. **It needs no change.**
   - Brief of NS3: its deliverable, a table of about 30 dates, stays true of the full table on the Reference page; no change.
   - Unwritten briefs: none names the table or asks for it from memory. In the course map they take the dates and the convention from NS3.
   - Filed modules: NS1, NS2 and NS4 point to NS3 for the convention or for single dates, never for the table. No question of the Self-test of NS3 asks for the table, and its Carry forward does not name it.
   - `docs/norse-prompts.md`: speaks of the convention of NS3, and of an anchor-date table only as an example of what goes to the Reference page; no conflict.

## Findings beside the change

1. [minor] `courses/norse/NS3-the-timeline-spine-and-how-the-dates-are-made.md`, line 147; Current: "Twelve of them are below;"; Problem: The outcome asks for these rows from memory, but the module never says that they are the ones to learn. EG3 and PE3 say it. Not a contradiction. The module goes from 4,994 to 4,996 reading words, under the limit. Fix: "Twelve of them are below, to memorise;"

## The changelog repair in the same diff

`records-<code>.md` became `records-&lt;code&gt;.md` in one changelog line. It changes what a reader sees, for the better: the browser took the raw form as a tag and showed "records-.md"; now the placeholder shows. No other word changes. It is judged here for that only.

## Not checked

- The site was not built and no gate was run. No date in the tables was checked against its source.
