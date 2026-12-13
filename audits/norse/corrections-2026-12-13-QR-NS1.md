---
audit: corrections check
unit: NS1 · How we know anything: the sources and the evidence key
course: norse · Viking and Norse history and mythology
model: claude-opus-5-5
date: 2026-12-13
chat: this session (thin main chat, row W-NS2, 13 Dec 2026)
---

The corrections checker's report on the quality review of NS1 (`audits/norse/quality-review-NS1-2026-12-13.md`), as returned by the agent (it could not write a file). Changes 1 to 18 are applied by `kit/thin.py correct`; New 1 is applied by hand because its replacement is empty (the script needs a non-empty fence); New 2 by `correct`. Held items stay as the checker states.

# Corrections check for NS1, row W-NS2

Packet read: PROMPT.md, corrections.md, files/NS1-how-we-know-anything-the-sources-and-the-evidence-key.md, briefs/NS1.txt, syllabus-flags.md, sourcing-standard.md. Live search on 13 December 2026. Every Current occurs exactly once in the filed file.

Summary:
- 14 findings checked. 10 PASS as proposed (finding 13 takes 2 blocks).
- Finding 1 (error): PASS, applied in 4 places (Changes 1 to 4).
- Finding 2 (caption): the finding is right, but the reviewer's fix is wrong. Change 5 gives the corrected replacement.
- Finding 4 (Jelling signum): PASS, but with a different source and wording (Changes 7 to 9).
- Findings 9 (Frog) and 11 (Staðarhólsbók): FAIL, no change (see Held).
- 2 new errors found against the brief (New 1, New 2).
- Total: 20 change blocks.

## Change 1
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
Is the earliest opened written source more than about a generation later, with no source of the period? If a measurement also bears on it, give both grades.
```
Replacement:
```
Is the earliest opened medieval written source (a saga, Snorri, an eddic poem as written down, a chronicle or law) more than about a generation later, with no source of the period? Modern scholarship is not such a source. If a measurement also bears on it, give both grades.
```
Result: PASS
Syllabus: no conflict. The brief asks for grades "defined so that two readers would give the same grade". No flag touches the tests of the key.
Basis: internal logic, verified. The figure applies the tests in this order: Announced, Contested, Scientific, Attested, Later tradition, Consensus, Conjecture. The Rök date (around 800, Holmberg and others 2020) has no source of the period; its written source, Holmberg 2020, is more than a generation later; so the Rök date reaches "Later tradition" before "Consensus", and the key gives its own Consensus example the wrong grade. With the fix, the Íslendingabók example and Self-test Q8 keep their grades.

## Change 2
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The earliest opened written source is more than about a generation after the thing, and no source of the period says it.
```
Replacement:
```
The earliest opened medieval written source is more than about a generation after the thing, and no source of the period says it; modern scholarship is not such a source.
```
Result: PASS
Syllabus: no conflict
Basis: as Change 1 (the Definition cell in the grade key).

## Change 3
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The earliest opened written source is more than about a generation later than what it describes, and no source of the period says it.
```
Replacement:
```
The earliest opened medieval written source is more than about a generation later than what it describes, and no source of the period says it; modern scholarship is not such a source.
```
Result: PASS
Syllabus: no conflict
Basis: as Change 1 (list item 2 of "The grades").

## Change 4
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
Is the earliest written source more than about a generation later?
```
Replacement:
```
Is the earliest medieval written source more than about a generation later?
```
Result: PASS
Syllabus: no conflict
Basis: as Change 1 (the question in the decision figure).

## Change 5
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The first yes gives the grade; where a claim passes two tests (a text and a measurement), both grades are given."}
```
Replacement:
```
The first yes gives the grade. A claim on more than one kind of evidence (a text and a measurement, a medieval text and the modern agreement on it, or a dated witness whose date is disputed) goes through the tests once for each, and carries each grade it gets."}
```
Result: PASS
Syllabus: no conflict
Basis: the unit's grade key (Attested example), its three rules, and its line on the date of the conversion; internal logic. The reviewer's rule "carries every grade it passes" is rejected: most claims pass more than one test (Kuitems' 1021 passes Scientific and the Consensus test), so every claim would carry two grades, which is not how the unit uses the key. The replacement agrees with the key's rule "A claim on two kinds of evidence carries both grades" and with the unit's actual double grades: Jelling (attested; date contested), Iceland 999/1000 (later tradition; consensus) and Íslendingabók 870 (later tradition; scientific).

## Change 6
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The limit, as the authors state it: the date says nothing of how long the Norse stayed.
```
Replacement:
```
The limit is this module's inference: the date fixes one felling year and says nothing of how long the Norse stayed, and the authors leave its relation to wider Norse activity "a matter for future research".
```
Result: PASS
Syllabus: no conflict
Basis: Kuitems and others 2022, PMC full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC8770119. The Discussion says: "It is a matter for future research how the year ad 1021 relates to overall transatlantic activity by the Norse." The authors do not say what the unit attributes to them; they do say the records "are consistent with a very brief occupation", so the inference is fair, but it is the module's own. The quotation has 5 words. Self-test Q7 still agrees.

