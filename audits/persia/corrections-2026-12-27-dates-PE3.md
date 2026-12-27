Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 27 December 2026.

# Corrections check: outcome 1 names the short table of PE3 (row LE-dates, flag F105)

**Verdict: pass.** The change is right in both places. Beside it: 0 errors, 1 should-fix, 0 minor, in text that the change does not touch.

The change: "the anchor-date table of PE3 from memory" becomes "the short anchor-date table of PE3 from memory". The decision is the owner's (27 December 2026, 09:01 UTC, "Yes and ten dates"); the wording is the builder's.

| Place | Verdict |
|---|---|
| `courses/persia/course.toml`, `outcomes`, outcome 1 | pass |
| `docs/persia-syllabus.md`, outcomes table, row 1 | pass |

## The four checks

1. **Only that part changed: yes.** The old words occur once in each file at the base `8e561409`. Putting in the one word "short" gives the new syllabus file exactly, and the new `course.toml` exactly but for the changelog repair below. Both places say the same.
2. **The meaning is clear: yes.** The module says "Ten dates to memorise" and "They keep their numbers in the full table of 32 dates, which is on the course's reference page". Its intro says the same. The Reference page says "Module PE3 keeps ten of them to memorise", but its next paragraph says the opposite (finding 1). Both sections have the title "The anchor-date table", and the brief of PE3 calls the table of about 30 dates "the anchor-date table"; so the word is needed. With "short" and "of PE3" together, only the ten rows printed in PE3 fit. A reader of the course home who does not know the two tables yet still understands it: a short table, in PE3, to know from memory. No smaller or better form is needed.
3. **The counts: 10 rows in the module, 32 on the Reference page.** Each of the 10 rows stands word for word in the full table. The changed text gives no number, so none is false.
4. **Contradictions: none from the change.**
   - Brief of PE53: names no anchor-date table. **It needs no change.**
   - Brief of PE3: its deliverable, a table of about 30 dates, stays true of the full table on the Reference page; no change.
   - Unwritten briefs: none names the table or asks for it from memory. In the course map they take the dates and the convention from PE3.
   - Filed modules: PE1, PE2, PE4 and PE5 point to PE3 for the convention or for single dates, never for the table as a thing to learn. The spine in Carry forward 3 of PE3 is a separate list to memorise and does not contradict the ten dates. No question of the Self-test of PE3 asks for the table, and its Carry forward does not name it.
   - `docs/persia-prompts.md`: speaks of the convention of PE3, and of an anchor-date table only as an example of what goes to the Reference page; no conflict.

## Findings beside the change

1. [should-fix] `courses/persia/notes/reference.md`, line 232, section "PE3 · The anchor-date table"; Current: "About thirty dates to memorise, with what each rests on and how firm it is."; Problem: This is the old lead-in of the module, left over the full table. It tells the reader to memorise the full table. That contradicts the outcome as it now reads, the module, and the paragraph just above it. The second check of PE3 (records, PE3-F4) named the contradiction, but its fix changed only the paragraph above. It was there before this change; it is a fault of the page and not of the new words. Fix: "The 32 dates, with what each rests on and how firm it is."

## The changelog repair in the same diff

`records-<code>.md` became `records-&lt;code&gt;.md` in one changelog line. It changes what a reader sees, for the better: the browser took the raw form as a tag and showed "records-.md"; now the placeholder shows. No other word changes. It is judged here for that only.

## Not checked

- The site was not built and no gate was run. No date in the tables was checked against its source.
