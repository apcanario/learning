---
audit: fresh check
unit: DD-SCE2 · Deep dive: peak and exceptions
course: supply-chain-execution · Supply Chain Execution for Product Teams
model: Opus 5.5 (claude-opus-5-5)
date: 2026-11-29
chat: https://claude.ai/code/session_01KMmgQyVojg4mk2aAVhrMgB
verdict: fix · 1 errors, 8 should-fix, 15 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: DD-SCE2 · fix · 1 error, 7 should-fix, 15 minor

A fresh agent context that did not see the unit written. I worked only in /tmp/p/c2, with live search on: WebSearch first, then WebFetch only on URLs those searches returned. The write to out/report.md was refused, so this reply is the report. No reference was found not to exist, so the row is not stopped.

## Pass 1 · References exist and match
All 23 Sources entries match the source log, and each was opened by the filed unit the log names (checked in filed/). Checked live today against the publisher's, index's or issuer's record:
- PASS: Ranasinghe, Loske & Grosse 2025 (IDEAS: IJPE 283, DOI 10.1016/j.ijpe.2025.109560)
- PASS: Jamili, van den Berg & de Koster 2025 (EconPapers: IISE Trans 57(3) 336–350)
- PASS: Kim 2018 (EUR repository PDF: Thai Young Kim, EI2018-02)
- PASS: Batt & Gallino (INFORMS)
- PASS: Scott, Parker & Craighead (INFORMS)
- PASS: DeHoratius et al. (EconPapers: MSOM 25(1) 288–306)
- PASS: Grosse & Glock (EconPapers: 2013, pp. 850–872, URL 24/6/850)
- PASS: Çeven (Auburn record: "Erdem Ceven", 2013, ISE dissertation)
- PASS: van de Weerd et al. (Utrecht PDF)
- PASS: FMCSA (last updated 3 Oct 2025)
- PASS: Bartholdi & Eisenstein (1 Aug 1996)
- PASS: Mississippi RFP 4459 Att. A
- PASS: ECR report (October 2019)
- PASS: Acocella et al. (arXiv: TRE 142, 2020, DOI)
- PASS: BLS JOLTS, 3 Nov 2026
- PASS: WERC 2025 survey
- PASS: X12 940
- PASS: GS1 guideline ("Release 1.3, Ratified, Jul 2019")

Not re-opened in this run; each matches its filed unit's record: NIST SP 800-145, CMR, GAO-25-107721, de Koster et al. 2007, Bartholdi & Hackman 0.98 (the PDF was opened for ch. 3 only).

## Pass 2 · Claims against sources
Every cited claim was checked against the filed unit it points to (sections checked against headings). These were also checked live:
- PASS: Kim. The quotation is exact: "…cut-off time and cause imbalanced workloads". The setting is an OEM warehouse of a multinational consumer-electronics manufacturer; see the first finding.
- PASS: Ranasinghe et al. 514,953 visits, 40 pickers, −21 °C, the S-shaped relation.
- PASS: Jamili et al. Low-demand clients share, high-demand clients dedicate.
- PASS: Batt & Gallino. Online and multichannel retailing; chaotic storage; up to 16%; experience reduces the effect; about 5%.
- PASS: Scott et al. "no legally binding obligation or penalty"; about 62%; one large national shipper; the abstract states no sample.
- PASS: DeHoratius et al. Over twice; over eight times; dm-drogerie markt.
- PASS: ECR. "negative inaccuracies clearly accumulate over time", §4.1 p. 20, Experiment II at retailer a only.
- PASS: Çeven. "missed orders and upset customers are the result".
- PASS: van de Weerd et al. 4 stores, 12 team managers, 292 respondents, W6 = 159, W1 = 247.
- PASS: FMCSA. About 1 in 10 stops; 1.4 h beyond the 2 h standard; 2014; the definition of detention.
- PASS: Bucket brigades. 15 minutes; half an hour; temporary workers; the DC of a US chain retailer.
- PASS: Mississippi. "at least 99.98% percent availability … measured monthly", §VIII, Maintenance and Support, "Service Availability and Restoration".
- PASS: BLS. 3.9, Table 3.
- PASS: X12 940. "modify or cancel a previously transmitted shipping order".
- PASS: WERC. Exact names confirmed (see the WERC-name findings).
- PASS: Bartholdi & Hackman. "scanned at all key decision points" is in the ch. 3 introduction; "30-minute time windows" is in §3.1.

