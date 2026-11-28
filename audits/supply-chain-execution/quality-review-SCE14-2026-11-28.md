---
audit: quality review
unit: SCE14 · Implementers and administrators
course: supply-chain-execution · Supply Chain Execution for Product Teams
model: Opus 5.5 (claude-opus-5-5)
date: 2026-11-28
chat: https://claude.ai/code/session_01KMmgQzMe8qwXyeLryD2JaE
verdict: keep · 0 errors, 4 should-fix, 12 minor
---

The reviewer's report, verbatim (the agent wrote it to its own packet folder; the main chat saved it here). Saved before any finding was applied. Run for F151, on SCE14 as corrected by the fresh check. The packet held the unit without its unsure list, the notes and the source log, so the finding that the unit has no unsure list and the bibliography flags are not findings against the filed unit.

Model: claude-opus-5-5

# Quality review: SCE14 "Implementers and administrators" (W-SCE14, F151)

Reviewer: a fresh Opus agent. I was not shown the writing, any earlier check or the chat's reasoning. I edited nothing in the unit. Live search was used. Every fetched URL was one that a search in this agent returned verbatim.

## Pass 1 · References exist and match

I opened 25 of the 26 Sources entries at the publisher or issuing body. The one I could not open is Hohpe & Woolf: the fetch was refused, so it is not checked. Every entry I opened exists and matches the record on author, title, venue, date, volume, pages and DOI where they apply:

- Abendroth et al. 2024 (ICEIS vol. 1, 17–27, doi 10.5220/0012305500003690)
- Alabama ABC RFP, 17 July 2024
- Bartholdi & Eisenstein, 1 August 1996
- Bartholdi & Hackman, release 0.98, revised 28 August 2017
- Birmingham's RFP Section 4
- Gartner's press release of 12 July 2022
- Gartner MQ TMS: 30 March 2026, G00832918, Johns, Sanchez Duran, Jain
- Gartner MQ WMS: 1 June 2022, G00755323, Tunstall, Klappich, Narang
- Gartner Peer Insights DOM page: title matches, "Updated July 2025"
- Grosse & Glock 2013: JMTM 24(6), 850–872
- GS1 reference card (undated)
- GS1 Logistic Label Guideline, release 1.3, July 2019
- He & King 2008: JMIS 25(1), 301–331. No DOI is shown on the editorial site, as the unit says.
- Howcroft & Light 2008: JEIM 21(6), 597–615
- Jalkala & Salminen 2009, Marseille
- Light 2001: 13(6), 415–429, doi 10.1002/smr.240. The Utah index gives the journal as "Journal of Software Maintenance and Evolution: Research and Practice"; the Salford record gives "Journal of Software Maintenance: Research and Practice". This is the discrepancy F58 already records.
- Light et al. 2000: ECIS 2000, paper 180
- NIST SP 800-145, September 2011
- Mississippi Attachment A to RFP 4459
- Olson et al. 2012: LNBIP 105, 64–74, eds Møller & Chaudhry
- Pinellas RFP 24-01, 12 January 2024
- Staudt et al. 2026: *Production* 36, e20250126, doi 10.14488/1980-5411.20250126
- UN/CEFACT Rec. 20: TRADE/CEFACT/2001/20, 15 January 2001
- VITA 24.3.1 (undated)
- Washington DES RFI, 7 February 2024
- X12 "About X12", 940 and 945

Every source cited in the body is listed, and every listed source is cited. Result: PASS, except Hohpe & Woolf, not checked.

## Pass 2 · Claims against sources

Each cited claim was read at the source.

**PASS: Mississippi.**
- All in Section V: the preliminary PMP, the system design document, the data migration plan and the UAT plan, each "with the proposal".
- Training of "three to five primary system administrators" in Section V, User Training and Documentation; the SAs "must be prepared to offer training to external users such as RAs and Distributors (train-the-trainer)".
- 99.98% availability, which is in Section VIII.

**PASS: Birmingham.** S, F, C, P and N codes; an ERP matrix.

