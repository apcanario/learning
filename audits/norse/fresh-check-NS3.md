---
audit: fresh check
unit: NS3 · The timeline spine and how the dates are made
course: norse · Viking and Norse history and mythology
model: claude-opus-5-5
date: 2026-12-13
chat: this session (thin main chat, 13 Dec 2026)
verdict: fix · 3 errors, 11 should-fix, 11 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: NS3 · fix · 3 error, 9 should-fix, 11 minor

Fresh check of NS3, "The timeline spine and how the dates are made". Checker: Opus 5.5 (claude-opus-5-5), a fresh agent that did not see the unit written. Live search was through WebFetch only, because the shell's network was blocked. Two fetches were refused as needing approval and were not retried: Skare 2024 at De Gruyter, and Price and others 2016 through doi.org. Those two are unverifiable until the fetches are allowed. Date: 13 December 2026. No audit errata (no audit report: skipped).

## (1) Coverage
- Period names (Roman Iron Age, Migration, Vendel/Merovingian, Viking Age, Middle Ages) by country: covered. The Middle Ages row is thin: Norway is not given, and the Danish and Swedish starts are the writer's reading of where the museums' spans end. The unit says so.
- 793 and 1066 as English bookends: covered.
- The case for an earlier start (Ribe, Salme) and other ends: covered. Karmøy is added; Iceland runs to 1264.
- Tree-ring dates for Oseberg, Gokstad, Danevirke and Trelleborg: covered. The Jelling monuments are thin: no opened source says that the Jelling dates are tree-ring dates. The unit says so.
- Radiocarbon and its ranges: covered (Borgring, Repton).
- The 993 event and L'Anse aux Meadows 1021: covered.
- Coins and hoards: covered.
- Tephra and the settlement layer: covered.
- Annals written at the time: covered, but short. It leans on NS1.
- Saga chronology with Ari as the best case: covered.
- King lists with the uncertain reigns marked: thin. Harthacnut is unsourced, the Norwegian reigns from Erik Bloodaxe to Earl Hákon are undated, and the Swedish kings before Olaf are undated. The unit says so.
- The course convention: covered.
- Deliverable: present. The table has 38 rows (the text says 36) and a timeline figure. Self-test (10) and Carry forward (3) are present.

## (2) to (6) Findings

[error] [accuracy] The kings of Denmark, Norway and Sweden, Norway table, Harald Greycloak row
Current: "A reign of nine or fourteen years, no calendar dates | Driscoll 2008, note 33, on the sources"
Problem: Driscoll's note 33 gives four lengths, not two. In Ágrip the number can be read as 15 or 12, Snorri gives 15, Theodoricus 12, Noregskonungatal nine and Historia Norvegiae fourteen. "Nine or fourteen" picks two of them and misstates the evidence.
Fix: "A reign of between nine and fifteen years (Ágrip 15 or 12, Snorri 15, Theodoricus 12, Noregskonungatal nine, Historia Norvegiae fourteen), no calendar dates | Driscoll 2008, note 33, reporting the sources"
Basis: Driscoll 2008, note 33, https://vsnr.org/wp-content/uploads/2021/11/Agrip.pdf

[error] [accuracy] What saga chronology is worth: Ari as the best case, second paragraph
Current: "he relied on informants, among them eyewitness accounts of the conversion assembly"
Problem: Sverrir Jakobsson (2017, 79) says that Ari "had access to eyewitness accounts" of the tithe-law assembly of 1096 or 1097. He does not say this of the conversion assembly. The claim is a stretch of the source.
Fix: "he relied on informants, and for the events of his own lifetime, such as the tithe law of 1096 or 1097, on eyewitness accounts"
Basis: Sverrir Jakobsson 2017, 78 to 79, https://journals.lub.lu.se/anf/article/download/27755/24224/73945

[error] [accuracy] Dates from wood, "Without the bark edge: a range, or only 'after'"
Current: "probably around AD 770\", because sapwood was missing"
Problem: The Storhaug ship sample kept its sapwood ("Four of the samples have sapwood preserved – two from the ship and two from the stray finds"). The range comes from the missing outer rings and bark edge, not from missing sapwood. As written, the sentence also contradicts the unit's own rule (no sapwood gives only "after").
Fix: "probably around AD 770\", because the sapwood survived but its outermost rings and the bark edge did not"
Basis: Bonde and Stylegar 2016, 22, https://core.ac.uk/download/386108234.pdf

