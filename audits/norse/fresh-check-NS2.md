---
audit: fresh check
unit: NS2 · The lands, the sea, the peoples and the names
course: norse · Viking and Norse history and mythology
model: claude-opus-5-5
date: 2026-12-13
chat: this session (thin main chat, 13 Dec 2026)
verdict: fix · 2 errors, 11 should-fix, 13 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: NS2 · fix · 2 error, 11 should-fix, 12 minor

# Fresh check: NS2, The lands, the sea, the peoples and the names

Checker: Opus 5.5 (claude-opus-5-5), with live search, 13 December 2026. Packet: /tmp/ns2/chk/. There is no audit errata (skipped, as the prompt says). The sourcing part is Part 14. Some fetches were refused because the approval prompt could not be shown: DOI addresses at doi.org, nva.sikt.no and Crossref. Those items are marked unverifiable below.

## Findings

[error] [figure] The sea as road, the land as barrier, and the farm; Current: "Mostadmarka stone made up about 47 per cent of the whetstones in one of those excavations and 64 per cent in the other, and about 75 per cent in the phase of 790 to 800 (Baug and others 2018) *(scientific; their percentages)*."; Problem: The 47 and 64 per cent figures count Eidsborg and Mostadmarka stones together, not Mostadmarka alone. The paper says "Nearly half of the whetstones dated to 710–850 (47%) are assumed to have an origin in Eidsborg or Mostadmarka" and "64% of the total number of whetstones from ASR 9 is assumed to originate in Eidsborg or Mostadmarka". The 75 per cent is the Mostadmarka peak in ASR 9; Fix: "Stone from Eidsborg or Mostadmarka made up about 47 per cent of the whetstones dated 710 to 850 in one of those excavations and 64 per cent in the other, and the share of Mostadmarka stone in the second rose to a peak of 75 per cent in the phase of 790 to 800 (Baug and others 2018) *(scientific; their percentages)*."; Basis: Baug, Skre, Heldal and Jansen 2018, https://link.springer.com/article/10.1007%2Fs11457-018-9221-3

[error] [attribution] The words: Northmen, Danes and pagans; Current: "(Story, English Heritage, "The Viking Raid on Lindisfarne", her translation of later Anglo-Saxon writers; the translator is not otherwise named) *(attested for the words; the annal is later than the raid, as Story says)*"; Problem: Story's page does not name the text it quotes, does not give its date and credits no translator. It does not say that "the annal is later than the raid". Its only "later Anglo-Saxon writers" sentence is about the omens before the raid. The claim is attributed to Story but Story does not make it, and the grade depends on that claim. NS1, "The Anglo-Saxon Chronicle", puts the Chronicle's shared entries at c. 892. If this text is the Chronicle, the attested grade would need a stated case under NS1's key; Fix: "(Story, English Heritage, "The Viking Raid on Lindisfarne"; the page names neither the text quoted nor its translator) *(attested for the words as Story quotes them; the page does not say when they were written, so their distance from the raid is not stated here)*"; Basis: https://www.english-heritage.org.uk/visit/places/lindisfarne-priory/history/viking-raid ; NS1, section "The outside witnesses".

[should-fix] [accuracy] The words: Viking: two words and an activity (dispute box); Current: "Eldar Heide rejects the derivations from *vík*, "bay" (no sign in the sources of any link with a place, he writes: "no indication whatsoever"), from the region Vík or Viken on the Skagerrak (a name too late, and formally difficult)"; Problem: "no indication whatsoever" belongs to Heide's argument against Viken: "the sources give no indication whatsoever that the Vikings were associated with the Norwegian Skagerrak coast" (p. 43). Against "bay", he argues that the Vikings "could hardly be more connected to bays than other seafarers were" (p. 42); Fix: "Eldar Heide rejects the derivations from *vík*, "bay" (the Vikings, he writes, were no more tied to bays than other seafarers), from the region Vík or Viken on the Skagerrak (the sources give "no indication whatsoever" of a link with that coast; a name too late, and formally difficult)"; Basis: Heide 2005, 42 to 43, https://journals.lub.lu.se/anf/article/download/11732/10412