Checked against filed units only, all PASS:
- SCE13 §1: eight of thirteen at a desktop.
- SCE13 §6: BLS, Ranasinghe.
- SCE15 §4: the arithmetic.
- SCE14 §§2.5–2.8.
- SCE4 §§1, 4–6, 9, 10.
- SCE7 §§3, 4, 6, 8–11.
- SCE10 §§2, 3, 7, 8, 11, deliverable B rows 2, 3, 7, 8.
- SCE9 §8.
- SCE3 §§8, 10, 12.
- SCE2 §§3.2, 3.4, 8.
- SCE5 §§1.3, 2, 4.
- SCE12 §4.
- SCE6 §3.
- SCE18 §6, deliverable A part 7, deliverable B.
- DD-SCE1 §§2.3, 4, cards 16–19.

Exceptions: the two minor [attribution] findings on §4.7's card pointer and §5's re-keying source.

Claims I could not verify in this run:
- Bartholdi & Hackman §8.2 "restocks … on another shift": not found in the first 100,000 characters fetched; it rests on SCE3.
- Bartholdi & Hackman ch. 9, "waist level".
- de Koster et al. §4, "a large amount of reshuffling of stock".
- GS1's SSCC matching rule (unsure 7).
- NIST's SaaS quotation (unsure 10).
- CMR Art. 30(1) wording.
- GAO para. 10.04.
- Grosse & Glock's abstract wording: the EconPapers page carries no abstract.
- Acocella et al.'s numbers: the full text was not re-opened, and the arXiv abstract carries no figures.

## Pass 3 · Grades
Every grade matches SCE1's key and the filed units' grading. No vendor statement appears. Every abstract-only reading says so in the body: Jamili, Grosse & Glock, Batt & Gallino, Scott, Çeven. No analyst grade is used. PASS.

## Pass 4 · Vendors
No real vendor is named, assessed or mapped. The only vendor is Halvern Warehouse, labelled (fictional) and placed at Corvane through SCE16's register row. There are no private figures. PASS.

## Pass 5 · The case
Each operation is labelled (fictional) on first use (lines 23, 25, 27). Every fact agrees with case-facts.md, and none is used as evidence. New facts are in notes Case facts 1–14. Gaps in the notes are listed under "Other observations".

## Pass 6 · Scope and tone
- No AI features, no interview framing, no method teaching, and nothing about the owner or his employer.
- No "not X but Y" constructions.
- Regions: §4.6 gives the US cascade with no region (should-fix).
- Terms: "routing guide", "spot market" and "tender" are used in §4.1 before they are defined in §4.6 (minor).

## Pass 7 · Deliverable and figures
- Coverage: every item the brief names is covered.
- The deliverable is built in full: the six-column catalogue across the three operations on the role cards; Corvane's peak checklist; then templates E1 and E2, each blank saying what goes in. Parts B, D and F are extra and consistent.
- "On a site visit" and "Self-check" (seven questions) are present, and the answers agree with the body.
- Word count: the body, with viz JSON excluded, is 5,792 words, inside 2,000–6,000. The deliverable adds 3,815 words, in line with the filed units.
- The deliverable A closing count of 17 rows is correct (unsure 9).
- Figures:
  - Figure 1 (bars, §1): FIX, caption only. All numbers trace to §§1, 3 and 4.3: 140/260, 150/270, 30/120. The kind fits.
  - Figure 2 (matrix, §4): FIX. "sellable figure" is in no text line, which is an error. The warehouse-system placement of "dock, if booked" is not in §4.1. All other cells trace. The kind fits.

## Flags
- F202: met (card 20).
- F279: met. Deliverable D fits SCE18 deliverable B's part 1 and 7 forms.
- F50, F52 and F184: handled as stated.
- F217: stays open. No cost per exception is stated.
- F231: the unit follows DD-SCE1's form. The owner decides.
- Notes contradictions 1–4 quote text that occurs verbatim in SCE5, SCE10, SCE13, SCE18 and DD-SCE1.

## Part 8, line by line
PASS on every line except:
- Inference labelling: the Kim and Tandric/Jamili findings.
- Region: the §4.6 finding.
- Source stretched: the NIST finding.
- A figure adds a fact: the Figure 2 error.
- Links given as links: Bartholdi & Hackman and the WERC, X12 and FMCSA pages are linked only in Sources, never in the body. Minor; no edit is proposed.

`kit/private_terms.py` was not run: it is not in the packet. A manual grep found no private terms.

## Findings
Every Current string below was checked to occur exactly once in unit.md.

