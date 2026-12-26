Checker model: claude-opus-5-6 (Opus 5.6), fresh corrections checker, 26 December 2026.

Verdict: fix · 9 changes fail (of 64), and one pointer is out of date.

## What was done

- Read the module before and after in full, each of the 64 changes, the brief, the cut list, the length rule and the evidence key; opened the pointed-to places in EG1 and EG2 (new versions), EG3 (old version) and the EG2 section of the reference page.
- Script: every line of the old module is in the new one, in `out/records.md`, or is the old line with its recorded changes. Nothing left the repo.
- `kit/length_check.py`: 4,948 reading words now; 4,996 with all fixes below. Every dispute box is at 90 words or under, before and after the fixes.
- Findings: no error, 4 should-fix, 5 minor, and 3 lost lines to complete (minor).

## The four points

- **(a) The gazetteer.** One pointer, line 90. It must name the reference page: finding 1. The row there has the words EG4 repeats.
- **(b) The Fayum or the Delta first.** The brief needs it; it goes back short, in the old words: finding 2.
- **(c) The three Sources entries.** All three are truly uncited. The Egyptian Museum page was cited only in the passages of C27 and C28; Friedman, Van Neer and Linseele 2011 and Maksoud and others 1994 were cited nowhere in the old module either (Maksoud only as a known gap in the old intro). Every other entry is still cited.
- **(d) Structure E8, "announced".** Well enough explained. The sentence says that the date is a radiocarbon date, known only from the expedition's page, with the day it was read; that is the key's test, and EG1 holds the definition. The raw date and the note on publication are in the records. No fix. The sentence on the Tomb 16 animals is the one that needs a repair (finding 3).

## The changes

| Id | Verdict | Why |
|---|---|---|
| C1 | fail | "It" lost its antecedent (finding 9) |
| C2 | fail | support of Carry forward 1 gone from the body (finding 5) |
| C3 | pass | citations kept; the UEE tag is the one line 15 had; losses named |
| C4 | pass | grade unchanged; only its explanation is shorter |
| C5 | pass | repeat of the two readings |
| C6 | fail | a two-sided dispute left the module (finding 2) |
| C7 | fail | Yarmukian unexplained; the road left the box but not the Self-test (findings 6, 7) |
| C8 | pass | nothing that remains depends on it; lost line true |
| C9 | pass | grade unchanged; only its explanation is shorter |
| C10 | pass | grade unchanged; only its explanation is shorter |
| C11 | pass | nothing that remains depends on it; lost line true |
| C12 | pass | nothing that remains depends on it; lost line true |
| C13 | pass | nothing that remains depends on it; lost line true |
| C14 | pass | figures and grade kept; the late end of the Badarian is in "The Badarian" |
| C15 | fail | lost line incomplete |
| C16 | pass | nothing that remains depends on it; lost line true |
| C17 | pass | grade unchanged; only its explanation is shorter |
| C18 | pass | grade unchanged; only its explanation is shorter |
| C19 | pass | both sides kept, Kaiser and Köhler; losses named |
| C20 | pass | grade unchanged; only its explanation is shorter |
| C21 | pass | the plainer burials are in the Maadi-Buto section |
| C22 | pass | nothing that remains depends on it; lost line true |
| C23 | pass | method note; each claim names the expedition |
| C24 | pass | E8 still explained (point d); losses named |
| C25 | fail | a claim without citation; "Both sources" orphaned (findings 3, 4) |
| C26 | pass | grade unchanged; only its explanation is shorter |
| C27 | pass | one of three years kept with its source; losses named |
| C28 | pass | one of two sizes kept, with its source; losses named |
| C29 | fail | lost line incomplete |
| C30 | pass | both lengths kept with sources; losses named |
| C31 | pass | revision and both spans still readable; loss named |
| C32 | pass | announced results say where they are known from; losses named |
| C33 | pass | same estimate, same grade |
| C34 | pass | nothing that remains depends on it; lost line true |
| C35 | pass | grade unchanged; only its explanation is shorter |
| C36 | pass | grade unchanged; only its explanation is shorter |
| C37 | pass | date and UEE name are in the next box |
| C38 | pass | three placings kept; losses named |
| C39 | pass | both sides kept; the citation closes the sentence; losses named |
| C40 | pass | losses named |
| C41 | pass | own assignment, no source; unsure item removed with it |
| C42 | pass | grade unchanged; only its explanation is shorter |
| C43 | pass | both questions keep their named sides; the origin question had one side only and is named as lost |
| C44 | pass | moved in its old words |
| C45 | pass | grade unchanged; only its explanation is shorter |
| C46 | pass | grade unchanged; only its explanation is shorter |
| C47 | pass | grade unchanged; only its explanation is shorter |
| C48 | pass | grade unchanged; only its explanation is shorter |
| C49 | pass | grade unchanged; only its explanation is shorter |
| C50 | pass | the box still says that Campagno reports him |
| C51 | pass | images and date of the burner are given above; losses named |
| C52 | pass | grade unchanged; only its explanation is shorter |
| C53 | pass | EG2 has the same claim (line 170 of the new file) |
| C54 | pass | sides kept; losses named |
| C55 | fail | "other sites" ambiguous (finding 8) |
| C56 | pass | grade unchanged; only its explanation is shorter |
| C57 | fail | lost line incomplete |
| C58 | pass | claim and answer kept; loss named |
| C59 | pass | uncited after C27 and C28 (point c) |
| C60 | pass | uncited before and after (point c) |
| C61 | pass | uncited before and after (point c) |
| C62 | pass | follows C25 |
| C63 | pass | true |
| C64 | pass | follows C41 |

