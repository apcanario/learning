Model: claude-opus-5-5

# Corrections check: CE3-C1, CE3-C2, CE3-C3 (CE1, CE2, CE3)

Date: 17 Dec 2026. Scope: corrections.md; flags F10, F60, F62, F65. No unit was edited. Every "Current" below occurs exactly once in its unit (checked by script). The machine-readable list is `fixes.json` (13 changes, all PASS, no syllabus conflict).

Sources opened in this run:
- Cassidy and others 2016, PNAS 113(2): PMC4720318 (full text). The LJMU repository PDF was opened through the fetch tool. The SI Appendix was not found by search and was not opened.
- CELT T301012, header: https://celt.ucc.ie/published/T301012/header.html
- Mac Gearailt 2010 (E. C. Quiggin Memorial Lectures 11), ASNC PDF: https://www.ASNC.cam.ac.uk/publications/Quiggin/ECQ Vol 11 2010 Mac Gearailt.pdf. The fetch tool opened it (the first 100,000 of 116,440 characters, which include pp. 4, 7, 10 and 26). A direct download was refused by the proxy.

## CE3-C1. CE1 and CE2 against CE3's date convention (rules 1, 2, 6)

### (a) Abbreviated ranges, Book of Hy Many and Book of Lecan (CE1)
| Unit | Current | Fix | Verdict |
|---|---|---|---|
| CE1 | `Book of Hy Many (1378–94)` | `Book of Hy Many (1378–1394)` | PASS. Rule 1: "A range gives both years in full" |
| CE1 | `the Book of Lecan (1416–18)` | `the Book of Lecan (1416–1418)` | PASS. Rule 1, the same |

The Book of Ballymote (1384–1406) is already in full. Syllabus: no conflict.

### (b) Cassidy and others 2016 (CE1)
In the PNAS paper, the ranges appear in the abstract, the introduction and Table 1 ("Date, cal BC": Ballynahatty 3343–3020; Rathlin1 2026–1885, Rathlin2 2024–1741, Rathlin3 1736–1534). The main text gives no probability, no calibration curve and no software. The main text does not send the reader to the SI Appendix for the dating, and the SI Appendix was not opened. Thus the unit says that the paper's main text does not give them. Rule 6 asks for them only "where the source gives them", so the other places in CE1 that repeat 2026–1534 cal BC (lines 189, 288, 333) need no change.

| Unit | Current | Fix | Verdict |
|---|---|---|---|
| CE1 | `three Early Bronze Age men from Rathlin Island (2026–1534 cal BC), from petrous bone, by shotgun sequencing;` | `three Early Bronze Age men from Rathlin Island (2026–1534 cal BC), from petrous bone, by shotgun sequencing (the paper's main text gives neither the probability nor the calibration curve of either range; its SI Appendix was not opened);` | PASS. PNAS Table 1 heads the column only "Date, cal BC" and gives no probability or curve |

Syllabus: no conflict.

### (c) Bare years below 500 and abbreviated ranges in CE1 and CE2
A script scanned every number below 500 that has no BC after it and no AD before it, and every range of the form NNNN–NN. Each hit was then read by hand.

| Unit | Current | Fix | Verdict |
|---|---|---|---|
| CE1 | `in 1960–61 by Derek Allen` | `in 1960–1961 by Derek Allen` | PASS. Rule 1, ranges in full |
| CE1 | `finished his book not long after 228 (` | `finished his book not long after AD 228 (` | PASS. Rule 1: "AD before the year for every year up to AD 499". The only other era in the sentence is a century ("third century AD") |
| CE1 | `published early in 51,` | `published early in 51 BC,` | PASS. Rule 1: "BC after the year (279 BC)" |
| CE1 (figure) | `"date": "soon after 228"` | `"date": "soon after AD 228"` | PASS. Rule 1. The figure already writes "c. AD 100" |
| CE1 (figure) | `"date": "alive in 391"` | `"date": "alive in AD 391"` | PASS. Rule 1, the same |

