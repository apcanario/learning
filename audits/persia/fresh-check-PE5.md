---
audit: fresh check
unit: PE5 · The Iranians arrive: Indo-Iranians and the Medes
course: persia · Persian history and mythology
model: Opus 5.5
date: 2026-12-14
chat: https://claude.ai/code/session_01KMmgR1NfBaTeFGBymdvVZe
verdict: fix · 3 errors, 17 should-fix, 11 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: PE5 · fix · 3 error, 17 should-fix, 11 minor

Checker: claude-opus-5-5 (Opus 5.5), fresh agent, 14 December 2026. Unit not seen written. Live WebSearch; WebFetch only on URLs returned by a search in this agent. One fetch was refused (Taylor 2019, Oracc Nimrud page): "not checked". The fetch tool gives its own account of a page, so a PASS on a quotation means that the tool gave those words as the page's words.

## Findings

[error] [figure] Herodotus's Median history, range figure (and the sentence after it); Current: "The figure draws only Herodotus's arithmetic as modern scholars adjust it;"; Problem: The rows "Cyaxares" (625 to 585, Stronach 1986) and "Astyages" (584 to 550, Schmitt 1987) are not in the unit's text. The body nowhere gives 585, 584 or a reign date for Astyages. Also, PE3's conversion of the same reigns (700 to 647, 647 to 625, 625 to 585, 585 to 550, after Dandamayev and Medvedskaya 2006) is different and is not flagged; Fix: "Stronach (1986) gives Cyaxares about 625 to 585 BC, and Schmitt (1987, EIr "Astyages") puts Astyages' reign at "probably 584-550" BC; module PE3 gives Dandamayev and Medvedskaya's (2006) conversion of the four reigns, about 700 to 647, 647 to 625, 625 to 585 and 585 to 550 BC [conjecture: reign lengths adjusted, no dated tablet]. The figure draws only Herodotus's arithmetic as modern scholars adjust it;"; Basis: Stronach 1986, https://iranicaonline.org/articles/archeology-ii ("Cyaxares, ca. 625-585 B.C."); Schmitt 1987, https://www.iranicaonline.org/articles/astyages ("probably 584-550 B.C."); filed PE3, "The Medes".

[error] [figure] Ecbatana, Tepe Nush-i Jan and Godin Tepe, and the timeline figure; Current: "its Period II, after a gap of about five centuries, begins near the start of Iron III (Stronach 1986)"; Problem: The timeline span "Iron III in western Iran (Muscarella)", -800 to -600, has no date in the unit's text. The body names Iron III but gives no date for it; Fix: "its Period II, after a gap of about five centuries, begins near the start of Iron III, about 800 BC (Stronach 1986), the period Muscarella (2006) dates from after 800 to about 600 BC"; Basis: Stronach 1986 ("start of Iron III (ca. 800 B.C.)"); Muscarella 2006, https://iranicaonline.org/articles/iron-age (Iron III "from after 800 to about 600 BCE").

[error] [attribution] Chiefs, horses and oaths, Kashtaritu paragraph; Current: "who probably coordinated the uprising [conjecture, by his "probably"]"; Problem: Delaunay does not use "probably". He says it is "quite possible" that Kashtaritu coordinated the forces. The words in quotation marks are not the source's words; Fix: "who may have coordinated the uprising, which Delaunay thinks "quite possible" [conjecture, by his "quite possible"]"; Basis: Delaunay 1987, https://www.iranicaonline.org/?p=6082.

[should-fix] [accuracy] Carry forward, item 3; Current: "and the first dated Iranian action is the Medes' capture of Assur in 614 BC."; Problem: This disagrees with the body. The body dates earlier Median actions: an embassy of 677/676 BC, the rising of the 670s, and Arrapha in 615 BC (Dandamayev and Grantovskii 1987); Fix: "and the first Median campaign that a Babylonian chronicle dates year by year is that of 615 to 614 BC against Arrapha and Assur."; Basis: unit, sections "Chiefs, horses and oaths" and "The fall of Nineveh"; Dandamayev and Grantovskii 1987, https://iranicaonline.org/articles/assyria-i.

