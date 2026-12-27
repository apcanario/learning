Checker model: claude-opus-5-6 (Opus 5.6), fresh second checker, 27 December 2026.

# Second check of the length cuts: NS1 to NS4 and the Reference page (row C-NS-LEN)

**Verdict: fix, two small ones.** Of 36 fixes, 34 pass and 2 fail. Findings: 0 errors, 0 should-fix, 2 minor. Neither touches a module's text.

What was done: the fixes were put into the cut modules again by script, and the result is the four modules now in the repo, exactly. Each fix was read against the old passage, the key and its records entry. The four modules were read from the first section to Carry forward, and the Reference page in full.

Reading words, from `python3 kit/length_check.py --course norse`: NS1 4,988, NS2 4,922, NS3 4,990, NS4 4,896; all OK, with no note. The two fixes below change the Reference page and a records file only, so these counts stay the same with them.

## The fixes

"unit" is the module, "reference" the Reference page, "lost" the list "Not in the module any more" in the records file.

| Fix | Change | Where | Result | Reason |
|---|---|---|---|---|
| NS1-F1 | C7 | unit | pass | the old tag graded "a later end" as conjecture; the new one says the same |
| NS1-F2 | C12 | unit | pass | the old tag said "the stone says it"; the claim is no longer given to Harald, whose part the box contests |
| NS1-F2L | C12 | lost | pass | the old tag wording is as quoted |
| NS1-F3 | C16 | unit | pass | NS32's brief is skaldic verse; the join reads well |
| NS1-F3L | C16 | lost | **fail** | the right words went, but a space stays before the semicolon (RE-2) |
| NS1-F3M | C16 | lost | pass | true: each of the three pointers stands where it says |
| NS1-F4 | C22 | unit | pass | right by flag F20, which gives this book's chapter on the Rus to NS35; see the note on F20 below |
| NS1-F4L | C22 | lost | pass | true after F4 |
| NS1-F5 | C25 | unit | pass | the old text has "the evergreen tree"; the box is 89 words |
| NS1-F5L | C25 | lost | pass | true after F5; the rest of the list holds |
| NS1-F6 | C29 | unit | pass | the course's own match, now named as its own and graded conjecture, as the key asks |
| NS1-F7 | C33 | unit | pass | the old text had "real in these cases"; the gap is still said at the end of the paragraph |
| NS1-F8 | C37 | unit | pass | the words are those of the old text |
| NS1-F9 | C37 | unit | pass | CELT is now introduced here, before NS2 uses it |
| NS1-F9L | C37 | lost | pass | true after F9 |
| NS2-F1 | C8 | unit | pass | agrees with Self-test 2, the only place that says a sample was analysed; it claims less than the wording it replaces |
| NS2-F2 | C6 | unit | pass | the old tag spoke of the opened page only |
| NS2-F3 | C22 | unit | pass | two of his reasons were cut, and "among" says so |
| NS2-F4 | C23 | unit | pass | the ground of the grade is back in three words |
| NS2-F5 | C23 | unit | pass | both facts of the old text and tag; it now parses |
| NS2-F6 | C26 | unit | pass | the work is named, and "forms throughout" is the old claim |
| NS2-F7 | C25 | lost | pass | true: the old paragraph and the Sources entry both say it |
| NS2-F8 | C27 | lost | pass | true: the old section opened with it |
| NS3-F1 | C10 | unit | pass | the old text set this tree against "the boat itself"; the gloss says no more than that |
| NS3-F2 | C28 | unit | pass | the Olaf meant is the Swedish king |
| NS3-F3 | C23 | unit | pass | true of the row on the Reference page |
| NS3-F4 | C5 | unit | pass | the old tag gave the gap of about a century |
| NS3-F5 | C25 | unit | pass | their dates for Cnut stand in the row above; no limit to Denmark is added |
| NS3-F6 | C24 | reference | pass | true of the one row with that mark |
| NS3-F7 | C24 | reference | **fail** | true for Simek, but Gregersen in the row Godfred is also only in the Sources of NS1 (RE-1) |
| NS3-F8 | C31 | reference | pass | the rows 795 and 808 are the only ones, and both name module NS1 |
| NS3-F9 | C1 | lost | pass | true: the old intro had this hedge |
| NS4-F1 | C25 | unit | pass | the old text: two of the four were tested, and both fell in the range; the box is 90 words |
| NS4-F2 | C18 | unit | pass | the reading is now introduced; the two grades stay |
| NS4-F3 | C23 | unit | pass | says what "a date after which" meant; the coin and the gap keep their own grades |
| NS4-F4 | C16 | lost | pass | true: the old box had the words |

