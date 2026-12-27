Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 4 changes fail
Changes checked: 41. Findings: 0 errors, 1 should-fix, 3 minor.

## What I did
- By script: put the 41 replacements into `unit.md`; the result is `out/unit.md` apart from blank lines. Every old line that changed is in `out/records-text.md` word for word. Self-test, Carry forward and the unsure list are unchanged; Sources lost one entry (C41).
- Read each change old against new, word by word, with its "Not in the module any more" list, its tags and its hedges.
- Opened the targets of the pointers after their cuts: NS1 (Viksø, dates of Snorri and the sagas, place names, measurement and reading, the editors of the CHS volume), NS2 (Gokstad, 23 m), NS3 (Roman Iron Age), and Rome module 0.1 in the repo (tests 1 and 6, Tacitus's dates).
- Checked the ten Self-test answers, the three Carry forward items, the figures and the brief's items against the body. All are supported. No brief item is lost.
- Checked Sources against citations both ways: they match. No tag is over four words, no dispute box over 90 words, and the intro has 69 words.
- Length, now: OK, 4,893 reading words. With the fixes, on a copy: `OK unit.md: 4,896 reading words, limit 5,000; prose 4,277, dispute boxes 533, tables 86`

## Each change
| Change | Result | Why |
|---|---|---|
| C1 | pass | wording true to the old; old text and list whole |
| C2 | pass | only adds the pointer to NS1 and NS3; both hold |
| C3 | pass | dates, hedge and grades kept; NS3 pointer true |
| C4 | pass | table heading and sections carry it |
| C5 | pass | claim, source and grade kept; list complete |
| C6 | pass | claim, source and grade kept; list complete |
| C7 | pass | claim, source and grade kept; list complete |
| C8 | pass | claim, source and grade kept; list complete |
| C9 | pass | claim, source and grade kept; list complete |
| C10 | pass | date, probability, reporter kept; NS1 still has it |
| C11 | pass | claim, source and grade kept; list complete |
| C12 | pass | both sides kept; 89 words |
| C13 | pass | gap, arithmetic and "without naming" kept |
| C14 | pass | claim, source and grade kept; list complete |
| C15 | pass | claim, source and grade kept; list complete |
| C16 | fail | dates, sources, grade right; "on a bog body" lost and not listed |
| C17 | pass | claim, source and grade kept; list complete |
| C18 | fail | claims and two new grades right; "The punishment reading" not introduced |
| C19 | pass | claim, source and grade kept; list complete |
| C20 | pass | claim, source and grade kept; list complete |
| C21 | pass | claim, source and grade kept; list complete |
| C22 | pass | chemistry and homeland graded apart |
| C23 | fail | grades right; "a date after which" breaks off in the sentence |
| C24 | pass | counts and inference graded apart |
| C25 | fail | two tested horses now read as two matches out of four tested |
| C26 | pass | claim, source and grade kept; list complete |
| C27 | pass | three datings and their grades kept apart |
| C28 | pass | caption carries the sources |
| C29 | pass | cups and owner graded apart; stamps still stand above |
| C30 | pass | finds and route graded apart |
| C31 | pass | reporter (Battaglia) kept |
| C32 | pass | both sides kept; NS1 pointer true; 89 words |
| C33 | pass | Rome 0.1 opened: tests 1 and 6 are as said |
| C34 | pass | reporter (Thomas) kept |
| C35 | pass | caution kept, now in the text |
| C36 | pass | conjecture and limits kept |
| C37 | pass | caution kept in tag and text |
| C38 | pass | partial quotation is exact against the old one |
| C39 | pass | claim, source and grade kept; list complete |
| C40 | pass | caption carries it |
| C41 | pass | nothing cites it in body, figures or Self-test |

## Failures in full
- **NS4-F1 · C25 · should-fix.** Old: "They tested two of the four horses for strontium isotopes, found values within the range for Denmark". New: "They found strontium values within the range for Denmark in two of the four horses". A reader takes it that four were tested and two did not match. The fix keeps the box at 90 words.
- **NS4-F2 · C18 · minor.** The Tacitus passage moved in front of the dispute box, so "The punishment reading" comes before anything has named it. Fix: "The other reading, punishment, draws on Tacitus".
- **NS4-F3 · C23 · minor.** "a date after which" came out of a tag into the sentence and breaks off there. Fix: "so the sacrifice cannot be earlier".
- **NS4-F4 · C16 · minor.** The warning was about an early radiocarbon date "on a bog body"; it is now general, and the list does not say so. Fix: add it to the list.

The two new grades of C18 are right: Germania 12 is "attested: his statement", and Moen and Walsh's report is "consensus: their account".

## Older than the cut
- Self-test 8 has the same doubt as F1. Proposal: "The two horses tested, of the four, gave strontium values within the range for Denmark".
- The intro says that the period to AD 400 is before any northern text, but the module names runic inscriptions at Illerup (c. AD 200). Proposal: "before any northern text longer than a short runic inscription", once NS6 bears it out.
- The box on sacrifice or punishment names no opened author for punishment, so by the key it is not contested; the box says so. Proposal: leave it until such an author is opened.
- Three opening remarks have no source or grade: "Much of the finest Bronze Age metalwork", "the equipment of whole armies" and "No Roman army conquered Scandinavia". Proposal: source them or cut them.
- Carry forward 3 says flatly that Tacitus "never went north"; the body says "on the evidence of the book". Proposal: add those words.
- The UNESCO address in Sources ends in "557/lother=ar", which looks damaged. Proposal: open and use <https://whc.unesco.org/en/list/557>.

## Not checked
- No outside source was opened: the old text settles every doubt that the cuts raise. Whether the old text reports its sources rightly was not tested again.
- The pointers to NS6, NS8, NS26, NS35, NS42 and NS53 lead to modules that are not written yet.
- The figures were read as data and not rendered. NS4 has no reference part.

## What was done with it (row C-NS-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