[should-fix] [label] §1 Retail; Current: "Outside the season there is a daily peak too: in a European distribution centre's field study, "Such cut-off rules induce order peaks just before the cut-off time" and imbalanced workloads ([Kim, 2018, report version](https://repub.eur.nl/pub/112492), as SCE3 §8 read it) [practice]."; Problem: the setting is not stated (an OEM warehouse of a consumer-electronics manufacturer), and the finding is applied to a fashion retailer with no inference label. Corvane has no cut-off in the register; Fix: "Outside the season a daily peak is likely too: of the European distribution centre of a consumer-electronics manufacturer, Kim's report states that "Such cut-off rules induce order peaks just before the cut-off time" and imbalanced workloads ([Kim, 2018, report version](https://repub.eur.nl/pub/112492), as SCE3 §8 read it) [practice]; applying it to a fashion retailer's web orders is this unit's inference, and Corvane's cut-off times are not in the register (SCE3 §8)."; Basis: https://repub.eur.nl/pub/112492/Repub_112492.pdf; SCE3 §§6, 8; Part 8 (one industry applied to another).

[minor] [label] §1 table, Corvane Volume; Current: "a daily peak before each cut-off (Kim, as SCE3 read it) [practice]"; Problem: the same inference, unlabelled; Fix: "a daily peak before each cut-off (Kim, a manufacturer's warehouse, as SCE3 read it) [practice; applied here by inference]"; Basis: as above.

[should-fix] [label] §1 Provider; Current: "A provider's peak is then the sum of nine clients' peaks in one building, two of them online sellers needing single-item picking [register], drawn from one labour pool."; Problem: a reading stated as fact, with no mark. "one labour pool" is not in the register; Fix: "As this unit's reading, a provider's peak is then the sum of nine clients' peaks in one building, two of them online sellers needing single-item picking [register]; whether the nine share one labour pool is not in the register."; Basis: case-facts.md (Tandric); DD-SCE1 §4.

[should-fix] [label] §1 Provider, after Jamili et al.; Current: "[independent: a model study; the abstract gives no figures]. On the freight side"; Problem: the model's result is applied to Tandric with no inference label, which DD-SCE1 §4 gives for the same move; Fix: "[independent: a model study; the abstract gives no figures]; applying it to Tandric's mix is this unit's inference, as in DD-SCE1 §4. On the freight side"; Basis: DD-SCE1 §4; https://econpapers.repec.org/RePEc:taf:uiiexx:v:57:y:2025:i:3:p:336-350.

[should-fix] [accuracy] §2 The need; Current: "At Corvane about 120 people join for each peak, if every agency worker is new to the site (SCE15 §4, that unit's arithmetic on the register's 140 and 260)"; Problem: the condition is attached to the wrong clause. About 120 agency staff join regardless (register, SCE16); SCE15's "if every agency worker is new" governs how many learn the work; Fix: "At Corvane about 120 agency staff join each peak [register, added by SCE16, that unit's arithmetic on the register's 140 and 260], so up to about 120 people learn the work each peak, if every agency worker is new to the site (SCE15 §4, that unit's arithmetic)"; Basis: case-facts.md SCE16 training row; SCE15 §4.

[should-fix] [accuracy] §4.8 Who can fix it; Current: "so on a subscription the fix is the provider's, and on the customer's own servers it is the customer's IT and its vendor's support (this unit's inference)."; Problem: a stretch of NIST. It covers the cloud infrastructure; the §4.8 event also covers the site's devices and local network, which stay the customer's; Fix: "so on a subscription the fix for the cloud infrastructure is the provider's, while the site's own handhelds, printers and local network stay the customer's; on the customer's own servers the whole fix is the customer's IT and its vendor's support (this unit's inference)."; Basis: NIST SP 800-145 §2, as SCE6 §3 read it.

[should-fix] [region] §4.6 Event; Current: "**Event.** The carrier offered a load (**tendered** it) rejects it. In for-hire truckload contracts"; Problem: the cascade and the no-obligation description are US truckload in both studies (SCE7 §3); the region is not named here; Fix: "**Event.** The carrier offered a load (**tendered** it) rejects it. Both studies below are of US truckload; applying the cascade to Europe is SCE7 §3's inference. In US for-hire truckload contracts"; Basis: SCE7 §3 "Where this holds"; https://pubsonline.informs.org/doi/fpi/10.1287/trsc.2016.0677.

