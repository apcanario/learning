Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 26 December 2026.

Verdict: fix · 16 changes fail

Findings: 0 error, 5 should-fix, 19 minor. No claim that stays lost its citation, no grade changed, and nothing left the repo.

## What was done

- The module was read in full before and after, with all 65 changes, the cut list, the length rules, the brief, the evidence key, the records and the reference page.
- A script applied the 65 changes to `unit.md`: the result is `out/unit.md`, with no other difference. Each old line or cut passage is in the module, in `out/records.md` or in `out/reference.md`, word for word.
- `kit/length_check.py`: 4,943 reading words; the intro has 79 words; no dispute box is over 90. With every fix below: 4,959 words and no box over 90.
- Each pointer to EG1, EG3 and EG4 was opened, in `filed-new/` for EG1. The pointers in EG1, EG3 and EG4 to EG2 still find what they expect, except the one in finding 24.
- No live search was needed: the old text settles each point.

## The four points

**(a) The gazetteer.** Pass by script: the reference page has all 49 rows, in the old order and word for word, with the old prose on how to read them; the 12 rows in the module are exact copies. Line 202 says where the full table is and gives the right name of the section. The fault is line 150, which speaks of "the gazetteer" before that and does not say where it is (finding 5). The intro and Self-test 9 can stand. On the reference page itself, two phrases need the name of the module (finding 12), and one row now carries a date without its hedge (finding 4).

**(b) Self-test 7 and 9.** Both questions are whole; only the answers changed. Answer 7: the change was needed, because only the cut stone table gave Harrell for the granite; line 158 gives Bloxam, and the answer agrees with it. "Lost: nothing" is not exact: a second source went (finding 23). Answer 9: the six sites are in the short table in that order. The change was not strictly needed, because the old words were still true, but it is clearer and does no harm.

**(c) "Module EG1 graded conjecture".** Right to drop. EG1 no longer grades the explanation conjecture: the version before its cut (line 74) gives it as consensus from EG2, and the version after (line 72) says only that it is sourced in EG2. The old words would be false against both. The sentence that stays reads well after line 84, and line 84 is still true. Only the reason line overstates what the new EG1 says (finding 15).

**(d) The four Sources entries.** Bunbury, Pennington and Pryer 2019, Holdaway and Wendrich 2017, Katary 2011 and Leprohon 2010 are cited nowhere in the module, its figures, the Self-test or the reference page. All four are in the records word for word. Each entry that stays is cited; the pages of the Austrian Archaeological Institute and the Hierakonpolis Expedition, Kockelmann 2012 and Toivari-Viitala 2011 are cited on the reference page only.

## The changes