Hits that need no change:
- CE1 Ammianus "born about AD 330 ... alive in 391" and Tacitus "AD 55, ... 97 or 98, ... AD 116": these are runs in one sentence with AD written once, as rule 1 permits.
- Posidonius "about 135–51 BC": both years are in full.
- Philip de Jersey "1992–2007": in full.
- The other hits are counts, page numbers, sigla (CO·48, MS 52, MS 111) and bibliography pages.
- CE2: no bare year below 500 and no abbreviated date range. Its figure uses "5th century AD" and "from about 2nd century BC". Rule 2 does not forbid "about" in a figure.
- Rule 2: CE1 has "c." only in its figure, and neither unit has "circa", "ca." or BCE/CE.

Syllabus: no conflict.

## CE3-C2. Máel Muire mac Céilechair (flag F62)
CELT T301012, header: "Three main scribes, including Máel Muire mac Célechair ... (slain by raiders at Clonmacnoise in 1106)". Mac Gearailt 2010, p. 7: the hand "referred to by Best as M" is identified by Best as Máel Muire mac Céilechair, who died in 1106.

| Unit | Current | Fix | Verdict |
|---|---|---|---|
| CE1 | `Its main scribe, Máel Muire mac Céilechair ("mwail MUR-yeh mac KAY-leh-har"), died in 1106 (Mac Gearailt 2010) [consensus]` | `One of its three main scribes, Máel Muire mac Céilechair ("mwail MUR-yeh mac KAY-leh-har"), was slain by raiders at Clonmacnoise in 1106 (CELT T301012, header; Mac Gearailt 2010, p. 7) [consensus]` | PASS. CELT header: "Three main scribes ... slain by raiders at Clonmacnoise in 1106" |
| CE1 | `That he and the other scribe were clerics` | `That he and the other scribes were clerics` | PASS. This follows from the fix above, because there were "Three main scribes" (CELT header) |
| CE1 (Self-test 5) | `(its scribe Máel Muire mac Céilechair died in 1106)` | `(one of its three main scribes, Máel Muire mac Céilechair, was slain in 1106)` | PASS. CELT header, the same |
| CE2 (name table, "Where met") | `\| its main scribe (CE1) \|` | `\| one of its three main scribes (CELT T301012) \|` | PASS. CELT header: "Three main scribes, including Máel Muire" |

Notes:
- The first CE1 fix keeps the existing guide to saying ("mwail MUR-yeh ..."). Flag F49, a separate open correction, replaces that guide. If F49 is applied after this fix, its Current must start from the new text.
- The CELT header spells the name "Célechair". The course form "Céilechair" (CE2's "Form as in: CE1") is not changed.

Syllabus: no conflict. The briefs of CE1 to CE3 do not name the scribe.

## CE3-C3. Mac Gearailt 2010: pages for Thurneysen's date
What the PDF says, by printed page:
- p. 4: "the coarse amalgam ('Gemengsel') of largely Old Irish material assembled in TBC I by the Kompilator".
- p. 26: "As already seen, he assigned TBC I to the mid-11th century".
- p. 10: O Daly "found no compelling reason to propose an alternative date to that suggested by him". This concerns TBC II, not TBC I.
- p. 10 n. 45: "Early Modern period (1200-1600)". This supports CE3's other p. 10 citation, which needs no change.

Result:
- CE1 "pp. 4 and 26" is correct. Page 4 gives the largely Old Irish material and page 26 gives the mid-eleventh-century date. CE1 needs no change.
- CE3 is wrong. The text does not say that O Daly accepted the date of TBC I, and p. 10 does not carry the date of TBC I.

| Unit | Current | Fix | Verdict |
|---|---|---|---|
| CE3 | `Thurneysen's date, which O Daly accepted (Mac Gearailt 2010, pp. 10 and 26, reporting both)` | `Thurneysen's date (Mac Gearailt 2010, p. 26, reporting him)` | PASS. p. 26: "he assigned TBC I to the mid-11th century" |

Syllabus: no conflict. This fix makes CE3 agree with CE1. Rule 10 of CE3 names only Thurneysen as proposer.

## Open items
- Cassidy and others 2016, SI Appendix: not opened. If a later row opens it and finds the probability and the curve, it replaces the parenthesis added by the CE3-C1b fix.
- Flag F49: see the note under CE3-C2.
