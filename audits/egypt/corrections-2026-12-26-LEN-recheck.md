Checker model: claude-opus-5-6 (Opus 5.6), fresh second checker, 26 December 2026.

# Second check: the fixes of EG1 to EG4, and the four modules against each other

**Verdict: fix.** 41 of the 44 fixes pass; 3 fail (1 should-fix, 2 minor). No error. The pointers between the four modules, the citations of the reference parts and the lengths are in order.

## The fixes

| Fix | Result | Why |
|---|---|---|
| EG1-F1 | pass | The old words, with 2.124 and [later tradition]; "the pyramid" in the next sentence has its noun again. |
| EG1-F2 | fail | One [consensus] covers "open" and "reliable"; see failure 1. |
| EG1-F3 | pass | The pointer is gone and nothing refers to it. |
| EG1-F4 | pass | EG3 gives the ranges and their limits, and its box puts Huni in the UEE's Dynasty 3. |
| EG1-F5 | pass | The three rules are the old key's own words. |
| EG2-F1 | pass | The old hedge is back; the figure and Self-test 5 agree. |
| EG2-F2 | pass | The cores are the Theban ones, as the old text and its section say. |
| EG2-F3 | pass | One archive only, as in the old text. |
| EG2-F3b | pass | Same meaning. |
| EG2-F3c | pass | Same citation, still [contested]. |
| EG2-F4 | pass | "Probably" was in the old body. |
| EG2-F5 | pass | The full table has the row of Medinet el-Fayum. |
| EG2-F6 | pass | Agrees with the Hawara row of the reference part. |
| EG2-F7 | pass | Self-test 8 and the body now say the same. |
| EG2-F8 | pass | Right name, first mention. |
| EG2-F9 | pass | First mention; the initial agrees with the Sources. |
| EG2-F10 | pass | Right name, first mention in a sentence. |
| EG2-F11 | pass | No longer claims every position. |
| EG2-F11b | pass | The old text has his excavations; agrees with Self-test 10. |
| EG2-F12 | pass | Clear on the reference page. |
| EG2-F12b | pass | Clear on the reference page. |
| EG2-F25 | pass | EG1 does not name Memphis now. |
| EG2-F26 | pass | The same; every other row that names EG1 is a site EG1 still uses. |
| EG3-F1 | pass | EG1 has no such figure now; the row still gives its 87 years. |
| EG3-F2 | pass | Both positions stand in the same row. |
| EG3-F3 | pass | Both dates, the source and the grade are the old text's; the table's 664 is now explained. |
| EG3-F4 | pass | The old box had this dispute; the grade stays on the closure only. |
| EG3-F5 | fail | "For the low" is right, but "earlier ended" can be read the wrong way; see failure 2. |
| EG3-F6 | pass | The old grade of that sentence. |
| EG3-F7 | pass | Old content, source and grade. |
| EG3-F8 | pass | As in the old preface of the table. |
| EG3-F9 | pass | The old first sentence; true of the table. |
| EG3-F10 | pass | Ten rows are in the module; the works named are in its Sources, or are named there as reported by one that is. |
| EG3-F11 | pass | Clear on the reference page. |
| EG3-F12 | pass | Both section names exist where the caption puts them. |
| EG4-F1 | pass | The row is in the full table, with the same words. |
| EG4-F2 | pass | Both sides, the source and [contested] are the old text's; the shorter clause keeps Eiwanger's point. |
| EG4-F3 | pass | Radiocarbon, page only, no sample or method, [announced]: all in the old text. |
| EG4-F4 | pass | Each source is named in the sentence that stays. |
| EG4-F5 | fail | Says more than the old text; see failure 3. |
| EG4-F6 | pass | The old text calls the Yarmukian Levantine. |
| EG4-F7 | pass | Agrees with Self-test 2. |
| EG4-F8 | pass | The meaning of "other" in the old text. |
| EG4-F9 | pass | "The module" is the right subject. |

## The failures

1. [should-fix] EG1, line 160 of out/unit.md; Current: "and mission pages (EES, Delta Survey) [consensus]."; Problem: the sentence joins two claims, that the material is open and that it is reliable. The old text graded what each resource is and holds; "reliable" stood only in the heading, with no source and no grade. No cited page is reported as saying it of the four kinds of material, so [consensus] does not fit it. The module's own rule is "Two claims take two grades". Fix: "and mission pages (EES, Delta Survey) [consensus: open; conjecture: reliable]."

2. [minor] EG3, line 128 of out/unit.md; Current: "Krauss and Warburton, for the low, earlier ended the Twelfth Dynasty around 1760 BC"; Problem: "earlier" means "before the 2025 study", but in a sentence on high and low dates it reads as "at an earlier date", the opposite of the low side (the UEE's end is c. 1809 BC). The year 2009 in the citation gives the order already. Fix: "Krauss and Warburton, for the low, ended the Twelfth Dynasty around 1760 BC"

3. [minor] EG4, line 15 of out/unit.md; Current: "with a radiocarbon model beside it before the Third Dynasty."; Problem: the old text said "wherever one was opened". Without that it promises a model beside every early date, and the module has early dates with none (the later phases of Merimde, c. 4600 to 4100 BC, line 21). Fix: "with any opened radiocarbon model beside it before the Third Dynasty."

## The four modules against each other

- Pointers: each mention of another of the four modules, in the units and the reference parts, was listed by script and read against the version of now. Each finds what it says, and the quoted section names exist in the module or reference part named.
- Gazetteer: the 12 rows in EG2 are the same as in the reference part. The sites whose row names EG1 were searched in EG1: all are there.
- Copies: the key's seven rows, the date convention and the ten anchor dates are the same in the module and the reference part.
- Citations of the reference parts: each has its entry in the Sources of its module. Works named only as another author reports them (Bietak and Strouhal 1974, Shaw 2009, Shaw 2000) are marked so in the row. "EES 2017" is the entry of the Egypt Exploration Society.
- Length: `length_check.py` on the four files gives OK with no note: EG1 4,991, EG2 4,958, EG3 4,995 and EG4 4,996 reading words. With the three fixes above, tried on copies, it stays OK with no note: EG1 4,994, EG3 4,994, EG4 4,997.

## Not checked

- No source was opened: the fixes were compared with the modules before the cut only.
- The changes of the cut outside these fixes, and the "lost" lines, were not checked again.
- Pointers to modules other than EG1 to EG4 were not followed.

## What was done with it (row C-EG-LEN, 26 Dec 2026)

The three fixes were put in by script and read by one more fresh agent (claude-opus-5-6). EG3: pass. EG4: pass. EG1: fail, on the tag only: the key says that a conjecture names its proposer, and "conjecture: reliable" names nobody. That was the second fail of this change, so by the rule of the row its open part is held: the word "reliable" left the sentence, which now reads "The open material is in ..." with [consensus], the grade that both checkers gave to "open". The question whether these sources are reliable, and by whose word, is flag F68.
