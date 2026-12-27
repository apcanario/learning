Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 8 changes fail
Changes checked: 45. Findings: 0 errors, 4 should-fix, 5 minor.

## What I did

- Read the old and the new module in full, with the change list, brief, rules, key and flags, and compared each change word by word.
- By script: the 45 changes applied to `unit.md` give `out/unit.md`, apart from blank lines left by C39 and C45. Every old line that changed is in `out/records-text.md` word for word. No long grade tag or box over 90 words is left, except the table's closing note, which is older and which the length check accepts.
- The key table in `out/reference.md` is the same as in the module, before and after, and is clear when read alone.
- Read the citations against Sources: no entry became uncited, and no remaining citation lost its entry.
- Read every pointer to NS1 in the other three cut modules and in the reference parts of NS2 and NS3, by search: each still finds its text here. NS1's pointers to NS3 are true after its cut.
- Every item of the brief keeps its treatment; the seven grades have their worked examples in the table.
- `kit/length_check.py`: `out/unit.md` OK, 4,970 words, no note; with all fixes 4,988 words, OK, no note.

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | pass | 80 words, true of the module; the list is complete in substance |
| C2 | pass | pointers true; no claim |
| C3 | pass | both grades and the reason stay |
| C4 | pass | same sense |
| C5 | pass | only an announcement, with a wrong count |
| C6 | pass | sex stays scientific in the sentence before |
| C7 | fail | F1: the end that is conjecture is no longer "a later end" |
| C8 | pass | figures and their owner stay |
| C9 | pass | "Isotopes" stands below |
| C10 | pass | reporter now in the sentence |
| C11 | pass | counters named |
| C12 | fail | F2: tag now gives the claim to Harald, which the box contests |
| C13 | pass | same sense |
| C14 | pass | both sides stay; Barnes stays above the box |
| C15 | pass | the quotation keeps "broad" and "may be disputed" |
| C16 | fail | F3: the pointer for skaldic verse is gone everywhere |
| C17 | pass | a remark only |
| C18 | pass | each claim has its tag |
| C19 | pass | annalist's figure and reporter stay; Self-test 4 and 5 hold |
| C20 | pass | each claim has its tag |
| C21 | pass | reporter stays |
| C22 | fail | F4: the joined pointer promises too much of NS31 to NS34 |
| C23 | pass | "abstract" stays in the citation |
| C24 | pass | Thietmar's figure stays |
| C25 | fail | F5: "the tree" is not introduced |
| C26 | pass | both sides stay; "probably changed" stays in the trap |
| C27 | pass | listed in full |
| C28 | pass | same sense |
| C29 | fail | F6: an identification without source, grade or "of the brief" |
| C30 | pass | "summary" stays in the citation |
| C31 | pass | his own argument, named |
| C32 | pass | reporter in the tag |
| C33 | fail | F7: the hedge "in these cases" is lost |
| C34 | pass | both grades; NS3 agrees after its cut |
| C35 | pass | quotation keeps both kinds of evidence |
| C36 | pass | "abstract" stays in the citation |
| C37 | fail | F8, F9: "Nordic" set against "Danish"; CELT not introduced |
| C38 | pass | rules 7 and 8 say the rest |
| C39 | pass | the table has each grade, test and example |
| C40 | pass | the quotation states the claim |
| C41 | pass | the details stay under "Ancient DNA" |
| C42 | pass | Thorvaldsen stays in the box |
| C43 | pass | facts from the list taken over exactly |
| C44 | pass | a record word |
| C45 | pass | the caption stands alone |

## Failures in full

**NS1-F1 · C7 · minor.** The old tag graded only 'a later end' as conjecture; 'the end' can be read as the older end of c. 850.
- Now: *(conjecture for the end)*
- Fix: *(conjecture: a later end)*

