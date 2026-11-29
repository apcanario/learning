---
audit: fresh check
unit: DD-SCE1 · Deep dive: the logistics provider's business
course: supply-chain-execution · Supply Chain Execution for Product Teams
model: Opus 5.5 (claude-opus-5-5)
date: 2026-11-29
chat: https://claude.ai/code/session_01KMmgQyVojg4mk2aAVhrMgB
verdict: fix · 1 errors, 9 should-fix, 12 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: DD-SCE1 · fix · 1 error, 9 should-fix, 12 minor

Model: claude-opus-5-5 (Opus 5.5). Fresh check, isolated context, did not see the unit written. Live search on, 29 Nov 2026. Every URL fetched was first returned by a WebSearch in this run.

No reference fails to exist. All 19 Sources entries were found at a publisher, repository, issuer or regulator page.

## Findings

[error] [accuracy] §10 table, "Standing conflicts"; Current: "K1 to K5 and K9 (SCE13)"; Problem: K3 is Ostrel's (Sofia against Ilse). Corvane's conflicts are K1, K2, K4, K5 and K9; Fix: "K1, K2, K4, K5 and K9 (SCE13; K1 also involves Ostrel's Ilse)"; Basis: SCE13 deliverable C.

[should-fix] [accuracy] §2.3 "By transaction"; Current: "C.H. Robinson's filing says it buys most of its truckload services from contracted carriers "on a spot market, or transactional basis""; Problem: this is the buy side. It does not show how clients pay the provider, so citing it for that model stretches the source; Fix: "C.H. Robinson's filing says that on the buying side it purchases most of its truckload services "on a spot market, or transactional basis", even where its customer terms are contractual"; Basis: CHRW 10-K 2025, Item 1 (https://s21.q4cdn.com/950981335/files/doc_financials/2025/ar/CHRW-2025-Annual-Report-10-K.pdf).

[should-fix] [accuracy] Self-check 3; Current: "by transaction (C.H. Robinson's and RXO's spot pricing)"; Problem: as finding 2; Fix: "by transaction (RXO's contract or spot pricing; C.H. Robinson's spot buying from carriers)"; Basis: RXO and CHRW 10-Ks, Item 1.

[should-fix] [staleness] §1; Current: "The *2026* study is gated behind a marketing form"; Problem: NTT DATA's page for "The 2027 Third-Party Logistics Study" (the 31st edition the UT page announces) is dated 6 Oct 2026 and gated. The unit never names it; Fix: "The *2026* study is gated behind a marketing form, and so is the *2027* study (the 31st edition), whose NTT DATA page is dated 6 October 2026 and was not read beyond that page"; Basis: https://www.nttdata.com/en-us/insights/reports/the-2027-third-party-logistics-study?utm_id=3PLStudy. Add it to Sources and the source log.

[should-fix] [staleness] §7; Current: "No final rule or supplemental proposal was found on the Federal Register pages read;"; Problem: FreightWaves (29 Aug 2026) and CCJ (31 Aug 2026) report that FMCSA sent a supplemental proposal on RIN 2126-AC63 to OIRA on 27 Aug 2026. Trade press may be named only as the claim under examination. reginfo.gov was refused in this run too; Fix: "No final rule or supplemental proposal was found on the Federal Register pages read; trade press reported in late August 2026 that FMCSA had sent a supplemental proposal to the White House's regulatory office for review, a report not confirmed at reginfo.gov here;"; Basis: FR 2025-02707 page (no later document listed). Carry the same caveat into notes Contradiction 2.

[should-fix] [label] §3 C.H. Robinson; Current: "[independent: the filer's own figures, as the results table in Item 7 reports the statement's line items; the audited statement itself was not in the part read]"; Problem: the unit's own rule grades Item 7 vendor-reported. I read the audited statements of operations (characters 200k–300k) and all eight figures match, which resolves unsure item 1; Fix: "[independent: the filer's own figures in the audited consolidated statements of operations, matched at the fresh check on 29 November 2026]"; Basis: CHRW 10-K Item 8.

