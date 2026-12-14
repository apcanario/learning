# Corrections check, PE4 quality review of 14 December 2026

Checker: claude-opus-5-5 (Opus 5.5), fresh agent, 14 December 2026. I read only /tmp/claude-0/work/qr4/cc. I wrote no files and edited nothing in the unit.

**Method.** I counted each Current in PE4-elam.md with a script. All 21 given Currents occur exactly once, and the new Currents for Changes 21, 22 and 23 also occur exactly once. I used WebSearch, and I used WebFetch only on URLs that a search in this agent returned.

**Sources opened:** Desset et al. 2022 (UniBo copy, first 100,000 characters); De Gruyter's page for doi:10.1515/za-2022-0003; Kelley et al. 2022 (authors' copy at anoopsarkar.github.io); Dahl 2023 (accepted manuscript at ORA); EIr entries Vallat "Elam i" (?p=9913), Hansman "Anshan" (/articles/anshan and ?p=5638), Windfuhr "Iran vii (3)", Carter "Čoḡā Zanbīl" (?p=7704), Schmitt "Achaemenid dynasty i"; UNESCO list 113; the RINAP 5/1 PDF (first 100,000 characters); CDLI composite Q003710; Oracc RIBO Q006653 (the Cyrus Cylinder).

**Not checked:** the first fetch of EIr ?p=9913 was refused because no search in this agent had returned that URL yet; it was then found by a search and opened. Oracc Q003710 and Crossref: no search returned these URLs, so they were not opened.

## Change 1
File: PE4-elam.md
Current:
```
some written in both Akkadian cuneiform and Linear Elamite
```
Replacement:
```
some carrying both an Akkadian cuneiform and a Linear Elamite text, which share some names and titles but do not translate each other
```
Result: PASS with a corrected Replacement (Desset et al. 2022 say that the LE texts never translate the cuneiform inscriptions, and the reverse is also never true. They say the two share only *some* proper nouns and titles, so I added "some")
Syllabus: no conflict

## Change 2
File: PE4-elam.md
Current:
```
with the bilingual Puzur-Inshushinak texts beside them
```
Replacement:
```
with the Puzur-Inshushinak monuments in both scripts beside them
```
Result: PASS (Desset et al. call the corpus bilingual and biscriptual, but the texts on one object are not translations of each other. "in both scripts" is accurate)
Syllabus: no conflict

## Change 3
File: PE4-elam.md
Current:
```
with Puzur-Inshushinak's bilinguals
```
Replacement:
```
with Puzur-Inshushinak's monuments in both scripts
```
Result: PASS (as for Change 2. Self-test 4 now agrees with the body)
Syllabus: no conflict

## Change 4
File: PE4-elam.md
Current:
```
disputes the descent from Proto-Elamite but neither adopts nor rejects the sign values
```
Replacement:
```
(superseded by Change 21)
```
Result: FAIL (superseded by Change 21. This Current is a substring of the Current of Change 21, so applying both changes would break the second one. Do not apply Change 4. Change 21 covers its clause. Change 22 covers its Sources part. Change 23 covers its front-matter part.)
Syllabus: no conflict

