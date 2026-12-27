Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 27 December 2026.

# Corrections check: outcome 1 names the short table of EG3 (row LE-dates, flag F69)

**Verdict: pass.** The change is right in both places. Beside it: 0 errors, 0 should-fix, 0 minor.

The change: "the anchor-date table of EG3 from memory" becomes "the short anchor-date table of EG3 from memory". The decision is the owner's (27 December 2026, 09:01 UTC, "Yes and ten dates"); the wording is the builder's.

| Place | Verdict |
|---|---|
| `courses/egypt/course.toml`, `outcomes`, outcome 1 | pass |
| `docs/egypt-syllabus.md`, outcomes table, row 1 | pass |

## The four checks

1. **Only that part changed: yes.** The old words occur once in each file at the base `8e561409`. Putting in the one word "short" gives the new syllabus file exactly, and the new `course.toml` exactly but for the changelog repair below. Both places say the same.
2. **The meaning is clear: yes.** The module says "The full table of thirty-one dates ... is on the course's reference page" and calls its own rows "the ten to memorise". The Reference page says "module EG3 prints the ten to memorise". Both sections have the title "The anchor-date table", and the brief of EG3 calls the table of about 30 dates "the anchor-date table"; so the word is needed. With "short" and "of EG3" together, only the ten rows printed in EG3 fit. A reader of the course home who does not know the two tables yet still understands it: a short table, in EG3, to know from memory. No smaller or better form is needed.
3. **The counts: 10 rows in the module, 31 on the Reference page.** Each of the 10 rows stands word for word in the full table. The changed text gives no number, so none is false.
4. **Contradictions: none from the change.**
   - Brief of EG57: names no anchor-date table. **It needs no change.**
   - Brief of EG3: its deliverable, a table of about 30 dates, stays true of the full table on the Reference page; no change.
   - Unwritten briefs: none names the table or asks for it from memory. In the course map they take the dates and the convention from EG3.
   - Filed modules: EG1, EG2 and EG4 point to EG3 for the chronology and the convention, never for the table. EG2 already says "the short table here" for its own twelve sites beside a full table, so the word has a precedent in the course. No question of the Self-test of EG3 asks for the table, and its Carry forward does not name it.
   - `docs/egypt-prompts.md`: speaks of the convention of EG3, and of an anchor-date table only as an example of what goes to the Reference page; no conflict.

## Findings beside the change

None.

## The changelog repair in the same diff

`records-<code>.md` became `records-&lt;code&gt;.md` in one changelog line. It changes what a reader sees, for the better: the browser took the raw form as a tag and showed "records-.md"; now the placeholder shows. No other word changes. It is judged here for that only.

## Not checked

- The site was not built and no gate was run. No date in the tables was checked against its source.