**PASS: Alabama.**
- ERP integration (Microsoft D365) in §3.2.
- Cross-docking and perpetual cycle counting in §3.2.
- 14 months in §5.1.
- Training in §5.7, not in §3.2. The unit's correction of SCE12 §5 is right.
- Five criteria at 20% each, timeline and experience among them (§6.0).
- Key personnel (§4.16), five references with contact and a "software, system configuration" summary (§4.18).
- "subject to any test, which the Alabama ABC Board may determine" (§7.1).
- Itemised fixed prices totalling the Firm Fixed Cost (§4.5).

**PASS: Pinellas.**
- Dated 12 January 2024.
- Weights: Implementation Services 20%, Technology 20%, Pricing and Total Five-Year Cost 10%.
- A fixed-price contract, no time and materials, each item one-time or annual, priced by component, milestone payments from kick-off to final acceptance.
- "PCSO expects software maintenance costs will not increase in the first five years upon live operation."
- Section C item 5: five references, equal or greater in size and complexity, with scope, dates, contract length and unanticipated delays.

**PASS: research and standards.**
- Light 2001: both quoted phrases and "most organizations" are in the abstract.
- Abendroth et al.: 26 articles; the SaaS sentence is verbatim; there is a shift to interface and integration customisation. On cost, the paper reports that heavy modification is "often advocated against … leading to increased cost". That is the literature's position as the review reports it; the unit's "found" is acceptable.
- NIST: the SaaS and private-cloud definitions.
- X12: the 940 purpose (make, confirm, modify or cancel); the 945 "used to reconcile order quantities with shipment quantities"; "chartered by the American National Standards Institute".
- Staudt et al.: 32 articles, Employees 1–4, three multinationals, Brazil, "full integration remains a distant goal".
- GS1 label guideline: §3.2 [3-1] and §9.1 quotes. The reference card: GTIN, GLN and SSCC as stated.
- UN/CEFACT: the quote, paragraph 1.
- Grosse & Glock: "An experimental study was conducted at a manufacturer of household products"; "learning occurs in order picking"; four of six curves fitted well.
- Bartholdi & Eisenstein: "fifteen minutes", "within a half-hour they were picking comfortably"; a major US chain retailer.
- He & King: 82 studies, "minimally-to-moderately beneficial", stronger effects on attitudinal and behavioural outcomes.
- Howcroft & Light: one SME consultancy, a CRM package, salesmanship, external parties' interests.
- Olson et al.: p. 67, ease of implementation not significant.
- Light et al. 2000: "around 36 months to date", comparable with a similarly sized ERP implementation; "may be left waiting for the next upgrade from their ERP software vendor".
- Jalkala & Salminen: four case companies, 38 interviews, both quotes.

**PASS: Gartner.**
- The regret release: 1,120 respondents, November and December 2021, three regions, 56%, regret at its peak before implementation, "7 to 10 months longer to complete that purchase".
- MQ TMS 2026: the customer definition and the reseller exclusion, verbatim.
- MQ WMS 2022: "contributes to implementation success and overall customer satisfaction"; "allows continuous upgrades" (Market Overview); "Third-party logistics (3PL) billing".
- DOM page: "configuration of business rules in a hierarchical manner".

**PASS: other public bodies.**
- VITA: "may provide information to the ET but cannot score". The subject is "Non-Commonwealth employee SMEs"; the unit's paraphrase "outside experts" is fair.
- Washington: the roadmap question, verbatim.

**PASS: Bartholdi & Hackman.**
- The chapter 4 introduction on items and locations.
- "Configurability" among high-end features; "Multi-DC view" among advanced features.
- §4.6.1: vendors customise "for the right price" and own the intellectual property.

**FIX:**
- Gartner's WMS inclusion criterion reads "direct or affiliate sales and implementation resources in three or more geographical regions". The unit drops "direct or affiliate", which bears on §5's argument. SCE6's unsure list item 2 says these terms were not checked.
- Deliverable A row 9 gives SCE8 card 5 a cause that card does not state.

**NOT CHECKED:** Hohpe & Woolf.