[error] [figure] Figure 2 (matrix, §4), row 4.5 cell "sellable figure", fixed in §4.5 How it fails; Current: "(SCE4 §1, working); who may approve an adjustment to a client's stock is a question for the contract."; Problem: "sellable figure" appears in no line of the unit's text, so the figure adds a fact. Fix it by adding the sourced line to the text; the figure then stands; Fix: "(SCE4 §1, working); who may approve an adjustment to a client's stock is a question for the contract. The order system's sellable figure is computed from the warehouse's location records (SCE10 §7, the course's placement), so an adjustment changes what can be promised (this unit's reading)."; Basis: SCE10 §7 table; audit-units §3 figures paragraph.

[should-fix] [figure] Figure 2, row 4.1 warehouse-system cell "dock, if booked", fixed in §4.1; Current: "For an outbound collection, the shift with the staged goods, at the collection time."; Problem: §4.1's text never places the appointment in the warehouse system. §4.1 also lacks the brief's "what the software does" line; Fix: "For an outbound collection, the shift with the staged goods, at the collection time. **What the software holds.** The appointment calendar and the door assignment, in the warehouse system where it holds them (SCE2 §3.2); SCE10 §7 places appointments at the operation's own doors there (the course's placement), so a missed inbound truck shows in the system only if it was booked (this unit's reading)."; Basis: SCE2 §3.2 "System"; SCE10 §7.

[should-fix] [figure] Figure 1 caption (bars, §1); Current: "Sections 1 and 3 of this unit. Case register only"; Problem: the shorts row (30 and 120) comes from §4.3, which the caption does not name; Fix: "Sections 1, 3 and 4.3 of this unit. Case register only"; Basis: unit §4.3.

[minor] [attribution] §4.7 First to know; Current: "(reading of SCE13 cards 2 and 12)"; Problem: card 12 is Lena (e-commerce operations, desk). The backlog watchers are Ilse (card 2) and Anke (DD-SCE1 card 17, field 5); Tobias has no card; Fix: "(reading of SCE13 card 2 and DD-SCE1 card 17; Tobias has no card)"; Basis: SCE13 cards 2 and 12; DD-SCE1 card 17.

[minor] [attribution] §5; Current: "(that unit's inference from the register)"; Problem: SCE10 §3 credits the re-keying to SCE3 deliverable C row 6's reading of the register; Fix: "(SCE3 deliverable C's reading of the register, as SCE10 §3 cites it)"; Basis: SCE10 §3.

[minor] [style] §4.1 Who can fix it; Current: "the shipper re-offers the load down its routing guide and then to the spot market"; Problem: the terms are used before §4.6 defines them; Fix: "the shipper re-offers the load down its **routing guide** (the ordered list of backup carriers per lane, section 4.6) and then to the **spot market**, where the price is set load by load"; Basis: brief, Frame; SCE7 §3.

[minor] [attribution] Sources, Mississippi; Current: "Undated. https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf (opened by SCE12, 28 Nov 2026)"; Problem: unsure 6, no locator; Fix: "Undated. Section VIII, Maintenance and Support, "Service Availability and Restoration" (99.98%, measured monthly; located by the fresh check, 29 Nov 2026). https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf (opened by SCE12, 28 Nov 2026)"; Basis: https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf.

[minor] [label] §4.1 Measure; Current: "On-time receipts from suppliers (WERC's name, as SCE2 §8 read it) [practice]"; Problem: WERC's name is "On Time Receipts - Supplier"; Fix: "On Time Receipts - Supplier (WERC's name, as SCE2 §8 read it) [practice]"; Basis: https://wercmetrics.werc.org/WERC-DC-Measures-Survey-2025.pdf.

[minor] [label] §4.2 Measure; Current: "Percentage of supplier orders received damage free (WERC's name, as SCE2 §8 read it) [practice]"; Problem: WERC's name is "Percent of Supplier Orders Received Damage Free"; Fix: "Percent of Supplier Orders Received Damage Free (WERC's name, as SCE2 §8 read it) [practice]"; Basis: as above.

[minor] [deliverable] Deliverable A row 5, Who can fix; Current: "Nuno records the refusal; who books goods back into stock and credits the customer is not in the register (SCE10 B row 8)"; Problem: the cell has no mark (the deliverable says "Each cell ends with its mark"); Fix: "Nuno records the refusal; who books goods back into stock and credits the customer is not in the register (SCE10 B row 8) [register, SCE8; open]"; Basis: unit, Deliverable intro; case-facts.md SCE8 Nuno row.