[should-fix] [attribution] The English name forms and the rule for them (opening paragraph and dispute box); Current: "but "Odin" in his English prose, and gives "Heimdall" in a table (Simek 2010, 10 to 12, 15)" and "Simek writes Old Norse forms for most of the Vanir but the English Odin in running prose (Simek 2010, 15)"; Problem: On p. 15 Simek writes "Óðinn". "Odin" is on p. 13. He uses both forms, so the page citations are wrong and the contrast is overstated; Fix: "writes both "Odin" (13) and Óðinn (15) in his English prose, and gives "Heimdall" in a table (Simek 2010, 10 to 13, 15)" and "Simek writes Old Norse forms for most of the Vanir but uses both Óðinn and the English Odin in running prose (Simek 2010, 13, 15)"; Basis: Simek 2010, https://maailmakeeled.ut.ee/sites/default/files/2023-10/rmn_newsletter_december_2010.pdf

[should-fix] [accuracy] Three countries by nature, Denmark; Current: "Denmark is the flattest and most farmed of the three."; Problem: Unsourced. The National Museum page that follows says nothing about relief or about comparison with Norway and Sweden; Fix: delete the sentence; Basis: https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/the-people/viking-homes

[should-fix] [accuracy] Three countries by nature, Norway; Current: "*(consensus)*: the great ship graves stand at the head of the same coast."; Problem: The writer adds this gloss and no source supports it. The museum places Gokstad "on the western side of the Oslo Fjord", which is not its head; Fix: "*(consensus)*."; Basis: https://www.khm.uio.no/english/research/projects/gokstad/

[should-fix] [deliverable] Self-test, answer 2; Current: "reached Ribe in layers of c. 705 to 850, by petrology and XRF on 446 stones;"; Problem: 446 stones were studied, but thin sections were made from 11 and XRF covered 14 samples. These were compared with 60 reference samples from 11 quarries. The answer also says "layers" where the body says "excavations"; Fix: "reached Ribe in excavations dated c. 705 to 850; of the 446 stones studied, a sample went through thin sections and XRF and was compared with 11 quarries;"; Basis: Baug and others 2018, as above.

[should-fix] [figure] Gazetteer, Lindisfarne row; Current: "Monastery raided on 8 June 793 (Story, English Heritage)"; Problem: Part 14 asks that every date say what it rests on. Story's page gives the day but not the text it comes from; Fix: "Monastery raided in 793, on 8 June as Story gives the day; her page does not name the text the date rests on (Story, English Heritage)"; Basis: Story page, as above; Part 14, "Every date ... says what it rests on".

[should-fix] [label] Gazetteer and table of name forms, intro; Current: "Every entry in the third column is sourced where the module states it; a date is given with what it rests on, pending module NS3's convention."; Problem: Several rows carry claims that appear only in the gazetteer and have no grade: Gokstad and Oseberg dates, Birka's burials, Repton, Iceland, L'Anse aux Meadows, Staraya Ladoga and Bulghar. Part 14 requires a grade for every claim; Fix: append "Each entry keeps the grade its source has in the body. Entries found only here are graded as follows: museum and excavation pages, consensus (Gokstad's mound, Oseberg's excavation, Birka, Hedeby, Bulghar as Montgomery's note gives it); tree-ring, radiocarbon, tephra and isotope results, scientific, one study each (Gokstad and Oseberg, Repton's charnel, the Landnám tephra, L'Anse aux Meadows, Staraya Ladoga from its publisher's summary only, Salme); the Jelling date, contested; the Repton winter, attested in the Anglo-Saxon Chronicle as Jarman and others report it."; Basis: Part 14, grades line; NS1, "The grade key".