## Pass 3 · Grades

Grades follow SCE1's key throughout:
- The public RFPs are graded practice.
- Gartner material is analyst, with how it was read and the reprint note.
- Standards are independent, for what they say.
- Keil and Tiwana are practice, with the origin not traced, as key question 3 requires.
- Abstract-only readings are said to be abstract-only: Light 2001, He & King, Howcroft & Light, Grosse & Glock, Jalkala & Salminen.

One inconsistency: Light et al. 2000 is independent in §3.1 but "practice: the authors' report" in §6, though both lines are the same peer-reviewed case's own interview findings. Result: PASS with one fix.

## Pass 4 · Vendors

PASS.
- No real vendor is assessed, ranked, compared, recommended or mapped.
- No real vendor or integrator is named in the text. The two reprint addresses carry the hosting vendors' domains as locators only, as SCE6 and SCE8 do.
- Gartner is named as an analyst firm.
- Only the fictional vendors are used: Halvern, Kestrow and Varnby, each labelled "(fictional)", each claim graded as the register's line, and none hinted to stand for a real company.
- No private company's figure appears. Every price cell says "no public figure".

## Pass 5 · The case

Every fact agrees with case-facts.md: Corvane's 140 and 260 staff, its peak, its twelve-year-old system on its own servers near the end of support; Tandric's nine clients, activity billing, the weeks to go-live, the slipped go-live, the disputed invoices; the six named staff; Halvern's own services team and partners; Kestrow's and Varnby's slogans. The first mention of each company is labelled "(fictional)".

The unit's own additions are stated in deliverable A: the tenth client, files, freight and the assumed test copy.

Three fixes:
- "once slipped" adds a count the register does not give.
- "permanent role" is tagged [register] but is the unit's reading.
- §2.7's "How it commonly fails" is filled only by a case fact, which puts the case in place of evidence.

## Pass 6 · Scope and tone

PASS.
- AI is dismissed in one sentence (§8).
- There is no interview framing and no method teaching.
- Nothing about the Project's owner or employer appears; a search for private terms found nothing.
- Terms are defined on first use and carried into glossary F. Some terms are left to earlier units (ERP, SaaS, control tower, best of breed); "conjoint study" and "MIS managers" are undefined but incidental.
- There is no "not X but Y" construction. "Regret rather than failure" is a precise contrast, which is allowed.

## Pass 7 · Deliverable and figures

**Deliverable: PASS with fixes.**
- The brief's deliverable is present and built in full: timeline A for Tandric's new client, with phase, who, what they do in the product and what goes wrong; cards 14 and 15 on Luis and Dario in SCE13's eleven-field form; the templates for the timeline, the role card and the effort lines. Conflict K10, effort lines D and glossary F are extra.
- "On a site visit" is present, with questions for colleagues, as the brief allows for a non-operations unit. "Self-check" is present with eight questions, and every answer agrees with the body.
- Fixes: card 14 field 5 lists six top tasks, where SCE13's form says three to five; card 14 field 11 lists K6, of which Luis is not a side; the summary line under timeline A miscounts the register rows.
- The role-card template gives only fields 1, 2, 4, 5, 8, 10 and 11 and sends the reader to SCE13 deliverable D for the rest. That is acceptable, but a phone reader has to switch units.

**Figures.**
- Figure 1 (flow, §1): PASS. Its eight labels and eight notes trace to §1's table and §2.1. The caption names the section and the sources.
- Figure 2 (matrix, §6): PASS. Every cell traces to §6's three upgrade bullets. The legend and caption name SCE6's inferences and the sources.
- Figure 3 (matrix, deliverable A): FIX. Every cell traces to the table's Who column, but the cell value "on hand" is missing from the legend.

## Brief coverage

The brief's subject is covered, but two items rest on gaps the unit states rather than on content: vendors' and integrators' published implementation methods, and what vendors currently say about shortening implementation. Both are absent because search was off and no filed unit opened such a source. The research on implementation is likewise limited to what filed units opened; the seed's critical-success-factor compilation (B4) is named as not opened. Each gap is stated in the unit, which is allowed, but the brief is not met in full on these two items.

