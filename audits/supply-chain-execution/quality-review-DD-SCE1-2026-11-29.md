---
audit: quality review
unit: DD-SCE1 · Deep dive: the logistics provider's business
course: supply-chain-execution · Supply Chain Execution for Product Teams
model: Opus 5.5 (claude-opus-5-5)
date: 2026-11-29
chat: https://claude.ai/code/session_01KMmgQyVojg4mk2aAVhrMgB
verdict: fix · 2 errors, 6 should-fix, 11 minor
---

The reviewer's final report, verbatim, from its hand-back. Saved before any finding was applied. The reviewer was given the unit as corrected by the fresh check, with no notes, source log or unsure list (its finding S5 on their absence is therefore an artefact of the packet: they are assembled at filing).

claude-opus-5-5
Verdict: DD-SCE1 · fix · 2 error, 6 should-fix, 11 minor

Fresh check of DD-SCE1 ("Deep dive: the logistics provider's business"), 29 Nov 2026, Opus 5.5 (claude-opus-5-5), live search on. Fetches were made only to URLs that a WebSearch in this run returned. GXO's 10-K was read in the boardroomalpha mirror of the same SEC filing (accession 0001852244-26-000007), because search did not return the sec.gov URL itself. The unit as supplied has no Notes section, no source log and no Unsure list (see S5), so there was no unsure list to start from. Writing out/report.md was refused, so this reply is the only copy of the report.

## Findings

[error] [figure] §2.3, figure 1 (matrix); Current: "\"cells\": [\"provider\", \"set in contract\", \"the work against scope\"]"; Problem: the cells "set in contract" (volume risk) and "the work against scope" (what must be counted) for a fixed price appear nowhere in the unit's text. Line 78 says only that "under a fixed price the provider carries cost risk for the agreed scope". A figure adds no fact; Fix: put the reading in the text so the figure traces to it. Replace "under a fixed price the provider carries cost risk for the agreed scope;" with "under a fixed price the provider carries cost risk for the agreed scope, the contract sets what happens when volume leaves that scope, and the system must count the work done against the scope;" (the figure stays as it is); Basis: P41 rule (every label in a figure traced to the unit's text); unit line 78.

[error] [figure] §10, figure 2 (matrix) against the §10 table; Current: "| IT | Ravi, IT director, veto on technical grounds | Dario, system administrator, the nearest named role (SCE11 Tandric card 3) |"; Problem: the figure gives Dario "technical, through Karin" under Can veto and "yes" under Uses daily. It gives Edda and Karin "yes" under Can veto, and Luis, Olu and Priya "yes" under Uses daily. None of these is in DD-SCE1's own text: they are in SCE11 (Tandric cards 1 and 3, Corvane card 1, the closing line of deliverable C) but not in this unit; Fix: "| IT | Ravi, IT director, veto on technical grounds | Dario, system administrator, the nearest named role; can veto on technical grounds, through Karin; works in the systems daily (SCE11 Tandric card 3) |". Also replace "| Who sponsors | Edda, vice-president supply chain, also the operations executive (SCE11 card 1) | Karin, commercial director, who also signs client contracts (SCE11 Tandric card 1) [register] |" with "| Who sponsors | Edda, vice-president supply chain, also the operations executive; can veto (SCE11 card 1) | Karin, commercial director, who also signs client contracts; can veto (SCE11 Tandric card 1) [register] |". Also replace "Priya, freight desk on both sides of each load (SCE13 card 8); the client's portal users (deliverable B) |" with "Priya, freight desk on both sides of each load (SCE13 card 8), each working in the system every day (SCE11 deliverable C); the client's portal users (deliverable B) |"; Basis: SCE11 Card 1 (Edda) and Tandric cards 1 and 3 field 7, and SCE11 line 373 "each works in the system every day", all in filed/SCE11; P41 rule.

