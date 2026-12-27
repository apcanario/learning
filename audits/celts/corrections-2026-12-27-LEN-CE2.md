Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 4 changes fail
Changes checked: 38. Findings: 0 errors, 1 should-fix, 4 minor.

## What I did
I put the 38 changes on the old module with a script (the result is `out/unit.md` exactly), read each one in a word diff with its lost list, and read the new module from start to end. A script found every old table row on the Reference page word for word, and the old text of every other change in `out/records-text.md`. I checked the grade tags, the counts, the Self-test, Carry forward, the Sources and the pointers to CE1, CE3 and CE4 after their cuts. I opened no web source: the old text settled each doubt. Length: OK, 4,971 reading words now, and OK, 4,980, with the fixes on a copy, with no note.

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | pass | 76 words; the known gaps are in the lost list |
| C2 | pass | the translator is named in the sentence |
| C3 | pass | only a remark went; CE1 has Posidonius |
| C4 | pass | "he thinks" stands |
| C5 | pass | box 88 words; the last sentence follows from the question; "by themselves" stands in the list entry |
| C6 | pass | "No inscription read for this module" keeps the limit |
| C7 | pass | both writers are named in the sentence |
| C8 | pass | the hedge and the missing date are in the sentences |
| C9 | pass | a separate claim left with its source |
| C10 | pass | citations moved, grade the same |
| C11 | pass | the open point is a sentence |
| C12 | pass | only a remark went |
| C13 | pass | still said to be unsourced; no fact left the records |
| C14 | pass | the limit "in the pages read here" stands |
| C15 | pass | arithmetic still named as the module's |
| C16 | pass | CE1 has Zeuss, 1853 |
| C17 | pass | the warning and its grade stand |
| C18 | pass | "He also says" names Jørgensen |
| C19 | pass | box 58 words; the last sentence matches Jørgensen's warning; the arrival is still conjecture, the date tentative |
| C20 | pass | CE4 asks this |
| C21 | fail | a quotation without an owner (F2, F3) |
| C22 | fail | "whether" says more than the old text (F4); box 81 words, the rest word for word |
| C23 | fail | the quotation now reads as Rhys's (F1) |
| C24 | pass | only a remark went |
| C25 | pass | "they" is the three senses above; still conjecture |
| C26 | pass | the occasion is in the lost list |
| C27 | pass | box 82 words; Koch is after it, his part in the quarrel still unsourced |
| C28 | pass | the bracket is now a sentence |
| C29 | pass | the pointer is true |
| C30 | pass | both authorities are in the citations |
| C31 | pass | the four names are on the Reference page |
| C32 | pass | 12 of 22 rows, counted; all 22 on the Reference page word for word |
| C33 | fail | "that date" has nothing behind it (F5); 13 rows and the figure are complete |
| C34 | pass | 12 of 40 rows, counted; all 40 on the Reference page word for word; the short titles agree with Sources |
| C35 | pass | the pointer is true |
| C36 | pass | no claim cites Mason 2020 |
| C37 | pass | the table and Lleu's row are there |
| C38 | pass | the words of the old intro |

## Failures in full
- **CE2-F1** (C23, unit, last paragraph of "Pictish", should-fix). "Probably Brittonic" was a quotation of the brief. The cut took out the brief, so the marks now give the phrase to Rhys, whose own quoted words are "probably distinct from Neo-Brittonic".
- **CE2-F2** (C21, unit, first paragraph of "Pictish", minor). The same phrase stands in quotation marks with no owner.
- **CE2-F3** (C21, unit, answer to Self-test 8, minor). The same phrase again; it follows from F1 and F2.
- **CE2-F4** (C22, unit, last sentence of the Pictish box, minor). The new sentence makes the use of "Celtic-speaking" hang wholly on whether Pictish was Brittonic. A Pictish that was not Brittonic could still be Celtic, and Rodway speaks of the inscriptions, not of Pictish as a whole.
- **CE2-F5** (C33, unit, "The Celtic languages", minor). "What that date rests on" follows a list with no date in it.

The exact texts are in `fixes.json`. No entry of a lost list is untrue. No brief item is lost: the three tables of the deliverable are whole on the Reference page.

## Older than the cut
The seven items of `out/older.md` are true, and none is a fault of the cut. Item 7 (Buchanan) is the most pressing: CE1 after its cut gives his argument with its source, while CE2 passes it on as unsourced. Two more:
1. "Name forms and how to say them", last paragraph: it says that the names CE1 used "are in the table" and then lists Ruaidhrí Ó Luinín, who is not in the table. Proposal: "Four names CE1 uses are in the table ...", then a sentence for Ó Luinín.
2. The section on the language family and the answer to Self-test 6 speak of "this course's brief" and "the brief's list" (Buchanan, Cumbric). A reader does not have the brief. Proposal: say only that no opened source names Cumbric.

## Not checked
- The sources themselves: the row only cuts, so the old text was the measure.
- The pointers to CE5 to CE49: those modules are not in this folder. The pointers to CE1, CE3 and CE4 are settled against their files in `out/`; if those files change after this check, look again at the pointers to CE1 (dates of Polybius, Diodorus, Strabo and Caesar; Zeuss; Karl's senses; Anglesey; Coligny).

## The list `out/older.md` (written by the agent that made the cuts)

1. **Criticism of Forster and Toth 2003.** The old text said "No published criticism of the study was opened here". CE4 (section with Forster and Toth's date) quotes Sims-Williams 2020, section 2, an article CE2 also opened, as calling that date for Celtic in the British Isles "pure fantasy". The cut removes the false sentence (its words are in the records). Proposal: add after "[scientific: tentative]": "Sims-Williams rejects the date (CE4)."
2. **Unsure item 7** says CE2 cites Caesar 1.1, Diodorus 5.32, Strabo 12.5.1 and Tacitus *Annals* 14 without a translator's name; Sources names Edwards, Oldfather, Jones and Jackson from the home pages of LacusCurtius. Proposal: rewrite the item: the pages of the text do not name the translator, and the names come from the home pages.
3. **Unsure item 8** says "Jerome's date is not checked"; the body dates Book I of the commentary to AD 387 from the opened translation. Proposal: "Jerome's date rests on the opened translation only."
4. **The Juvencus verses.** The region Britain has "later ninth- and tenth-century scribes"; the table of the languages has "in the ninth or tenth century". Proposal: one wording, after a look at the Cambridge record.
5. **Gazetteer, Emain Macha row** (now only on the Reference page): Mac Gearailt is named through CE1 and has no entry in CE2's Sources. The row says so; the header "the short references point to the Sources of that module" is not exact for it. Its tag is also longer than four words. Proposal: add "(CE1's Sources)" and move the words of the tag into the cell.
6. **Name forms, the row Celtae, Galli** (now only on the Reference page): the guide "KEL-tye, GAL-lee" is Latin, and the note under the table speaks only of Welsh and Gaulish guides as unsourced. Proposal: add "and Latin".
7. **Buchanan.** CE1 now gives his argument from his own book (*Rerum Scoticarum Historia* 2.39, Sutton's edition). CE2 (section "From an ancient name to a language family", and the answer to Self-test 5) still leaves it unsourced and passes it to CE47. The words "No source opened for this module" stay true; the hand-over does not. Proposal: "CE1 gives his argument from place-names; CE47 takes it further." and the same in the answer; flags F9, F13 and F51 follow.

## What was done with it (row C-CE-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