[should-fix] [style] Herodotus's Median history, The story; Current: ""The Median tribes are these: the Busae, the Paretaceni, the Struchates, the Arizanti, the Budii, the Magi" (1.101, trans. Godley)"; Problem: The quotation has 17 words. The brief sets a limit of under 15 words. The text agrees with Godley; Fix: "Herodotus names six Median tribes, the Busae, Paretaceni, Struchates, Arizanti, Budii and "the Magi" (1.101, trans. Godley)"; Basis: brief, sourcing standard; Godley at https://cts.perseids.org/read/greekLit/tlg0016/tlg001/perseus-eng2/1.100.1-1.102.2.

[should-fix] [style] Tepe Nush-i Jan; Current: ""the altar was first surrounded by mud-bricks and shale in such a way that no harm could come to it""; Problem: The quotation has 20 words, above the limit of 15. Only "the altar was first surrounded by mud-bricks and shale" could be confirmed in the Cambridge abstract; Fix: ""the altar was first surrounded by mud-bricks and shale", to protect it"; Basis: Stronach 1985, https://www.cambridge.org/core/product/identifier/CBO9781139054935A022/type/BOOK_PART.

[should-fix] [accuracy] Ecbatana; Current: "the Assyrian texts make "no obvious reference to Ecbatana", and may never have gone east of the Alvand (Brown 1997) [consensus]."; Problem: Radner (2013), an opened source cited elsewhere in the unit, identifies Sagbita, "the royal city of Hanaširuka the Mede", plundered under Shamshi-Adad V, with Ecbatana and Hamadan "with reasonable certainty". So the matter is disputed: the consensus grade fails, and the brief requires a dispute box; Fix: "the Assyrian texts make "no obvious reference to Ecbatana", and may never have gone east of the Alvand (Brown 1997); Radner (2013), however, identifies Sagbita, the royal city of Hanaširuka the Mede, with Ecbatana [contested]."; Basis: Radner 2013, https://discovery.ucl.ac.uk/id/eprint/1397066/1/Radner_OHAI%20%282013%29%20Assyria%20%26%20Medes.pdf; Brown 1997, https://www.iranicaonline.org/?p=8693.

[should-fix] [accuracy] Set against the contemporary record, table row Deioces; Current: "no Assyrian text refers to Ecbatana (Brown 1997)"; Problem: This goes further than Brown's "no obvious reference". It also leaves out Radner's identification of Sagbita; Fix: "no obvious Assyrian reference to Ecbatana (Brown 1997), unless Sagbita is Ecbatana (Radner 2013)"; Basis: as above.

[should-fix] [accuracy] Parsua and the Medes in the ninth century BC; Current: "Whether the Parsua of the Zagros has anything to do with the later Persians of Fars is open."; Problem: Filed module PE2 ("Parsa, Persis, Persia, Fars") says, without a flag, that "The people first appear in Assyrian records as the Parsua of 843 BC" [consensus], after de Planhol 2000. PE5 says the link is open but gives no flag or pointer; Fix: "Whether the Parsua of the Zagros has anything to do with the later Persians of Fars is open; module PE2 takes the Parsua of 843 BC as the first appearance of the Persians, after de Planhol (2000), and the entries opened here do not settle it (flag for PE2)."; Basis: filed PE2, line 126; Dandamayev and Grantovskii 1987.

[should-fix] [label] What ancient DNA shows, Narasimhan; Current: "with 523 newly sampled ancient individuals,"; Problem: Part 13 requires a scientific result to state its method. The unit gives the sample but not the method; Fix: "with genome-wide ancient DNA from 523 newly reported individuals (in-solution capture of about 1.2 million SNPs),"; Basis: Narasimhan et al. 2019, https://pmc.ncbi.nlm.nih.gov/articles/6822619 (methods).

