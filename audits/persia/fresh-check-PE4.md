---
audit: fresh check
unit: PE4 · Elam
course: persia · Persian history and mythology
model: claude-opus-5-5
date: 2026-12-14
chat: this session (W-PE4 bundle chat)
verdict: fix · 2 errors, 7 should-fix, 12 minor
---

The checker's final report from its hand-back, saved before any finding was applied (findings as one line each; the Confirmed list condensed).

Model: Opus 5.5 (claude-opus-5-5), fresh isolated agent context, live search. Date: 14 December 2026. Packet: the PE4 checker folder. The write to out/report.md was refused, so the report was returned as the agent's reply; findings are saved as returned (as one line each, with the Fix and Basis), and the Confirmed list is condensed.

Verdict: PE4 · fix · 2 error, 7 should-fix, 12 minor (finding 21 has two replacements)

## (1) Coverage
All eleven items of the brief are covered. The length (about 5,800 words) is above the guide; notes Needs 6 records it. Cyrus's Anshan is left to PE6, as the brief asks.

## (2) Findings

[error] [accuracy] The Old Elamite period in outline / Linear Elamite; Current: "Linear Elamite "only partly deciphered" [consensus as of 1998]"; Fix: "Linear Elamite of which "only a few signs have been deciphered with certainty" [consensus as of 1998]"; Basis: Vallat 1998, https://www.iranicaonline.org/?p=9913: the words are not Vallat's.
[error] [figure] Linear Elamite; Current: "with 5 vowel signs, 15 consonant signs and 53 syllabic signs"; Fix: "with 73 values from the 72 signs (one sign, u2/w, has two): 5 vowels, 15 consonants and 53 syllables"; Basis: Desset et al. 2022: 5+15+53 = 73, not 72; one sign has two values.
[should-fix] [attribution] The ziggurat; Current: "Ghirshman's sequence is "probably too simple""; Fix: "the simple two-phase sequence is "likely to have been more complex""; Basis: Carter 1992, https://www.iranicaonline.org/?p=7704
[should-fix] [label] Linear Elamite; Current: "[attested for what the paper claims]"; Fix: "[conjecture: the authors' account of their own method]"; Basis: PE1, The seven grades, test 3.
[should-fix] [accuracy] What Elam gave Persia, Language; Current: "and Old Persian loanwords, mostly agricultural [consensus]"; Fix: "and a noun class in *-(a)š* made up mostly of agricultural terms and Old Persian loans [consensus]"; Basis: Windfuhr 2006, https://iranicaonline.org/articles/iran-vii3-elamite
[should-fix] [label] What Elam gave Persia, Language; Current: "Windfuhr also reports that Ebn al-Moqaffa (died AD 757) described a language called Khuzi as the private speech of the nobles of Khuzestan, a possible late survival (Windfuhr 2006) [later tradition: an eighth-century writer, more than a thousand years after the Achaemenids; conjecture for the link to Elamite]."; Fix: "Windfuhr also reports that Ibn al-Muqaffa' (died AD 757) described a language called Khuzi as the private speech of the nobles of Khuzestan, a report that survives in Ibn al-Nadim's *Fihrist*, compiled about 987 (Windfuhr 2006) [later tradition: the Fihrist writes more than two centuries after the observer; conjecture for the link to Elamite, more than a thousand years after the Achaemenids]."; Basis: Windfuhr 2006; PE1 line 137.
[should-fix] [accuracy] Neo-Elamite, dispute box on the destruction; Current: "while finding the prism's picture of the city's layout confirmed (Vallat 2008)"; Fix: "(Vallat 2008)"; Basis: Vallat 2008, https://www.iranicaonline.org/?p=1495: the entry does not say this.
[should-fix] [style] What Assurbanipal says; Current: "written in his reign, 668 to about 631 BC, by the winning side"; Fix: "written in his reign, 668 to about 631 BC in Oracc's catalogue (which does not name its chronology), by the winning side"; Basis: Oracc Q003710 metadata; PE3 dating convention.
[should-fix] [figure] Figure 2 caption; Current: "All dates before 626 BC are Mesopotamian synchronisms and approximate;"; Fix: "Dates before 1000 BC are Mesopotamian synchronisms and approximate; 653 and 646 rest on the Assyrian annals;"; Basis: The body.
[minor] [attribution] The name and the two poles; Current: "Elam's boundaries were "never fixed" (Potts 2016, ch. 1)"; Fix: "at no point, Potts writes, were Elam's boundaries "fixed" (Potts 2016, ch. 1)"; Basis: Potts 2016 ch. 1.
[minor] [deliverable] Self-test 3; Current: "capacity systems) and some ideograms are understood"; Fix: "capacity systems) are understood"; Basis: The body does not mention ideograms.
[minor] [accuracy] What Assurbanipal says; Current: "(Ashurbanipal 11 v 130 to vi 1.)"; Fix: "(Ashurbanipal 11 v 130 to 133.)"; Basis: Oracc Q003710.
[minor] [accuracy] What Assurbanipal says; Current: "(vi 30 to 47)"; Fix: "(vi 30 to 46)"; Basis: Oracc Q003710.
[minor] [style] Shutruk-Nahhunte; Current: "Enlil-nadin-ahi (1157 to 1155 BC)"; Fix: "Enlil-nadin-ahi (1157 to 1155 BC, Vallat's dates; chronology not named)"; Basis: Vallat 1998.
[minor] [style] Shutruk-Nahhunte; Current: "Nebuchadnezzar" I (1125 to 1104 BC)"; Fix: "Nebuchadnezzar" I (1125 to 1104 BC, Vallat's dates; chronology not named)"; Basis: Vallat 1998.
[minor] [style] The name and the two poles; Current: "*Uja* (Jacobs 2006, in PE2)"; Fix: "*Ūja* (Jacobs 2006, in PE2)"; Basis: PE2 line 146.
[minor] [style] Dispute box on the centre of Elam; Current: "with no fixed limits [contested]."; Fix: "with no fixed limits [contested]. Module PE2 calls Khuzestan "the core of Elam" after Brunner (2004); both readings here qualify that phrase."; Basis: PE2 line 35.
[minor] [attribution] What Assurbanipal says; Current: "and 647 or 646 in his entry on Susa, after Aynard (Vallat 2008)"; Fix: "and 647 (the sack) or 646 (the fall of Susa) in his entry on Susa (Vallat 2008)"; Basis: Vallat 2008.
[minor] [label] What Elam gave Persia, The title; Current: "took the highland half of an Elamite title; what"; Fix: "took the highland half of an Elamite title [conjecture: this course's reading of Hansman and Vallat]; what"; Basis: PE1 key.
[minor] [style] Neo-Elamite survival; Current: "Delaunay (1987, EIr "Assurbanipal")"; Fix: "Delaunay (1987, EIr "Aššurbanipal")"; Basis: https://www.iranicaonline.org/?p=6085
[minor] [style] Sources; Current: "- Vallat, F. "Elam i. The History of Elam." *Encyclopaedia Iranica*; 15 Dec 1998."; Fix: "- Vallat, F. "Elam i. The History of Elam." *Encyclopaedia Iranica* VIII/3, 301–313; 15 Dec 1998, updated 18 Aug 2016."; Basis: PE3 Sources.
[minor] [style] Sources (Zournatzi); Current: "*American Journal of Archaeology* 117.1 (January 2013). Read at"; Fix: "*American Journal of Archaeology* 117.1 (January 2013). https://doi.org/10.3764/ajaonline1171.Zournatzi. Read at"; Basis: The DOI shown in the opened PDF.

