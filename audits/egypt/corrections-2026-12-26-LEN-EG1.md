Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 26 December 2026.

Verdict: fix · 4 changes fail (C19, C33, C34, C38); 3 should-fix and 1 minor. Two further minor findings are in other modules' files, caused by cuts here.

## What I did

- Read the cut list, the length rule, the brief, the key, the module before and after, and all 43 changes.
- Ran a script over each line of the module before: each is in the module after, or word for word in `out/records.md`. Four lines (42, 72, 124, 176) were changed inside the line only, and the removed part of each is in the records. Nothing left the repo.
- Matched the Sources entries with the citations, both ways.
- Opened every mention of EG1 in EG2, EG3 and EG4 (before and after their cuts, with their reference pages), and the targets of EG1's own pointers in EG2 and EG3.
- Measured the length: 4,946 reading words now; 4,991 with all the fixes below (limit 5,000).

## The three points asked

- **(a) The open material.** The brief item has no sentence left. The Thesaurus Linguae Aegyptiae is named nowhere, and no sentence says that the UEE, the databases or the mission pages are the open material. Fix at C34 puts back one sentence.
- **(b) The three Sources entries.** Each is uncited in the module after: body, figures, Self-test and reference page. The Bibliothèque nationale entry (C40) stays out. The fix to C34 cites the other two again, so C41 and C42 are then to be undone.
- **(c) Huni to Radjedef.** The text still reads true: nothing left in EG1 leans on the box or its figure, and Bussmann's "c. 2600 to 2500 BC" stays with its citation. The pointer holds: EG3 has the dispute in its box on the Old and Middle Kingdoms, with both ranges, both sources and the radiocarbon verdict. Two faults follow: the pointer's place and wording (C33), and a back-reference in EG3's table that is now false (new 1).

## The changes

| Change | Result | Why |
|---|---|---|
| EG1-C1 | pass | Intro is 46 words; what left is named. |
| EG1-C2 | pass | Same words, one sentence. |
| EG1-C3 | pass | Holding, citation and grade as before. |
| EG1-C4 | pass | Bussmann's warning, the reused stone and both grades stay. |
| EG1-C5 | pass | Note on a source; nothing in the module depends on it. |
| EG1-C6 | pass | "Such assemblages" still has its antecedent; Self-test 2 holds. |
| EG1-C7 | pass | "For him" is Popko; the Drovetti fact stays in line 152. |
| EG1-C8 | pass | The box still says "As Bieke Mahieu reports them". |
| EG1-C9 | pass | Two named sides, both cited; 84 words. |
| EG1-C10 | pass | The reading note stays in the key's table, Sources and Unsure item 3. |
| EG1-C11 | pass | The double tag is split correctly, one grade to each claim. |
| EG1-C12 | pass | Same grade. |
| EG1-C13 | pass | The section title in EG2 is exact and EG2 grades that summary [conjecture] too; the working rule stays. |
| EG1-C14 | pass | Three dates, three names; the arithmetic is unchanged. |
| EG1-C15 | pass | The figure follows its text. |
| EG1-C16 | pass | Self-test 5 holds. |
| EG1-C17 | pass | The three figures and the chart agree; 68 words for the box on its own question. |
| EG1-C18 | pass | The figure follows its text. |
| EG1-C19 | fail | the pyramid was cut out of the Cheops sentence; "the pyramid" now has no antecedent. |
| EG1-C20 | pass | Figures, sections and grade stay; the gap is in the sentence. |
| EG1-C21 | pass | Two named sides with citations. |
| EG1-C22 | pass | The claim is unchanged. |
| EG1-C23 | pass | Self-test 7 holds in each point. |
| EG1-C24 | pass | Sections still match what is told. |
| EG1-C25 | pass | Every label of the timeline is still backed. |
| EG1-C26 | pass | Sources (Gold, Library of Congress) still cited; Uljas still cited in the Budge trap. |
| EG1-C27 | pass | No argument used it. |
| EG1-C28 | pass | Mariette, the collectors and the grades stay. |
| EG1-C29 | pass | The colonial setting is still treated. |
| EG1-C30 | pass | Citation names Stevenson; grade the same. |
| EG1-C31 | pass | Aha's date and its grade stay; EG3 does give the ranges and the limits. |
| EG1-C32 | pass | The criticism is still said to be unopened; the hedge stays. |
| EG1-C33 | fail | the pointer is true, but it is weaker than before and stands alone after another subject. |
| EG1-C34 | fail | a brief item has no sentence left. |
| EG1-C35 | pass | The Attested row of the key says it. |
| EG1-C36 | pass | The trap keeps its reason (age of the translations) and its sources. |
| EG1-C37 | pass | Grade, date and Self-test 9 hold. |
| EG1-C38 | fail | rules that later modules use are in neither the module nor the reference page. |
| EG1-C39 | pass | The figure follows the table. |
| EG1-C40 | pass | Truly uncited now. |
| EG1-C41 | pass | Truly uncited as cut; the fix to C34 brings the entry back. |
| EG1-C42 | pass | Truly uncited as cut; the fix to C34 brings the entry back. |
| EG1-C43 | pass | Nine items, all still about claims in the module. |