[should-fix] [label] What ancient DNA shows, Lazaridis; Current: "with 727 ancient individuals,"; Problem: The method is not stated (Part 13); Fix: "with genome-wide ancient DNA from 727 newly reported individuals, analysed with PCA, ADMIXTURE and qpAdm,"; Basis: Lazaridis et al. 2022, https://pmc.ncbi.nlm.nih.gov/articles/PMC10064553.

[should-fix] [label] Ecbatana, 16th season report; Current: "[consensus for the abstract's claim; read in abstract only]"; Problem: The source is one excavation report with a thermoluminescence result. Under PE1's key, one study is never consensus, because consensus needs a reference work that states the claim in its own voice. A TL result is a laboratory result, and the abstract does not state the sample; Fix: "[scientific, from one report read in abstract only, sample not stated; the abstract adds that the Parthian attribution needs reconsidering]"; Basis: PE1 grade key; abstract at https://magiran.com/paper/1275291/preliminary-report-of-16th-season-of-excavations-at-tepe-hegmataneh-hamedan?lang=en.

[should-fix] [accuracy] Ecbatana, 16th season report; Current: "in a preliminary report whose page gives neither its authors nor its date, uncovered architecture of the historical period in four squares of 400 m²"; Problem: The record names the journal and the year: Iranian Journal of Archaeological Studies 2, no. 2 (2012). The abstract gives "400" with no unit, so "m²" is the unit's own addition; Fix: "in a preliminary report (Iranian Journal of Archaeological Studies 2, no. 2, 2012; no authors shown), uncovered architecture of the historical period in four squares, 400 in all (the abstract gives no unit)"; Basis: magiran record, URL above.

[should-fix] [accuracy] Sources, Modern works, 16th season entry; Current: "Preliminary Report of 16th Season of Excavations at Tepe Hegmataneh; Hamedan. Authors, journal and year not shown on the page (affiliations: Bu-Ali Sina University, University of Tehran, Islamic Azad University, Abhar). Abstract only,"; Problem: The entry does not match the publisher's record. Part 13 requires journal, year and volume; Fix: "Preliminary Report of 16th Season of Excavations at Tepe Hegmataneh; Hamedan. *Iranian Journal of Archaeological Studies* 2, no. 2 (2012), from p. 13; authors not shown on the pages opened (affiliations: Bu-Ali Sina University, University of Tehran, Islamic Azad University, Abhar). Abstract only, https://magiran.com/paper/1275291/preliminary-report-of-16th-season-of-excavations-at-tepe-hegmataneh-hamedan?lang=en and"; Basis: magiran record.

[should-fix] [label] The fall of Nineveh; Current: "It is graded attested here, as the nearest record of the events, with that caveat [attested]."; Problem: PE1's test for attested is that the source was made within 100 years of the event, not that it is the nearest record. The only date the unit gives is the copy's, 550 to 400 BC, which can be more than 100 years after 612 BC. The unit opens no source for the date of composition; Fix: "It is graded attested here on the assumption, unsourced in this module, that the chronicle was composed within a century of the events and the British Museum's tablet is a later copy of it [attested, with that stated assumption]."; Basis: PE1, "The grade key"; British Museum record, https://artsandculture.google.com/asset/cuneiform-tablet-with-part-of-the-babylonian-chronicle-616-609-bc/xAEPSobA2ozDxw ("-550/-400").

[should-fix] [label] The magi, Strabo; Current: "while Strabo (15.3.1) calls them a Persian tribe"; Problem: Part 13 and PE1 require the century and the side of an outside writer, and the gap to the events. None is given for Strabo; Fix: "while Strabo (15.3.1), a Greek of the Roman world who died early in the first century AD, more than five centuries after Darius I (module PE1), calls them a Persian tribe"; Basis: filed PE1, observers table (Brunner 2004).