## The seven passes
1. References exist and match: PASS (21 references exist; gaps in Sources detail are in the last two findings).
2. Claims against sources: FIX (findings 1, 3, 5, 7, 10, 12, 13).
3. Grades: FIX (findings 4, 6, 19). The decipherment is not graded announced, which is right: it is peer reviewed (ZA 112).
4. Time and number: FIX (findings 2, 8, 14, 15).
5. Names and positions: PASS. The five dispute boxes each name someone on each side.
6. Lane, pointers, tone: FIX (findings 6, 16, 17). Pointers to PE1, PE2 and PE3 opened and true; no em dash.
7. Closing material and figures: FIX (findings 9, 11). 10 Self-test items and 3 Carry forward items. Figure 1 PASS; figure 2 caption FIX.

## Confirmed (condensed)
Vallat 1998, Carter 1992, UNESCO 113, Hansman 1985, Desset et al. 2022, Englund 1998, Windfuhr 2006, Dahl 2023, Louvre SB 4 and the Code of Hammurabi page (no word on erasure of columns, so the unit is right to leave it unsourced), Vallat 2008, Delaunay 1987, Zournatzi 2013, the NINO record, Potts 2016 ch. 1 and Oracc Q003710 were opened and the unit's claims from them confirmed except as listed.

## Part 13 and reader's reading
Part 13 passes except the grade key (4, 6, 19), regnal systems (8, 14, 15) and quotations in the translation read (1, 3, 10). A search on 14 December 2026 found no peer-reviewed test of the 2022 sign values after Dahl; only the authors' own ANE Today piece and press reports. The unit reads clearly on a phone; the decipherment paragraph is balanced.