## Failures in full

[should-fix] EG1-C19, line 108; Current: "in gangs of 100,000 men for three months at a time (2.124)"; Problem: the labour is no longer said to be for a pyramid, and the next sentence speaks of "the pyramid" with nothing before it. The reader cannot tell what the 100,000 men built until the dispute box; Fix: "in gangs of 100,000 men for three months at a time, ten years on the causeway and twenty on the pyramid (2.124)"
Corrected `lost` line: "Min as first king, the dam and the founding of Memphis (2.4, 2.99), with the gap of some 26 centuries after Aha; Cheops' closing of the temples; the 1,600 talents of silver for purges, onions and garlic (2.125)"

[should-fix] EG1-C34, line 158; Current: "and whose names appear in the reports."; Problem: the brief asks for "where the open, reliable material is today", and no sentence treats it; Fix: "and whose names appear in the reports.

The open, reliable material is in the UCLA Encyclopedia of Egyptology (UEE, "About"), the Thesaurus Linguae Aegyptiae (Saxon Academy, TLA page), museum collection databases (Museo Egizio, Cat. 1874) and mission pages (EES, Delta Survey) [consensus]."
With it, undo C41 and C42, so that both entries are in Sources again:
- after the entry "Saleem, S. N. and Hawass, Z. 2021": `- Saxon Academy of Sciences and Humanities in Leipzig. "Thesaurus Linguae Aegyptiae" (project page). <https://sae.saw-leipzig.de/en/project/tla>`
- after the entry "Tallet, P. 2017": `- UCLA Encyclopedia of Egyptology. "About the UEE." <https://uee.ucla.edu/about>`

Corrected `lost` line: "the details of the section on the open material: the UEE's peer review and eScholarship; the Thesaurus Linguae Aegyptiae's figures (online since 2004, 1.4 million text words in 2015, new version of 31 October 2022); what a museum database gives, with the House of Savoy's purchase of Cat. 1874 and its place in the Writing Gallery; the Metropolitan Museum's open essays and records; what a mission page reports, with the Durham survey as example; the sites that hold the Loeb translations"

[should-fix] EG1-C38, `out/reference.md` (and its source `out/reference-extra.md`), no change to the module; Current: "This table is a copy of the key in module EG1, section 'The grade key'."; Problem: the length rule says that a convention which later modules use stays in the module and is copied to the reference page. The rules for a text known through a later writer and for objects are now in the records file only. The key's own example of later tradition ("about 33 by that of Africanus, through whom it is known") rests on the first; EG2's gazetteer and EG4's graves use the second; Fix: "This table is a copy of the key in module EG1, section 'The grade key'.

This key is shared by the four History courses, Egypt, Persia, Norse and Celts. A text known only through a later writer takes that writer's date, unless he quotes its words and an opened source accepts the quotation. An object attests what is on it, and where and with what it was found; a claim about practice or belief drawn from it is an interpretation or a measurement."
The `lost` line of C38 is right as it stands; add to it: "(these rules are on the reference page)".

[minor] EG1-C33, line 171; Current: "Module EG3 treats the high and the low chronology for the kings from Huni to Radjedef."; Problem: a hard join. The sentence stands alone after the box on Seqenenre's wounds, and it no longer says that EG3 chooses, which EG3 does (its box and row 7 of its anchor-date table); Fix: remove line 171 with its blank line, and in line 164 change
Current: "Module EG3 gives the ranges and their limits."
to: "Module EG3 gives the ranges and their limits, and chooses between the high and the low chronology for the kings from Huni to Radjedef."

[minor] new 1, in EG3's `out/reference.md`, row 7 of the anchor-date table (not in EG1); Current: " (module EG1's "about 85" compares the whole ranges)"; Problem: EG1 no longer has that figure (C33); Fix: "" (remove it). In the same row, Current: "the course's answer to module EG1's two positions"; Fix: "the course's answer to the two positions".

[minor] new 2, in EG2's gazetteer, row Memphis (`out/unit.md` line 208 and `out/reference.md` line 17); Current: "| EG1, EG5, EG11, EG37 |"; Problem: the column names EG1 where it already uses the site, and Memphis left EG1 with C19. All other EG1 rows of that table still hold; Fix: "| EG5, EG11, EG37 |"

## Read once as a reader

Hard joins: line 108 (C19) and line 171 (C33), both above. No other place stops the reader.

## Not checked

- No live search: no cut changed what a sentence says about a source in a way that the old text does not settle.
- The sources themselves were not opened again; this check compares the module with its earlier text.
- `filed-new/` was empty. The new EG2, EG3 and EG4 were read from their own packets and may still change.
- EG53 and the later modules named in the text are not written.

## What was done with it (row C-EG-LEN, 26 Dec 2026)

Each fix and each corrected `lost` line above was applied by script, none held. `unit.md` is the module before the cut, `out/unit.md` the module with the cut; line numbers are those of the version the checker read. The applied fixes were read again by another fresh agent: `corrections-2026-12-26-LEN-recheck.md`.