[should-fix] [attribution] 793 and 1066: the English bookends (pointer to NS1)
Current: "The Chronicle's shared entries run to about 892 and were compiled in the reign of Alfred (module NS1, from O'Brien O'Keeffe)"
Problem: NS1 says that the shared entries run to c. 892 and are "primarily interested in the reign of Alfred". It grades the link to Alfred's court as conjecture. It does not say that they were compiled in his reign, so the pointer is not true to the filed module.
Fix: "The Chronicle's shared entries run to about 892 and centre on the reign of Alfred (module NS1, from O'Brien O'Keeffe)"
Basis: NS1, "The Anglo-Saxon Chronicle" paragraph (filed/NS1)

[should-fix] [attribution] Self-test 2, answer (same pointer)
Current: "The Anglo-Saxon Chronicle, whose shared entries were compiled about 892, about a century later."
Problem: Same as the finding above.
Fix: "The Anglo-Saxon Chronicle, whose shared entries run to about 892, about a century later."
Basis: NS1, as above

[should-fix] [attribution] Later Norwegian histories
Current: "Frans-Arne Hedlund Stylegar, citing Claus Krag, notes that the sagas seem to know more about Harald the further they are from his lifetime (Stylegar 2023, 134) *(consensus, as he reports it)*"
Problem: The observation is Stylegar's own ("sagaforfatterne ser ut til å vite mer og mer om Harald jo lenger bort fra hans levetid vi beveger oss"), on p. 132. Krag (1991, 1993) is cited only on how the saga tradition grew. Under NS1's key, a scholar's own argument is conjecture.
Fix: "Frans-Arne Hedlund Stylegar notes that the sagas seem to know more about Harald the further they are from his lifetime (Stylegar 2023, 132) *(conjecture by the key: his own observation)*"
Basis: Stylegar 2023, https://cdforskning.no/cdf/catalog/view/211/1142/9709

[should-fix] [accuracy] Norway, Stiklestad dispute box
Current: "Theodoricus gives 1029, with a qualifying phrase that Driscoll quotes in Latin; and the sources between them give 1028 and 1030, which Bjarni Einarsson reads 1029 as reconciling"
Problem: Driscoll's note 98 names the sources. The Acta give 1028; Ari and the Anglo-Saxon Chronicle (E) give 1030. The unsure list says that they are not named, but the opened note names them. The reader needs to know that an English annal carries 1030.
Fix: "Theodoricus gives 1029, with a qualifying phrase that Driscoll quotes in Latin; the Acta of Olaf give 1028, and Ari and the Anglo-Saxon Chronicle (E) give 1030, which Bjarni Einarsson reads 1029 as reconciling"
Basis: Driscoll 2008, note 98, https://vsnr.org/wp-content/uploads/2021/11/Agrip.pdf

[should-fix] [accuracy] Anchor-date table, Stiklestad row, and Self-test 10 (same basis)
Current: "| 29 July 1030 | Stiklestad | The traditional date; 1028 and 1029 also given (Driscoll 2008) |"
Fix: "| 29 July 1030 | Stiklestad | The traditional date, also in Ari and the Anglo-Saxon Chronicle E; 1028 (the Acta) and 1029 (Theodoricus) also given (Driscoll 2008, notes 95, 98) |"
Current: "Traditionally 29 July 1030; Theodoricus gives 1029, and the sources give 1028 and 1030, as Driscoll reports."
Fix: "Traditionally 29 July 1030, the year Ari and the Anglo-Saxon Chronicle (E) give; Theodoricus gives 1029 and the Acta 1028, as Driscoll reports."
Basis: Driscoll 2008, notes 95, 98