## Flags

- **F2:** C7 is carried in §3.1 as untested, with the gap stated.
- **F58 and F144:** these are bibliography needs. The unit cites those references, but the notes that would carry them are not in the packet.
- **F59:** dealt with in §6, C8 kept at "no independent source found".
- **F60:** dealt with in §2.4.
- **F139:** VITA is used in §5.
- **F145:** stated in §1.
- **F148:** used in §1's table and in §§2 and 7.
- **F149:** Corvane's partner is unnamed (§5) and legal counsel is pointed to (§7).
- **F156:** the unit follows SCE13's practice, grading claim by claim plus a closing grade line.
- **F158:** not mentioned in unit.md.
- **F159:** dealt with; SCE13's eleven-field form is used.

The flag texts in the packet are cut off at about 350 to 450 characters, so each was assessed on its visible part only.

## The reader in the brief

For a PM or implementer on a phone, the unit reads clearly and every citation can be followed. Its many "as SCEn read it" pointers and gap statements make some sections, §§3, 4 and 8, mostly statements of absence. That is honest, but thin on the domain depth the brief's reader wants. The deliverable is the most usable part.

## Findings

[should-fix] [accuracy] §5 "What the analysts' rules show"; Current: "required, among its inclusion criteria, sales and implementation resources in three or more regions"; Problem: the report's criterion is "direct or affiliate sales and implementation resources in three or more geographical regions". "Affiliate" bears directly on why vendors rely on partners, and SCE6's unsure list item 2 says the exact terms were not checked; Fix: "required, among its inclusion criteria, \"direct or affiliate sales and implementation resources in three or more geographical regions\" (wording checked at the reprint by the quality review, 28 Nov 2026)"; Basis: Gartner, Magic Quadrant for WMS, 1 June 2022, Inclusion and Exclusion Criteria, reprint https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a

[should-fix] [case] §2.7; Current: "**How it commonly fails.** At Tandric, a new client's go-live slipped [register]. The register gives no cause."; Problem: the heading claims a common failure and the only content is a case fact, so the fictional case stands in for evidence (Part 8: the case is never evidence); Fix: "**How it commonly fails.** No source opened says how go-lives commonly fail or how often they slip. In the case, a new client's go-live at Tandric slipped [register]; the register gives no cause, and the case is an illustration, not evidence."; Basis: sourcing-standard.md Part 8; brief ("the case is never evidence for a claim about the world")

[should-fix] [structure] end of unit; Current: none (section absent); Problem: every filed unit, SCE1 to SCE13, ends with an "Unsure list" carrying the fresh-check line that audit-units §3 requires ("adds a line under the unit's unsure list"). unit.md has none, and the "notes" it points to repeatedly (case additions, searches needed, flags) are not in the unit; Fix: none, add "## Unsure list" / "# Unsure: SCE14" after Sources, with the writer's unsure items, the line "Fresh check <date> (<model>): <verdict> · <counts>; all applied; report `audits/supply-chain-execution/fresh-check-SCE14.md`", and the Object line, as SCE13 does; Basis: audit-units-SKILL.md §3; filed/SCE13 lines 582–598

[should-fix] [coverage] §§1 and 8; Current: "No vendor's or integrator's published implementation method was opened by any filed unit."; Problem: two brief items, "vendors' and integrators' published methods, each attributed and graded" and "what vendors currently say about shortening implementation", are met only by stating the gap, so the brief is not met in full; Fix: none, keep the statement, and open a search-on follow-up row to read published implementation methods and dated vendor statements on implementation time (graded vendor-reported, each vendor given alike), to be added to §§1 and 8; Basis: brief.txt, SCE14 Cover; docs/BACKLOG rule (nothing done that is not a row)

[minor] [deliverable] Deliverable B, card 14 field 5; Current: "set the client up as a depositor with its rules, labels and billable activities; map its order file;"; Problem: six top tasks; SCE13's form (deliverable A field 5) fixes "Three to five, in the order of time spent"; Fix: "set the client up as a depositor with its rules, labels and billable activities, and map its order file;"; Basis: filed/SCE13 deliverable A, field 5

