Checker model: claude-opus-5-6 (Opus 5.6), fresh second checker, 27 December 2026.

# Second check of the length cuts: CE1 to CE4 and the Reference page (row C-CE-LEN)

**Verdict: fix, three small ones.** Of 32 fixes, 32 pass and 0 fail. Findings: 0 errors, 0 should-fix, 3 minor.

What was done: the changes and the fixes were put into the four old modules again by script, and the result is the four modules now in the repo, exactly. Each fix was read against the old passage, the key and its records entry. The four modules were read from the first section to Carry forward, and the Reference page in full.

Reading words, from `python3 kit/length_check.py --course celts`: CE1 4,987, CE2 4,980, CE3 4,987, CE4 4,981; all OK, with no note. The three fixes were tried on a copy: each current text occurs once, and the four counts stay the same, so the counts in the records stay true.

## The fixes

"unit" is the module, "reference" the Reference page, "lost" the list "Not in the module any more" in the records file.

| Fix | Change | Where | Result | Reason |
|---|---|---|---|---|
| CE1-F1 | C11 | unit | pass | the old tag said that the Lexicon marks its interpretation as uncertain; conjecture by the key |
| CE1-F2 | C15 | unit | pass | the old text gives the 170 dates as the sample |
| CE1-F3 | C21 | unit | pass | CE2 has guides for four of the names and none for Ó Luinín |
| CE1-F4 | C29 | unit | pass | the sentence now has its subject |
| CE1-F5 | C33 | unit | pass | the words of the old text |
| CE1-F6 | C30 | reference | pass | the rule stands in that section of CE1 and not in the table |
| CE1-F7 | C11 | lost | pass | true: CE4 calls the Lepontic inscriptions the oldest Celtic ones, with Sims-Williams 2020 |
| CE2-F1 | C23 | unit | pass | the claim of the old text, without the brief's quotation |
| CE2-F2 | C21 | unit | pass | as F1 |
| CE2-F3 | C21 | unit | pass | as F1; the old answer is not in the records (RC-3) |
| CE2-F4 | C22 | unit | pass | claims less than "whether"; Rodway speaks of the inscriptions only |
| CE2-F5 | C33 | unit | pass | the table on the Reference page gives the date and what it rests on |
| CE3-F1 | C35 | unit | pass | the old pointer; the box has 83 words |
| CE3-F2 | C35 | lost | pass | with F1 the pointer is not lost |
| CE3-F3 | C17 | unit | pass | the old text has "the whole revolt fell in the summer of AD 60" |
| CE3-F4 | C7 | unit | pass | the old text has "the transition"; the box has 90 words |
| CE3-F5 | C22 | unit | pass | the old text has the name; the box has 88 words |
| CE3-F6 | C1 | lost | pass | true: unsure items 1, 2, 8 and 9 and the Reference page have these points |
| CE4-F1 | C2 | unit | pass | CE1 has the slab, and the gazetteer's pointer to CE4 is true again |
| CE4-F2 | C2 | lost | pass | true after F1 |
| CE4-F3 | C5 | unit | pass | the old text has the name |
| CE4-F4 | C7 | unit | pass | the old text has "scenarios" |
| CE4-F5 | C7 | unit | pass | the old text: two reject the Iron Age Hallstatt date, one revives an eastern origin in the Bronze Age |
| CE4-F6 | C14 | unit | pass | the sense of the old "after Koch" |
| CE4-F7 | C15 | unit | pass | the old text has the name |
| CE4-F8 | C15 | lost | pass | true: CE1 still quotes the words; the reason was changed too |
| CE4-F9 | C16 | unit | pass | the old word |
| CE4-F10 | C20 | lost | pass | as F8 |
| CE4-F11 | C26 | unit | pass | CE1 and its key grade the ancestry scientific; the proposal keeps conjecture |
| CE4-F12 | C32 | lost | pass | the slip is gone |
| CE4-F13 | C38 | unit | pass | the next paragraph says that each model can borrow a movement; the box has 90 words |
| CE4-F14 | C38 | lost | pass | true: the result of Patterson and others has the place |

## The findings

**RC-1** · minor · `courses/celts/CE3-the-timeline-spine-and-how-the-dates-are-made.md`
The known doubt is right. CE1 still states the rule on Christian clerics, and marks it unsourced, but no longer calls it a working rule.
- Current: `by Christian clerics or men trained by them (CE1's working rule) [later tradition]`
- Fix: `by Christian clerics or men trained by them (CE1's unsourced rule) [later tradition]`