[should-fix] [label] Sweden table and the paragraph after it
Current: "| 1022 to 1050 | Swedish History Museum | uncertain |" / "| 1050 to 1060 | Swedish History Museum | uncertain |" / "| 1060 to 1066 | Swedish History Museum | uncertain |"
Problem: The museum does not mark these three reigns as uncertain. It marks only later entries that way: "Halsten 1067–1070 and possibly 1079–1081", "Uncertain regent 1070–1079" and "Blot-Sven (possibly fictional)". The unit's own rule 6 makes a museum date with no basis "consensus, basis not given".
Fix (each row): "| 1022 to 1050 | Swedish History Museum; basis not given | consensus |", "| 1050 to 1060 | Swedish History Museum; basis not given | consensus |", "| 1060 to 1066 | Swedish History Museum; basis not given | consensus |"
Current: "and that some of the early reigns in its list are marked uncertain"
Fix: "and that later entries in its list are marked as possible or uncertain (Halsten, an \"uncertain regent\" of 1070 to 1079, Blot-Sven \"possibly fictional\")"
Basis: Swedish History Museum, "When Sweden became Sweden", https://historiska.se/en/explore-history/history-hub/when-sweden-became-sweden/

[should-fix] [deliverable] The anchor-date table, opening line
Current: "Thirty-six dates"
Problem: The table has 38 rows.
Fix: "Thirty-eight dates"
Basis: the unit's table (rows counted)

[should-fix] [style] The convention this course follows, last paragraph
Current: "they need no change to follow it."
Problem: The writer's own notes (Contradiction 2, Needs 1) propose changes to NS1 (870 becomes 869/870) and to NS2's Lindisfarne row. The body contradicts the notes and the convention's own rule 3.
Fix: "two need a change, which the filer makes: NS1's settlement year from Íslendingabók, 870, is written 869/870, and NS2's Lindisfarne row names the Anglo-Saxon Chronicle as the text that gives 8 June."
Basis: unit, convention rule 3; notes.md Contradiction 2, Needs 1; filed NS1 grade-key row; filed NS2 gazetteer row Lindisfarne

[should-fix] [style] The unit's own convention for Ari's years (four places)
Problem: Rule 3 says that a year of Ari's reckoning is written 869/870. The unit writes "Ari's 870" in its own voice.
Current: "agree with Ari's 870 within a decade" / Fix: "agree with Ari's 869/870 within a decade"
Current: "how does it bear on Ari's 870?" / Fix: "how does it bear on Ari's 869/870?"
Current: "it agrees with Ari's 870 within a decade" / Fix: "it agrees with Ari's 869/870 within a decade"
Current: "Ari's 870 is the best case" / Fix: "Ari's 869/870 is the best case"
Basis: unit, "The convention this course follows", rule 3

[should-fix] [attribution] Sources, Aarhus University entry
Current: "Aarhus University, danmarkshistorien.dk. Open online course in Danish history, module 1, \"1. The beginning of the Viking Age.\""
Problem: The page shows no author. Part 14 bars unsigned web pages. The page carries the c. 790 start and the "oldest securely dated attack" claim. The owner decides whether it stands (notes Needs 7), and until then the reader must see that it is unsigned.
Fix: "Aarhus University, danmarkshistorien.dk. Open online course in Danish history, module 1, \"1. The beginning of the Viking Age.\" No author shown on the page; kept pending a decision under Part 14."
Basis: page read, https://danmarkshistorien.dk/en/open-online-course/modules/module-1-the-viking-age-c-790-1050/1-the-beginning-of-the-viking-age

[should-fix] [figure] Figure 1 (range): see section (7)

[minor] [figure] Radiocarbon and its ranges, Repton
Current: "obtained a combined date of 779 to 887"
Problem: Rule 4 says to state the margin where the source gives one.
Fix: "obtained a combined date of 779 to 887 at 95.4 per cent probability"
Basis: Jarman and others 2018, 195, https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/30DFE4A0D5581DEBC8B43096A37985EE/S0003598X1700196Xa.pdf/viking_great_army_in_england_new_dates_from_the_repton_charnel.pdf

[minor] [attribution] 793 and 1066
Current: "in Dorothy Whitelock's translation"
Problem: The Bergen page gives "ed. D. Whitelock" and names no translator.
Fix: "in the translation edited by Dorothy Whitelock"
Basis: https://www.hist.uib.no/grunnfag/kjelder/789_793_the.html

[minor] [attribution] Ari dispute box
Current: "(Allport 2021, 61 to 62, 68, reporting Hermann)"
Problem: Allport's conclusion that Ari used a manuscript with both Abbo's Passio and Hermannus's De miraculis is on p. 69.
Fix: "(Allport 2021, 61 to 62, 69, reporting Hermann)"
Basis: https://core.ac.uk/download/519745391.pdf