## The failures

1. `[should-fix] new (pointer, point a), line 90 of out/unit.md`
   Current: "is in module EG2's gazetteer as a site stretching over 3 km"
   Problem: EG2 keeps 12 rows and Hierakonpolis is not one of them; the row, with the same words, is in the full gazetteer on the reference page. This is EG4's only pointer to the gazetteer.
   Fix: "is in module EG2's gazetteer on the course's reference page as a site stretching over 3 km"

2. `[should-fix] C6 (point b), line 21 of out/unit.md`
   Current: "the late sixth and most of the fifth millennium BC (Streit 2017) [scientific: the dates]."
   Problem: The dispute between Streit and Eiwanger on whether farming came first to the Fayum or the Delta left the module. It is named in the lost line, but the brief asks for the Neolithic of the Fayum and Merimde, module EG2 hands the question of the first farmers to EG4, and none of EG1 to EG3 holds the dispute, which has two named sides.
   Fix: "the late sixth and most of the fifth millennium BC (Streit 2017) [scientific: the dates]. Streit reads the same dates as allowing that the Fayum Neolithic began before the Delta's; Eiwanger, as she reports him, thought it very unlikely that farming passed the Delta by (Streit 2017) [contested]."

3. `[should-fix] C25, line 96 of out/unit.md`
   Current: "It dates the animals of the Tomb 16 complex to 3660 to 3640 BC, again known only from its page, which gives no sample or method [announced]."
   Problem: The new sentence carries a date and a grade but no citation, and no longer says that the date is a radiocarbon result (the lost line does not name that either).
   Fix: "It dates the animals of the Tomb 16 complex by radiocarbon to 3660 to 3640 BC, known only from its page, which gives no sample or method (Hierakonpolis Expedition, "HK6") [announced]."

4. `[should-fix] C25 (its effect on the next paragraph), line 98 of out/unit.md`
   Current: "Both sources note a break. HK6 was abandoned"
   Problem: "Both sources" were Stevenson and the expedition in the paragraph before; C25 removed Stevenson from it, so "both" has no antecedent. The next sentence names each source and says the same.
   Fix: "HK6 was abandoned"

5. `[minor] C2, line 15 of out/unit.md`
   Current: "and follows the convention of module EG3."
   Problem: Carry forward 1 says that before the Third Dynasty every date has two forms; with C2 the body no longer says this anywhere (the Third Dynasty is not named).
   Fix: "and follows module EG3, with a radiocarbon model beside it before the Third Dynasty."