[should-fix] [label] §3 RXO; Current: "[independent: the filer's own figures, as the extraction read gave them from the statements or the results table]"; Problem: the audited statements and the Item 7 table both give the six figures, which resolves unsure item 2; Fix: "[independent: the filer's own figures in the audited consolidated statements of operations, matched at the fresh check on 29 November 2026]"; Basis: RXO 10-K, characters 100k–200k.

[should-fix] [vendors] Opening rules; Current: "Three listed logistics companies are named below, and only as the filers of the filings read (section 3)."; Problem: the notes justify the naming under rule 5's second route, a dated list taken from an audited filing. No filing supplies a list; the writer chose the three. The naming does pass the first route (dated public statements, Items 1/1A/7 graded vendor-reported) and SCE16's precedent; Fix: "Three listed logistics companies are named below, and only to attribute what their dated filings say (section 3): their descriptions graded vendor-reported, their audited figures independent, as SCE16 did for two listed software vendors. They are not a list taken from any report; they are the filings this unit's searches returned."; Basis: brief, Vendors; SCE16 line 17 and §3. F72's text is not in the packet.

[should-fix] [label] Writer rule 1, repository and index records (Selviaridis & Spring, Marasco, Andersson & Norrman, Lukassen & Wallenburg, Selviaridis & Norrman, Jamili et al.); Current: "Selviaridis and Spring reviewed 114"; Problem: the brief requires the publisher's page, the DOI address or the issuing body's page. These six were read at Lancaster, Lund, IRIS, IDEAS and EconPapers. I re-read all six records and the paraphrases match; Fix: owner's decision (notes Needs 7). If accepted, add "(read at a repository record, which the course accepts for an abstract)" to the first such citation. If not, delete the six research lines and their uses in card B2 field 3, card 17 and the glossary; Basis: brief, sourcing.

[should-fix] [length] §1; Current: "Its respondent section, read in full, gives the respondents as shares, not as a count: shippers that use 3PLs 44%, shippers that do not 9%, 3PL or 4PL providers 27%; typically vice-presidents, directors and managers; shippers in the US 73%, Europe 58%, Canada 42% and Asia 32% (respondents could name several regions); 3PLs in the US 66% and Europe 32%; 37% of shippers and 34% of 3PLs with annual sales of $1 billion or more [vendor-reported]."; Problem: the body runs to about 6,530 words (without viz JSON) against 2,000–6,000. The rest of the overage is the owner's call; Fix: "Its respondent section, read in full, gives the respondents as shares, not as a count: shippers that use 3PLs 44%, shippers that do not 9%, 3PL or 4PL providers 27%; shippers most often in the US (73%) and Europe (58%), with several regions allowed [vendor-reported]."; Basis: brief; 2025 Study, About the Respondents.

[minor] [vendors] Opening rules; Current: "Each is given in the same form, with the same fields; no comparison is drawn between them, and none is assessed or recommended."; Problem: across §§2.3, 6 and 9 GXO is quoted far more than the other two, and the brief says no vendor receives more space; Fix: append " GXO is quoted more often in sections 2.3 and 6 only because it is the one filer of the three whose filing describes warehouse contracts."; Basis: brief, Vendors.

[minor] [label] §1; Current: "and Maloni notes it had not gained much traction by 2006 [independent]"; Problem: the source says "has not seemed to gain significant traction". That is an observation with no measurement, so key question 4 grades it practice; Fix: "and Maloni observes that it had not seemed to gain significant traction by 2006 [practice: no measurement given]"; Basis: Maloni PDF; SCE1 §10.

[minor] [attribution] §9; Current: "(2006, Table 2, citing Lieb and Randall 1996 and others)"; Problem: Table 2 cites no sources; the text does; Fix: "(2006, Table 2; the text cites Lieb and Randall 1996)"; Basis: Maloni PDF.

