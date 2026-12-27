Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 10 changes fail
Changes checked: 40. Findings: 0 errors, 6 should-fix, 8 minor.

## What I did
I compared the old and the new module word by word with a script, read each change with its lost list, and then read the new module from start to end. The 40 changes put into the old module by script give the new one exactly. Each old line that is not in the new module stands word for word in `out/records-text.md`. I checked the pointers to CE1, CE2 and CE3 in their texts after the cuts, and the pointers to Rome module 3.3 in the filed module. I checked the Self-test, Carry forward, Sources, matrix and figure labels against the body. The length check gives OK with no note: 4,977 words.

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | pass | 80 words; the gaps in reading stand in unsure item 11 |
| C2 | fail | the Prestino slab is gone, but CE2's gazetteer sends the reader here for it (F1, F2) |
| C3 | pass | a remark only |
| C4 | pass | the hedge is in the sentence; the page is right |
| C5 | fail | "he" reads as Sims-Williams (F3) |
| C6 | pass | a pointer only |
| C7 | fail | a lost noun, and a rejection wider than the old one (F4, F5) |
| C8 | pass | "unsourced here" stays |
| C9 | pass | "his counts" keeps the owner of the 153 and 62 |
| C10 | pass | still said to be unsourced and left to CE19 |
| C11 | pass | agrees with the old intro and Self-test 4 |
| C12 | pass | each proposal keeps its owner; the date keeps its warning |
| C13 | pass | unsure item 5 keeps the missing date |
| C14 | fail | "After Koch" reads as time (F6) |
| C15 | fail | "he" reads as Sims-Williams; untrue reason (F7, F8) |
| C16 | fail | "the cause" is stronger than "causal" (F9) |
| C17 | pass | the journal is in Sources |
| C18 | pass | the hedge is in the sentence |
| C19 | pass | three claims, three grades; Rome 3.3 has the two accounts |
| C20 | fail | the text is good; the reason is untrue (F10) |
| C21 | pass | 90 words; each method keeps its owner |
| C22 | pass | "unverified" stays |
| C23 | pass | exchange and interpretation each have a grade |
| C24 | pass | the definition stands earlier |
| C25 | pass | the new sentence says what the old tag said |
| C26 | fail | the new tag grades the ancestry as conjecture (F11) |
| C27 | pass | the finding and the module's reading keep their grades |
| C28 | pass | wording only |
| C29 | pass | the dates and the missing probability stay |
| C30 | pass | the limit to the sample is in the sentence |
| C31 | pass | caution and date each have a grade |
| C32 | fail | a slip in the lost list only (F12) |
| C33 | pass | the same grade |
| C34 | pass | the conversion is still the module's |
| C35 | pass | the mismatch and Hallstatt C are still marked unverified |
| C36 | pass | the paragraph above and item 11 carry the warning |
| C37 | pass | the state on the day stays |
| C38 | fail | a new claim on homelands; the lost list is not complete (F13, F14) |
| C39 | pass | the matrix sentence is clear; the figure has its caption |
| C40 | pass | agrees with the old introduction |