## Change 7
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The stone's signum in the Danish corpus was not confirmed in an opened record for this module.
```
Replacement:
```
Its signum is DR 42, Jelling 2 (Runor, Swedish National Heritage Board, record DR 42, read 13 December 2026; the record cites the Danish database entry "Jelling-sten 2" at runer.ku.dk, which was not opened).
```
Result: PASS
Syllabus: no conflict with the brief, whose example signum is "DR 42". Flag F16 proposed that NS6 opens runer.ku.dk and that NS1 then adds the signum. This change adds it now from Runor. F16 stays open so that NS6 confirms it at runer.ku.dk.
Basis: https://runor.raa.se/inscription?id=a4071a93-512a-47d0-b645-cb2757f08fe0 ; https://rundata.info/inscription/dr-42/ ; https://www.runesdb.de/find/1159. Runor's DR 42 record: Jelling 2, King Haraldr's monument for Gormr his father and Þyrvé his mother, Viking Age, 900–1050. It cites http://runer.ku.dk/VisGenstand.aspx?Titel=Jelling-sten_2 (DK SJy 11). Not checked: runer.ku.dk itself (no search returned a runer.ku.dk URL); DR 41 (Jelling 1, Gorm's smaller stone) seen only in search titles, so the unit does not name it. The unit should read DR 42, Jelling 2 (Haraldr's stone), not DR 41.

## Change 8
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
the Danish runic database record of the larger Jelling stone, so its signum is not given;
```
Replacement:
```
the Danish runic database record of the larger Jelling stone (its signum, DR 42, is taken from Runor, which cites that record);
```
Result: PASS
Syllabus: no conflict (F16 stays open)
Basis: as Change 7. It follows from Change 7, so that the Known gaps list in the front matter agrees with the body.

## Change 9
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
- Thorvaldsen, B. Ø.
```
Replacement:
```
- Swedish National Heritage Board (Riksantikvarieämbetet). Runor. "DR 42" (Jelling 2). Read 13 December 2026. <https://runor.raa.se/inscription?id=a4071a93-512a-47d0-b645-cb2757f08fe0>
- Thorvaldsen, B. Ø.
```
Result: PASS
Syllabus: no conflict
Basis: as Change 7. The Sources entry for Change 7, in alphabetical order between Sundqvist and Thorvaldsen. The filer must enter it in the source log as "database record, read 13 December 2026" (Part 14).

## Change 10
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
Surviving versions about 350 to 450 years after the settlement of 870 to 930
```
Replacement:
```
Surviving versions about 340 to 450 years after the settlement of 870 to 930
```
Result: PASS
Syllabus: no conflict
Basis: the row's own dates give 1270 − 930 = 340 and 1320 − 870 = 450 (Sverrir Jakobsson 2023, title; Schmid and others 2018).

## Change 11
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
*(attested for the excavation date; consensus for the old assumption)*
```
Replacement:
```
*(consensus for the excavation date and the old assumption, as Price and others give them)*
```
Result: PASS
Syllabus: no conflict
Basis: by the unit's grade key, Attested needs a witness within about a generation. The 1878 date is carried by Price and others 2019, 181, https://doi.org/10.15184/aqy.2018.258

## Change 12
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
*(consensus for the signum and date)*
```
Replacement:
```
*(consensus for the date)*
```
Result: PASS
Syllabus: no conflict
Basis: the unit's grade key. A signum is a catalogue designation, not a claim to grade, and the dispute box grades only the date and the reading.

## Change 13
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
*(attested for the embassy, from the account itself)*
```
Replacement:
```
*(attested for the embassy, from the account as Montgomery translates and dates it)*
```
Result: PASS
Syllabus: no conflict
Basis: Montgomery 2000, https://lancaster.ac.uk/jais/volume/docs/vol3/v3_1_Montgomery.htm. The account was read only through his article, and the date is in his note. This matches how the unit handles Ibn Rusta and Part 14's rule to keep the reporter separate.

## Change 14
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
participated" with Nazi organizations
```
Replacement:
```
participated" with Nazi organisations
```
Result: PASS
Syllabus: no conflict
Basis: brief, Tone (British spelling). "variously modernized" stays, because it is inside Foote's quotation.