| Change | Result | Why |
|---|---|---|
| C1 | fail | minor: the lost line leaves out five things the intro said (finding 13) |
| C2 | fail | minor: Pinch loses her first name, line 128 (finding 8) |
| C3 | pass | the reference row for Philae has it |
| C4 | pass | the grade is the same |
| C5 | pass | the row for Elephantine has the border |
| C6 | fail | minor: Kuckertz loses her first name, line 182 (finding 9) |
| C7 | pass | the grade is the same |
| C8 | pass | the box and its citation 17.1.4 keep the count |
| C9 | pass | 90 words; both sides, citations and grades stay |
| C10 | pass | named in the lost line; the text is whole |
| C11 | pass | the grade is the same |
| C12 | pass | the grade is the same |
| C13 | pass | named in the lost line; the text is whole |
| C14 | pass | the box follows; nothing lost |
| C15 | pass | the grade is the same |
| C16 | pass | module EG3, line 59, has the same example |
| C17 | pass | the hedge and its grade stay |
| C18 | pass | named in the lost line; the text is whole |
| C19 | pass | the grade is the same |
| C20 | pass | the brief item stays with sources and grades |
| C21 | pass | 85 words; the figure rows and answer 4 are still backed by lines 67 and 69 |
| C22 | fail | should-fix: the hedge "conservatively estimated" went and is not named (findings 1, 14) |
| C23 | fail | should-fix: the text no longer says that the sebakh evidence is from Thebes (finding 2); one false clause in the reason line (finding 15) |
| C24 | pass | number, sample and region stay |
| C25 | pass | words, dates and grade are those of the cut table; answer 6 holds |
| C26 | pass | the figure and line 109 keep the phases and dates |
| C27 | pass | named in the lost line; the text is whole |
| C28 | pass | the measured and the argued part keep their two grades |
| C29 | pass | module EG4 treats the first farmers |
| C30 | fail | minor: "the entrance" has no antecedent (finding 6); lost line short (finding 16) |
| C31 | fail | should-fix: Cook's reading of one archive became a claim about the Greek engineers in general (finding 3); lost line short (finding 17) |
| C32 | fail | minor: lost line short (finding 18) |
| C33 | pass | the grade is the same |
| C34 | pass | the row for Amarna keeps the 15th nome |
| C35 | fail | should-fix: "the gazetteer" does not say that it is on the reference page (finding 5); lost line short (finding 19) |
| C36 | fail | minor: Bloxam loses her first name, line 158 (finding 10) |
| C37 | pass | named in the lost line; the text is whole |
| C38 | pass | named in the lost line; the text is whole |
| C39 | pass | line 158 names each stone and its source, with citations |
| C40 | pass | 81 words; both sides stay |
| C41 | fail | should-fix: "probably" is gone from every reading text; the reference row states the date of Quban flat (finding 4) |
| C42 | pass | an example only |
| C43 | pass | the count is named as lost; the join is good |
| C44 | fail | minor: Self-test 8 says "only from", which the body no longer supports (finding 7); lost line short (finding 20) |
| C45 | pass | claims, citations and grades stay; module EG1 has Wadi el-Jarf |
| C46 | fail | minor: lost line short (finding 21) |
| C47 | pass | named as lost |
| C48 | pass | named as lost; the sentence is whole |
| C49 | pass | a needed join |
| C50 | pass | the row for Byblos keeps 2200 BC; line 170 keeps ash-wood |
| C51 | pass | the Sources entry has the years |
| C52 | fail | minor: "all the positions" is not true with Beaux gone, and "excavations", used in answer 10, is gone (finding 11); lost line short (finding 22) |
| C53 | fail | minor: rows and prose are exact; "the body" and "this module" are unclear on the reference page (finding 12), and one pointer in EG4 needs a word (finding 24) |
| C54 | fail | minor: the change is right; "nothing" is not exact (finding 23) |
| C55 | pass | the six sites are in the short table in that order |
| C56 | pass | uncited in the module and on the reference page |
| C57 | pass | uncited in the module and on the reference page |
| C58 | pass | uncited in the module and on the reference page |
| C59 | pass | uncited in the module and on the reference page |
| C60 | pass | the quotations left are the ones listed |
| C61 | pass | both details are gone |
| C62 | pass | number is right |
| C63 | pass | agrees with the box |
| C64 | pass | number is right |
| C65 | pass | true for both tables |

## The failures

1. [should-fix] C22, line 88 of out/unit.md; Current: "is adopted, by 1.4 to 5.3 mm a year"; Problem: the old text had "by a conservatively estimated 1.4 to 5.3 mm a year". The authors' caution about the figure is gone, so the claim is stronger, and the lost line does not say so; Fix: "is adopted, by a conservatively estimated 1.4 to 5.3 mm a year"

2. [should-fix] C23, line 103 of out/unit.md; Current: "Toonen and colleagues found the upper metre of their cores disturbed"; Problem: the old grade tag said "for Thebes only". That is gone, and this sentence now stands directly after the paragraph on the Delta, so a reader takes the cores for Delta cores; Fix: "At Thebes, Toonen and colleagues found the upper metre of their cores disturbed"

3. [should-fix] C31, line 138 of out/unit.md; Current: "Cook (2011) makes them administrators of a system already built"; Problem: "them" is "Greek engineers". The old text has Cook on one archive only (that of the engineers Kleon and Theodoros), so the cut makes his claim wider than Davoli reports it. The fix adds four words; to keep the box at 90, also change "was managed and how big it was." to "was managed and its size." and "(as Davoli 2024 reports them)" to "(in Davoli 2024)", each of which occurs once; Fix: "Cook (2011) treats one archive as that of administrators of a system already built"

4. [should-fix] C41, line 50 of out/reference.md; Current: "a fortress built under Senusret I (Broschat 2024)"; Problem: the old body had "probably built under Senusret I". The cut removed that sentence, so the course now gives the date only here, without its hedge. The row was like this before; the body corrected it then; Fix: "a fortress probably built under Senusret I (Broschat 2024)"