[minor] [attribution] §2.3; Current: "In GXO's audited revenue note"; Problem: the quotations are in Note 2, "Basis of Presentation and Significant Accounting Policies". Note 3 is GXO's Revenue Recognition note; Fix: "In GXO's audited accounting-policies note (Note 2, its revenue-recognition policy)"; Basis: GXO 10-K, SEC copy.

[minor] [figure] §3 GXO; Current: "(auditor KPMG LLP)"; Problem: the field parity the unit claims is broken; the other two give report dates; Fix: "(auditor KPMG LLP, report dated 25 February 2026)"; Basis: GXO 10-K auditor's report.

[minor] [label] Card 18 field 6; Current: "(SCE10 B row 14 [register])"; Problem: the register logs that row as working; Fix: "(SCE10 B row 14 [working])"; Basis: case-facts.md, SCE10 Tandric rows 12–14.

[minor] [deliverable] Card B1 field 6; Current: "| 6 | Asks in a solution presentation | Show me"; Problem: SCE11's field 6 is "Asks in a demonstration", and the rename is not stated; Fix: "| 6 | Asks in a solution presentation (SCE11's "Asks in a demonstration", for a service purchase) | Show me"; Basis: SCE11 deliverable A.

[minor] [accuracy] §7; Current: "In Europe the comparable business is commonly sold as forwarding (FIATA, as SCE7 read it) [practice]"; Problem: SCE7 sourced FIATA's description of forwarding, not "commonly sold as"; its table says "No legal term sourced here"; Fix: "In Europe and internationally, FIATA describes forwarding as a wider service that can include arranging carriage (as SCE7 read it) [practice]; whether a European desk like Tandric's is sold as forwarding is this unit's inference"; Basis: SCE7 §1.

[minor] [style] §7; Current: "If the carrier refuses a tender and the load goes down the routing guide"; Problem: "routing guide", "GAAP", "consignor" and "control tower" are undefined; Fix: "If the carrier refuses a tender and the load goes down the routing guide (the ordered list of carriers for a lane, SCE7 §3)", plus glossary lines for routing guide, consignor and GAAP; Basis: brief, Frame.

[minor] [label] §4; Current: "(as SCE6 read it, reprint) [analyst]"; Problem: the key requires the reprint-licence note, and SCE6 W26 is not cited; Fix: "(SCE6 W26, as SCE6 read it in a reprint; vendors license Gartner's reprints) [analyst]"; Basis: SCE1 §10 question 2.

[minor] [attribution] Card 19 field 6; Current: "a rate set up wrongly at onboarding (SCE14 A row 3)"; Problem: SCE14 A row 3's failure is an activity "not set up"; Fix: "a billable activity or rate not set up at onboarding (SCE14 A row 3)"; Basis: SCE14 A row 3.

[minor] [references] Sources, Maloni; Current: "(published version read at https://core.ac.uk/download/225001217.pdf)"; Problem: the journal's own page gives DOI 10.22237/jotm/1143849840 in its DOI field and …900 in its citation; the PDF prints …900. Crossref was not reachable; Fix: "(published version read at https://core.ac.uk/download/225001217.pdf; journal page https://digitalcommons.wayne.edu/jotm/vol17/iss1/14, which also shows DOI 10.22237/jotm/1143849840; the DOI given is the one printed on the article)"; Basis: digitalcommons.wayne.edu/jotm/vol17/iss1/14.

Note with no exact edit: the MIT source is a press release; the thesis is at https://dspace.mit.edu/handle/1721.1/142920 (returned by search, not opened).

## The seven passes

(1) **References exist and match.** All 19 exist.
- Matches on authors, title, journal, year, volume, issue and pages: Selviaridis & Spring 2007, Marasco 2008, Andersson & Norrman 2002, Selviaridis & Norrman 2014, Jamili et al. 2025, Lukassen & Wallenburg 2010.
- Maloni matches except for its DOI (finding 22).
- Crossref was not reachable. The unit's DOI is confirmed where a record gives one (Andersson & Norrman, Jamili, Lukassen at RePEc).
- The study, UT, landing, HKQF, TU Darmstadt, MIT, LII, FR and FMCSA pages, and the three 10-Ks (auditors and dates) all match.
- Sources has 19 entries and so does the log.