[should-fix] [accuracy] Set against the contemporary record, table row Astyages; Current: "*Ištumegu* in two inscriptions of Nabonidus, the Abu Habba cylinder and the Nabonidus Chronicle (Schmitt 1987, EIr "Astyages")"; Problem: The Nabonidus Chronicle is a chronicle, not an inscription of Nabonidus. Schmitt cites the two texts for the war with Cyrus; as read, he does not cite them for the name form; Fix: "Astyages, Babylonian *Ištumegu*, at war with Cyrus in the Abu Habba cylinder of Nabonidus and in the Nabonidus Chronicle, and captured about 550/49 BC (Schmitt 1987, EIr "Astyages")"; Basis: Schmitt 1987, https://www.iranicaonline.org/articles/astyages.

[should-fix] [figure] Chiefs, horses and oaths, Shamshi-Adad V; Current: "(823 to 811 BC in Radner's dating)"; Problem: PE3 convention rule 3 says that every regnal date names the system it rests on; Fix: "(823 to 811 BC in Radner's dating; the chapter does not name the system behind it)"; Basis: filed PE3, "The convention this course follows", rule 3.

[should-fix] [figure] Chiefs, horses and oaths, Esarhaddon; Current: "(680 to 669 BC in Delaunay's dating)"; Problem: The same rule: no system is named; Fix: "(680 to 669 BC in Delaunay's dating; the entry does not name the system behind it)"; Basis: PE3 rule 3; Delaunay 1987.

[should-fix] [label] Parsua and the Medes, dispute box; Current: "The gap of two years reflects how each counts"; Problem: This is the module's own inference. No opened source gives it, and it is stated as fact without a grade (the writer's unsure list, item 8, says so); Fix: "The gap of two years probably reflects how each counts"; Basis: unsure.md item 8; PE1 key (conjecture).

[minor] [accuracy] Table row Scythians; Current: "Conflicts with the Assyrian sources (Diakonoff 1993)"; Problem: Diakonoff says that the 28 years contradict the "oriental" sources, not specifically the Assyrian ones; Fix: "Conflicts with the oriental (Near Eastern) sources (Diakonoff 1993)"; Basis: Diakonoff 1993, https://www.iranicaonline.org/?p=7844.

[minor] [attribution] From a language family, dispute box; Current: "He favours the north-western road for the Persians, from the Assyrian records, and reports"; Problem: Schmitt presents the Parsuaš evidence as "the main argument for a northwestern invasion route". As read, he does not state a preference of his own; Fix: "He reports the Assyrian evidence for Parsuaš as "the main argument" for the north-western road, and reports"; Basis: Schmitt 1987, https://www.iranicaonline.org/?p=5955.

[minor] [accuracy] Tepe Nush-i Jan; Current: "The central temple stood as a tower more than 30 m above the plain"; Problem: The 30 m in Stronach is the height of the rock outcrop above the plain, not the height of the building; Fix: "The central temple stood on a rock outcrop more than 30 m above the plain"; Basis: Stronach 1986, https://iranicaonline.org/articles/archeology-ii.

[minor] [accuracy] Sources, Stronach 1986; Current: "(the author's name is not printed on the page as read; attributed from the entry's volume record)"; Problem: The page as fetched on 14 December 2026 names D. Stronach; Fix: "(author D. Stronach, as the page names him)"; Basis: https://iranicaonline.org/articles/archeology-ii.

[minor] [style] The story, pointer; Current: "is module PE3's ("Before the tablets: the Medes")"; Problem: In PE3 the section is "Before the tablets: Elam and the Medes", with the subsection "The Medes"; Fix: "is module PE3's ("Before the tablets: Elam and the Medes", subsection "The Medes")"; Basis: filed PE3, headings.