[minor] [attribution] Norway table, Olaf Tryggvason row
Current: "Grønlie, \"The Sagas and Conversion History\", 7,"
Problem: The passage ("he follows Ari in connecting the conversion to the date of Óláfr Tryggvason's death") is on p. 8.
Fix: "Grønlie, \"The Sagas and Conversion History\", 8,"
Basis: https://core.ac.uk/download/56749722.pdf

[minor] [attribution] Norway table, Olaf Haraldsson row
Current: "Stylegar 2023, 146"
Problem: The fetch found the 1015 return on p. 141, and Stiklestad is not on the page. This is unverifiable beyond the fetch, as the writer's unsure item 9 also notes.
Fix: "Stylegar 2023, 141"
Basis: https://cdforskning.no/cdf/catalog/view/211/1142/9709

[minor] [attribution] Sources, Stylegar entry
Current: "Cappelen Damm Akademisk/NOASP, 2023, 131–151"
Problem: The chapter page gives 131–147.
Fix: "Cappelen Damm Akademisk/NOASP, 2023, 131–147"
Basis: as above

[minor] [style] The royal works of the tenth century
Current: "\"according to the dendrochronological dates\""
Problem: This is the writer's translation of Danish ("ifølge de dendrokronologiske dateringer"), printed as a quotation with no translator named.
Fix: "\"ifølge de dendrokronologiske dateringer\" (according to the dendrochronological dates; this module's translation)"
Basis: Christensen 2014, 309, https://tidsskrift.dk/kuml/article/download/24470/145851/199088

[minor] [attribution] Reused or repaired timber, Danevirke
Current: "and suggest a date \"a few decades later\""
Problem: The authors write "it was added a few decades later, as it was suggested by H. Andersen".
Fix: "and follow H. Andersen's suggestion of a date \"a few decades later\""
Basis: Tummuscheit and Witte 2018, 72, https://museumodense.dk/wp-content/uploads/2025/11/Hansen-og-Bruus-2018_The-Fortified-Viking-Age.pdf

[minor] [coverage] With the bark edge (lane: NS2 states Gokstad differently, with no flag)
Current: "the Gokstad grave dates to 900 to 905 and the Tune grave to 910 to 920"
Fix: "the Gokstad grave dates to 900 to 905 (module NS2 gives the Museum of Cultural History's broader last decade of the ninth and first decade of the tenth century) and the Tune grave to 910 to 920"
Basis: filed NS2, gazetteer row Gokstad

[minor] [style] Tephra
Current: "a Veidivötn layer"
Fix: "a Veiðivötn layer"
Basis: Schmid and others 2018, 5 (source spelling)

[minor] [attribution] Sources, Bonde and Stylegar entry has no DOI (Part 14: the DOI address for a paper)
Current: "Read at <https://core.ac.uk/download/386108234.pdf>"
Fix: "<https://doi.org/10.1080/21662282.2016.1245885>. Read at <https://core.ac.uk/download/386108234.pdf>"
Basis: the article's own header, as read in the core.ac.uk copy

