Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 6 changes fail
Changes checked: 35. Findings: 0 errors, 1 should-fix, 6 minor.

## What I did
I put the 35 changes on the old module with a script (the result is `out/unit.md` exactly), read each one in a word diff with its lost list, and read the new module from start to end. A script found every old line that is not in the new module word for word in `out/records-text.md`. I compared the grade key with `evidence-key.md` and with the Reference page, and the eight rules with the old module and the shared key. I read every line of CE2, CE3 and CE4 (after their cuts) and of their reference parts that points to CE1, and looked for its text here. I checked the Self-test, Carry forward, the Sources, the three figures and the tags. I opened no web source: the old text settled each doubt. Length: OK, 4,984 reading words now, and OK, 4,987, with the fixes on a copy, with no note.

The points asked for:
- **The figure's caption (C32): right.** Only the caption line changed in that figure. The definitions now stand in the section "The grade key", so the new pointer is true. The other two figures are unchanged. The matrix caption still names "The seven grades"; that is true, since rules 2 and 5 and the rule on medieval texts are there.
- **The key: whole.** The grade, definition and test of all seven rows are word for word those of the shared key, and the table is the same on the Reference page.
- **The rules: none lost by the cut.** The eight rules are the old ones, unchanged. The rule on medieval texts and folklore stayed in the section. The order of testing stands under the table and in the figure. The Reference page does not send a writer to the rule on medieval texts (F6).
- **Pointers from CE2, CE3 and CE4: all find their text,** among them the dates of Polybius, Diodorus, Strabo and Caesar, Zeuss in 1853, Karl's senses, Anglesey, the scribe Máel Muire, the late manuscript of the Annals of Ulster, the working rule on clerics, the eleven and a half centuries, the Bodleian's date for the Red Book, the plateau, the range from about 700 BC, ogham from White 2015, the Rathlin men and unsure item 8.

## Each change

| Change | Result | Why |
|---|---|---|
| C1 | pass | 51 words; the known gaps are in the lost list |
| C2 | pass | still the module's own judgement, conjecture |
| C3 | pass | "men trained in the Church's learning" is the old paragraph's phrase |
| C4 | pass | only a remark went |
| C5 | pass | one tag for one author's summary; Carry forward 3 has the rule on naming the sense |
| C6 | pass | the limit on belief stands |
| C7 | pass | the citation and the tag name the museum |
| C8 | pass | 1874 stands in the section on the field |
| C9 | pass | announcement and report each keep their count, date and grade |
| C10 | pass | only a remark went |
| C11 | fail | an interpretation without a grade (F1); one claim missing from the lost list (F7) |
| C12 | pass | the kinds stand in the first section |
| C13 | pass | 2007 is the end of the tenure in the old text |
| C14 | pass | only a remark went |
| C15 | fail | "from" makes the sample the basis of the plateau (F2) |
| C16 | pass | the one unchecked date is said at Lucan |
| C17 | pass | thirteen writers, each with his date and grade; CE4 has the arithmetic for Livy |
| C18 | pass | box 86 words; Nash was read in part, still said |
| C19 | pass | both sides stand |
| C20 | pass | what the date rests on is now in the sentence |
| C21 | fail | "the ... names" promises a guide CE2 does not have (F3); the statement on what is unsourced is true |
| C22 | pass | dates and holders stand |
| C23 | pass | the rule is still said to be unsourced |
| C24 | pass | date of the text and dates of the manuscripts each have a grade |
| C25 | pass | the three reasons stand as conjecture |
| C26 | pass | box 71 words; the three quoted judgements are still Hutton's |
| C27 | pass | Buchanan's argument keeps its source and grade |
| C28 | pass | "nativist" for Jackson follows from the old paragraph; the other side on *Celt* is in CE2, its home; boxes 72 and 84 words |
| C29 | fail | "This material" has nothing behind it (F4) |
| C30 | fail | the pointer on the Reference page misses one rule (F6); definitions, tests and order are in the table |
| C31 | pass | it only introduced a figure |
| C32 | pass | the pointer is true; nothing else changed in the figure |
| C33 | fail | a rule of the course became "here" (F5) |
| C34 | pass | the four courses are named in "The seven grades" |
| C35 | pass | no claim in CE1 to CE4 cites Carpentras |