[minor] [style] Parsua and the Medes, dispute box; Current: "module PE3's anchor row stands as one of its ends (see notes)."; Problem: The reader does not see the notes; Fix: "module PE3's anchor row stands as one of its ends, flagged for PE3."; Basis: reader in the brief's preamble.

[minor] [coverage] Sources, Herodotus as cited; Current: "Herodotus 1.95.2, 1.98, 1.100.2 and 1.178: 1.95.2 and 1.178 as cited by Zournatzi 2013, 1.98 as quoted by Brown 1997, 1.100.2 as quoted by Schmitt 1994."; Problem: The body quotes Herodotus 7.152 ("what is said"), through Greek module 0.1, but Sources does not list it; Fix: "Herodotus 1.95.2, 1.98, 1.100.2, 1.178 and 7.152: 1.95.2 and 1.178 as cited by Zournatzi 2013, 1.98 as quoted by Brown 1997, 1.100.2 as quoted by Schmitt 1994, 7.152 as cited by Greek module 0.1."; Basis: Part 1, "the unit leaves its sources".

[minor] [accuracy] Sources, Brown 1997; Current: "Brown, S. C. "Ecbatana." *Encyclopaedia Iranica*; 15 Dec 1997."; Problem: The volume, pages and update date are missing. Filed PE2 and the entry page give VIII/1, 80–84, updated 8 Jan 2014; Fix: "Brown, S. C. "Ecbatana." *Encyclopaedia Iranica* VIII/1, 80–84; 15 Dec 1997, updated 8 Jan 2014."; Basis: https://www.iranicaonline.org/?p=8693.

[minor] [figure] Timeline caption; Current: "Schmitt 1987 (550 BC)"; Problem: The unit has two Schmitt 1987 entries, so this is ambiguous. With the Astyages table fix applied, the body gives 550/49; Fix: "Schmitt 1987, "Astyages" (about 550/49 BC)"; Basis: Schmitt 1987 "Astyages".

[minor] [label] What ancient DNA shows; Current: "A language can spread with few people; genes date movements of people, not of words."; Problem: This is an interpretive claim with no grade and no source; Fix: "A language can spread with few people; genes date movements of people, not of words [conjecture: this course's reasoning]."; Basis: PE1 key.

[minor] [label] Parsua, 820 BC; Current: "That is the earliest roll-call in which Iranian speakers can be counted, and they are a minority."; Problem: This interpretation has no grade; Fix: "That is the earliest roll-call in which Iranian speakers can be counted, and they are a minority [conjecture: this course's reading of Dandamayev and Grantovskii 1987]."; Basis: PE1 key.

Every Current string above was checked by script and occurs exactly once in unit.md.

## (7) Figures

1. Timeline, section "Chiefs, horses and oaths" (it covers three sections). Kind fits the data (dated events). Every event except the Iron III span traces to the text: 843, 835 range, 820, 744, 737, 715, 673, 672, about 656, 614, August 612, 610, 550 (550 only after the Astyages fix). The span -800 to -600 is not in the text: FIX, by the body replacement in error 2. Caption: FIX, "Schmitt 1987 (550 BC)" (minor above). Verdict: FIX.
2. Range, section "Herodotus's Median history against the record". Kind fits (competing estimates, with the two Phraortes rows). The Deioces row (727 to 675) and the two Phraortes rows (675 to 653 and 678 to 625) trace to the text. The Cyaxares row (625 to 585) and the Astyages row (584 to 550) do not: FIX, by the body replacement in error 1. Caption: PASS. Verdict: FIX.

## The seven passes