## Confirmed
- Writer's unsure 1: the Bergen page heads the entry "789 (787)" and has three ships of Northmen and the reeve slain. The 793 entry has "on 8 June". The page cites Whitelock, Eyre and Spottiswoode 1961, 35 to 36. PASS. https://www.hist.uib.no/grunnfag/kjelder/789_793_the.html
- Writer's unsure 2: Christensen 2014 has "980‑815" on p. 309 (a misprint) and "Trelleborg (opført 980‑81)" on p. 322; Kuml 2014, 309–325. PASS.
- Writer's unsure 3: Skare 2024 ("unanimously adopted", "artefacts and style", AD 1 to 400, 550 to 750/800, c. 800 to 1100, the names' national roots). UNVERIFIABLE: the fetch was refused.
- Writer's unsure 4: Sverrir Jakobsson 2017 is in ANF 132, 75–99. The following PASS: "to form a major chronological framework" (78); "actually occurred in 869" in note 3 on p. 78, after Ólafía Einarsdóttir; conversion act of 999 (79); based on Bede, "demonstrated" (83); Leo IX died 1054, two years before Ari's date (79, note 4); final revision "about or after 1134" (77); 930 (78). The eyewitness claim FAILS (finding above).
- Writer's unsure 5: Goeres and North give Sveinn ca. 986–1014; death on 2 or 3 February 1014 at Gainsborough; Haraldr holding Denmark from July 1013; Edmund dead on 30 November; Cnut formally king of Denmark in 1019; death at Shaftesbury on 12 November 1035; "there is little in the field that may be called secure"; no Harthacnut dates. PASS. That these rest "on the Anglo-Saxon Chronicle D and E" was not confirmed: unverifiable.
- Writer's unsure 6: Driscoll gives Ágrip as "written sometime before 1200 but after 1188" (xiii), and the following notes PASS: 3 (Harald's birth too early); 56 (994 or 995); 71 (1012, traditional); 76 (autumn 1015); 95 (29 July 1030); 98 (Theodoricus 1029, Bjarni Einarsson); 109 (Norway 1046); 113 (25 October 1047). Note 33 FAILS (finding above).
- Writer's unsure 7: Søvsø 2018, 84 to 85: "one very substantial phase of the Danevirke to AD 737". PASS.
- Writer's unsure 8: the National Museum of Denmark gives the North Mound chamber "built in 958-59 AD" and the South Mound "constructed around 970", with no method stated. Gorm died "around 958"; Harald reigned "958-987"; Denmark existed "with certainty" from around 960, by the Jelling stone. PASS.
- Writer's unsure 9: Stylegar 2023, p. 140, "mellom 872 og 900" (Opedal 2016; Einarsdóttir 1968). PASS. The Krag point FAILS (finding above).
- Writer's unsure 10: the Aarhus page shows no author; it gives c. 790 to 1050 and calls Lindisfarne in 793 "the oldest securely dated attack". PASS.
- Swedish History Museum, "Late Iron Age": Iron Age 500 BC to AD 1100; Early Iron Age to AD 400; Migration 400 to 550; Vendel 550 to 750; "Archaeologists ... prefer" 750 to 1100; published 10 November 2025. PASS.
- National Museum of Denmark, "The Late Iron Age": 400 to 800, Early Germanic 400 to 550, Late Germanic 550 to 800. PASS.
- Kuitems and others 2022: "the entire Viking Age (ad 793–1066)"; 83 rings from four items, three dated; anomaly in rings −31 to −26; cutting year 1021; "the only secure calendar date for the presence of Europeans"; more than 150 dates, 55 Norse; Extended Data Fig. 4 gives about 13 years and about 3 years; dendrochronology described as pattern matching against reference series. PASS. https://pmc.ncbi.nlm.nih.gov/articles/PMC8770119/
- Miyake, Masuda and Nakamura 2013: "from AD 993 to 994" (as corrected on 7 November 2013); "solar activity is a plausible cause"; Japanese cedar. PASS. https://www.nature.com/articles/ncomms2783
- Bonde and Stylegar 2016: Storhaug felled 758 to 787, probably c. 770, burial probably summer 779; boat after 733; Grønhaug 790 to 795; Oseberg ship c. 820, burial summer 834; Gokstad 900 to 905; Tune 910 to 920; raids "just before AD 800" (29); no sapwood gives a terminus post quem (22). PASS, except the sapwood finding above.
- Bonde and Christensen 1993 abstract: "exact nearly to the year"; earlier dating by "the style of the carved wooden artefacts"; Antiquity 67(256), 575–583. PASS.
- Bencard and Bender Jørgensen 1990 abstract: "from the first years of the 8th century AD"; Antiquity 64(244), 576–583. PASS.
- Tummuscheit and Witte 2018: c. 500 to 1250 (69); five radiocarbon samples in the 5th and 6th centuries, first rampart late 5th century by stratigraphy, c. 740 (Kramer 1984) (71); doubt, second half of the 8th century, "may even be associated with the Danevirke of king Godfred", gateway in the second half of the 10th century (72); Kovirke "less than two decades later", road posts c. 1200 (73). PASS. The volume (Hansen and Bruus, Kulturhistoriske studier i centralitet 3, University Press of Southern Denmark, 2018) PASS.
- Christensen and others 2021: plank "after 966 AD (no sapwood preserved)", which "cannot be proven to be related to the fortress", p. 14; DJA 10, 1–22; 11 authors as listed. PASS.
- Goodchild, Holm and Sindbæk 2017: fortresses "around AD 975–980, in the reign of King Harald Bluetooth" (1027); AAR-21258 1082 ± 25 (elm) and AAR-21259 1091 ± 25 (oak), outermost rings of charred logs in the north gateway, OxCal 4.2.3 and IntCal13, ranges printed as BC (1038 to 1039). PASS. The erratum in Antiquity 95(384), 2021, 1629, correcting to AD, PASS.
- Jarman and others 2018: 873 to 874 "according to the Anglo-Saxon Chronicle", at least 264 people (183); five pennies 872 to 874 (186); δ13C only (189); combined 779 to 887 at 95.4%, and 872 to 874 consistent (195); eight charnel samples. PASS.
- Schmid and others 2018: "precisely dated to AD 877 ± 1" (Grönvold 1995, Zielinski 1997); three sites below; 81 sites and 132 dates; Eldgjá 939; Veiðivötn 938 ± 6; Hekla 1104 (5); 866 to 883 at 68%, consistent with 870 (10); old-wood effect (1). PASS.
- Allport 2021: "870 winters after the birth of Christ" (58); "argues for an origin in a learned, ecclesiastical milieu" (61); Hermann Pálsson's lost-saga view and Allport's reply (61); Einar Ól. Sveinsson (63); Grønlie's composite version (66); Gripla 32, 57–72. PASS.
- Sverrir Jakobsson 2023: Age of the Sturlungs 1220 to 1264 (69); transfer to Hákon and Magnús in 1262, 1263 and 1264 (72); ANF 138, 59–84. PASS.
- English Heritage 1995: "Monday 25 September 1066"; Chronicle manuscripts C, D, E; "Harold, king of Norway, was slain" in the passage from C; Fulford on 20 September 1066. PASS. One caveat: the report's endnote for that passage cites manuscript A.
- Story, English Heritage: signed by Joanna Story; Alcuin "wrote to Higbald, bishop of Lindisfarne". PASS.
- Ashmolean, Cuerdale: "Coins dating to AD901-905 give a terminal date for the hoard (the probable date of burial ...)". PASS.
- Swedish History Museum, Spillings: found on 16 July 1999; youngest coin 870; mostly dirhams. PASS.
- Museum of Gothenburg: first coins "in about the year 995"; "Olof, kung i Sigtuna". PASS.
- Swedish History Museum, "When Sweden became Sweden": Olof 995 to 1022, Anund Jakob 1022 to 1050, Emund 1050 to 1060, Stenkil 1060 to 1066; "written sources are lacking"; "was not king of a united Sweden"; published 10 November 2025, updated 3 June 2026. PASS. The grade issue is a finding above.
- Price and others 2016 (Salme around 750 by ornament types, 1022 and 1033): UNVERIFIABLE (fetch refused). It agrees with filed NS1.
- Pointers to filed modules that are true: NS1 gives Margaryan "about AD 750-1050"; Godfred's rampart of 808 through Gregersen; the Jelling stone dispute (965 against Glørstad); Sveinn Estridsson 1047 to 1074 (Simek 2022); Heimskringla mid-1220s to early 1230s; the five annals with their sides; Cuerdale (NS1) and Spillings (NS2); the sagas two centuries and more after events (NS1, later-texts table). NS1 ("compiled in the reign of Alfred") FAILS (finding above).