[should-fix] [accuracy] §3, "What the filings show"; Current: "Two of the filers mention AI features of their platforms; the course does not treat them."; Problem: all three filings mention AI. C.H. Robinson's Item 1 reads "We have expanded the use of generative and agentic AI in our industry", and its Item 1A also mentions AI. GXO's Item 1A has a section titled "Risks Related to the Use of Artificial Intelligence and Emerging Technologies". RXO's Item 1 names "artificial intelligence and machine learning"; Fix: "All three filings mention AI in their business or risk sections; the course does not treat it."; Basis: https://s21.q4cdn.com/950981335/files/doc_financials/2025/ar/CHRW-2025-Annual-Report-10-K.pdf ; https://www.boardroomalpha.com/sec/gxo-10-k-2026-02-25-0001852244-26-000007 ; https://s201.q4cdn.com/733042408/files/doc_financials/2025/ar/RXO-2025-Q4-10K.pdf

[should-fix] [label] §1, Maloni; Current: "whether the journal is peer-reviewed was not confirmed) [independent, for the review's own synthesis]"; Problem: SCE1's key gives independent only to peer-reviewed research. The unit says peer review was not confirmed, and the journal's own About page does not call it peer-reviewed or refereed: it mentions only an "Editorial Review Board". Under question 4 of the key the grade is practice. The same applies to "only as one factor buyers weigh in choosing a provider [independent]", "[independent, for the classification]" and the glossary's "Maloni 2006 [independent]" (for 3PL and 4PL); Fix: "whether the journal is peer-reviewed was not confirmed) [practice: peer review not confirmed]", and change the other three Maloni grades to [practice]; Basis: SCE1 §10, questions 3 and 4; https://digitalcommons.wayne.edu/jotm/about.html

[should-fix] [vendor] §6; Current: "What the filings say about start-ups."; Problem: the brief says "No vendor receives more space ... than another". GXO is named 19 times, C.H. Robinson 11 and RXO 10. Line 20 admits the imbalance but does not remove it. §6 rests its start-up point on three GXO statements, and its "why speed matters" bullets are the unit's own inference anyway; Fix: cut the paragraph to one statement: "**What the filings say about start-ups.** GXO's liquidity discussion says \"The timing and magnitude of our new contract start-ups can vary\" (Item 7) [vendor-reported]; neither C.H. Robinson's nor RXO's filing, in the parts read, describes start-ups." Delete the Item 1A and Note 2 sentences. Also review §2.3, where GXO alone supplies four of the five models, and say there that the other two filings, in the parts read, do not describe warehouse pricing; Basis: brief, Vendors clause; unit line 20.

[should-fix] [deliverable] Deliverable E, contract-to-cash template; Current: "| 2 | Solution design | ______ (who designs the site and the system) | ______ (forecast activity by type; rules; space and labour assumed) | ______ | ______ |"; Problem: the brief says each template blank must say what goes in it. Many blanks are bare: Common failure and Basis in rows 2 to 13, Who in rows 3 and 6 to 13, and the "Can veto" cells of part 3's rows 1 and 3 in deliverable D; Fix: "| 2 | Solution design | ______ (who designs the site and the system) | ______ (forecast activity by type; rules; space and labour assumed) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, \"register\", or \"working\") |". Make the same additions in every bare cell of rows 3 to 13 (Who: "______ (the person or team at this stage, provider or client side)"), and in D part 3 ("______ (yes, no, or on what grounds, from the buyer card's field 7)"); Basis: brief, deliverables clause ("each blank saying what goes in it").

