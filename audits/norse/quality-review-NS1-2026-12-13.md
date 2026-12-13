---
audit: quality review
unit: NS1 · How we know anything: the sources and the evidence key
course: norse · Viking and Norse history and mythology
model: claude-opus-5-5
date: 2026-12-13
chat: this session (thin main chat, 13 Dec 2026)
verdict: fix · 1 error, 3 should-fix, 10 minor
---

The reviewer's final report, verbatim. Saved before any finding was applied. Packet gap: the reviewer's brief.txt held NS2's brief, not NS1's own; NS1's brief items were not checked by it.

Model: claude-opus-5-5.

# NS1 quality review (fresh, seven passes)

Packet note: brief.txt holds the course preamble and module NS2's brief ("Takes: NS1"), not NS1's own Aim/Cover/Deliverable. NS1 is checked against the preamble, Part 1, Part 14 and its own front matter. Its coverage of the NS1-specific brief items could not be checked.

## Findings

[error] [deliverable] The grade key (table, Later tradition row, Test column); Current: "Is the earliest opened written source more than about a generation later, with no source of the period? If a measurement also bears on it, give both grades."; Problem: The test does not restrict "written source" to medieval texts. Every claim carried only by modern scholarship (for example, the Rök stone carved around 800, which the key itself grades consensus with Holmberg 2020 as its earliest written source) passes this test and reaches "Later tradition" before the Consensus test. So the course-wide key and its decision figure give the wrong grade. The same wording is in the Definition cell ("The earliest opened written source is more than about a generation after the thing, and no source of the period says it."), in list item 2 of "The grades" ("The earliest opened written source is more than about a generation later than what it describes, and no source of the period says it.") and in the decision figure (q "Is the earliest written source more than about a generation later?"); Fix: Test cell: "Is the earliest opened medieval written source (a saga, Snorri, an eddic poem as written down, a chronicle or law) more than about a generation later, with no source of the period? Modern scholarship is not such a source. If a measurement also bears on it, give both grades." Definition cell and list item 2: "The earliest opened medieval written source is more than about a generation after the thing, and no source of the period says it; modern scholarship is not such a source." Figure q: "Is the earliest medieval written source more than about a generation later?"; Basis: the unit's own grade key and its Rök example (sections "The grades" and "The grade key"); internal logic, no external source.

[should-fix] [figure] The grade key, decision viz caption; Current: "The first yes gives the grade; where a claim passes two tests (a text and a measurement), both grades are given."; Problem: Contested is tested before Attested, so the key's own Attested example (Jelling, "attested ... (contested: Glørstad 2024)") stops at Contested by "first yes". The caption allows a double grade only for text and measurement; Fix: "The first yes gives the grade; a claim that passes more than one test (a text and a measurement, or a dated witness whose date is disputed) carries every grade it passes."; Basis: the unit's grade key, Attested example, and the rule "A claim on two kinds of evidence carries both grades".

[should-fix] [attribution] The scientific methods and their limits, Radiocarbon; Current: "The limit, as the authors state it: the date says nothing of how long the Norse stayed."; Problem: Kuitems and others do not state this. The nearest text is "It is a matter for future research how the year ad 1021 relates to overall transatlantic activity by the Norse." The limit is the module's inference, attributed to the authors; Fix: "The limit is this module's inference: the date fixes one felling year and says nothing of how long the Norse stayed, and the authors leave its relation to wider Norse activity \"a matter for future research\"."; Basis: Kuitems and others 2022, PMC full text, https://pmc.ncbi.nlm.nih.gov/articles/PMC8770119

[should-fix] [accuracy] The contemporary record, Runic inscriptions; Current: "The stone's signum in the Danish corpus was not confirmed in an opened record for this module."; Problem: The signum can be found and opened. The Rundata record DR 42 is "Jelling 2", Haraldr's stone for Gormr and Þyrvé, which says he "made the Danes Christian". The course brief itself uses DR 42 as its example signum. Part 14 asks for an inscription by its signum; Fix: "Its signum is DR 42 (Rundata record DR 42, rundata.info, read 13 December 2026; to be checked against runer.ku.dk before filing)." Add to Sources: "Rundata. \"DR 42.\" <https://rundata.info/inscription/dr-42/>"; Basis: https://rundata.info/inscription/dr-42/