(2) **Claims against sources.** Every cited claim was re-opened. Stretches are in findings 2, 13, 14, 18 and 21. Everything else holds; see Confirmed.

(3) **Grades.** The sponsored study is graded vendor-reported, Items 1, 1A and 7 vendor-reported, audited figures independent, and abstract-only readings are labelled. Faults are in findings 6, 7, 12, 16 and 20. Maloni's independent grade depends on whether the journal is peer-reviewed, which is not confirmed (unsure item 6 stands).

(4) **Vendors.**
- No real vendor is assessed, ranked, recommended or mapped. Navisphere and RXO Connect are named only as the filers' own descriptions, graded vendor-reported.
- No private company's figure appears. The TU Darmstadt partner (DB Schenker) is not named, and GXO's mentions of SAP and Oracle are not repeated.
- No fictional vendor is used or tied to a real one.
- C.H. Robinson, GXO and RXO: the naming passes rule 5's first route and SCE16's precedent, not the second route the writer claims (finding 8). Space balance: finding 11.
- The margins set side by side in §3 are what the brief asks for and are disclaimed; accepted.

(5) **The case.** Every Tandric fact matches case-facts.md: setting, people, the tenth client from SCE14, deliverables A–C. "(fictional)" appears on first use for Tandric (§1) and Corvane (§10). Added facts are in notes 1–9. The case is never used as evidence. One grade slip: finding 16.

(6) **Scope and tone.** AI appears in one sentence (§3). No interview framing and no method teaching. A grep for the owner and employer found nothing. No "not X but Y". Legal points are put as questions. Regions are marked. Term gaps are in finding 19.

(7) **Deliverable and figures.** A (13 rows), B (B1, B2 and cards 16–19), C, D, E and F are in full. The templates' blanks say what goes in them, which matches the brief's wording. "On a site visit" is present. The Self-check agrees with the body except item 3 (finding 3).
- Fig 1 (matrix, §2.3): every label traces to §2.3's text; the caption names its sources and says the risk columns are the unit's reading; the kind fits. PASS.
- Fig 2 (matrix, §10): traces to the §10 table and SCE11/SCE13; the caption is complete; the kind fits. PASS.
- Fig 3 (flow, deliverable A): all 13 steps and notes trace to the table; the kind fits. PASS.

**Word count.** About 6,530 words (6,877 with viz JSON); see finding 10.

**Flags.**
- F95: met in part and stated in §7; reginfo.gov was refused in this run too.
- F101: decided in the notes and applied in §3.
- F230: proposed close.
- F249: carried; the filings are stated as US-only.
- F279: deliverable D; confirmed by SCE18 §6 and template line 468.
- F210: deliverable C plus notes Contradiction 1.
- F158: cards 16 and 17 set; notes Contradiction 3 is correct.

**Part 8.** Every line passes except as noted:
- grades: findings 6, 7, 12, 16 and 20
- analyst licence note: finding 20
- vendor-naming basis: finding 8
- Sources against records: finding 22
- Self-check: finding 3
- not checkable from the packet: the course's common-claims list and kit/private_terms.py (grep found nothing)
- the UT, TU Darmstadt and MIT pages are not on the listed source types but are graded practice; acceptable.

## Confirmed (29 Nov 2026)
- **Maloni 2006** (core.ac.uk PDF): Murphy & Poist definition; late 1980s; $65–70bn (eyefortransport 2004); ~80%; Table 4 functions; Table 5 technology and asset vs non-asset; cost and service; Lieb & Bentz first selection vs renewal; 4PL/LLP.
- **Selviaridis & Spring:** 114 papers, 1990–2005, findings and call (Lancaster ePrints).
- **Marasco:** 152 articles, 1989–2006, 33 journals (EconPapers).
- **2025 Study:**
  - 29th edition; 82% and 61% (p. 12)
  - respondent shares 44/9/27; regions 73/58/42/32 and 66/32; $1bn+ 37/34%
  - closed July 2024; no total count
  - must-haves 68/54/53/53; 55% control tower; 87% satisfied (p. 4)
  - sponsors NTT DATA and Penske