[should-fix] [coverage] Front matter, §3 and Deliverable intro (missing Notes, source log and Unsure list); Current: "facts this unit adds to the case are listed in its notes"; Problem: the unit points to "its notes" (lines 15 and 252) and to "the source log" (line 82, "in parts (the source log says which)"), but has neither, and has no Unsure list. Every filed unit ends with an Unsure list, and SCE2 to SCE5 also carry "Notes: facts for the case register". Without them, the case assumptions cannot be appended to the register. These are: the tender answered by Karin's team; Anke and Luis in the solution design; activity and per-load pricing with no gain share; cards B1, B2 and 18 employed by the client; card 19's billing function; Karin's conditions. The parts of each filing read cannot be checked either, and flags F218, F230 and F249 have no recorded disposition. If these sections were removed only for this check, restore them and check them against this list; Fix: add, after Sources, "## Notes: facts for the case register" listing each "case assumption" in the unit, and "## Unsure list". The list should give: the filing parts read (C.H. Robinson Item 1, Item 7, statements of operations and auditor's report; GXO Items 1, 1A and 7, Note 2, statements and auditor's report; RXO Item 1, statements and auditor's report); F95 met in part (the eCFR not read); F101 decided (filings give company-wide figures only, no per-load margin; the 2025 study's respondent section read in full, no count); F218 (the unit names three listed providers under the brief's audited-filings clause, pending the owner's decision under F72); F230 (Pinellas items not used: carried or closed); F249 (no Descartes or European-listed filing read: carried); F279 met (parts 3 and 4); Basis: brief ("listed in the notes"; "recorded in the unit's source log with the address, what was read ... and the date"); filed units' structure.

[should-fix] [label] §4, Separate stock; Current: "In the X12 standard's warehouse messages"; Problem: the brief says to name the region where a document differs. X12 is the North American EDI standard, Europe commonly uses EDIFACT, and the unit does not say so; Fix: "In the X12 standard's warehouse messages (X12 is the North American EDI standard; Europe more often uses EDIFACT, SCE10)"; Basis: brief, Regions clause; SCE10 (filed), which treats X12 and EDIFACT.

[minor] [accuracy] §2.3, Selviaridis and Norrman; Current: "semi-structured interviews of 30 managers, 35 documents"; Problem: the abstract reports 30 semi-structured interviews with managers of service providers and sub-contractors, not 30 managers; Fix: "30 semi-structured interviews with managers of providers and sub-contractors, 35 documents"; Basis: https://eprints.lancs.ac.uk/id/eprint/70832

[minor] [vendor] §9; Current: "C.H. Robinson's Navisphere, GXO's cloud warehouse management platform, RXO Connect, a digital brokerage platform."; Problem: naming product platforms edges toward mapping a real vendor's product line and adds nothing the argument needs; Fix: "each names a platform of its own."; Basis: brief, Vendors clause.

[minor] [style] §3, C.H. Robinson; Current: "income from operations $794,961 thousand (2024: $669,141 thousand) [independent: the filer's own figures in the audited consolidated statements of operations, matched at the fresh check on 29 November 2026]"; Problem: process residue in reader-facing text; Fix: "income from operations $794,961 thousand (2024: $669,141 thousand) [independent: the filer's own figures in the audited consolidated statements of operations, read 29 November 2026]"; Basis: Tone clause.

[minor] [style] §3, RXO; Current: "operating loss $79 million (2024: loss of $56 million) [independent: the filer's own figures in the audited consolidated statements of operations, matched at the fresh check on 29 November 2026]"; Problem: same as above; Fix: "operating loss $79 million (2024: loss of $56 million) [independent: the filer's own figures in the audited consolidated statements of operations, read 29 November 2026]"; Basis: Tone clause.

[minor] [coverage] §3, C.H. Robinson; Current: "The filer calls the first figure adjusted gross profit and says it is a non-GAAP measure"; Problem: GAAP is used in the body without a definition (it is defined only in glossary F); Fix: "The filer calls the first figure adjusted gross profit and says it is a non-GAAP measure (one calculated outside US generally accepted accounting principles, GAAP)"; Basis: brief, "define each term on first use".

[minor] [coverage] §3, RXO; Current: "a managed transportation service described as asset-light"; Problem: "asset-light" and "control tower" are not defined on first use (control tower appears again in §8); Fix: "a managed transportation service described as asset-light (owning few or no trucks or buildings)" and, at that bullet's "control tower", add "(a team and screens watching shipments across carriers)"; Basis: brief, "define each term on first use".

[minor] [coverage] §7; Current: "the consignor's name and address"; Problem: "consignor" is not defined in the body; Fix: "the consignor's (the sender's) name and address"; Basis: brief, "define each term on first use".

[minor] [deliverable] Deliverable A, row 11; Current: "Register; SCE15 [case assumption]"; Problem: the row uses nothing from SCE15's case assumptions (12 disputed lines a month, 45 minutes each), so the basis points to a fact that is not there; Fix: "Register; SCE11 Tandric card 1 [working]"; Basis: case-facts.md SCE15 rows; SCE11 Tandric card 1 field 2.

[minor] [accuracy] §1; Current: "The University of Tennessee, which now runs the study with its sponsors"; Problem: the page says the study "comes home" to UT and that research continues in collaboration with its Global Supply Chain Institute. "Runs" stretches that; Fix: "The University of Tennessee, to which the study moved after its founder retired, and whose Global Supply Chain Institute now collaborates on it"; Basis: https://haslam.utk.edu/gsci/news/annual-3pl-study-university-of-tennessee/

[minor] [figure] Deliverable A, figure 3 (flow); Current: "{\"label\": \"Pick and ship\", \"note\": \"picks by client\"}"; Problem: the caption says the stages are drawn from the Stage column, but two labels differ from it: "Pick and ship" (the table has "Pick, pack and ship") and "Renewal" (the table has "Review and renewal"); Fix: "{\"label\": \"Pick, pack and ship\", \"note\": \"picks by client\"}", and change "{\"label\": \"Renewal\"" to "{\"label\": \"Review and renewal\""; Basis: deliverable A table; P41 rule.

[minor] [label] §7, the rule's status; Current: "(FMCSA, docket FMCSA-2023-0257 page, read 29 November 2026) [practice: the agency's account]"; Problem: the docket page gives the regulator's own text of the proposal. SCE1's key question 3 grades a regulation's text as independent "for what it says", as the unit does for the Federal Register notice. The grades are inconsistent, and the page also has no URL inline; Fix: "([FMCSA, docket FMCSA-2023-0257 page](https://www.fmcsa.dot.gov/regulations/docket-no-fmcsa-2023-0257-rin-2126-ac63-transparency-property-broker-transactions), read 29 November 2026) [independent, for what the proposal says]"; Basis: SCE1 §10, question 3.

## The seven passes

**(1) References exist and match.** All 20 Sources entries were found by search. I checked them against the issuer's or a repository record (Crossref was not queried directly).
- Andersson & Norrman 2002: PASS (Lund record: EJPSM 8(1) 3–14, DOI 10.1016/S0969-7012(01)00018-1).
- C.H. Robinson 10-K 2025: PASS.
- FMCSA docket page: PASS (the page shows no date).
- Federal Register 2025-02707: PASS (90 FR 9702; comment period reopened 30 days to 20 March 2025; original NPRM 89 FR 91648, 20 Nov 2024).
- GXO 10-K 2025: PASS (mirror, same accession number).
- HKQF LOCUOM402B: PASS (level 4; sea freight, air freight and express; no date).
- Jamili et al. 2025: PASS (IISE Trans. 57(3) 336–350, DOI matches).
- LII §371.3: PASS.
- Lukassen & Wallenburg 2010: PASS (DOI 10.2307/40904872).
- Maloni 2006: PASS (both DOIs appear on the journal page, as the unit notes; the article prints …900).
- Marasco 2008: exists (IJPE 113(1) 127–147, May 2008, PII S0925-5273(07)00249-6). The DOI 10.1016/j.ijpe.2007.05.017 is unverifiable: a search for it returned no record, and the unit already says it was not confirmed.
- MIT CTL 2023: PASS (Oleksyn & Kook, 7 Mar 2023).
- NTT DATA 2026 landing page: PASS.
- NTT DATA 2027 page: PASS (dated 6 Oct 2026, gated, no edition number).
- 2025 3PL Study: PASS (29th annual; sponsors NTT DATA and Penske; Langley founder). The subtitle "Navigating Change: …" was not confirmed.
- RXO 10-K 2025: PASS.
- Selviaridis & Norrman 2014: PASS (SCM 19(2) 153–172; the DOI resolves per search).
- Selviaridis & Spring 2007: PASS (IJLM 18(1) 125–150; the DOI resolves per search).
- TU Darmstadt SyD3: PASS (May–December 2019; partners DB and Schenker, left unnamed in the unit).
- University of Tennessee page: PASS (8 June 2026).

**(2) Claims against sources.**
- C.H. Robinson: revenues 16,232,763 / 17,724,956; purchased transportation 12,235,163 / 13,719,935; purchased products 1,268,190 / 1,240,007; income from operations 794,961 / 669,141; Deloitte, Minneapolis, 13 Feb 2026; "We purchase most of our truckload services … on a spot market, or transactional basis"; "Most of our contractual rate commitments are for one year or less"; the Managed Solutions shipper's-agent sentence; adjusted gross profit as a non-GAAP measure; profit from the difference between what it charges and what it pays: all PASS.
- GXO: revenue 13,178 / 11,709; operating income 245 / 218; KPMG, 25 Feb 2026; Note 2 fixed component "represents reimbursement for warehouse, technology and equipment costs", recognised straight-line; variable component "is recognized over time based on the level of activity"; cost reimbursement, per-unit and time-and-materials; performance-metric adjustment; "ranging from a few months to a few years"; acquisition and fulfilment costs amortised over the term; Item 7 "cost-plus contracts (open book contracts)" and "closed book or hybrid contracts"; "vast majority … long-term in nature"; leases "generally align with contract length"; "timing and magnitude of our new contract start-ups can vary"; Item 1A on time, operational focus and capital, shelving and racking; cloud WMS platform: all PASS.
- RXO: 5,742 / 4,550; cost 4,611 / 3,565; operating loss (79) / (56); Deloitte, Charlotte, 9 Feb 2026; "operates as an intermediary between shippers and carriers"; "We price our service on either a contract or a spot basis"; "non-exclusive, one-year, renewable agreement"; managed transportation asset-light, with load planning and procurement, performance monitoring and control tower; RXO Connect; no customer contract length: all PASS.
- Arithmetic:
  - C.H. Robinson: 2,729,410 = 16.8% (2024: 15.6%); operating income 4.9% / 3.8%.
  - GXO: 1.9% / 1.9%.
  - RXO: 1,131 = 19.7% (21.6%); operating loss 1.4% / 1.2%.
  - Onboarding delay: 1/104 ≈ 1%, 1/156 ≈ 0.6%.
  - Study respondent shares: 44 + 9 + 27 = 80.
  - All PASS.
- 2025 study:
  - Outsourcing and respondents: 82% and 61% (p. 12); survey closed July 2024; 44% / 9% / 27%; US 73%, Europe 58%; no count. All PASS.
  - Technology: 68/54/53/53, 55% and 87% (pp. 4, 12–13). All PASS.
- 2026 landing page: 57% satisfied, 88% successful relationships, no sample. PASS.
- UT page: 31st edition, no count. PASS ("runs" is a stretch, see minor finding).
- Maloni: Murphy & Poist definition; "late 1980's"; the functions table (Table 4); 4PL "has not seemed to gain significant traction"; $65–70 billion and 80% (2004 sources, Lieb & Bentz among them); Table 2 technology citing Lieb & Randall 1996; Table 5 cost and service, with cost governing initial selection and service renewals; asset versus non-asset model in Table 5; technology in Table 5: all PASS.
- Selviaridis & Spring: 114 papers, 1990–2005, empirical-descriptive, survey-dominant, agenda on design, implementation and 4PL. PASS.
- Marasco: 152 articles, 1989–2006, 33 journals. PASS.
- Andersson & Norrman: purpose and conclusion. PASS.
- Lukassen & Wallenburg: price model central; contracts "often fail to govern the relationship"; "wrong or misleading incentives"; no models listed. PASS.
- Selviaridis & Norrman: two cases (food retail, automotive), 35 documents, four factors. PASS; the 30-interviews wording is a minor finding.
- MIT CTL: pain/gain versus value-sharing (two-thirds of pay on cost KPIs); difference-in-differences on cost per pallet; "found no causal link"; no sample. PASS.
- HKQF: requirements, check against every requirement, avoid overlap, new technologies with IT and operations, own resources. PASS.
- TU Darmstadt: "There is no structured and standardised decision support"; simulation under uncertain demand; Solution Design. PASS.
- Jamili: low-demand clients share, high-demand clients dedicated; depends on warehouse and similarity of products and picking. PASS.
- LII §371.3: (a) six items; (b) three years; (c) right to review; history note 62 FR 15421, Apr. 1, 1997; no currency date. PASS.
- FMCSA docket page: electronic records; itemised charges with description, amount and date; payment dates shipper to broker and broker to carrier; 48 hours. PASS.
- Federal Register notice: PASS. My searches also found no final rule and no supplemental proposal on federalregister.gov.
- Cross-references to filed units were checked against filed/: SCE7 B rows 2, 4, 8, 10, 11; SCE10 B rows 11, 12, 14; SCE11 Corvane cards 1 and 4 and Tandric cards 1 to 4; SCE11 §4; SCE13 cards 5, 7, 8, 9 and K1/K2/K4/K5/K6/K9; SCE14 cards 14 and 15, A rows 1, 3, 6–9 and deliverable D (carried unchanged apart from the stage column and a dropped internal "(section 2.1)"); SCE18 §6 and deliverable B parts 3 and 4 (column heads match); SCE8 card 5; Evangelista et al. as SCE8 read them; Brown et al. as SCE11 read them; §13102(2) as SCE7 read it. All PASS.

**(3) Grades against SCE1's key.**
- Most grades are correct.
- Filings follow the SCE16 rule as SCE16 and SCE17 applied it: audited statements and notes independent, Items 1, 1A and 7 vendor-reported. This is consistent with the course.
- The 2025 and 2026 studies are vendor-reported (sponsored). Correct.
- The MIT capstone, the TU Darmstadt page and the HKQF standard are practice. Correct.
- Wrong: Maloni is graded independent although peer review is unconfirmed (should-fix), and the FMCSA docket page is practice while the Federal Register notice is independent (minor).

**(4) Vendors.**
- No software vendor is named, and no real or fictional product is used for Tandric.
- Three listed logistics providers are named, only to attribute dated statements from their filings; the brief's margins clause anticipates this. None is assessed, ranked, compared or recommended, and no private figures appear.
- Defects:
  - GXO gets more space than the other two (should-fix).
  - §9 names product platforms (minor).
  - Naming providers at all still rests on the owner's open decision under F72/F218, which the unit should record (S5).
- No fictional vendor is tied to a real one. Halvern does not appear.

**(5) The case against case-facts.md.**
- Tandric's register facts are used correctly: nine clients, 7 + 2, no trucks, activity rates, margin, two to three years, within weeks, the three known troubles, the three systems, and the six people with their roles.
- Earlier units' added facts are used correctly: the tenth client (SCE14), K6 and K10, cards 14 and 15, Olu as analyst (SCE8), and the client portal.
- "(fictional)" labels are on first use, including Corvane in §10.
- The new case assumptions are labelled in place but not listed in any Notes section (S5).
- The case is never used as evidence ("evidence of nothing", §3).

**(6) Scope and tone.**
- AI: one sentence, but factually wrong (should-fix).
- No interview framing, no method teaching, nothing about the Project's owner or his employer.
- No "not X but Y" constructions were found.
- Regions: US/Europe handled in §7, Hong Kong labelled, X12 region missing (should-fix).
- Terms missing a definition on first use: non-GAAP, asset-light, control tower, consignor (minor).
- Process residue: "matched at the fresh check" (minor).

**(7) Deliverable and figures against the brief.**
- Contract-to-cash flow: built in full for Tandric and its tenth client, with Stage, Who, What the system must record and Common failure (plus Basis); 13 rows. PASS.
- Buyer cards B1 and B2 and role cards 16 to 19 for the roles a provider adds: PASS.
- Effort lines carried from SCE14 (F210): PASS.
- Deep-dive rows for SCE18 parts 3 and 4 (F279): PASS.
- Templates: present, but many blanks do not say what goes in them (should-fix).
- Glossary: PASS.
- "On a site visit" (8 items) and "Self-check" (8 questions) are present and agree with the body. All eight answers were checked against §§1–10; Q2, Q5 and Q6 were checked against the sources too.
- Figures:
  - Figure 1, matrix, §2.3: the kind fits and the caption names the section and sources; FIX (cells not in the text).
  - Figure 2, matrix, §10: the kind fits and the caption is good; FIX (veto and daily-use cells not in DD-SCE1's text).
  - Figure 3, flow, deliverable A: the kind fits and the caption is good; FIX (minor: two labels differ from the Stage column).

## Brief, flags and length

- **Brief coverage.**
  - Covered: 3PL and the literature on its growth and kinds; the tender, solution design and pricing models (activity, transaction, cost-plus, gain share, plus fixed price), each sourced; margins and contract lengths from audited filings and the annual study, dated; the multi-client site (rules, stock, labour); billing and what the record must hold; onboarding speed; broker and managed transport and the margin on a load; the client as a second set of users; the system as part of what is sold; committee and roles against SCE11 and SCE13.
  - Thin: solution design (two minor sources, as the unit says) and the growth literature (no growth rate, as the unit says).
- **Length.** The body (lines 11–249, viz JSON excluded) is 5,992 words, within 2,000–6,000 but at the ceiling. It is 5,448 without "On a site visit" and "Self-check". The fixes above add about 150 words. If the body may not go over 6,000, cut the §6 GXO material (should-fix S3) to balance.
- **Flags naming DD-SCE1.**
  - F95: met in part in the body (Federal Register read; LII copy of §371.3 with no currency date; eCFR not read; the trade-press report is named only as unconfirmed).
  - F101: dealt with (filings give company-wide margins only; the study's respondent section read in full, no count).
  - F210: dealt with (deliverable C).
  - F218: not recorded; the unit names providers while the owner's decision is open (S5).
  - F230: not used and not recorded (S5).
  - F231: no action needed (the unit has no italic grades line, as in SCE15 and SCE16).
  - F249: not dealt with: no Descartes or European-listed filing was read, and it is not recorded (S5).
  - F279: dealt with (parts 3 and 4; the brief names no other parts).
  - F102 does not name DD-SCE1.

## Claims I could not verify

- That GXO's filing "uses the term [contract logistics] for its business" (§1). Not in the excerpts returned.
- Maloni's alias "also called a lead logistics provider" (§1). The fetch did not confirm the phrase.
- Marasco's DOI 10.1016/j.ijpe.2007.05.017. No record returned by search.
- The 2025 study's subtitle as given in Sources.
- Whether FMCSA sent a supplemental proposal for review in August 2026 (the unit marks it unconfirmed), and the eCFR currency of §371.3.
- Claims cited "as SCEn read it" were not reopened: Rodrigue 6th ed.; Evangelista et al. 2013; Brown et al. 2002; Gartner 2022 WMS reprint (W26); Bartholdi & Hackman (W29); X12 940/945; 49 U.S.C. §13102(2); FIATA; Acocella et al. 2020. I checked only that the filed units say what DD-SCE1 attributes to them.
- C.H. Robinson's "they allow for renegotiation" was confirmed only as a paraphrase in the fetch result.

Verdict: DD-SCE1 · fix · 2 error, 6 should-fix, 11 minor