## Change 5
File: PE4-elam.md
Current:
```
Assurbanipal's campaign is also where the first Persian king of Anshan meets the record.
```
Replacement:
```
Assurbanipal's campaign is also where a Cyrus, king of Parsumash and Anzan, meets the record; Schmitt (1983, in PE3) identifies the Cyrus, king of Parsumash, of an Assurbanipal inscription of 639 BC with Cyrus I [conjecture: one scholar's identification, as module PE3 grades it].
```
Result: PASS with a corrected Replacement (Schmitt, EIr "Achaemenid dynasty i", opened: "Cyrus, king of Parsumaš, is expressly said to have paid tribute to Assurbanipal in an inscription from 639 B.C.", and he takes this Cyrus as Cyrus I. Schmitt does not give "and Anzan"; Delaunay does, in the next sentence. The corrected text keeps the two sources apart, keeps the date and follows the unit's "(X, in PEn)" style. The grade follows PE3 line 78.)
Syllabus: no conflict (the next sentence still leaves Cyrus's Anshan to PE6)

## Change 6
File: PE4-elam.md
Current:
```
Elamite was the main written language of the Persian heartland's administration under Darius I, and changed under Old Persian influence [consensus].
```
Replacement:
```
Elamite was a written language of the Achaemenid administration at Persepolis, and changed under Old Persian influence (Windfuhr 2006; Vallat 1998) [consensus].
```
Result: PASS (Windfuhr: "The Achaemenids continued the official use of Elamite"; he does not call it the main language. Vallat: the Persepolis archive "documents were written in Elamite", which had "absorbed Iranian influences")
Syllabus: no conflict (brief item "the Elamite language of the Persepolis archives" kept)

## Change 7
File: PE4-elam.md
Current:
```
Vallat says that Elamite served the Achaemenid administration, "though it had absorbed Iranian influence" (Vallat 1998) [consensus].
```
Replacement:
```
Vallat says that the administrative documents were written in Elamite, which "had by then absorbed Iranian influences" in structure and vocabulary (Vallat 1998) [consensus].
```
Result: PASS (Vallat's exact words: "Elamite had by then absorbed Iranian influences in both structure and vocabulary.")
Syllabus: no conflict

## Change 8
File: PE4-elam.md
Current:
```
"destroyed by Assyrian king Ashurbanipal about 640 BCE"
```
Replacement:
```
"destroyed by the Assyrian king Ashurbanipal about 640 BCE"
```
Result: PASS (UNESCO 113: "was destroyed by the Assyrian king Ashurbanipal about 640 BCE")
Syllabus: no conflict

## Change 9
File: PE4-elam.md
Current:
```
Proto-Elamite is undeciphered [consensus].
```
Replacement:
```
Proto-Elamite is largely undeciphered, its number systems excepted [consensus].
```
Result: PASS (the unit already cites Englund's "only partially deciphered" and Dahl's "largely undeciphered", and it says the number systems are understood. Kelley et al. 2022 also say "mostly undeciphered")
Syllabus: no conflict

## Change 10
File: PE4-elam.md
Current:
```
2. Proto-Elamite is undeciphered;
```
Replacement:
```
2. Proto-Elamite is largely undeciphered;
```
Result: PASS
Syllabus: no conflict

## Change 11
File: PE4-elam.md
Current:
```
Hansman reports that a Babylonian text calls Cyrus I
```
Replacement:
```
Hansman reports, citing Pritchard's *Ancient Near Eastern Texts*, p. 316, that a Babylonian text of Cyrus II calls his grandfather Cyrus I
```
Result: PASS with a corrected Replacement (Hansman, opened: "In a Babylonian text Cyrus II (the Great) gives his grandfather Cyrus I the title 'Great King of Anshan'", citing "Prichard, Near Eastern Texts, p. 316". Hansman does not say that the text is the Cyrus Cylinder. No opened source ties ANET p. 316 to BM 90920, so the identification is left out. Sources line 202 stays true as written.)
Syllabus: no conflict

## Change 12
File: PE4-elam.md
Current:
```
inscribed bricks point to an earlier ziggurat nearby
```
Replacement:
```
inscribed bricks point to an earlier ziggurat in about the same area
```
Result: PASS (Carter: "an even earlier ziggurat construction in approximately the same area of the site")
Syllabus: no conflict

## Change 13
File: PE4-elam.md
Current:
```
faience cylinder seals with banquet scenes
```
Replacement:
```
cylinder seals, faience their most popular material and a "banquet" their commonest image
```
Result: PASS with a corrected Replacement (Carter: "The most popular material for the seals was faience and the most common image a 'banquet.'" "most popular" does not mean "mostly")
Syllabus: no conflict

## Change 14
File: PE4-elam.md
Current:
```
economic texts excavated from 1972 that name *Anzan* as their place of writing
```
Replacement:
```
economic texts excavated from 1972 that name *Anzan*, apparently as their place of writing
```
Result: PASS (Hansman: "attest Anzan, apparently as the location where the texts were written". Self-test 2 now agrees with body line 19)
Syllabus: no conflict

## Change 15
File: PE4-elam.md
Current:
```
Šutur-Nahhunte, son of Humban-umena III
```
Replacement:
```
Shutur-Nahhunte, son of Humban-umena III
```
Result: PASS (PE2 rule 1, English form in running text. This matches the unit's "Shutruk-Nahhunte")
Syllabus: no conflict

## Change 16
File: PE4-elam.md
Current:
```
suggests, after Aynard, (Vallat 2008)
```
Replacement:
```
suggests, after Aynard (Vallat 2008)
```
Result: PASS (punctuation only)
Syllabus: no conflict

## Change 17
File: PE4-elam.md
Current:
```
RINAP 5 Ashurbanipal 11 (Prism A), written in his reign, 668 to about 631 BC
```
Replacement:
```
RINAP 5/1 Ashurbanipal 11 (Prism A), written in his reign, 668 to about 631 BC
```
Result: PASS with a corrected Replacement. CDLI composite Q003710 is "RINAP 5/1 Ashurbanipal 011 composite", and the RINAP 5/1 volume (Novotny and Jeffers 2018) lists no. 11 as Prism A, so "5/1" is correct. "about 668" is not supported. RINAP 5/1 gives "668–631 BC". The sentence attributes the dates to "Oracc's catalogue", and I could not open that catalogue (no search returned its URL). So the start date is kept as the writer read it.
Syllabus: no conflict

## Change 18
File: PE4-elam.md
Current:
```
*Zeitschrift für Assyriologie* 112.1
```
Replacement:
```
*Zeitschrift für Assyriologie und vorderasiatische Archäologie* 112.1
```
Result: PASS with a corrected Replacement (the publisher's page, De Gruyter Brill, gives "Zeitschrift für Assyriologie und vorderasiatische Archäologie", 112(1), 11–60, with a lower-case "v". Kelley et al. 2022 cite it the same way. The article's own first page prints "Zeitschrift für Assyriologie")
Syllabus: no conflict

## Change 19
File: PE4-elam.md
Current:
```
15 Dec 2006, updated 29 Mar 2012
```
Replacement:
```
15 Dec 2006, updated 14 May 2018
```
Result: PASS (Windfuhr entry: Vol. XIII, Fasc. 4, pp. 386–390, published 15 Dec 2006, "Last Updated May 14, 2018")
Syllabus: no conflict

## Change 20
File: PE4-elam.md
Current:
```
*Encyclopaedia Iranica*; 15 Dec 1985.
```
Replacement:
```
*Encyclopaedia Iranica* II/1, 103–107; 15 Dec 1985, updated 27 Feb 2013.
```
Result: PASS (iranicaonline.org/?p=5638: John F. Hansman, "Anshan", Vol. II, Fasc. 1, pp. 103–107, 15 Dec 1985, last updated 27 Feb 2013)
Syllabus: no conflict

## Change 21
File: PE4-elam.md
Current:
```
disputes the descent from Proto-Elamite but neither adopts nor rejects the sign values; no opened peer-reviewed study tests the readings sign by sign, and no edition of the corpus by other scholars has been opened [the state of the question: unsourced beyond these two authors; dated 14 December 2026]
```
Replacement:
```
disputes the descent from Proto-Elamite and (2023) doubts that the values can be carried back to Proto-Elamite, but neither adopts nor rejects them as readings of Linear Elamite. Kelley, Born, Monroe and Sarkar (2022) apply the values to the Proto-Elamite corpus, since the Linear Elamite corpus was not yet available in transliteration with the new readings, and judge that "overall conclusions on the proposed LE-PE sign value correspondences are premature at this point" (Kelley et al. 2022) [conjecture: one study's test, provisional by its authors' account]. No opened peer-reviewed study tests the readings on the Linear Elamite texts themselves sign by sign, and no edition of the corpus by other scholars has been opened [the state of the question: unsourced beyond Dahl and Kelley et al.; dated 14 December 2026]
```
Result: PASS with a corrected Replacement (written by the checker; it replaces Change 4).

The Current is extended to the end of the bracket, which occurs once. The old bracket said "these two authors", which is no longer true once Kelley et al. are added. Kelley et al. 2022, opened: they apply the Linear Elamite values of Desset et al. (2022, ZA) to the Proto-Elamite corpus; they say the Linear Elamite corpus "is not yet available for study in transliteration using the readings of Desset et al. (2022)"; the quoted sentence is exact (14 words). Dahl 2023, opened: he is sceptical that the readings can be carried over to Proto-Elamite, and he does not rule on the readings as Linear Elamite. Kelley et al. test the values on Proto-Elamite, not on the LE texts themselves. Dahl 2023 cites a "Born et al. (forthcoming)" on the same question; it is not identified here with Kelley et al. 2022. Grade: the change proposed "[conjecture: one study's test, reported]"; "reported" is dropped, because the study was read directly.
Syllabus: no conflict (this improves the brief item "the state of the decipherment claims and their reception". The source type, a peer-reviewed journal article, is accepted by Part 13)

## Change 22
File: PE4-elam.md
Anchor: the Henkelman line. Kelley falls after Henkelman and before Potts (He < Ke < Po). The Hansman line is the wrong anchor, because inserting after it would put Kelley before Henkelman.
Current:
```
- Henkelman, W. F. M. *The Other Gods Who Are: Studies in Elamite-Iranian Acculturation Based on the Persepolis Fortification Texts*. Achaemenid History XIV. Nederlands Instituut voor het Nabije Oosten, Leiden, and Peeters, Leuven, 2008. ISBN 978-90-6258-414-7. Publisher's description only, https://www.nino-leiden.nl/publication/the-other-gods-who-are; the book was not opened.
```
Replacement:
```
- Henkelman, W. F. M. *The Other Gods Who Are: Studies in Elamite-Iranian Acculturation Based on the Persepolis Fortification Texts*. Achaemenid History XIV. Nederlands Instituut voor het Nabije Oosten, Leiden, and Peeters, Leuven, 2008. ISBN 978-90-6258-414-7. Publisher's description only, https://www.nino-leiden.nl/publication/the-other-gods-who-are; the book was not opened.
- Kelley, K., Born, L., Monroe, M. W., and Sarkar, A. "On Newly Proposed Proto-Elamite Sign Values." *Iranica Antiqua* 57 (2022): 1–25. https://doi.org/10.2143/IA.57.0.3291506 (read in full in the authors' copy, https://anoopsarkar.github.io/papers/pdf/IA57001.pdf, 14 December 2026; the page range is from that copy, pages 2 to 25 numbered, and was not checked against the publisher's or Crossref's record)
```
Result: PASS. Authors, title, journal, volume, year and DOI are as printed in the authors' copy. Crossref was not opened, so the page range carries the note in the entry.
Syllabus: no conflict

## Change 23
File: PE4-elam.md
Note: this is the front-matter part of Change 4, given as its own change because Change 4 is superseded.
Current:
```
no peer-reviewed test of the 2022 sign values beyond Dahl was found
```
Replacement:
```
the one peer-reviewed test of the 2022 sign values found beyond Dahl, Kelley et al. 2022, applies them to Proto-Elamite only, and none was found on the Linear Elamite texts themselves
```
Result: PASS (it agrees with Change 21 and with Kelley et al. 2022)
Syllabus: no conflict

## Notes for the main chat
- Totals. PASS as proposed: 2, 3, 6, 7, 8, 9, 10, 12, 14, 15, 16, 19, 20, 22, 23. PASS with a corrected Replacement: 1, 5, 11, 13, 17, 18, 21. FAIL (superseded): 4.
- Order. Apply Change 21 and do not apply Change 4.
- Flag F70 is now out of date. After Kelley et al. 2022 it needs its own correction, and F73 needs Kelley et al. 2022 added.
- New fact for the bibliography, from this check. Kelley, Born, Monroe and Sarkar 2022, Iranica Antiqua 57, doi:10.2143/IA.57.0.3291506, read in full in the authors' copy.
