Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 8 changes fail
Changes checked: 32. Findings: 0 errors, 5 should-fix, 4 minor.

## What I did
I compared the old and the new module word by word with a script, and read each change with its lost list. A script found every old line that is not in the new module word for word in `out/records-text.md` or `out/reference.md`. I opened the targets of the pointers to NS1 and NS2 after their cuts, and checked the Self-test, Carry forward, Sources, tables and the figures' labels against the body and the reference part. The length check gives OK with no note: 4,971 words now, and OK with the fixes tried on a copy (see the end of "Failures in full").

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | fail | the lost list misses the hedge on 8 June (F9) |
| C2 | pass | the sentence names Skare; the grade is the same |
| C3 | pass | the tag still names his argument |
| C4 | pass | the box is 80 words; Bonde and Stylegar stay cited elsewhere |
| C5 | fail | the 789 entry lost its gap in time (F4) |
| C6 | pass | the open point on manuscript C is now a sentence |
| C7 | pass | the hedge is in the sentence |
| C8 | pass | each date still has its giver |
| C9 | pass | "one laboratory's work" is in the sentence |
| C10 | fail | "the tree" at Storhaug reads as the ship (F1) |
| C11 | pass | each claim has its own grade; the road posts are in the lost list |
| C12 | pass | the missing basis at Jelling is still said |
| C13 | pass | the erratum is still cited |
| C14 | pass | winter and count each have a grade |
| C15 | pass | the gap is in the sentence; NS1 supports the pointer |
| C16 | pass | the hedge on a later coin is in the sentence |
| C17 | pass | "may" is still there |
| C18 | pass | each writer is named |
| C19 | pass | Einarsdóttir is in the citation; the pope is in the lost list |
| C20 | pass | both grades stand |
| C21 | pass | the box is 84 words; the reply is still Allport's |
| C22 | pass | date and judgement each have a grade |
| C23 | fail | "unsourced" is outside the marks named (F3) |
| C24 | fail | two new lines on the Reference page are untrue (F6, F7) |
| C25 | fail | "For Denmark" is a new limit on the caution (F5) |
| C26 | pass | four rows kept as they were; the rest on the Reference page |
| C27 | pass | one row kept; the rest on the Reference page |
| C28 | fail | "Olaf" now reads as Olaf Haraldsson (F2) |
| C29 | pass | the pointer is true |
| C30 | pass | 38 rows there and 12 here, counted; all 12 are sourced above |
| C31 | fail | two works are not in the NS3 Sources (F8) |
| C32 | pass | the figure is on the Reference page word for word |

## Failures in full
- **NS3-F1** (C10, unit, should-fix). The cut took out the contrast "for the boat itself", so "the tree" has no noun to belong to and AD 758 to 787 reads as the date of the ship. No entry of the lost list becomes untrue.
- **NS3-F2** (C28, unit, should-fix). The Swedish table that stood above has gone. The last Olaf named before this sentence is now Olaf Haraldsson of Norway, in the Stiklestad box.
- **NS3-F3** (C23, unit, should-fix). The new sentence says that each reign on the Reference page has one of the three words or a grade. Harthacnut's mark there is "unsourced", which is neither.
- **NS3-F4** (C5, unit, minor). The gap in time of the 789 entry stood only in the old tag. The paragraph gives the gap for the 793 entry only, and the key asks for it at each later tradition. No entry of the lost list becomes untrue.
- **NS3-F5** (C25, unit, minor). "For Denmark" is new wording: the old text put the caution under the Danish list but did not say that the authors limit it to Denmark. The prologue could not be opened to settle it.
- **NS3-F6** (C24, reference, should-fix). New wording that is false for the row Harthacnut, marked "unsourced", which is not a grade.
- **NS3-F7** (C24, reference, should-fix). Simek 2022 is not in the Sources of module NS3; it is in those of module NS1.
- **NS3-F8** (C31, reference, minor). The Annals of Ulster and Gregersen, named in the rows 795 and 808, are in the Sources of module NS1, not of NS3.
- **NS3-F9** (C1, lost, minor). The summary of "Known gaps" does not name this hedge on a date that the module still uses; the unsure list, item 1, does not have it either.

The exact texts are in `fixes.json`. Length with the fixes: OK unit.md: 4,990 reading words, limit 5,000; prose 3,835, dispute boxes 342, tables 813.

No brief item is lost. The king lists, the full anchor-date table and its timeline are on the Reference page, as the cut list sets.

## Older than the cut
- The marks "firm" for Cnut and for Olaf Haraldsson's return in 1015 rest on modern scholars only, not on an annal, coin or measurement as the definition asks. Proposal: define "firm" to include a date that an opened scholar gives as settled, or change the marks.
- Self-test 6 calls 872 to 874 "the years of the Chronicle's winter"; the body gives that winter as 873 to 874. Proposal: "consistent with a single event and with 872 to 874, the years of the five pennies; the Chronicle's winter is 873 to 874".
- The day 8 June 793 may be an editor's correction of the manuscripts, as the old intro said; one search did not settle it. Proposal: open an edition with its notes, then add the point to item 1 of the unsure list.

## Not checked
- No source was opened. The Bergen page, core.ac.uk (Bonde and Stylegar) and UCL Discovery (Goeres and North) are blocked by this session's network settings. F1 and F5 therefore rest on the old text alone.
- The modules pointed to that are not written yet (NS5, NS7, NS11 and later) and their contents.

## What was done with it (row C-NS-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