- **UT page, 8 Jun 2026:** 31st edition; no count; Langley quote; GSCI collaboration.
- **2026 landing page:** 57% satisfied; 88% successful; no sample; gated.
- **Andersson & Norrman:** purpose and abstract points (Lund).
- **HKQF LOCUOM402B:** all points; no issuer or date.
- **TU Darmstadt SyD3:** May–Dec 2019; quotation; simulation; Solution Design.
- **Lukassen & Wallenburg:** price model central; wrong incentives (IDEAS).
- **GXO 10-K:**
  - $13,178m / $11,709m revenue; $245m / $218m operating income (audited)
  - KPMG, 25 Feb 2026
  - Note 2 quotations and terms
  - Item 7 contract types, long-term, leases, "start-ups can vary"
  - Item 1A time, focus and capital
  - cloud platform; contract logistics
- **CHRW 10-K:** all eight figures (audited and Item 7); Deloitte, 13 Feb 2026; spot buying; one year or less; Managed Solutions as agent with a fee; non-GAAP label; earns the difference; Navisphere.
- **RXO 10-K:** six figures (audited and Item 7); Deloitte, 9 Feb 2026; intermediary; contract or spot; one-year renewable; managed transportation; RXO Connect.
- **Arithmetic:** 2,729,410; 16.8, 15.6, 4.9, 3.8, 1.9, 19.7, 21.6, 1.4 and 1.2%; 1.0 and 0.6% per week. All correct.
- **Selviaridis & Norrman:** two cases, 30 interviews, 35 documents, four factors.
- **MIT, 7 Mar 2023:** Oleksyn & Kook; FMCG company; two-thirds of pay on cost KPIs; difference-in-differences; "no causal link"; no sample size.
- **Jamili et al.:** all abstract points.
- **LII §371.3:** (a)(b)(c); history to 1 Apr 1997.
- **FR 2025-02707:** 90 FR 9702; to 20 Mar 2025; NPRM of 20 Nov 2024; no later document.
- **FMCSA page:** electronic, itemised, payment dates, 48 hours.
- **Filed-unit pointers found right** (apart from findings 1, 16, 17, 20 and 21):
  - SCE1 §5, §10
  - SCE7 §1, §3, §4; B rows 2, 4, 8, 10, 11
  - SCE8 §4; card 5
  - SCE10 940/945; B rows 11, 12, 14
  - SCE11 §4; cards 1–4; forms A and D; roles 3.1, 3.4, 3.7
  - SCE13 cards 5, 7, 8, 9; K1, K6; D
  - SCE14 cards 14 and 15; A rows 1, 3, 6–9; D (carried unchanged except the stage column); E; K10
  - SCE6 W29; B&H §4.6.1
  - SCE16 rule; SCE18 §6, template parts 3 and 4; SCE15 rows
- **Internal pointers:** all §§ and row pointers are right.

## Could not verify
- Whether *Journal of Transportation Management* is peer-reviewed.
- Crossref records for any DOI. Maloni's DOI is ambiguous; Marasco's and Selviaridis & Spring's DOIs are not shown on the records opened.
- Whether Maloni's Table 4 credits each function to earlier studies.
- GXO Item 1A: "shelving, racking and other warehousing systems".
- GXO Item 7: the sentence on fixed-price profit against estimates.
- CHRW: "from contracted carriers".
- The reginfo.gov record for RIN 2126-AC63 (fetch refused) and the supplemental proposal's status.
- The 2026 and 2027 study reports (gated).
- HKQF's issuer and date.
- Sources cited "as SCEn read it" (§13102, FIATA, Rodrigue, Evangelista, Gartner 2022, B&H, X12, Brown et al.); checked only against the filed units.
- F72, writer rule 5 and the common-claims list are not in the packet.
- The other 20% of the 2025 study's respondents.