5. [should-fix] C35, line 150 of out/unit.md; Current: "Of the sites in the gazetteer, an opened source"; Problem: the reader is not told where the gazetteer is now. The table in this module has no row for Medinet el-Fayum, the one site the sentence is about; Fix: "Of the sites in the gazetteer on the course's reference page, an opened source"

6. [minor] C30, line 136 of out/unit.md; Current: "Amenemhat III stand near the entrance, and"; Problem: the entrance of the Bahr Yussef at el-Lahun was named in the sentence that is cut; the sentence before this one is now about the capital; Fix: "Amenemhat III stand near the entrance of the Fayum, and"

7. [minor] C44, line 251 of out/unit.md; Current: "and date tin bronze as the norm only from the New Kingdom"; Problem: the body now says "tin bronze as the norm in the New Kingdom"; the gradual increase and the arsenical copper that supported "only from" are cut; Fix: "and tin bronze as the norm in the New Kingdom"

8. [minor] C2, line 128 of out/unit.md; Current: "Pinch's survey gives the same picture"; Problem: first mention now, and the cut took the first name; Fix: "Geraldine Pinch's survey gives the same picture"

9. [minor] C6, line 182 of out/unit.md; Current: "Kuckertz dates the Kingdom of Kerma"; Problem: first mention now, and the cut took the first name; Fix: "Josefine Kuckertz dates the Kingdom of Kerma"

10. [minor] C36, line 158 of out/unit.md; Current: "Bloxam counts travertine from Hatnub"; Problem: first mention in a sentence now, and the cut took the first name; Fix: "Elizabeth Bloxam counts travertine from Hatnub"

11. [minor] C52, line 198 of out/unit.md; Current: "review reports all the positions (Mahfouz 2023). Brugsch"; Problem: the old words meant that Mahfouz reports every position listed; now they read as "every position there is", while the position of Beaux is cut. In the same box "Fattovich found Kassala" (occurs once) becomes "Fattovich's excavations found Kassala", because answer 10 names his excavations; the box stays at 90 words; Fix: "review reports the positions (Mahfouz 2023). Brugsch"

12. [minor] C53, line 3 of out/reference.md; Current: "A cell whose fact is in the body takes the grade it has there."; Problem: on the reference page "the body" is nowhere in sight. In the same paragraph "that arrangement is this module's" (occurs once) becomes "that arrangement is module EG2's"; Fix: "A cell whose fact is in the body of module EG2 takes the grade it has there."

13. [minor] C1, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: five things the old intro said are not named; Corrected line: "lost: the history of the checks, the count of figures and sources, the ten references not opened, the note that no opened source gave the usual count of the nomes (22 and 20), the note that the module writes Ta Shemaw where the brief writes Ta-shema, the note on how Hawara and Esna were assigned to modules, the words "as a cause of its history", the list of works read only as an abstract or an excerpt (Sources still marks them), the note that the Punt positions rest on Mahfouz (still in the unsure list), the note on tin (still in the body), and the note on the length (about 11,260 words)."

14. [minor] C22, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: two limits of the Toonen figures are not named; Corrected line: "lost: Bunbury, Pennington and Pryer 2019 on the gezira mounds, Ikram on Delta towns founded on high ground, the recommendation of Pennington and colleagues to survey the sandy rises, the three earlier estimates that agree with Toonen's rates (Ball 1939, Bunbury and colleagues 2008, Pacha 1896), the limit that the channel rate takes the whole New Kingdom as the time of deposition, and the comparison in words with Ikram's 10 cm a century (the figure still shows it)."

15. [minor] C23, the reason line; Problem: "because module EG1 now gives this explanation as consensus" is true of filed/ (EG1 before its cut, line 74) and not of filed-new/EG1.md (line 72), which only says that the reason is sourced in module EG2 and grades the desert-edge sentence conjecture; Corrected words: "because module EG1 no longer grades this explanation conjecture: it says that it is sourced here."

16. [minor] C30, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: three details are not named; Corrected line: "lost: the entrance at el-Lahun at about 25 m, with its Middle Kingdom name Ra-Henet (on the reference page), Davoli's remark on the word "valorization" and that the methods of the Twelfth Dynasty works are unknown, the locks at the mouths of Strabo's canal, the canal by which Strabo's nome was reached, the gap of nearly two thousand years to Strabo, Davoli's form Sesostris II, and Strabo's Crocodeilonpolis with the sacred crocodile Suchus (17.1.38)."