**NS1-F2 · C12 · should-fix.** Stronger than the old tag ('the stone says it'): that Harald himself made the claim is what the dispute box just below contests (Glørstad 2024).
- Now: *(attested: Harald's claim)*
- Fix: *(attested: the stone's claim)*

**NS1-F3 · C16 · minor.** The reason says that the section on the later texts has the pointer, but that section speaks of the texts of the myths and the sagas, not of skaldic verse; no pointer for the verse remains. NS32's brief is skaldic poetry. Makes untrue in the lost list of C16: 'in this place, the pointer to modules NS31 to NS35 (still in the sections on Byzantium and on the later Norse texts)'; see NS1-F3L.
- Now: (Skaldic Project, home page) *(consensus)*.
- Fix: (Skaldic Project, home page) *(consensus)*. Module NS32 takes this verse in detail.

**NS1-F4 · C22 · should-fix.** The cut joined two sentences into a new, narrower promise: that NS31 to NS35 treat this book's passages on the Rus. NS31 to NS34 have the Edda, skaldic verse, Snorri and the sagas by their briefs; only NS35 is given this chapter (flag F20).
- Now: its passages on the Rus are left to modules NS31 to NS35.
- Fix: its passages on the Rus are left to module NS35.

**NS1-F5 · C25 · minor.** 'the tree' has no introduction in the module. Makes 'that the tree is evergreen' in the lost list untrue; see NS1-F5L.
- Now: not on the temple, the tree or the numbers of victims
- Fix: not on the temple, evergreen tree or numbers of victims

**NS1-F6 · C29 · should-fix.** 'of the brief' marked a match with the brief; without it the sentence is a plain statement with no source and no grade. As far as a search result shows Langer's abstract, it speaks of antiquarians but not of national romantics.
- Now: These are the antiquarians and the national romantics.
- Fix: By this module's reading, these are the antiquarians and the national romantics *(conjecture)*.

**NS1-F7 · C33 · should-fix.** Lost hedge: the old text said the turn is 'described here only through' the studies and 'real in these cases'; the new one says that two studies show the turn as a whole.
- Now: two studies show it.
- Fix: two studies show cases of it.

**NS1-F8 · C37 · minor.** 'the Nordic ... and the Danish ones' sets the Danish apart from the Nordic; the old text had 'the Swedish and wider Nordic', and the lost list does not name the loss.
- Now: the Nordic runic inscriptions through Runor
- Fix: the Swedish and wider Nordic runic inscriptions through Runor

**NS1-F9 · C37 · minor.** CELT is nowhere introduced in the text that remains. Makes 'with University College Cork as its home' in the lost list untrue; see NS1-F9L.
- Now: the Annals of Ulster at CELT;
- Fix: the Annals of Ulster at CELT, University College Cork;

The objects of `fixes.json` with the target "lost" bring the lists of C12, C16, C22, C25 and C37 into line with these fixes.

## Older than the cut

- Self-test 6 says that Simek holds the temple "modelled on Thietmar"; the body says "in part". Proposal: "modelled in part on Thietmar".
- Archaeology magazine carries the press date of 8 March 2023 and has no Sources entry. Proposal: add the entry when its page is opened.
- Barnes 2007 has no Sources entry; it is known only through Holmberg and others. Proposal: none, as the text says "citing".
- The Viksø date is graded scientific on a university news page; the study itself was not read in full (flags F23, F56). Proposal: close it with those flags.
- The National Museum's "only one preserved helmet" is tagged consensus, and the box below calls the count contested. Proposal: tag the count contested.
- Skaldic verse is listed as open online, but part of the database needs a login (flag F7). Proposal: "in part" when NS32 has checked it.

## Not checked

- Langer's abstract (C29) was seen only through a search result for https://periodicos.ufpb.br/index.php/scandia/en/article/view/78078; that page and the DOI address could not be opened from this session, so the wording of the abstract is not confirmed.
- No other source was opened: for the other changes the old text settled the question.
- Modules NS31 to NS35 are not written; pointers to them were checked against their briefs and flag F20 only.

## What was done with it (row C-NS-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