## The seven passes (docs/norse-prompts.md §2)
1. References exist and match: all opened entries exist and match, except the Stylegar page range (minor) and the missing Bonde and Stylegar DOI (minor). Skare and Price could not be opened in this check (unverifiable, not failed). No missing reference, so nothing stops the row.
2. Claims against sources: three FAIL (Greycloak, eyewitnesses, Storhaug sapwood) and one stretch (the Krag attribution). The rest PASS as listed. The Norse designations (Ágrip notes, Annals of Ulster U795.3 through NS1, Chronicle years) match the opened editions.
3. Grades: mostly in line with NS1's key. Exceptions: the Swedish museum reigns graded "uncertain" (should-fix) and Stylegar's own observation graded consensus (should-fix). Sagas, Ari and Ágrip never grade as attested for ninth-century events. PASS otherwise.
4. Time and number: dates follow the convention, except "Ari's 870" (should-fix) and Repton's missing probability (minor). Gaps are stated for the Chronicle (about a century), Ari (about 250 years and 120 to 130 years) and Ágrip (about 160 years). No annalist's fleet figure is stated as fact. The anchor-table count is wrong (36 against 38).
5. Names and positions: the dispute boxes have a named side each (Swedish History Museum, Aarhus, Skare, Bonde and Stylegar; Søvsø against Tummuscheit and Witte; Hermann Pálsson against Allport; Theodoricus, the traditional date and Bjarni Einarsson). The Krag view is misattached (should-fix). The Andersen suggestion is credited to Tummuscheit and Witte (minor).
6. Lane, pointers, tone: one pointer to NS1 is untrue (should-fix). Gokstad is stated differently from NS2 with no flag (minor). The closing sentence of the convention contradicts the proposed NS1 and NS2 changes (should-fix). Tone: British spelling, no em dashes, no preamble, no pleasantries. PASS. The faith-and-identity rule does not apply.
7. Closing material and figures: the deliverable is built in full (38 rows, each with what it rests on, a margin and a grade). There are ten Self-test questions; their answers agree with the body, apart from the items fixed above (Self-test 2, 8 and 10). There are three Carry forward ideas. Figure 1 needs a FIX; Figure 2 PASSES.