## Failures in full
- **CE4-F1** (C2, unit, should-fix). The gazetteer of CE2 lists CE4 as a module that has the Prestino slab, in its text and in its reference part. The cut took out the only mention. The fix puts four words back; the other way is to take "CE4" out of both CE2 rows.
- **CE4-F2** (C2, lost, minor). Goes with F1.
- **CE4-F3** (C5, unit, minor). "Sims-Williams argues that he heard of Celts" has two men for one "he".
- **CE4-F4** (C7, unit, should-fix). "The most parsimonious" of four, with no noun after it.
- **CE4-F5** (C7, unit, should-fix). The old text has two scholars reject the Iron Age Hallstatt date. The new text has them reject "an Iron Age origin", which is more. In this module Koch 2025b puts the forming of the western branches, Celtic among them, at about 800 BC.
- **CE4-F6** (C14, unit, minor). The debt to Koch reads as an order in time.
- **CE4-F7** (C15, unit, should-fix). "Sims-Williams writes that he seems to be the only Celtic linguist" can be read as a claim about himself, which turns the sides round.
- **CE4-F8** (C15, lost, minor). The reason of the change says that CE1 no longer quotes the words. CE1 after its cut still quotes them in its dispute box. The reason is printed in the records text, so it must be corrected there too.
- **CE4-F9** (C16, unit, minor). "Causal" became "the cause".
- **CE4-F10** (C20, lost, minor). As F8, for "entirely hypothetical".
- **CE4-F11** (C26, unit, should-fix). The measured ancestry of the Rathlin men and the proposal on language now share one tag, conjecture. CE1 grades the first scientific.
- **CE4-F12** (C32, lost, minor). "that that".
- **CE4-F13** (C38, unit, should-fix). The new last sentence says that the answer decides which homeland the movement supports. No old sentence says this, and the next paragraph says that a model borrows a movement and that fit is not proof.
- **CE4-F14** (C38, lost, minor). "In southern Britain" left the box and is not in the list.

The exact texts are in `fixes.json`. For F8 and F10, also change the `reason` in `changes.json` and the same words in `records-text.md`: C15 "The pointer to CE1 goes to save words."; C20 "The pointer to CE1 goes to save words; the paper itself is cited."

Length with the fixes, tried on a copy: OK, 4,981 reading words, limit 5,000, no note; each dispute box has 90 words.

No brief item is lost.

## Older than the cut
- The five points in `out/older.md` are true as described. On point 5, CE2 also says that a mention by Hecataeus survives only in a sixth-century AD text.
- "The oldest Celtic words": the tag grades only the Celtiberian date. The Lepontic date of Sims-Williams has no grade here, and CE1 grades it consensus. Proposal: make the tag `[consensus: his dating]`.
- "beyond the Pillars of Heracles" (Herodotus 2.33) has no grade here, and CE2 grades it attested. Proposal: add `[attested]`.

## Not checked
- No source was opened: the old text settled each doubt.
- CE1, CE2 and CE3 were read as they stood in their `out/` folders on this day. Their own checks may still change them; F1, F8 and F10 depend on CE1 and CE2.
- Pointers to modules not written yet: CE5, CE7, CE8, CE16 and CE19.

## The list `out/older.md` (written by the agent that made the cuts)

1. **Matrix, row "Celtic from the West", last cell.** "Cunliffe (1997 to 2018, as Sims-Williams reports him)" makes Cunliffe a holder of the western model from 1997, but the section "Celtic from the West" says that in 1997 he held a central European origin and moved towards the Atlantic in 2001 and 2018. Proposal: "Cunliffe (2001 to 2018, as Sims-Williams reports him)".
2. **The sixth-century limit.** The first section gives a Lepontic range from about 700 BC (Mullen and Ruiz Darasse, in CE1), and then says that everything earlier than the sixth century BC is inference; the last paragraph and Carry forward 1 say that no model has a Celtic word earlier than the sixth century BC. Proposal: add "on Sims-Williams's dating" at these places.
3. **Unsure item 7 against Sources.** Item 7 says that the volume of Olalde and others 2018 was left out of the Sources entry; the entry has "555(7695) (2018), 190–196". Proposal: remove item 7, or say that the volume was added later, after a check.
4. **An era is missing.** "Irish is first written in ogham from at least the fifth century" ("Its problems", Ireland) and the answer to Self-test 3 stand near BC dates. Proposal: "the fifth century AD".
5. **Hecataeus.** The text gives his mention of Nyrax as a plain report. CE1 says that a reference of his to a Celtic land survives only in Stephanus of Byzantium (sixth century AD). Whether the mention of Nyrax comes the same way was not checked here. Proposal: check, and add the late witness if so.

## What was done with it (row C-CE-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