[should-fix] [coverage] The neighbours; the words; Current: "The Saxons, between the Danes and the Franks, appear in this module only as a name" / "The peoples he names along the way were not read in an opened translation for this module" / "no opened source for this module gives the Old Norse word or its etymology"; Problem: The brief names Saxons, Slavs and Balts as neighbours, and also asks for "Danes as the English and Franks used it" and for Varangians. Saxons, Slavs and Balts are missing, the Frankish *Dani* and *Nordmanni* are missing (only *pagani* is sourced), and Varangians are thin. The gaps are declared honestly (notes 4 to 6); Fix: no text change if Pedro accepts the declared gaps. Otherwise, before filing, open Wulfstan in a modern translation and a Frankish annal in translation and add one sourced sentence each. Slocum's lesson 4 does not hold Wulfstan's text (checked); Basis: brief.txt; https://lrc.la.utexas.edu/eieol/engol/40

[should-fix] [accuracy] Table of name forms, Norway row; Current: "| Norway | *Nordvegr* | the coastal route, as Baug and others name it | Baug and others 2018 (Norðvegr) |"; Problem: Under "This course writes" the row puts Norway next to Nordvegr, which states that Norway's name comes from Norðvegr. No opened source here says so: Baug and others use Norðvegr for the sailing route; Fix: "| the coastal route along Norway | *Nordvegr* | sailing route, as Baug and others name it | Baug and others 2018 (Norðvegr) |"; Basis: Baug and others 2018: "the coastal sailing route, the Norðvegr".

[should-fix] [figure] The English name forms, decision figure; see (7), figure 3.

[should-fix] [figure] Gazetteer timeline; see (7), figure 4.

[minor] [attribution] Sources, Baug and others; Current: "*Journal of Maritime Archaeology* (online December 2018)."; Problem: The issue and pages are on record: issue 1, pp. 43–80 (OUCI record; the volume is not shown there, and it is probably 14, 2019, still to confirm at Crossref); Fix: "*Journal of Maritime Archaeology*, issue 1, 43–80 (online December 2018; volume to confirm)."; Basis: https://ouci.dntb.gov.ua/works/40YpAm3l

[minor] [attribution] Sources, Cooijmans; Current: "*Northern Studies* 47 (year not read)."; Problem: The year and pages are found: 2015, pp. 32–46 (this answers unsure item 2); Fix: "*Northern Studies* 47 (2015), 32–46."; Basis: https://www.liverpool.ac.uk/people/christian-cooijmans/research-outputs

[minor] [attribution] Sources, Coupland; Current: "The Rod of God's Wrath or the People of God's Wrath?"; Problem: The publisher's page prints "People of God' Wrath ?" (unsure item 7). Part 14 asks Sources to match the publisher's record; Fix: "The Rod of God's Wrath or the People of God' Wrath? [sic, as printed]"; Basis: Cambridge Core page for Coupland 1991 (address in the source log).

[minor] [accuracy] Gazetteer, Salme row; Current: "around 750 by their swords' ornament"; Problem: Price and others date the objects by "ornament types" in general; the sword hilts are only parallels; Fix: "around 750 by the ornament types of their objects"; Basis: Price and others 2016, https://www.cambridge.org/core/product/2104723979CFABF9B89CD36851218E62/core-reader

[minor] [figure] Gazetteer, Dublin row; Current: "in 851 (Annals of Ulster U851.3)"; Problem: CELT shows "Year U851" with the note "AD 850" (unsure item 3 confirmed). The body states this, but the row does not; Fix: "in the annal for 851 (Annals of Ulster U851.3; CELT's page notes AD 850)"; Basis: https://celt.ucc.ie/published/T100001A/text421.html

[minor] [accuracy] The languages; Current: "in a phrase it marks as a simplification,"; Problem: The page does not call the phrase a simplification. It adds "But this is not the whole story"; Fix: "in a phrase it at once qualifies ("But this is not the whole story"),"; Basis: https://lrc.la.utexas.edu/eieol/norol