Part 14, line by line: the lines on sources sourced in place, the source kinds, the log, grades, gaps stated, NS3's convention, number ownership, scholars from opened texts, dispute boxes, scientific sample and method, name forms, pointers, Self-test agreement and links are met, except as listed above. The one source-kind problem is Aarhus (unsigned; should-fix). The Bergen page and the English Heritage report are outside the listed kinds, as notes Needs 7 already flags. As the reader in the preamble would read it, the unit is clear and checkable. The king tables mix the firm/uncertain/tradition marks with NS1 grades in one "Grade" column, which a reader may find confusing. It is not counted as a finding.

## (7) Figures

Figure 1: range, in "The period names and the edges of the age" (after "The case for an earlier start, and other ends"). FIX.
- The labels and numbers trace to the text: Swedish History Museum 750 to 1100; Margaryan 750 to 1050; Aarhus 790 to 1050; Kuitems 793 to 1066; Skare 800 to 1100; Sturlung 1220 to 1264.
- The kind fits (competing estimates: range). The caption names the section and the sources.
- The problem: the row label "Iceland: Sturlung Age ends" describes a span of 1220 to 1264, not an end, and a reader will take it as one more estimate of the Viking Age's end.
Exact replacement JSON:
{"kind": "range", "years": true, "min": 700, "max": 1300, "ticks": [700, 800, 900, 1000, 1100, 1200, 1300], "rows": [{"label": "Swedish History Museum", "low": 750, "high": 1100, "low_src": "Historiska", "high_src": "Historiska", "tone": 1}, {"label": "Margaryan and others (NS1)", "low": 750, "high": 1050, "low_src": "Margaryan", "high_src": "Margaryan", "tone": 2}, {"label": "Aarhus University", "low": 790, "high": 1050, "low_src": "Aarhus", "high_src": "Aarhus", "tone": 3}, {"label": "Kuitems and others", "low": 793, "high": 1066, "low_src": "Kuitems", "high_src": "Kuitems", "tone": 4}, {"label": "Skare", "low": 800, "high": 1100, "low_src": "Skare", "high_src": "Skare", "tone": 5}, {"label": "Iceland: Age of the Sturlungs (not a Viking Age span)", "low": 1220, "high": 1264, "low_src": "S. Jakobsson", "high_src": "S. Jakobsson", "tone": 6}], "caption": "The edges of the Viking Age as each opened source draws them, from the section on the period names (Swedish History Museum, 'Late Iron Age'; Margaryan and others 2020, as module NS1 gives it; Aarhus University, danmarkshistorien.dk, module 1; Kuitems and others 2022; Skare 2024). The last row is not an estimate of the Viking Age: it is the Age of the Sturlungs in Iceland, 1220 to 1264, from Sverrir Jakobsson 2023, 69, which ends with the transfers of power that close this course's spine. Aarhus's 790 and Skare's 800 are 'about'."}

Figure 2: timeline, in "The anchor-date table". PASS.
- Every event traces to the table and text. Spans: Vendel 550 to 750, cut at 700 (in the caption); course span 793 to 1066 (convention rule 8); Sturlung Age 1220 to 1264.
- The kind fits (dated events: timeline). The caption says what the figure shows, names the table and sections, and gives the sources.
- If the Stiklestad row is fixed as above, the event's date string "29 July 1030 (contested)" still holds.