6. `[minor] C7, line 23 of out/unit.md`
   Current: "compared it with the Yarmukian,"
   Problem: The box no longer says that the Yarmukian is a Levantine culture, so the side Eiwanger's comparison supports cannot be read.
   Fix: "compared it with the Levantine Yarmukian,"

7. `[minor] C7, line 23 of out/unit.md`
   Current: "The domesticates are attested; who brought them is not."
   Problem: The answer to Self-test 2 says that the people and the route are contested; the box no longer has the route.
   Fix: "The domesticates are attested; people and road are not."

8. `[minor] C55, line 190 of out/unit.md`
   Current: "on the lower share of Egyptian objects at other sites,"
   Problem: "Other" meant other than Tell es-Sakan, named in the clause that was cut; it now reads as other than "several sites".
   Fix: "on the lower share of Egyptian objects at sites other than Tell es-Sakan,"

9. `[minor] C1, line 8 of out/unit.md`
   Current: "intro: Egypt before the kings. It runs from"
   Problem: "It" was the module; it now refers to Egypt.
   Fix: "intro: Egypt before the kings. The module runs from"

## The lost lines, corrected

The same text goes in the change's entry in `out/records.md`.

- `[minor] C6` (follows finding 2): "Per Lugn and Hjalmar Larsen; Junker's seasons (1929 to 1939 in Topoi, seven seasons from 1929 to 1937 in Streit) and Eiwanger's exact years (1977 to 1982, 1976 to 1982), with the note that the reports differ; the hearths and storage bins of the earliest level; the mud foundations and internal hearths of the later houses; Eiwanger's words, as Streit reports him, on farming beginning in the oasis (the dispute with Streit stays, shortened)"
- `[minor] C7` (follows findings 6 and 7): "Streit's argument against the Lodian and Yarmukian (both begin at least 300 years before the Egyptian Pottery Neolithic); Linseele and colleagues' reading of Egypt as a corridor for Near Eastern domesticates; that the Lodian is a Levantine culture and the blades sickle blades"
- `[minor] C15` (C38 names the same loss; C15 did not): "the 95 per cent range of Aha's accession, 3218 to 3035 BC, in the text (it stays in the figure); the 68 per cent label of the model's range for the start of Naqada IIIA in this box (it stays in the section on the phases)"
- `[minor] C29` (both were stated in the box before): "the comparison with Dee's model (its IIB and IIC boundary stays in the section on the phases); that the shell date is older than both and was not opened in its own publication; Brunton's doubt that it was a tomb at all; that Kaiser's stage IIc is the middle of Naqada II; that IIc and IId both fall in the UEE's late Naqada II"
- `[minor] C57` (the source of the gloss was named here before): "the serekhs on Naqada IIIB vessels at Tell el-Farkha; Stevenson as a second source for those of Ka and Narmer at Tell es-Sakan; the assignment of the rest of B10 to B19 to Aha; the note that the module spells the kings' names as the UEE does; that the gloss "palace façade" is the ISAC Museum's, in this section (it stays in the section on Nubia)"

C6 and C7 change only if their findings are applied.

## Hard joins, read as a reader

- Line 8, "It runs from" (finding 9); line 98, "Both sources" (finding 4); line 190, "other sites" (finding 8).
- Line 17: "the Upper K pits" comes without the group it belongs to. It can be read; no fix asked.
- Line 170: the paragraph now opens with the date of the first writing and then says "The safe statement is narrow". Abrupt, but clear.

## Not checked

- No source was opened: no cut changed what a sentence says about a source in a way the old text does not settle.
- EG3's cut version was not in `filed-new/`; its pointers were checked against the version before its cut.
- The modules EG5 and EG7, which EG4 points to, are not in the packet.
- The reference page of the course is not in the repository yet; the EG2 section was read in EG2's packet, so finding 1 is true only once that page is filed.

## What was done with it (row C-EG-LEN, 26 Dec 2026)

Each fix and each corrected `lost` line above was applied by script, none held. `unit.md` is the module before the cut, `out/unit.md` the module with the cut; line numbers are those of the version the checker read. The applied fixes were read again by another fresh agent: `corrections-2026-12-26-LEN-recheck.md`.
