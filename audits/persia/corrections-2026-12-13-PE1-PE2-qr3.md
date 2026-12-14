Model: Opus 5.5 (claude-opus-5-5)

# Corrections check: PE1 and PE2, Changes 1 to 3

All Basis sources were found by WebSearch and opened at iranicaonline.org on 13 Dec 2026: Shahbazi 1988 "Bahram II" (Sept 274, "17 1/4 years ... till the end of 291"); Weber 2016 "Narseh" ("when Bahrām II died (293)"); Shahbazi 2005 at ?p=2116 ("Yazdegerd I (r. 399-421)"); Vööbus 1983 "Acts of the Persian Martyrs" (Yazdegerd 399-420); Morony 1986 "Arab ii" (Qadisiyya "probably in Jomādā I, 16/June, 637", then the siege of al-Madaen "for two or three months or for over a year"); Lewental 2014 "Qadesiya, battle of" ("The historical sources are unclear regarding both the date of the battle ..."; "many scholars have proposed the years 636 or 637, Parvaneh Pourshariati has argued for an earlier chronology"); Kröger 1993 "Ctesiphon" ("in March 637 the city was conquered"). Each Current text occurs exactly once (checked as a literal substring).

## Change 1
File: PE1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
Bahram II (Warahran in the inscriptions' Middle Persian; Bahram II reigned 276 to 293 in Skjærvø's dating)
```
Replacement:
```
Bahram II (Warahran in the inscriptions' Middle Persian; Bahram II reigned from 274 to 291 or 293, module PE3; 276 to 293 in Skjærvø's dating)
```
Result: PASS (Shahbazi 1988 gives Sept 274 to the end of 291, Weber 2016 has him die in 293; not stronger than either; the pointer to module PE3 holds only once PE3 is filed and gives these dates)
Syllabus: no conflict (it works flag F14; PE1's brief puts chronology in PE3; PE2 gives no date for Bahram II)

## Change 2
File: PE1-how-we-know-anything-the-sources-and-the-evidence-key.md
Current:
```
before the reign of Yazdgerd I (399 to 420)
```
Replacement:
```
before the reign of Yazdgerd I (399 to 420 as Vööbus dates him; 399 to 421 in Shahbazi 2005, module PE3)
```
Result: PASS (Vööbus 1983 gives 399-420 and Shahbazi 2005 gives r. 399-421, both opened; Shahbazi 2005 is not in PE1's Sources, so a Sources line must go in with it, see Summary)
Syllabus: no conflict (flag F14; matches the sentence's existing "as Vööbus dates him" form for Shapur II)

## Change 3
File: PE2-the-land-the-peoples-and-the-names.md
Current:
```
taken by Muslim troops in March 637 (Kröger 1993)
```
Replacement:
```
taken by Muslim troops in March 637 (Kröger 1993); Morony 1986 narrates the capture after Qadisiyya, which he dates probably to June 637, and Lewental 2014 finds the sources unclear on the battle's date (636 or 637 for many scholars, earlier for Pourshariati as he reports her), so the date of the capture is disputed (module PE3)
```
Result: PASS with a corrected Replacement (the proposed Fix said only "the month is disputed" and the Basis said the year is not in question, but Lewental 2014 says the battle's date itself is unclear, 636 or 637, and earlier for Pourshariati; Morony also gives no date for the capture, only its order after Qadisiyya; the corrected text says only what the two entries say; no "|" in the table cell, no em dash)
Syllabus: no conflict (PE1 and PE2 give no other date for Qadisiyya or Ctesiphon; pointer to module PE3 holds only once PE3 is filed and covers the date)

## Summary
PASS: 3 (Change 3 with a corrected Replacement). FAIL: 0.
Dependencies: all three point to module PE3, so they must be applied together with, or after, PE3's filing, and only if PE3 as filed gives these dates (I could not open PE3; it is not in this folder). Change 1 and Change 2 edit the same file (PE1) and are independent of each other. Change 2 needs a Sources line in PE1 for Shahbazi 2005 ("Sasanian Dynasty" as corrections.md names it; the page at https://www.iranicaonline.org/?p=2116 opened with the heading "Sasanian i. History", published 20 July 2005, updated 14 May 2018; the filer should confirm the title). Change 3 needs Sources lines in PE2 for Morony 1986 ("ʿArab ii. Arab conquest of Iran", EIr II/2, 203-210, 15 Dec 1986, updated 25 Aug 2016, https://iranicaonline.org/articles/arab-ii) and Lewental 2014 ("Qādesiya, Battle of", EIr, 21 July 2014, https://iranicaonline.org/articles/qadesiya-battle). corrections.md lists none of these Sources lines as a change.