[minor] [accuracy] Three countries by nature, Norway, and Self-test answer 1; Current: "written down at Alfred's court"; Problem: Slocum's introduction says only that the account was included in King Alfred's translation of Orosius, "composed or copied from an unknown source"; Fix: "inserted into King Alfred's Old English Orosius" (in both places); Basis: https://lrc.la.utexas.edu/eieol/engol/40

[minor] [style] The languages; Current: "*uþin*" and figure 2 "Younger futhark"; Problem: The module's rule 6 puts a runic form in bold transliteration, and the body writes "fuþark"; Fix: "**uþin**"; figure 2 label "Younger fuþark"; Basis: the module's rules 5 and 6.

[minor] [accuracy] Northmen, Danes and pagans; Current: "and Denmark, on one stone, from the inside."; Problem: The larger stone names Denmark too: the National Museum says "Denmark is named in the inscription"; Fix: "and Denmark, on the Jelling stones, from the inside."; Basis: https://en.natmus.dk/historical-knowledge/denmark/prehistoric-period-until-1050-ad/the-viking-age/the-monuments-at-jelling/the-jelling-stone

[minor] [figure] Birka and the ring fortresses; Current: "founded c. 750" / "built around 975 to 980 under Harald"; Problem: The module does not say what either date rests on (Part 14). Goodchild and others' date comes from the earlier fortress studies; Fix: "founded c. 750 (Price and others' date)" / "built around 975 to 980 under Harald, on the date Goodchild, Holm and Sindbæk give"; Basis: Price and others 2019 core reader; Goodchild and others 2017 core reader (addresses in the source log).

[minor] [accuracy] Gazetteer, Truso row; Current: "| Poland |"; Problem: The opened page gives only "the Vistula Delta" (unsure item 10); Fix: "| Poland (Vistula delta; country not named in the opened source) |"; Basis: Englert and Trakadas announcement.

[minor] [deliverable] Carry forward 1; Current: "goods from Arctic Norway were moving south by it a century before the first recorded raid."; Problem: The whetstones come from Telemark and Trøndelag. The Arctic trade is Baug and others' argument; Fix: "goods from Norway were moving south by it, Baug and her co-authors argue, the better part of a century before Lindisfarne."; Basis: Baug and others 2018.

[minor] [attribution] Sources, Wang; Current: "*Nordlit* 46 (2020), 246–262."; Problem: The running heads suggest 245–262, but this is unverifiable in the opened copy; Fix: confirm at Crossref before filing; Basis: https://septentrio.uit.no/index.php/nordlit/article/download/5480/5311/19772

## Confirmed