## The failures

**RE-1** · minor · `courses/norse/notes/reference.md`
NS3-F7 is incomplete: the row Godfred names Gregersen (reporting the Royal Frankish Annals), who has no entry in the Sources of module NS3 either, only in those of module NS1.
- Current: `The works named are in the Sources of module NS3; Simek 2022 is in those of module NS1.`
- Fix: `The works named are in the Sources of module NS3; Gregersen and Simek 2022 are in those of module NS1.`

**RE-2** · minor · `courses/norse/notes/records-NS1.md`
NS1-F3L took out the bracket and left a space before the semicolon.
- Current: `in this place, the pointer to modules NS31 to NS35 ; that the home page was read`
- Fix: `in this place, the pointer to modules NS31 to NS35; that the home page was read`

## The four modules against each other

- **Pointers.** Every pointer from one of the four modules to another finds its text: the key, the date convention, the rule for names, the dates of Snorri and the sagas, Viksø, the Jelling dispute, Cuerdale and Spillings, Godfred, the Annals of Ulster, Ibn Fadlan, Gokstad, the Roman Iron Age. Every section name quoted on the Reference page is a heading of its module. The two tests of Rome module 0.1 that NS4 names are there.
- **Copies.** By script, line by line: the key table, the 12 places and all 28, the table of name forms, the 8 kings, the 12 anchor dates and all 38 are the same as in the modules, now and before the cut. The eight rules for names are the same. Of the nine date rules, 7 and 9 differ only in where they send the reader ("of module NS3", "on this page"), as they must.
- **Counts in the text.** 28 places with 12 kept, 38 dates with 12 kept, and three, four and one kings are right.
- **Dates in two places.** They agree, or NS3 says the difference (Gokstad, the edges of the age). The exceptions are older; see below.
- **Sources.** Each work cited has its entry in the module or its reporter's, apart from RE-1 and the older case of Archaeology magazine. Jarman and others 2018 and Schmid and others 2018 stay in the Sources of NS2 rightly: the gazetteer on the Reference page cites them.
- **Self-test and Carry forward.** All answers and all twelve ideas are supported by the text that remains, apart from the older points that the first checkers listed.
- **Reading.** No hard join or missing noun was found. No dispute box is over 90 words.
- **Records.** By script, every old line that left a module is in its records file or on the Reference page, apart from two sentences in NS2 (C30, C31): only their opening words were replaced, and the records quote those.

## Older than the cut

New here; the points in the four first reports are not repeated.

- NS1, "Byzantium", points to module NS35 for the Rus in the *De Administrando Imperio*. Flag F20 gives it that chapter and is still open, and NS35's brief does not name the book. Add it to the brief.
- NS1 says that each later text is taken in NS31 to NS35; the laws (Grágás) are in the brief of NS30.
- NS1 says that "only three sites show traces of human activity" below the Landnám tephra, NS3 that "only three sites show little evidence" of it. NS1's wording is the clear one.
- The gazetteer has Cuerdale "buried c. 905"; NS1 gives coins of 901 to 905, and the anchor-date table "after 901 to 905", a floor only.
- NS3 gives the ring fortresses as built c. 975 to 980 and Trelleborg, one of them, as built in 980 to 981, and does not remark on the difference. The gazetteer has only the first date.
- NS4 says of the Suiones' double prows that they are Tacitus's and Kontny's reading, but its last section counts "the double-ended unsailed boats" as a point where the ground bears Tacitus out. Only "unsailed" is shown.
- Abbreviations with no introduction: AMS (NS1, NS4), XRF and ALINE (NS2), BP (NS4).

## Not checked

- No outside source was opened. The fixes were judged on the old text and the key, so NS2-F1 (a sample of the whetstones) rests on the module's own Self-test and NS3-F1 (the Storhaug tree) on the old text's contrast.
- Modules not yet written: the pointers to them were compared with their briefs only.
- The Academy pages were not built or viewed.

## What was done with it (row C-NS-LEN, 27 Dec 2026)

The two fixes were put in by script. A last fresh agent read them with the whole diff of the row; its result is in `docs/CHANGELOG.md`.
