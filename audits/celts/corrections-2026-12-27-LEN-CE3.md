Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 5 changes fail
Changes checked: 42. Findings: 0 errors, 2 should-fix, 4 minor.

## What I did
A script put the 42 changes into the old module and got the new one exactly, so there is no change outside the list. I read each change against its lost list, and each sentence that has words not in the old text. I then read the new module from start to end. The script found every old line of a changed passage word for word in `out/records-text.md` or, for C41 and C42, in `out/reference.md`. I compared the pointers to CE1, CE2 and CE4 with those modules after their cuts (`../CE1/out/unit.md` was there), and the pointers to later modules with `courses/celts/briefs.md`. I checked the Self-test, Carry forward, Sources, the nine table rows and the labels of the two figures against the body. The length check gives OK with no note: 4,981 words now, 4,987 with the fixes.

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | fail | the lost list leaves out known gaps (F6) |
| C2 | pass | the convention and CE1, CE2 are still pointed to |
| C3 | pass | the reading keeps its grade; two asides are in the lost list |
| C4 | pass | same claim, fewer words |
| C5 | pass | every date kept; the start near 800 BC has the grade |
| C6 | pass | why the grade is not scientific is a sentence now |
| C7 | fail | 'it' is unclear (F4) |
| C8 | pass | the hedges on the Ashmolean page and the Irish report stand in the sentences |
| C9 | pass | only a repeat went |
| C10 | pass | the gap of two to three centuries is true and in the sentence |
| C11 | pass | Roth is named for the Roman date |
| C12 | pass | 279 BC keeps its source and its margin of a year |
| C13 | pass | the year keeps its source; two details are in the lost list |
| C14 | pass | the hedge on 133 BC is in the sentence and still conjecture |
| C15 | pass | CE1 gives 58 to 51 BC; the quiet year 50 is explained |
| C16 | pass | wording only; CE10's brief has the writers' dates |
| C17 | fail | 'all' has no noun (F3) |
| C18 | pass | the heads show the span |
| C19 | pass | 'the period of the break' was in the old tag, with the same grade |
| C20 | pass | both sides are named |
| C21 | pass | the grade stands at the entries, the gap in the sentence |
| C22 | fail | 'he' is unclear (F5) |
| C23 | pass | every scholar and date kept; 'he' is Mc Carthy |
| C24 | pass | who reports whom stands in the paragraph above; 90 words |
| C25 | pass | the tag's words are a sentence, true on each view above |
| C26 | pass | wording only |
| C27 | pass | the 240 ships are still the annalist's |
| C28 | pass | the grade is the same |
| C29 | pass | all periods kept; two details are in the lost list |
| C30 | pass | the summary is still conjecture |
| C31 | pass | 'late witness' says no more than the old tag; CE1 has the eleven and a half centuries |
| C32 | pass | the arithmetic is still named as such |
| C33 | pass | CE2's Reference page has the same guide; CE30's brief has the date |
| C34 | pass | three claims, three grades; CE1 gives the fifteenth century |
| C35 | fail | a pointer is lost and the lost list is untrue (F1, F2) |
| C36 | pass | both hedges stay |
| C37 | pass | the new sentence on 1998 is the old tag's claim, with its source |
| C38 | pass | the hedge on 'bc' is in the sentence |
| C39 | pass | the spans that Self-test 3 and Carry forward 3 use are kept |
| C40 | pass | only the module's remark went |
| C41 | pass | twelve rules kept; the full text is on the Reference page word for word |
| C42 | pass | nine rows, unchanged, each sourced above; 33 rows and the timeline on the Reference page word for word |

## Failures in full
- **CE3-F1** (C35, unit, should-fix). The box on the Four Branches lost its pointer to CE40, which dates the Welsh tales.
- **CE3-F2** (C35, lost, should-fix). The list says that this pointer stands in the paragraph on the language strata. That paragraph points to CE40 only for the start and end dates of Old and Middle Welsh.
- **CE3-F3** (C17, unit, minor). "That all fell in the summer of AD 60": "all" stands for "the whole revolt", which was cut.
- **CE3-F4** (C7, unit, minor). "Puts it at 685 to 655 cal BC" follows a sentence on a felling date; "it" should be the transition.
- **CE3-F5** (C22, unit, minor). After "one, who came about 457 and died about 490", the "he" of Dumville's view can read as Carney's Patrick.
- **CE3-F6** (C1, lost, minor). The list does not name four gaps of the old intro (Kaenel alone; no peer-reviewed British or Irish periods; Hastings inferred; 133 BC as the module's reading), nor the timeline. All stand in the unsure list or on the Reference page, so nothing left the repo. It also says that each unsourced item stands at its claim; for the dates of Pausanias, Appian and Dio the text has only a pointer.

The exact texts are in `fixes.json`. Each current text occurs once.

No brief item is lost. The table of 33 anchors and the timeline drawn from it are on the Reference page, as the cut list sets.

## Older than the cut
- The six items of `out/older.md` are right; I agree with their proposals.
- Táin, recension I: the manuscript is "by Christian clerics or men trained by them (CE1's working rule)". CE1 calls that rule unsourced, and after its cut no longer uses the words "working rule". Proposal: "(the course's rule, unsourced in CE1)".
- The figure of the proposals for the Four Branches has no row for Saunders Lewis (after 1171), whom the box names. Proposal: say so in the caption, or add a row.

## Not checked
- No source was opened: the old text settled each doubt.
- The modules that are not written yet (CE7 to CE40): their pointers were compared with the briefs only. The briefs do not say that CE7 or CE10 gives Pausanias's date, or that CE8 or CE10 gives Appian's, by name; the old text and flag F69 hand these dates to them.

## The list `out/older.md` (written by the agent that made the cuts)

1. "Language strata", "Their project dates language changes ...": "Their" follows the sentence on Mac Gearailt but means Qiu, Stifter and colleagues. Proposal: "The project of Qiu and colleagues dates ...".
2. Anchor table, row 25: "arguments from his letters" (Patrick). The sections above say only that his own two texts give no year. Proposal: "Rival annal entries and scholars' arguments".
3. Anchor table, row 3 (Reference page): "Radiocarbon dates and artefact transitions". The text gives only the artefact transitions for the start at 700 BC. Proposal: "Artefact transitions", or source the radiocarbon part from Becker and others 2008.
4. Anchor table, row 16: "Dendrochronology (Baillie)" for Navan. The text names Baillie only as a co-author of the 1999 article. Proposal: "Dendrochronology, as the excavators report it".
5. Convention, rule 1: the common evidence key (row LEARN-4) adds "but AD again beside a BC date (1086 BC to AD 642)"; CE3's rule does not have it. Proposal: add the clause in the module and on the Reference page.
6. List of phases, Hallstatt D: "600 to about 400 BC at Hallstatt (NHM Vienna)" has no grade. Proposal: [consensus].

## What was done with it (row C-CE-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