[minor] [accuracy] The later Norse texts, table, Landnámabók row; Current: "Surviving versions about 350 to 450 years after the settlement of 870 to 930"; Problem: 1270 minus 930 is 340, so the arithmetic is wrong; Fix: "Surviving versions about 340 to 450 years after the settlement of 870 to 930"; Basis: the row's own dates (Sverrir Jakobsson 2023 title, 1270–1320; Schmid and others 2018, AD 870–930).

[minor] [label] The contemporary record, Graves; Current: "*(attested for the excavation date; consensus for the old assumption)*"; Problem: By the key, Attested means a source of the period, within about a generation. An 1878 excavation date reported by Price and others 2019 is not a Viking Age witness; Fix: "*(consensus for the excavation date and the old assumption, as Price and others give them)*"; Basis: unit grade key; Price and others 2019, 181–182, https://doi.org/10.15184/aqy.2018.258

[minor] [label] The contemporary record, Runic inscriptions; Current: "*(consensus for the signum and date)*"; Problem: A signum is a catalogue designation and not a graded claim. In the dispute box the date is the claim graded; Fix: "*(consensus for the date)*"; Basis: unit grade key.

[minor] [label] The outside witnesses, Ibn Fadlan; Current: "*(attested for the embassy, from the account itself)*"; Problem: The account was read only through Montgomery's article (his translation, and the date in his note 71); Fix: "*(attested for the embassy, from the account as Montgomery translates and dates it)*"; Basis: Montgomery 2000, https://lancaster.ac.uk/jais/volume/docs/vol3/v3_1_Montgomery.htm

[minor] [accuracy] The contemporary record, Skaldic verse; Current: "is very often ascribed to named poets\" and tied to the events it celebrates"; Problem: Frog writes "linked to historical situations". "Events it celebrates" stretches what he says; Fix: "is very often ascribed to named poets\" and linked to historical situations"; Basis: Frog 2023, 19, https://ojs.utlib.ee/index.php/smp/article/download/22927/17376/32192

[minor] [style] The making of the field; Current: "participated\" with Nazi organizations"; Problem: American spelling outside the quotation; Fix: "participated\" with Nazi organisations"; Basis: brief, Tone (British spelling).

[minor] [style] The later Norse texts, table, Grágás row; Current: "Staðarhólsbók c. 1270"; Problem: This is the only ð outside a source title. Flag F15 says that under F1 only Haraldr is given in an Old Norse form, until NS2 decides; Fix: "Stadarholsbok c. 1270"; Basis: flags.txt F15.

[minor] [figure] Sources, Wood entry; Current: "*Leeds Medieval Studies* 1 (2021). <https://ims.leeds.ac.uk/article/obituary-peter-hayes-sawyer-25-june-1928-7-july-2018/>"; Problem: The article has a DOI. Part 14 asks for the DOI address for a paper; Fix: "*Leeds Medieval Studies* 1 (2021). <https://doi.org/10.57686/256204/11>"; Basis: https://ims.leeds.ac.uk/article/obituary-peter-hayes-sawyer-25-june-1928-7-july-2018/

[minor] [coverage] Front matter intro and Unsure list item 4; Current: "Also unsure: the volume and pages of Roesdahl 2022 could not be checked against the journal record; "; Problem: The relbib record and the article header confirm RvT 74 (2022), 385–395, so the item is closed; Fix: "" (delete), and close Unsure item 4 with "Roesdahl 2022: RvT 74 (2022), 385–395, confirmed at relbib.de record 1802499261."; Basis: https://relbib.de/Record/1802499261/FulltextSearch

[minor] [style] Unsure list; Current: "# NS1 unsure list"; Problem: This is a second H1 inside the unit, under a ## heading; Fix: "" (delete the line); Basis: AGENT-SPEC form (one # title, ## sections).