17. [minor] C31, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: Davoli's verdict on Hassan's figures is named only in part; Corrected line: "lost: Hassan's Middle Kingdom level of 10 m above sea level, Davoli's note that his figures were announced but never demonstrated and his core data are unpublished, and the archive of the engineers Kleon and Theodoros with its dates (256 to 237 BC)."

18. [minor] C32, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: one comparison is not named; Corrected line: "lost: the distance of about 180 km between the chief towns of Kharga and Dakhla, that they are closer to each other than to the Nile, the Water Mountain or Mountain of Radjedef south-west of Dakhla (Bárta 2017), and the Qena Bend as the start of the shortest route to Kharga and Dakhla (on the reference page)."

19. [minor] C35, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: the sum is not named; Corrected line: "lost: the grade later tradition for the pharaonic nomes with its gap (22 to 26 centuries), the sum of Strabo's three figures (thirty-six), and the note that the standard reference for the Egyptian nome lists was not opened."

20. [minor] C44, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: the reference row has the crucibles but not what was mixed in them; Corrected line: "lost: the earliest tin bronzes from Abydos in the Second Dynasty, the gradual increase in the Middle Kingdom, the veins and wadi placers, perhaps worked more heavily in the New Kingdom, that copper was mixed directly with cassiterite in the crucibles of Pi-Ramesse (the crucibles are on the reference page), and arsenical copper as the dominant alloy until and during the Middle Kingdom."

21. [minor] C46, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: two details are not named; Corrected line: "lost: the sequence of Wawat in Middle Kingdom texts and Kush in New Kingdom ones (Broschat; the three golds stay), Buzon and Smith's dates for Classic Kerma (c. 1680 to 1500 BC) and for the colonial period (c. 1450 to 1069 BC), Tombos as an Egyptian fortress (on the reference page) at a strategic internal boundary of the empire, Pope's placing of the kings of the Twenty-fifth Dynasty in Kush, on the Sudanese Middle Nile, and the royal cemeteries at el-Kurru and Nuri (on the reference page)."

22. [minor] C52, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: the ground of Fattovich's view is not named (leave this out if finding 11 is applied in full); Corrected line: "lost: Tallet's reading of Ramesses III's rock inscriptions in Sinai and at Tayma as a land route, Beaux's suggestion that several places were grouped under one name, that Fattovich's view comes from excavations, the note that none of the scholars' own texts was opened (it stays in the unsure list), and the note that an isotope study of baboon mummies could not be opened."

23. [minor] C54, the lost line (out/applied.md, and the same words after "Not in the module any more:" in out/records.md); Problem: the fact stays, but one of its two sources goes; Corrected line: "lost: Harrell 2012a as a second source for the granite of Aswan."

24. [minor] C53, for the filer, not in EG2: EG4 (filed/, line 92) says "Hierakonpolis, ancient Nekhen, is in module EG2's gazetteer as a site stretching over 3 km". The row is no longer in module EG2; Problem: a reader who opens EG2 does not find it, though line 202 sends him on; Fix, in EG4: "is in module EG2's gazetteer on the course's reference page as a site stretching over 3 km"

## Hard joins

- Line 103: the sentence on sebakh stands alone after the Delta (finding 2).
- Line 136: "the entrance" after the sentence on the capital (finding 6).
- Lines 128, 158 and 182: three scholars come in by surname only (findings 8 to 10).
- Line 63: Elephantine comes in without a word on what it is; the table at line 217 says that it is an island. No fix is asked.

## Not checked

- No source was opened: the check is of the cut, not of the old claims against their sources.
- Pointers to modules that are not written yet (EG5, EG7, EG12 and later) could not be opened.
- EG3 and EG4 were read in their versions before their own cuts; no newer version was in the packet.
- An old fault, not made by the cut: flag F46 in `notes/syllabus-flags.md` says that the "EG4" in the last cell of the row for Coptos is false. The cell now stands in two places, the module and the reference page, so a later correction must change both.

## What was done with it (row C-EG-LEN, 26 Dec 2026)

Each fix and each corrected `lost` line above was applied by script, none held. `unit.md` is the module before the cut, `out/unit.md` the module with the cut; line numbers are those of the version the checker read. The applied fixes were read again by another fresh agent: `corrections-2026-12-26-LEN-recheck.md`.