[minor] [deliverable] Deliverable B, card 14 field 11; Current: "| 11 | Standing conflicts | K6 (SCE13: he stands between Karin's contracts and Anke's shared site); K10 |"; Problem: field 11 holds "the conflict codes of deliverable C this role is a side of". K6's sides are Anke and Karin, and the unit itself says K6 is unchanged; Fix: "| 11 | Standing conflicts | K10; stands between the two sides of K6 (SCE13: Anke against Karin), not a side of it |"; Basis: filed/SCE13 deliverable A field 11 and deliverable C row K6

[minor] [figure] Deliverable A, figure (matrix "Who works in each phase"); Current: "{\"mark\": \"supplies\", \"means\": \"sends the data Luis loads\"}]"; Problem: the cell value "on hand" (Luis, Go-live) has no legend entry; Fix: "{\"mark\": \"supplies\", \"means\": \"sends the data Luis loads\"}, {\"mark\": \"on hand\", \"means\": \"present to answer problems, not running the phase\"}]"; Basis: unit deliverable A row 8 ("Luis on hand")

[minor] [deliverable] Deliverable A, line below the table; Current: "Below the table: ten rows; one rests on a register known trouble in its own words (row 8, the slipped go-live), three draw on the register's disputed invoices (rows 3, 6, 9), and the rest are this unit's or an earlier unit's working readings."; Problem: row 2 also gives a register known trouble in its own words ("each client wants its own rules and reports [register]"), and row 1 cites the slipped go-live too; Fix: "Below the table: ten rows; the register's known troubles appear in rows 1 and 8 (the slipped go-live), row 2 (each client's own rules and reports) and rows 3, 6 and 9 (the disputed invoices); the rest are this unit's or an earlier unit's working readings."; Basis: unit deliverable A rows 1–9; case-facts.md, Tandric "Known trouble"

[minor] [case] Deliverable A lead; Current: "a new client's go-live once slipped [register]"; Problem: "once" adds a count the register does not give; Fix: "a new client's go-live slipped [register]"; Basis: case-facts.md, Tandric "Known trouble"

[minor] [case] §1, "Two kinds of implementation"; Current: "At Tandric the implementer is a permanent role: Luis, the onboarding lead, configures the system for each new client [register]."; Problem: "permanent role" is the unit's reading (card 14 field 1 says so) but sits under the [register] tag; Fix: "At Tandric the implementer is a standing role (this unit's reading): Luis, the onboarding lead, configures the system for each new client [register]."; Basis: case-facts.md, Tandric people (Luis); unit card 14 field 1

[minor] [attribution] Deliverable F, glossary; Current: "| Depositor | The owner of goods held in a warehouse, who tells the warehouse to ship | X12 940, as SCE10 read it [independent, for the standard] |"; Problem: X12's 940 page uses the term but does not define the depositor as the owner of the goods. SCE10's glossary marks the definition as the course's; Fix: "| Depositor | The owner of goods held in a warehouse, who tells the warehouse to ship | X12 940, as SCE10 read it [independent, for the standard]; definition working |"; Basis: https://x12.org/node/4444; filed/SCE10 glossary line "definition is the course's"

[minor] [accuracy] Opening, search-off paragraph; Current: "and the date are SCE12's, and nothing was re-read."; Problem: the unit itself reports two re-readings by the fresh check ("as the RFP was read at the fresh check", §1 table; "wording checked at the release by the fresh check", §3.1); Fix: "and the date are SCE12's; nothing was re-read by the writer, and the two points the fresh check re-read are marked where they stand."; Basis: unit §1 table (Training row) and §3.1

[minor] [deliverable] Deliverable C lead (flag F158); Current: "SCE13's K6 (Anke against Karin) is unchanged."; Problem: F158 names SCE14. Anke and Karin, both sides of K6 and of the new card links, still hold only SCE11 buyer cards, and the unit does not state the gap; Fix: "SCE13's K6 (Anke against Karin) is unchanged; Anke and Karin still hold only SCE11 buyer cards, and their role cards remain open (flag F158)."; Basis: unit-flags.txt F158