- Spillings: 16 July 1999, Othem, about 76 kg of silver and bronze, over 5,000 and over 9,000 coins, youngest coin AD 870, "typically uncovers one hoard per year": PASS (Swedish History Museum page).
- Eketorp phases 300–400 and 400–650, all Öland forts abandoned around 650, reoccupied around 1170; Expedition 49(1), March 2007: PASS (Penn Museum).
- Gokstad: Kongshaugen, "a few kilometers north" of Sandefjord, 23 m ship, tree-ring date; Oseberg "from 1903 on": PASS (Museum of Cultural History).
- Viking homes: nearly all parts of Denmark, small proportion in towns, 6–7 farms, open area or common street, burials 300–600 m away: PASS (National Museum of Denmark).
- Hedeby: narrow passage quote, trade from the 8th to the 11th century, joined to the Danewerk in the 10th century: PASS (Wikinger Museum Haithabu).
- Story: 8 June 793 and the "heathen men" quotation: PASS for the words. The attribution fails (see the error above).
- Annals of Ulster U851.3, the dark heathens and the fair-haired foreigners at Áth Cliath; CELT's note "AD 850": PASS.
- Ingvardson: more than 100 hoards, c. 850 to c. 1150, 588 km²: PASS (abstract).
- Star and others 2018: 37 archaeological specimens against 306; 1 of 7 before the 1120s and 10 of 12 after; "exclusive supplier"; Barents Sea "the most likely alternative based on the Ohthere account"; Igaliku (Gardar) controls; Proc. R. Soc. B 285(1884), 20180978: PASS.
- Price and others 2016: 7 and 34 dead; eight premolars sampled; c. 750; the Mälaren quotation: PASS. Citation block not shown; unverifiable here.
- Price and others 2019: Björkö in Lake Mälaren, Uppland; founded c. 750; more than 1,100 excavated burials: PASS.
- Goodchild, Holm and Sindbæk 2017: fortresses in Jutland, Funen and Zealand, built c. 975–980 under Harald; Borgring near Køge, radiocarbon date in the tenth century or the first two decades of the eleventh: PASS.
- Woolf 2025: "pseudo-ethnographic", "denies the huge variety...", "detaches...", "does not help us to understand them", from Tmutarakan to Greenland over 250 years, pirates "regardless of their ethnic or national origins", Danes, Northmen and Heathens; EMEN 51, e2: PASS. Paragraph numbers are not shown on the page: unverifiable.
- Jarman and others 2018: at least 264 people; a single late ninth-century event; winter of 873–874 in the Chronicle: PASS.
- Baug and others: 446 stones, c. 440 from ASR7 and ASR9 dated c. 705–850; Eidsborg and Mostadmarka; 11 quarries; "early eighth century"; Lade; Norðvegr; Mostadmarka the majority at Ribe, Kaupang and Hedeby until the eleventh century; Eidsborg more common from the early ninth century; soapstone and Kaupang: PASS. "early ninth-century soapstone vessels": PASS as words, but the paper moves the start of that trade to the late eighth century.
- Andersson 2007, ANF 122, 5–13: Roþrin and Roden; Ruotsi; "practically general agreement"; Schramm treats it as unresolved (n. 2); Svear; St-Bertin for 839; the elite including Slavs: PASS.
- Mees 2012, ANF 127, 5–12: the glosses; Epinal; Widsith; Old Frisian late eleventh century; "tenuous"; Viken rejected; *wîkan; víkja; Wadstein, Grønvik, Hofstra: PASS.
- Heide 2005: Old English wīc, the feminine as primary ("shifting"), West Germanic in the 4th century: PASS. The quotation is placed on the wrong argument (see above).
- Schulte 2006, ANF 121, 41–74: 500–700 (p. 53); uþin < *Wōdinaz, Óðinn (p. 47); Ribe cranium 725 on a tree-ring basis (pp. 42, 46); Page and Hagland, early 1100s (p. 66): PASS.
- Krause and Slocum: inscriptions from the 2nd century AD; þ and ð values; ð "not phonemically ... distinct"; q and w East Norse; Old Icelandic: PASS.
- Slocum, Ohthere: "very long and very narrow"; graze or plough; Finns on the moors; sixty, thirty and three miles; two weeks and six days; no one north of him; Helgeland; Onions 1959, 19–20: PASS.
- Appleton: the White Sea, Skiringssalr, Hedeby, sailing times, skin tribute, reindeer, walrus ivory: PASS. The page is signed (Helen Appleton, St Hilda's) but gives no venue or date; Part 14 kind still open (unsure item 5).
- Englert and Trakadas announcement: "from the root of Jutland to the Vistula Delta"; Hedeby and Truso; Ohthere's account late 9th century (volume 1); ISBN: PASS.
- Montgomery 2000: "not convinced", "perilous presumption", Bulghar near Kazan (n. 11), 921: PASS. JAIS 3, 1–25 not shown on the page: unverifiable.
- Cooijmans: p. 32 centre and rivers; p. 33 834 and "devastated"; p. 39 merchants moved; p. 42 870s; raids not the sole cause: PASS.
- Coupland 1991: clerics, *pagani*, punishment for sins; JEH 42(4), 535–554: PASS.
- Sawyer 2005, Hikuin 32, 31–36: "the two Jelling stones (DR 41 and 42)"; tanmarkaR in Gorm's inscription, with no signum given: PASS (unsure item 9 stands).
- National Museum, Jelling: around 965, Harald, Gorm and Thyra: PASS.
- Kuitems and others 2022: "the only confirmed Norse site in the Americas", 1021, three trees, the 993 spike; Nature 601, 388–391: PASS.
- Wang 2020: p. 246 Sámi, p. 249 contact, p. 256 Hálogaland as frontier: PASS.
- Keller 2020, NOWELE 73(2), 252–275: Anglian Old English and Old Icelandic, Levenshtein and ALINE, "overall close enough to be mutually intelligible": PASS.
- Grigorjeva 2021, Arc, 37–52: Volkhov, 12 km, no later than 753, "Aldejgjuborg": PASS (summary only).
- Hjärthner-Holdar and others 2018: pp. 23, 19, 9, 38 and 18 quotations and figures: PASS. The 5 kg is an upper estimate ("not more than"), which the text gives correctly.
- Sporrong 2003, pp. 13–42: coarse glacial deposits, land uplift over 5,000 years, the Norwegian Sea: PASS (abstract, Cambridge Core).
- Barraclough 2017, Viator 48(3), 27–51: "otherness", "far more complex and interconnected": PASS.
- Pettit 2023: Óðinn, Þórr, Loki, Sigurðr, Guðrún, Brynhildr, Vǫluspá, Hávamál, Vafþrúðnismál, Þrymskviða: PASS.
- Pons-Sanz and Roberts 2025, p. 2, citing Townend 2002 and Keller 2020: PASS. The p. 3 wording "to an extent without the need to learn the other language" was given in paraphrase by the fetch: unverifiable as exact words.
- Pointers to NS1, all opened and true: the latest-coin rule (Cuerdale); sagas two to four centuries late; antler at Ribe, Aarhus and Aggersborg from the 780s; Godfred through Gregersen; Ibn Fadlan 921 through Montgomery; the edges of the Viking Age are chosen; Old Uppsala hall burned c. 800 and Adam's temple contested; Rök Ög 136 c. 800; Jelling c. 965 contested; Harald (Haraldr); Salme counts. No fact is stated differently from NS1.

## The seven passes

1. References exist and match: every Sources entry exists. Mismatches: Baug (issue and pages missing), Cooijmans (year), Coupland (title as printed). Unverifiable: Price 2016, Montgomery page range, Wang page range. No reference is missing, so the row does not stop.
2. Claims against sources: one figure error (Baug), one attribution error (Story), one misplaced quotation (Heide), one wrong page (Simek), two unsourced glosses (Denmark flattest, Gokstad coast). Designations checked: U851.3, DR 41/42, Ög 136 through NS1, Simek pages, Schulte pages.
3. Grades: they follow NS1's key except for the Lindisfarne attested grade, which rests on a claim Story does not make, and the gazetteer-only rows, which have no grade. No saga or Snorri claim is graded as attested. Keller and Star are graded as single scientific studies, correctly.
4. Time and number: numbers name their owners (museums, Ingvardson, Baug, Hjärthner-Holdar, Star, Ohthere's miles). Dates without a stated basis: Lindisfarne's day, Birka's founding, the ring fortresses. NS3 is pending, as the notes say. No fleet figures.
5. Names and positions: every scholar's view was found in their own opened text (Andersson for Schramm, as the reporter). All five dispute boxes have a named side each. The etymology, the Rus, Dorestad's cause and "Vikings" as a people's name are left contested, correctly.
6. Lane, pointers, tone: nothing from NS1 is retold beyond a sentence. Forward pointers (NS5 to NS54, DD-NS3/4) are unverifiable, because the syllabus is not in the packet. No Greek or Roman pointer is made (F24 carried). British spelling; no em dashes; no preamble. The Sámi are named as a living people and pointed to NS48: the faith-and-identity rule is met.
7. Closing material and figures: the gazetteer and name table are built in full. There are 10 Self-test questions; answer 2 disagrees with the body, and answer 1 carries the "Alfred's court" gloss. There are 3 Carry forward ideas; idea 1 overstates. Figures are in (7).

Part 14, line by line: fails on "the source says what the claim says" (Baug, Story, Heide), "every claim carries a grade" (gazetteer-only rows), "every date says what it rests on" (Lindisfarne, Birka, the fortresses) and "Sources match the record" (Baug, Cooijmans, Coupland). Appleton and Krause and Slocum are not among Part 14's listed kinds (unsure items 5 and 6); Pedro to decide. The rest passes. The text reads correctly for the preamble's reader: dense, but every claim can be checked.

## (7) Figures

1. objects, The neighbours: PASS. Every label traces to the text: "moors east of the farms", "Ruotsi", "Truso, Vistula delta", "clerical annals" (Coupland, "mostly by clerics"), "skin tribute" (Appleton), "raids from 834" (Cooijmans), "call them pagani". The caption names the section and the sources. "objects" fits things and relationships.
2. flow, The languages: PASS, with the minor fix above. Every label traces to the text ("2nd century AD", "500 to 700", "by c. 725 (Ribe cranium)", "east and west forms"). Relabel "Younger futhark" to "Younger fuþark".
3. decision, The English name forms: FIX. The caption says the figure is drawn from "this section's eight rules", but it leaves out rules 7 (places) and 8 (modern people). As drawn, a place such as Ribe, or a scholar's name, ends at "Old Norse form". Replacement JSON:
```viz
{"kind": "decision", "root": {"q": "Is it the title of a text?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "Normalised title, þ and ð kept, ǫ as ö", "tone": 2}}, {"label": "no", "to": {"q": "Is it a runic form?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "Bold lower-case transliteration by signum", "tone": 3}}, {"label": "no", "to": {"q": "Does the syllabus fix an English form?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "That form; Old Norse form once in italics", "tone": 1}}, {"label": "no", "to": {"q": "Is it a place?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "Modern local form in Scandinavia; standard English form outside it", "tone": 6}}, {"label": "no", "to": {"q": "Is it a modern scholar?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "As published; th for þ, d for ð in running text", "tone": 6}}, {"label": "no", "to": {"outcome": "Old Norse form: th for þ, d for ð, ending kept", "tone": 5}}]}}]}}]}}]}}]}, "caption": "The course's rule for a name, read top-down, from this section's eight rules. It adds no fact; the letter values behind 'th for þ, d for ð' are from Krause and Slocum, Old Norse Online, lesson 1."}
```
4. timeline, Gazetteer: FIX. The caption says "The dated entries of the gazetteer", but it leaves out dated rows: Birka c. 750, Rök and the Old Uppsala hall c. 800, Gokstad, Cuerdale c. 905, Dublin 851. The Jelling event has no contested mark, though the gazetteer row has one (NS1's timeline labels it "(date contested)"). Every label in it does trace to the text, and "timeline" fits dated events. Replacements: the event becomes {"at": 965, "label": "Larger Jelling stone (date contested)", "date": "around 965"}, and the caption opens "A selection of the dated entries of the gazetteer, from the gazetteer and the sections it draws on (...)", with the rest unchanged.

## Unsure list, resolved

1. Baug: issue 1, 43–80 (OUCI); volume to confirm.
2. Cooijmans: 2015, 32–46.
3. AU: CELT gives "Year U851" and "AD 850". Confirmed.
4. Quotations: Mees "tenuous", Montgomery "not convinced" and "perilous", Barraclough and Hjärthner-Holdar confirmed. Heide's "no indication whatsoever" is real but belongs to the Viken argument.
5. Appleton: content confirmed; kind still open.
6. Krause and Slocum: content confirmed; kind still open.
7. Coupland: printed "God'".
8. Price 2016: still unverifiable here.
9. Sawyer: confirmed, no signum given.
10. Truso: inferred.