(1) References exist and match. PASS: Brown 1997 (VIII/1 80–84; the volume is missing in the unit), Calmeyer 1986, Dandamayev 2000, Dandamayev and Grantovskii 1987 (II/8 806–815, updated 23 Dec 2016), Delaunay 1987 (II/8 803–805), Diakonoff 1993 (VI/5 478–479), Frye 2004 (XIII/3 321–326), Kuhrt 2009, Levine 1989 (IV/3 308), Medvedskaya 2004, Muhly 2004 (BMCR 2004.11.11), Muscarella 2006 (XIII/6 605–609), Narasimhan 2019 (Science 365(6457) eaat7487), Lazaridis 2022 (PMC10064553), Rollinger 2003b (XII/3 255–257), Schmitt 1987 "Astyages" (II/8 873–874), Schmitt 1994 (VII/3 226–227), Stronach 1985 (CHI 2, 832–837, DOI 10.1017/CHOL9780521200912.020), Stronach 1986, Zournatzi 2013 (DOI 10.2143/IA.48.0.2184701; the author's copy runs from p. 222, the unit says 221: unverifiable against the publisher), Zournatzi 2021 (870–874), Oracc Q004619 (Grayson 1996, Novotny 2016, Morello 2016), BM 1896,0409.6. FAIL: the 16th-season report (finding above). Unverifiable: the Brill DOIs for Brown and Schmitt "Aryans"; Taylor 2019 (fetch refused); Medvedskaya and Dandamaev 2017; the Glassner ISBN; the Radner volume title.

(2) Claims against sources. Opened and PASS: Oracc year 24; D&G 1987 (843 "near Urmia", Sanandaj, 834 Amadaya, 820 "at least ten", 744, horses, 677/676, Kaštariti and his allies, 615/614, August 612); Radner 2013 (all items); Schmitt "Aryans"; Muscarella; Calmeyer; Frye; Narasimhan (523, BMAC, plateau); Lazaridis (727, Hasanlu "no trace of Eastern hunter-gatherer ancestry", R-M12149, Indo-Iranian through the steppe, Indo-Anatolian homeland); Glassner chronicle 22, years 12 and 14 (page numbers unverifiable: the tool put year 14 at pp. 221 to 222, the unit says 220 to 221); BM record; Godley 1.95, 1.101 to 1.107 ("Nineveh" is in the Perseus text); Brown; Schmitt 1994; Medvedskaya 2004; Diakonoff; Levine; Kuhrt; Muhly; Rollinger; Dandamayev 2000; Zournatzi 2013 and 2021; Stronach 1985 and 1986. FAIL: Delaunay on "probably"; Stronach on the 30 m reading; Schmitt "Astyages" (partly, the table row). Iranian texts: DB 2.76 for *Hamgmatāna* PASS through Brown. DB for Gaumata and the PF tablets (Ukpiš, no PF number) are cited only "as reported" through Dandamayev 2000, which the unit's Sources says.

(3) Grades against PE1's key. Herodotus is graded later tradition throughout, with the gap and side stated. Strabo has no side or century (finding above). No Shahnameh or Pahlavi material appears. No announcement is graded above announced. The genetic results are scientific and the inferences from genes to languages are conjecture: PASS. The single TL report is graded consensus (finding above). The chronicle copy is graded attested without the key's test (finding above).

(4) Time and number. Dates 612 and 614 and the 836–834 range follow PE3. Shamshi-Adad V and Esarhaddon name no system (findings above). The Median kings are given as ranges with disputes: PASS. Source-event gaps are stated for Herodotus and the BM copy, not for Strabo. Every number has its owner: PASS. No Greek army figures appear.

(5) Names and positions. Every view comes from the scholar's opened text or from a named reporter: PASS. There are nine dispute boxes, each with a named side. One undisclosed disagreement was found (Radner's Sagbita = Ecbatana against Brown). The claim under examination (Aryans native to the plateau) is not left as fact: PASS.

(6) Lane, pointers, tone. Nothing is retold from PE1 to PE4. One conflict with a filed module is unflagged (PE2 on Parsua); the PE3 conflict on 834 BC is flagged in the notes. The PE3 section name is wrong (minor). Greek module 0.1 is unverifiable. Pointers to modules not yet filed (PE6, PE7, PE10, PE13, PE41, PE52) follow the syllabus. No em dashes; British spelling; no emoji. Faith and identity (the Aryan claim, the magi): PASS.