## Figures
- Fig 1 (decision, The grade key): FIX. The Later tradition question must name a medieval source (error above), and the caption must allow multiple grades (should-fix above). The other labels trace to the key table.
- Fig 2 (timeline, The grade key): PASS. Every event and date traces to the body: U795.3; Rök around 800; tephra 877 ± 1; 921 to 922; Jelling around 965, contested; 999/1000; 1021; around 1076; 1122 to 1133; shortly after 1208; c. 1220 to 1230; c. 1270; the span 750 to 1050 from Margaryan. The caption names sections and sources, and the kind fits dated events.

## Confirmed
Confirmed: Vindelev reading first in the press on 8 March 2023 (Archaeology, dated 8 March 2023, citing The Guardian, no journal named) and NOWELE 76(1), 60–99 published online 19 June 2023; IK 737 horaz not houaz; IK 738 "rather indicates the latter" (a king). https://benjamins.com/catalog/nowele.00074.ime ; https://archaeology.org/news/2023/03/08/230309-denmark-odin-bracteate/
Confirmed: Cuerdale 1840, Ribble near Preston, about 40 kilos, 7,500 coins, 1,000 ingots, more than 170 recipients, AN1909.519-551, coin origins, Irish bullion, terminal date AD 901–905. https://britisharchaeology.ashmus.ox.ac.uk/highlights/cuerdale-hoard.html
Confirmed: Viksø AMS 1006–857 BC at 95.4%, Vandkilde and others, news dated 10 January 2022, the "Popular culture" quotation. https://cas.au.dk/en/archaeology-and-heritage-studies/news-and-events/news/show/artikel/new-study-about-the-viksoe-helmets
Confirmed: Gjermundbu helmet made between 950 and 975. https://www.khm.uio.no/english/visit-us/viking-ship-museum/viking-age/weapons-and-golden-treasures/weapons/gjermundbu.html
Confirmed: National Museum of Denmark, only one preserved Viking Age helmet (Gjermundbu); no contemporary source mentions horned headgear; Oseberg tapestry shows horned helmets. https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/weapons/helmets/
Confirmed: Caple 2020, Medieval Archaeology 64(1), 31–64; found 1950s; "original 9th–11th-century helmet"; compared with Gjermundbu. https://dro.dur.ac.uk/33082
Confirmed: Uppsala University, over 7000 inscriptions, Runor launched 3 December 2020 on the Swedish National Heritage Board site, materials sentence. https://www.uu.se/en/news/2021/2021-02-02-all-known-runestones-now-documented-digitally
Confirmed: National Museum of Denmark "Runes": definition quotation, developed in the centuries after the birth of Christ, over 900 Danish inscriptions, runer.ku.dk with English translations. https://en.natmus.dk/historical-knowledge/historical-themes/runes/
Confirmed: Salme, 7 and 34 individuals, eight sampled (premolars), around AD 750 by Vendel-period parallels, the three quotations. https://www.cambridge.org/core/product/2104723979CFABF9B89CD36851218E62/core-reader
Confirmed: Roesdahl 2022, RvT 74, 385–395, the three quotations. https://relbib.de/Record/1802499261/FulltextSearch ; https://tidsskrift.dk/rvt/article/download/132112/177479/281322
Confirmed: Sverrir Jakobsson, ANF 138 (2023), 59–84, DOI 10.63420/anf.v138i.27951; twelfth-century earliest version, two lost early-thirteenth-century versions, first decades of royal rule (abstract, paraphrased by the fetch). https://journals.lub.lu.se/anf/en/article/view/27951
Confirmed: Langer 2026, Scandia 1(1), Monograph Series 1, DOI as given; 1755 to 1891; Niels Kayser Nielsen; political, entertainment and nationalist uses. https://periodicos.ufpb.br/index.php/scandia/en/article/view/78078
Confirmed: Holmberg and others, Futhark 9–10 (2018–2019, published January 2020), 7–38, DOI 10.33063/diva-401040; "around 800 CE"; "seems to stand" with Barnes 2007; Theodoric quotation; Ralph 2007 "dead end"; Wessén 1958; 536–47 and 536–50. https://doaj.org/article/a6d392620fa84bd88301e4114bdb749a ; https://archaeology.org/wp-content/uploads/2020/04/FULLTEXT01.pdf
Confirmed: Glørstad 2024, Viking 89(1), DOI 10.5617/viking.12014; Absalon, end of the twelfth century, Valdemar the Great and Knut. https://doaj.org/article/aaf5c1a759184ef1a9980b296e8458cc
Confirmed: Kuitems and others 2022: more than 150 dates, 55 Norse; "entire Viking Age (ad 793–1066)"; three pieces of wood from different trees with waney edge; the "This coincidence" quotation. https://pmc.ncbi.nlm.nih.gov/articles/PMC8770119
Confirmed: Margaryan and others 2020 abstract: about AD 750–1050, 442 genomes, median depth about 1x, gene flow from south and east, the Danish, Swedish and Norwegian destinations. https://ora.ox.ac.uk/objects/uuid:27aa70ef-d184-4c76-a3d9-92431e05b1ac
Confirmed: Schmid and others 2018, QG 48, 64–71: Landnám tephra AD 877 ± 1 in Greenland ice, three sites below, 81 settlement sites above, consistent with the medieval texts' 870. https://www.pure.ed.ac.uk/ws/files/70387886/70387822._Dugmore._.pdf
Confirmed: Bonde and Christensen 1993, Antiquity 67(256), 575–583; "exact nearly to the year"; grave goods formerly dated by style of the carved wood. https://www.cambridge.org/core/journals/antiquity/article/dendrochronological-dating-of-the-viking-age-ship-burials-at-oseberg-gokstad-and-tune-norway/C7210A0D64B4AB02F548A05716EAEE01
Confirmed: Price and others 2019, Antiquity 93(367), 181–198; 1878; "always assumed to be male" p. 181; "two X chromosomes", "in a gendered sense", "No, we cannot" p. 191; "depends on definitions" p. 192. https://core-prod.cambridgecore.org/core/services/aop-cambridge-core/content/view/7CC691F69FAE51DDE905D27E049FADCD/S0003598X18002582a.pdf/viking_warrior_women_reassessing_birka_chamber_grave_bj581.pdf
Confirmed: Simek 2022, RvT 74, 217–230; Adam written in the 1070s and already outdated; borrowing from Thietmar's Lejre, written about 75 years earlier (abstract only). https://tidsskrift.dk/rvt/article/view/132104
Confirmed: Sundqvist (CHS page posted 30 March 2021): hall north of the church found in the late 1980s, 50 m by the 2011 excavations, burned around 800, not Adam's temple; Bruun and Finnur Jónsson 1909, Alkarp 1997 and 2007, Janson satire; the "cannot be ruled out" quotation. https://www-current.chs.harvard.edu/chapter/olof-sundqvist-the-temple-the-tree-and-the-well-a-topos-or-cosmic-symbolism-at-cultic-sites-in-pre-christian-northern-europe
Confirmed: Annals of Ulster U795.3 "The burning of Rechru by the heathens". https://celt.ucc.ie/published/T100001A/text365.html
Confirmed: Frog 2023, SMP 10(1), 7–35: p. 19 named poets; p. 22 the stability, chronology and dispute quotations; Bragi reliably active from AD 850 (Clunies Ross 2017); holders of the earlier view not named. https://ojs.utlib.ee/index.php/smp/article/download/22927/17376/32192
Confirmed: Gammeltoft, Odense, 988, Othenesuuigensem, unnamed Latin text, Odin + wī "sacred object, shrine", dated 20 August 2014. https://names.ku.dk/selectednames/odense/
Confirmed: Palmer 2004, JEH 55(2), 235–256, abstract: Louis the Pious and Ebbo in the 820s, "apostle to the north", waning support, Rimbert's death 888, Harald's conversion "a century later". https://research-repository.st-andrews.ac.uk/handle/10023/1554?show=full
Confirmed: Montgomery 2000: "passably 'ethnographic' observation"; note 25 "could scarcely himself have witnessed"; al-Muqtadir, 921, king of the Bulghārs of the Volga; note 71 309/921–2. https://lancaster.ac.uk/jais/volume/docs/vol3/v3_1_Montgomery.htm
Confirmed: Ármann Jakobsson 2015, SCS 22, 12–25: Weibull 1911 and 1915, the "re-evaluation" quotation p. 14, Rafnsson 1974 and Benediktsson p. 15, "essentially legendary" p. 22, note 1 (twelfth-century start, fourteenth- and fifteenth-century manuscripts, "fairly distant"). https://hcmc.uvic.ca/~scancan/jakobsson_1_22.htm
Confirmed: Wood 2021 on Sawyer 1962: "radically challenged", "traders not raiders", numbers and ships, "no successful full-scale resurrection" quotation. https://ims.leeds.ac.uk/article/obituary-peter-hayes-sawyer-25-june-1928-7-july-2018/
Confirmed (pass 4, arithmetic): 220 and 270 years; Íslendingabók 120 to 130 years; Self-test Q8 "about 250 years" (252 to 263); Kristni saga about 250.
Confirmed (pass 6): no em dashes (en dashes only in page ranges and quoted titles), no emoji, no rune signs; dispute boxes on Viking Age span, Jelling, Rök, Uppsala, Codex Regius, Landnámabók and helmets each have a named source on each side; quotations all under 15 words.
Confirmed (pass 7): deliverable (grade key table + three rules + decision figure) built in full; 10 Self-test questions, each agreeing with the body (Q7 agrees once the Kuitems attribution is fixed as the module's own inference); exactly 3 Carry forward ideas.
Flags: F2 dealt with (the closed books are listed in the intro's Known gaps and carry only what is stated). F15 still open for NS2 (see the Staðarhólsbók finding). F24 still open: the three "Modules NS31 to NS35" pointers cannot be opened until those modules are filed.

## Could not verify
Could not verify: Simek 2022 page-located claims (Adam "in around 1076", died after 1080, IV.26, Sven Estridsson 1047–1074, Thietmar died 1018, Lejre "every ninth year", 99 victims, I.17, the two quotations at 217 and 228–229). The full-text fetch was not approved, and only the abstract was read.
Could not verify: Şan 2020 on Ibn Rusta (death after 913, khāqān, island, Saqāliba, note 30).
Could not verify: Gregersen's report of RFA 804, 808 and 810, and the 200 ships; Scholz 1972 record.
Could not verify: Nelson 1991 and Reuter, the publisher's descriptions (St-Bertin 830–882, Prudentius, Hincmar; Fulda to 900, the "principal narrative source" quotation).
Could not verify: O'Brien O'Keeffe on MS A (six manuscripts, CCCC 173, c. 892, the two quotations).
Could not verify: Foote 2005 ("say about 1125", Konungsbók c. 1250, Staðarhólsbók c. 1270, "variously modernized").
Could not verify: Pettit 2023 (999/1000 note 17; Snorri c. 1220–1230; Codex Regius c. 1270; AM 748 I a 4to; the "centuries earlier", "probably changed" and "wholly editorial" quotations; CC BY-NC 4.0).
Could not verify: Thorvaldsen 2016 ("from around 1275", the "could be as old as the manuscript" quotation).
Could not verify: Grønlie 2006 (Íslendingabók 1122–1133, history to 1118; Kristni saga mid-thirteenth century in Hauksbók 1306–1310).
Could not verify: Janson (Heimskringla mid-1220s to early 1230s, pp. 97, 100, 108); Heslop 2014 "attributed to".
Could not verify: Jensen 2021 (Saxo completed shortly after 1208, Absalon's task).
Could not verify: Link and Hare 2015 summary quotations; Ashby, Coutu and Sindbæk 2015 "from the 780s AD at the latest"; Sindbæk 2022 Ribe quotations ("enticing tenth-century dates", "a concerted foundation by a ruler").
Could not verify: National Museum of Denmark "The Jelling Stone" page text (around 965, the museum's translation); the helmets page's "perhaps for display or cult".
Could not verify: Dumbarton Oaks DAI commentary quotation; Skaldic Project home-page quotation; Sverrir Jakobsson's exact words "purportedly composed in the twelfth century" (only a paraphrase was returned).
Could not verify: Sundqvist volume editors and print year (the CHS page read does not name the editors).

Verdict: NS1 quality review · fix · 1 error, 3 should-fix, 10 minor