## Change 15
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
*Leeds Medieval Studies* 1 (2021). <https://ims.leeds.ac.uk/article/obituary-peter-hayes-sawyer-25-june-1928-7-july-2018/>
```
Replacement:
```
*Leeds Medieval Studies* 1 (2021). <https://doi.org/10.57686/256204/11>
```
Result: PASS
Syllabus: no conflict
Basis: the article page gives Ian N. Wood, Leeds Medieval Studies 1 (2021), DOI 10.57686/256204/11, https://ims.leeds.ac.uk/article/obituary-peter-hayes-sawyer-25-june-1928-7-july-2018/. Part 14 asks for the DOI address of a paper.

## Change 16
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
Also unsure: the volume and pages of Roesdahl 2022 could not be checked against the journal record; Foote's two quotations
```
Replacement:
```
Also unsure: Foote's two quotations
```
Result: PASS
Syllabus: no conflict
Basis: relbib.de record 1802499261 gives Roesdahl, Else, "Archaeology and Odin in Late Pagan Denmark: A Note", Religionsvidenskabeligt tidsskrift 74 (2022), 385–395. https://relbib.de/Record/1802499261/FulltextSearch

## Change 17
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
4. Roesdahl 2022: the page header was read as "RvT 7, no. 4"; the module gives volume 74, the issue Simek's article is in (published March 2022). Check against the journal record.
```
Replacement:
```
4. Roesdahl 2022: RvT 74 (2022), 385–395, confirmed at relbib.de record 1802499261.
```
Result: PASS
Syllabus: no conflict
Basis: as Change 16.

## Change 18
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
## Unsure list

# NS1 unsure list

1. Holmberg
```
Replacement:
```
## Unsure list

1. Holmberg
```
Result: PASS
Syllabus: no conflict
Basis: the unit has one # title and ## sections. This line is a second H1 under a ## heading.

## New 1
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
The rest of the module sets out the record by kind, oldest and nearest first, then the later texts, then how the field was made and how science dates and tests, and ends with the seven grades that every later module uses.
```
Replacement: delete the paragraph and the blank line after it.
Result: PASS
Syllabus: no conflict
Basis: the brief's Tone says "no preamble, no summary of what is about to be said", and this paragraph is that kind of summary. The reviewer did not have the brief, so could not check this.

## New 2
File: NS1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
who died in 1018
```
Replacement:
```
a Christian bishop who wrote in the early eleventh century and died in 1018
```
Result: PASS
Syllabus: no conflict
Basis: The brief's Frame says: "every statement about belief says whether its source is of the pagan period or was written by Christians". The Lejre rite (every ninth year, 99 victims) is a statement about pagan cult, but the unit does not say that Thietmar was a Christian cleric or when he wrote. Simek 2022, 223 (full text at https://tidsskrift.dk/rvt/article/download/132104/177471/281307, read through the fetch's paraphrase) says Thietmar began writing around 1000 and died on 1 December 1018. No gap in centuries is added: Simek holds it "most improbable" that the rite was still held in Thietmar's time, and the opened text does not date the rite.

## Held

- Finding 9 (Frog, "tied to the events it celebrates"): FAIL, no change. The full sentence on p. 19 is: "Skaldic poetry is very often ascribed to named poets and linked to historical situations of their composition or what they refer to or celebrate." The unit's paraphrase is supported. The reviewer's fix leaves out half of what Frog says. Basis: Frog 2023, 19, https://ojs.utlib.ee/index.php/smp/article/download/22927/17376/32192
- Finding 11 (Staðarhólsbók to Stadarholsbok): FAIL, no change. Staðarhólsbók is the name of a manuscript book; the same cell keeps Konungsbók, and the table keeps Hauksbók, in the same way as titles. Flag F15 keeps þ and ð in titles of texts. The reviewer's form also drops the accents, so it would not agree with Konungsbók in the same cell. F15 already makes NS1 follow NS2's table of name forms when NS2 is filed, and that row decides this.
- Note, not a change: the unit grades Thietmar's Lejre account "attested as Thietmar's claim". By the key, Attested needs a witness within about a generation of the thing. Simek doubts that the rite was held in Thietmar's day, and the opened text does not date the rite. So the checker cannot confirm or correct the grade from what it opened. The writer of NS5 or NS35 should open Thietmar I.17 in a named translation.

## Brief items checked (NS1 brief, item by item)

Present and adequate: the central problem stated first, with the gap of two to three centuries; archaeology; runic inscriptions; skaldic verse; coins and place names (coins thin, F25); annals; Arabic writers (Byzantine texts thin, F20, F25); missionaries and clerics; later Norse texts (Saxo a table row only, F25); the making of the field (the archaeological turn stated as unsourced, F11, F17); scientific methods with their limits; where the open material is; seven grades, each with a definition, a test and a Norse worked example; the body ends with all six traps; the deliverable table has its four columns; 10 Self-test questions and exactly 3 Carry forward ideas; no em dashes; British spelling, except the word that Change 14 fixes.

Still open: the pointers to NS31 to NS35 point to modules that are not yet filed (F24).

The only errors against the brief are New 1 and New 2.
