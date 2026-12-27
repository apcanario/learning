Checker: a fresh agent (claude-opus-5-6) that did not make the cuts, 27 December 2026.
Verdict: fix · 7 changes fail
Changes checked: 31. Findings: 0 errors, 1 should-fix, 7 minor.

## What I did
Read the old and new module, the reference part and the records text in full. By script (`check/t.py`, `check/d.py`): applied the changes again (the result differs from `out/unit.md` only in blank lines), tested that each replaced passage is word for word in the records text, compared old and new word by word, compared the reference part with the old module line by line, counted the 28 rows and the boxes, and matched Sources against citations. Opened the targets in the cut NS1 and NS3 (hoard dating, antler, Godfred, Jelling, Rök, Old Uppsala, Cuerdale, Ibn Fadlan, edges of the age, date of the sagas; the 8 June entry and Gokstad) and the pointers to NS2 in NS3 and NS4: all hold; NS1 has none. All brief items keep their treatment; all Self-test answers and Carry forward items are supported, with F1 for answer 2.
Length check: 4,911 reading words now, OK with no note; with the fixes, OK unit-fixed.md: 4,922 reading words, limit 5,000; prose 3,684, dispute boxes 429, tables 809.

## Each change
| Change | Result | Why |
|---|---|---|
| C1 | pass | intro 73 words; the rest is in the records |
| C2 | pass | reporter kept; pointer to the box on "Vikings" true |
| C3 | pass | report, king and Orosius still in the sentences |
| C4 | pass | nothing lost |
| C5 | pass | sample size kept; loss listed |
| C6 | fail | "the opened page" became the whole work (F2) |
| C7 | pass | both reporters now in the sentences |
| C8 | fail | reads as if all 446 stones were analysed (F1) |
| C9 | pass | nothing lost |
| C10 | pass | authors still named |
| C11 | pass | both grades kept |
| C12 | pass | reporter kept; loss listed |
| C13 | pass | both grades kept; sample in the text |
| C14 | pass | pointer to "Rus and Varangians" true |
| C15 | pass | both grades kept |
| C16 | pass | nothing lost |
| C17 | pass | nothing lost |
| C18 | pass | both grades kept |
| C19 | pass | the gap still stated |
| C20 | pass | only the publisher's record is still said |
| C21 | pass | gap in centuries and Christian writers kept; NS1 supports it |
| C22 | fail | part of the reasons given as all of them (F3) |
| C23 | fail | "of the period" lost and not listed (F4); unclear clause (F5) |
| C24 | pass | second point follows the box, cited and graded |
| C25 | fail | lost list incomplete (F7) |
| C26 | fail | Pettit's work not named any more (F6) |
| C27 | fail | lost list incomplete (F8) |
| C28 | pass | 12 rows exact; all 28 on the reference page |
| C29 | pass | figure moved whole |
| C30 | pass | pointer true |
| C31 | pass | pointer true |

## Failures in full
- **NS2-F1** (C8, should-fix, unit): The method moved from the tag into the sentence and now reads as if all 446 whetstones were analysed; Self-test answer 2 says a sample was. The words "of a sample" come from that answer. No word of the lost list becomes untrue. Now: "by thin sections and whole-rock XRF compared with samples from 11 quarries, identified". Fix: "by thin sections and whole-rock XRF of a sample, compared with stone from 11 quarries, identified".
- **NS2-F2** (C6, minor, unit): The old text spoke only of the opened page; the new text speaks of the whole work, which is stronger. The lost list says "nothing", which is then true. Now: "(Olofsson and Josefson 2007, which does not say what the dates rest on)". Fix: "(Olofsson and Josefson 2007; the opened page does not say what the dates rest on)".
- **NS2-F3** (C22, minor, unit): Two of his reasons against Viken were cut, so the sentence must not present the rest as all of them. The lost list stays true. Now: "Heide's reasons are that the Vikings". Fix: "Among Heide's reasons are that the Vikings".
- **NS2-F4** (C23, minor, unit): The tag lost that the inscription is of the period, which is the ground of the grade, and the lost list does not say so. With this fix nothing is to be added to the list. Now: "*(attested: the inscription)*". Fix: "*(attested: period inscription)*".
- **NS2-F5** (C23, minor, unit): "name ... when it was written" does not parse, and "it" can be the page or the translation. Now: "the page does not name the text quoted, its translator or when it was written)". Fix: "the page does not name the text quoted or its translator, or say when that text was written)".
- **NS2-F6** (C26, minor, unit): With the paragraph before the box cut (C25), the module no longer says which work of Pettit is meant. The lost lists of C25 and C26 stay true. Now: "Edward Pettit uses the normalised Old Norse forms throughout". Fix: "Edward Pettit's Poetic Edda uses the normalised Old Norse forms throughout".
- **NS2-F7** (C25, minor, lost): Missing from the list. Add: that Pettit's Poetic Edda is a dual-language edition (its Sources entry has it).
- **NS2-F8** (C27, minor, lost): Missing from the list, and not on the reference page either. Add: that the gazetteer and the table of name forms are the module's deliverable ("The deliverable.").

The reference part: no finding. Rules and both tables are exact copies; the lead sentences, the gazetteer's introduction and the figure's caption were changed only so that they read alone.

## Older than the cut
- "That is a century before Lindisfarne" is about 90 years on the module's own dates; proposal: "the better part of a century", as in Carry forward 1.
- The sentence on Townend's book has no grade; proposal: add "(consensus: publisher's record)".
- "the Vanir" is used in the box on name forms with no explanation; proposal: "the Vanir, a family of gods", once a source is cited for it.
- Rule 4 (Old Norse form at first mention) is not followed for Harald in the Jelling row; proposal: "Harald (*Haraldr*)".
- The grading note puts Birka under "museum pages", but its row cites an article (Price and others 2019); proposal: "museum pages and an excavation article".
- Baug and others 2018: the volume is marked unverified; a search result of 27 December 2026 gives 14(1), 43–80; proposal: open the record and add it.

## Not checked
- The full text of Baug and others 2018 (link.springer.com) and the Eketorp page (www.penn.museum): both hosts are blocked in this session. That only a sample of the whetstones was analysed therefore rests on the module's own Self-test, not on the paper; a web search did not settle it.
- Pointers to modules NS5 and later (not written yet, flag F42). The other quotations against their sources. The figures as rendered.

## What was done with it (row C-NS-LEN, 27 Dec 2026)

Each fix above and each corrected "Not in the module any more" list was put in by script, none held. The applied fixes were read again by another fresh agent: `corrections-2026-12-27-LEN-recheck.md`.