## Failures in full
- **CE1-F1** (C11, unit, "The inscriptions", Lepontic, should-fix). The Lexicon's interpretation of the Prestino text has no grade. The old tag covered it: "the interpretation is the Lexicon's, marked by it as uncertain". The consensus tag now ends before it.
- **CE1-F2** (C15, unit, "The laboratory", radiocarbon, minor). The study places the plateau "from 170 radiocarbon dates". The old text gives the dates as the sample only.
- **CE1-F3** (C21, unit, "When writing came", second paragraph, last sentence, minor). CE2 has guides for four of the names that CE1 used, and says that Ó Luinín has none.
- **CE1-F4** (C29, unit, "Where the open, reliable material is", minor). "This material" refers only to the heading.
- **CE1-F5** (C33, unit, the trap on Victorian retellings, minor). "this course cites them only as claims" became "are cited here only as claims". It is a rule for later writers.
- **CE1-F6** (C30, reference, first sentence, minor). The rule that an Irish or Welsh text never attests pagan belief, and grades with folklore as later tradition, is in neither the table nor the eight rules, and the page points only to those rules.
- **CE1-F7** (C11, lost, minor). The list does not say that the claim "the oldest Celtic inscriptions, the Lepontic ones" left.

The exact texts are in `fixes.json`. No entry of a lost list is untrue. No brief item is lost: the monastic scholars and learned families are still named, as unsourced.

## Older than the cut
The five items of `out/older.md` are true, and none is a fault of the cut. Item 1 (rule 3) is the most pressing, since later writers grade by it. Three more:
1. Two other rules are shorter than in the shared key. Rule 2 does not say that the sentence names the writer, and rule 5 does not say "as its excavator, its museum or its study records", nor which grades an interpretation can take. Proposal: point to `docs/evidence-key.md` for the full text, or put the eight full rules on the Reference page beside the table.
2. Unsure list, item 2, names Ammianus 15.9.8, which the module does not cite. Proposal: take it out of the item.
3. Flags that the module now answers but that are still open or carried in `flags.md`: F9 and F13 (Buchanan's argument has a source) and F49 (the old guides to saying are gone). Proposal: the filer closes them, with CE2's sentence on Buchanan (item 5 of `older.md`) still to be repaired.

## Not checked
- The sources themselves: the row only cuts, so the old text was the measure.
- The pointers to CE9 to CE47 and DD-CE8: those modules are not in this folder, and the pointers did not change their targets.
- CE3 was read in `out/`, since it has no `fin/` yet. If its fixes change a line that points to CE1, look at that line again.

## The list `out/older.md` (written by the agent that made the cuts)

1. Rule 3 of the eight rules (section "The seven grades") lacks the last sentence of rule 3 in the shared key, docs/evidence-key.md: "If only the copy has a date, the copy's date decides." Proposal: add it.
2. The main trap "A Victorian retelling as a text" states facts about Lady Gregory and Lady Guest with no citation and no grade. Proposal: add a source or "[unsourced here]"; CE47 is the likely home.
3. Flag F79 (open): the key's example for contested names two sides only; McColl and others 2026 (East) is a third. Proposal: decide it in the next correction of CE1, and then change the copy on the Reference page too.
4. Self-test 1 calls ogham Irish an inscription "from the pre-Christian period"; the body dates ogham from the fifth century AD at least and does not say that the stones are pre-Christian. Proposal: "Only the inscriptions are in a Celtic language from before the Christian manuscripts".
5. CE2, section on Buchanan, and its Self-test 5 say that what he argued about the languages is unsourced; CE1 gives his argument from Rerum Scoticarum Historia 2.39. Proposal: CE2 points to CE1.

## What was done with it (row C-CE-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