[minor] [deliverable] Deliverable A row 16; Current: "Whoever books store transport (not in the register; SCE7 open)"; Problem: no mark; Fix: "Whoever books store transport (not in the register; SCE7 open) [open]"; Basis: as above.

[minor] [accuracy] Glossary F, Agency staff; Current: "Both; their treatment is national law"; Problem: a legal point stated as fact (brief, Safety rules), and incomplete in the EU; Fix: "Both; their treatment is a question for the country's labour ministry or inspectorate (section 2)"; Basis: brief; SCE5 §2.

[minor] [figure] Deliverable A closing line; Current: "and the fixer at a desk in most (this unit's count)"; Problem: a count is claimed and none is given; several fixers are on the floor or split (rows 1, 8, 10, 11, 12, 19, 20); Fix: "and the fixer works mainly at a desk in most (this unit's reading of the cards' field 4, not counted)"; Basis: deliverable A; SCE13 cards' field 4.

[minor] [attribution] Deliverable C row 3; Current: "120 is SCE15's arithmetic"; Problem: the register credits the 120 to SCE16's arithmetic; Fix: "120 is SCE16's arithmetic [register, added by SCE16], repeated in SCE15 §4"; Basis: case-facts.md SCE16 row.

[minor] [accuracy] §4.2 First to know; Current: "so a missing unit can show at the scan"; Problem: the SSCC is matched per logistic unit, so a short inside a case or pallet will not show at that scan; Fix: "so a missing logistic unit (a pallet or case with its own SSCC) can show at the scan; a short inside a unit still needs the count (this unit's reading)"; Basis: SCE10 §3 (GS1 guideline, release 1.3).

[minor] [style] Opening paragraph; Current: "what changes when the volume quadruples and half the people are new."; Problem: Corvane's figures are stated as general (only web volume quadruples; "up to" about 120 of 260); Fix: "what changes when, at Corvane (fictional), web volume quadruples and up to nearly half the people are new to the site."; Basis: case-facts.md; SCE15 §4.

[minor] [label] Deliverable C row 9; Current: "3 days and 30 a week [register, added by SCE18]; 120 in peak is SCE18's untested arithmetic"; Problem: a recommendation resting on case facts alone; the unit's own sourced reason is left out; Fix: "3 days and 30 a week [register, added by SCE18]; 120 in peak is SCE18's untested arithmetic; records drift between counts (ECR report, as SCE4 §5 read it) [independent: stores; applied here by inference]"; Basis: unit §4.5; SCE4 §5.

## Confirmed
- Acocella et al. 2020. Figures as SCE7 §4 read them (full text).
- Ranasinghe et al. 2025. IDEAS abstract.
- Jamili et al. 2025. EconPapers.
- Kim 2018. EUR PDF.
- Grosse & Glock 2013. Metadata at EconPapers.
- Batt & Gallino 2019. INFORMS abstract.
- Bartholdi & Eisenstein 1996. PDF.
- BLS JOLTS, 3 Nov 2026. Release.
- Bartholdi & Hackman. Ch. 3 introduction and §3.1 (PDF).
- de Koster et al. 2007. As SCE4 read it.
- Mississippi RFP 4459. PDF, §VIII.
- GS1 guideline 1.3. As SCE10 read it.
- CMR Art. 30. As SCE7 read it.
- GAO 10.04. As SCE5 read it.
- DeHoratius et al. 2023. EconPapers abstract.
- ECR 2019. PDF, p. 20.
- van de Weerd et al. 2019. Utrecht PDF.
- FMCSA. Page.
- Çeven 2013. Auburn record.
- Scott et al. 2017. INFORMS abstract.
- X12 940. x12.org.
- WERC 2025. PDF.
- NIST SP 800-145. As SCE6 read it.

## Other observations (notes.md; no unit edit)
- Case facts 11 lists only rows 1, 5, 6, 12, 13 and 15 of deliverable C. Rows 10, 14 and 16 are new working owner assignments too: Tobias and Lena write down cut-offs; Ravi holds the old vendor's support contact; Marek and Lena read the measures daily. So are, in deliverable A, row 10 (Tobias's shift stops the parcel), row 12 (Anke's team stops the work) and row 15 (Anke adjusts a client's stock, Olu tells the client). Add them to the notes for the register.
- Unsure 3, 6 and 8 are resolved by the live checks above. Unsure 7 and 10 stay as they are.

DD-SCE2 · fix · 1 error, 7 should-fix, 15 minor