**RC-2** · minor · the same file
Rule 9 of the convention, here and on the Reference page, points to "the working rule in the section on the annals". The cut took the word "working" out of the box on the annals.
- Current: `before about 550 as compilers' placements [conjecture: the module's rule].`
- Fix: `before about 550 as compilers' placements [conjecture: the working rule].`

**RC-3** · minor · `courses/celts/notes/records-CE2.md`
CE2-F3 changed the answer to Self-test 8 after the records were written. Its old last sentence is in no records file.
- Current: `Not in the module any more: that "probably Brittonic" is the brief's phrase.`
- Fix: `Not in the module any more: that "probably Brittonic" is the brief's phrase. The answer to Self-test 8 was changed in the same way; its last sentence was: "Probably Brittonic" is one side of a live dispute.`

## The four modules against each other

- **Pointers.** Apart from RC-1 and RC-2, every pointer from one of the four modules to another finds its text: the key, the writers' dates, Karl's senses, Zeuss, the plateau, the range from about 700 BC, the Prestino slab, ogham, the Rathlin men, the scribe Máel Muire, the Red Book, the usage of *Celtic*, the guides to saying, Forster and Toth's date, the start of Hallstatt C, Livy's gap. Every section name quoted on the Reference page is a heading of its module. Rome module 3.3 has Livy's two accounts and the Lepontic writing of Golasecca.
- **Copies.** By script, line by line: the key table (its grades, definitions and tests also against `docs/evidence-key.md`), the 12 name forms, the 9 anchor dates and the two paragraphs of rules for names are the same as on the Reference page. Of the 12 places, 11 are; the row Delphi has the same words with a shorter tag, and the records say so. The twelve date rules on the Reference page are word for word those of the old module; CE3 keeps them in a shorter form, as the page says, and no rule differs in substance.
- **Counts in the text.** 22 places with 12 kept, 40 names with 12 kept, 33 anchors with 9 kept, 24 anchors in the timeline, twelve date rules, eight grade rules: all right.
- **Dates in two places.** They agree, or the text says the difference (the start of Lepontic, the end of Hallstatt, the plateau, the Red Book, Caesar's war).
- **Sources.** Each work cited has its entry in the module or its reporter's, by script and by reading, apart from Mac Gearailt in one row of the gazetteer, which the first report on CE2 lists as older.
- **Self-test and Carry forward.** All answers and all twelve ideas are supported by the text that remains, apart from the older points in the first reports and one below.
- **Reading.** No hard join or missing noun was found. No dispute box is over 90 words. Each names two sides, except the one on Boudica's revolt, which says that its source names no holder (older than the cut).
- **Records.** By script, every old line that left a module is in its records file or on the Reference page, apart from RC-3.

## Older than the cut

New here; the points in the four first reports are not repeated.

- CE2 says that Tacitus's date "is not checked in this module; CE10 and CE17 give it". CE1 gives it (consul in 97 or 98, the *Annals* in AD 116). Proposal: "(dated in CE1)".
- CE1 leaves the date of Navan Fort to CE19, but CE3 gives it (95 BC). Proposal: "CE3 gives the date; CE19 treats the site".
- CE1 says that isotopes are explained in the first module that uses them. CE4 uses isotope evidence (Patterson and others 2022) and does not explain it. Proposal: one sentence in CE4 or a named later module in CE1.
- CE2 and its table of the languages give only the sixth century BC for the start of Lepontic; CE1 and CE4 also give the range from about 700 BC. Proposal: add "CE1 also gives a range from about 700 BC".
- The gazetteer row Coligny names CE3 as a module that uses the place; CE3 never names it. Proposal: take CE3 out of the row on the Reference page.
- CE3, unsure item 6, says that "Innes Review 69(1), 2018" is not used in the citation of Evans; the Sources entry has it, with a DOI. Proposal: rewrite the item after a look at the DOI record.
- CE4, answer to Self-test 8, has "1240k enrichment"; the text says "about 1.2 million positions" and never "1240k". Proposal: use the words of the text.

## Not checked

- No outside source was opened. The fixes were judged on the old text and the key.
- Modules not yet written: the pointers to them were not compared with the briefs again; the first checkers of CE1 and CE4 did not check theirs either.
- The Academy pages were not built or viewed.

## What was done with it (row C-CE-LEN, 27 Dec 2026)

The three fixes (RC-1 to RC-3) were put in by script.

The last review of the whole diff, by another fresh agent, found 0 errors, 1 should-fix and 3 minor points, all put right: the coins paragraph of CE3 says again that Hobbs joins two kinds of evidence; the 1998 work at Navan "reportedly" solved the dating (CE3); "whose study" became "that study" (CE4, Rathlin); flags F9, F11 and F13 are closed.