[minor] [grade] §6, C8 paragraph; Current: "(Light et al. 2000, as SCE10 read it) [practice: the authors' report]"; Problem: the managers' concern is the peer-reviewed case study's own interview finding, and the same paper is graded independent in §3.1 (SCE1 key, question 3); Fix: "(Light et al. 2000, as SCE10 read it) [independent: one case, two interviewees]"; Basis: filed/SCE1 §10; https://salford-repository.worktribe.com/OutputFile/1499857

[minor] [grade] §6, grade line; Current: "*Grades in this section:* independent (NIST SP 800-145, Abendroth et al. and Light 2001, as SCE6 read them); analyst (Gartner's 2022 WMS evaluation, reprint, as SCE6 read it); practice (Bartholdi and Hackman, as SCE6 read them; the Mississippi and Washington documents, as SCE12 read them; Light et al. 2000's report of managers' concern, as SCE10 read it); the administrator's work working; the upgrade cells SCE6's inference."; Problem: this follows the previous fix, which regrades Light et al. 2000 as independent; Fix: "*Grades in this section:* independent (NIST SP 800-145, Abendroth et al. and Light 2001, as SCE6 read them; Light et al. 2000, as SCE10 read it); analyst (Gartner's 2022 WMS evaluation, reprint, as SCE6 read it); practice (Bartholdi and Hackman, as SCE6 read them; the Mississippi and Washington documents, as SCE12 read them); the administrator's work working; the upgrade cells SCE6's inference."; Basis: filed/SCE1 §10

[minor] [accuracy] Deliverable A row 9; Current: "reports built by hand because the report set-up did not fit (SCE8 card 5 [register, working])"; Problem: SCE8 card 5 says Olu builds reports by hand for each client because each client wants its own reports. It gives no "set-up did not fit" cause; Fix: "reports for the new client built by hand (SCE8 card 5 [working]), since each client wants its own reports [register]"; Basis: filed/SCE8 card 5 fields 6–7; case-facts.md, Tandric "Known trouble"

Could not verify:
1. Hohpe & Woolf, Integration Styles introduction (enterpriseintegrationpatterns.com): the fetch was refused, so it is not checked. The four styles and Woolf's authorship rest on SCE10.
2. The unit's notes and source log (sources.md) are not in the packet. I could not check the case additions said to be "listed in the notes", the searches sent to the notes (C7, C8, vendor statements, vendor methods) or the bibliography additions for F58 and F144.
3. The flag texts in unit-flags.txt are cut off in the packet. F2, F58, F139, F144, F145, F148, F149, F156, F158 and F159 were assessed on their visible text only.
4. Whether the unit's correction of SCE12 §5 (training is in Alabama §5.7, not §3.2) has been raised as a flag or erratum against SCE12 is not visible.
5. Light (2001): the Crossref record was not opened. The Utah bibliography index gives "...and Evolution: Research and Practice", the Salford repository omits "and Evolution", and the DOI is confirmed only through the Utah index.
6. Light et al. (2000), "two interviewees": the paper says "two person interviews with the key personnel", which may not mean two interviewees.
7. Birmingham RFP Section 4: the fetched text was truncated and shows no title or date. The year rests on the address, as the unit says.
8. Alabama RFP: the exact title "Request for Proposal: Warehouse Automation with Software Integration" was not quoted back; the content matched.
9. Gartner MQ WMS 2022: fetched at the search-returned address without the "?v=d2e94df6" parameter the unit gives. The content matched.
10. Gartner MQ TMS 2026: read only in a vendor-posted reprint, as the unit says. Gartner's own copy was not opened.
11. Grosse & Glock (2013): the abstract was read through an Emerald content-delivery copy returned by search, not at emerald.com itself.

Verdict: keep
Counts: 0 error, 4 should-fix, 12 minor