(7) Closing material and figures. The Self-test and Carry forward are present in full. All ten Self-test answers agree with the body. There are exactly three Carry forward ideas; item 3 contradicts the body (finding above). Figures: both FIX.

## Part 13, line by line

PASS on: sourced where made (two ungraded interpretations are minors), source types (the unsigned Godin Tepe entry was rightly not cited), no banned source, no nineteenth-century translation, source log complete, numbers owned, scholars from opened texts or reporters, popular claim named and not mocked, faith and identity, PE2 transcription, Self-test agreement, links.
FAIL on: one Sources entry against the publisher's record (16th season; Brown is a minor); two quotations of 15 words or more; gap and side for Strabo; the PE3 system rule twice; one disagreement without a dispute box (Sagbita); a scientific result without its method twice; one pointer section name.
Partial: Iranian texts by designation (DB and the PF tablets only "as reported", with no PF number); published criticism of the DNA studies (the unit says it opened none, which is acceptable but thin).

## As the reader would read it

The text is clear and in order, and each section says what kind of evidence it rests on. "(see notes)" points to a file the reader does not have. Until errors 1 and 2 are fixed, the figures show dates the reader cannot find in the text.

## Length

The guide is 2,500 to 5,000 words, and the brief says to write what the topic needs. The body before the Self-test is about 6,900 words, including the figure JSON; the text to Sources is about 7,800. All nine brief items are covered and no padding was found. No cut is required; note the length in the intro, as PE4 does.

## Could-not-verify list

- Taylor 2019 (fetch refused): the copy counts, Kalhu and Assur fragments, Tell Tayinat, "Media, Ellipi and Zamua", the dates (12 Ayyar, the 16th and 18th), the question of the smashed tablets.
- Medvedskaya and Dandamaev 2017 (Russian, not opened): all the claims that rest on it.
- Greek module 0.1 and its use of Herodotus 7.152.
- Narasimhan 2019, the exact words "between about 2000 and 1000 BCE" (the tool paraphrased).
- Muscarella 2006, "a migration of Indo-European speakers, predecessors of the Medes and Persians" (not in the tool's account).
- D&G 1987: the revolt "in the same year or the next", and "Harran was taken in 610" (the entry as read says the revolt came after the treaties, and that in November 610 the Umman-manda marched on Harran).
- Glassner 2004, the page numbers for year 14.
- The Brill DOIs for Brown and Schmitt "Aryans"; the Zournatzi 2013 start page.
- The Radner 2013 volume title.
- DB, the PF tablets, the Abu Habba cylinder and the Nabonidus Chronicle: not opened in any edition by the writer or the checker.

## Confirmed (sample)

- Oracc Q004619: year 24, the 27 kings of Parsua, Media (Amadāyu).
- D&G 1987: 843, 834, 820 "at least ten".
- 836 (Schmitt 1987, Calmeyer 1986); 835 (Stronach 1986).
- Radner 2013: all the "Chiefs" items and Godin 120 by 50 m.
- Delaunay 1987: 675 lines, "tutors and protectors".
- Schmitt 1994: "only hypothetical", 727 to 675.
- Diakonoff 1993: *Uvaxštra*, "a rich oriental empire".
- Glassner 2004: the year 12 and year 14 quotations.
- BM record: -550/-400.
- Godley: the Herodotus quotations.
- Kuhrt 2009: "broadly accepted by a majority of scholars".
- Muhly 2004: the contributors' positions.
- Rollinger 2003b: "Herodotean conception".
- Dandamayev 2000: the views on the magi.
- Stronach 1985 and 1986: the dimensions.
- Zournatzi 2013 and 2021: the quotations.
- Narasimhan 2019 and Lazaridis 2022: the samples and the Hasanlu result.

No rewrite verdict is open.
