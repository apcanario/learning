---
audit: fresh check
unit: SCE15 · Demo versus shift
course: supply-chain-execution · Supply Chain Execution for Product Teams
model: claude-opus-5-5
date: 2026-11-29
chat: https://claude.ai/code/session_01KMmgQzARhK2eV3kdqCTYX3
verdict: fix · 1 error, 6 should-fix, 6 minor
---

The checker's final report, verbatim, from its hand-back. Saved before any finding was applied.

Verdict: SCE15 · fix · 1 error, 6 should-fix, 6 minor

Checker: claude-opus-5-5, fresh agent, live search, 29 Nov 2026. I read the packet: unit.md, brief.txt, notes.md, unsure.md, sources.md, sourcing-standard.md (Parts 1 and 8), case-facts.md and filed/SCE1 to SCE14. Every reference exists, so the row was not stopped. The tool refused or failed several fetches: dblp, the Crossref API, the Gartner B2B and Peer Insights routing pages, the GAO third-party copy, and IDEAS for Venkatesh & Davis. Each is recorded as not checked and was not retried. viz.py is not in the packet, so the figures were inspected as JSON and not rendered.

(Saved verbatim by the main chat from the checker's reply: the harness refused the checker's write of out/report.md.)

## 1. References exist and match

Matches the record (source in brackets):
- Brown et al. 2002, EJIS 11(4) 283–295, doi 10.1057/palgrave.ejis.3000438 (IDEAS)
- Verville & Halingten 2002, QMR 5(3) 188–198, doi 10.1108/13522750210432995 (Emerald)
- Howcroft & Light 2008, JEIM 21(6) 597–615, doi 10.1108/17410390810911203 (Emerald)
- Howcroft & Light 2010, JAIS 11(3), doi 10.17705/1jais.00224 (AIS eLibrary; end page not shown)
- He & King 2008, JMIS 25(1) 301–331 (jmis-web.org; DOI not shown, see M4)
- Dijkstra, Coler & Redeker 2021, Multilingua 40(5) 589–616, doi 10.1515/multi-2020-0038 (De Gruyter Brill)
- Kull et al. 2013, JBL 34(3) 189–208, doi 10.1111/jbl.12019 (Marquette repository)
- Grosse & Glock 2013, JMTM 24(6) 850–872 (Emerald)
- Acimovic & Graves 2015, MSOM 17(1) 34–51 (IDEAS)
- Olson, Johansson & de Carvalho 2012, CONFENIS 2011, eds. Møller & Chaudhry, LNBIP 105, 64–74 (Springer PDF)
- Grudin 1991, *Computer* 24(4) 59–69, 1 Apr 1991, doi 10.1109/2.76263, IEEE (Scilit)
- van de Weerd et al., ECIS 2019, Stockholm & Uppsala, paper 183 (AIS eLibrary)
- Washington DES RFI, 7 Feb 2024; printed title "REQUEST FOR INFORMATION (RFI) Asset Management Software Solution"
- Info-Tech template: H. Kwok, published 2023-04-10, modified 2026-10-15
- Info-Tech "Master the Enterprise Application Vendor Demo": A. Hay, 18 Dec 2007, modified 3 Apr 2012
- Gartner press release, 12 Jul 2022
- Gartner Peer Insights DOM page: definition, mandatory features "Updated July 2025"
- Bartholdi & Eisenstein, *Bucket Brigades*, 1 Aug 1996

Matches with a problem:
- BLS JOLTS release of 3 Nov 2026 exists, but the table is wrong (M1).
- Keil & Tiwana 2006 exists. Olson et al.'s reference [22] gives *Information Systems Journal* 16, 237–262, and the Sciweavers index confirms the authors, title and year. The unit's entry withholds the title and journal (M3).

Not checked:
- Venkatesh & Davis 2000 (fetch refused)
- Gartner B2B page (fetch refused)
- Peer Insights routing page (fetch failed, then refused)
- Gartner WMS Magic Quadrant 2022 (not fetched; authors unverified)
- Bartholdi & Hackman release 0.98 (not opened)
- GAO para. 10.04 (fetch refused)

## 2. Claims against sources

PASS:
- Brown et al.: "primarily in environments in which adoption was voluntary"; a banking field study; no sample size given.
- Verville & Halingten: four organisations; "among the most notable of which was the influence of users".
- Howcroft & Light 2008: an SME management consultancy adopting a CRM package; both quotations exact.
- Howcroft & Light 2010: a longitudinal study of one small organisation; "best technology solution".
- He & King: 82 studies; "minimally-to-moderately beneficial"; a stronger effect on attitudes and behaviour.
- Olson et al. p. 67: 126 completed responses from MIS managers; reliability .464 and functionality .457 largest; cost significant but less; customisation significant; ease of use "significant at a lower degree"; vendor reputation and ease of implementation not significant.
- Dijkstra et al.: two Dutch warehouses; language alternates between English and German "depending on speakers' abilities"; exploratory.
- Grosse & Glock: a manufacturer of household products; "learning occurs in order picking".
- Bartholdi & Eisenstein: fifteen minutes; "within a half-hour they were picking comfortably"; a US chain retailer's DC.
- Acimovic & Graves: average outbound shipping cost lowered by about 1%.
- Gartner regret: 56%; 1,120 respondents at manager level or above; three regions; Nov–Dec 2021.
- Gartner DOM: "configuration of business rules in a hierarchical manner".
- Washington RFI: a 50-minute virtual demonstration.
- Both Info-Tech pages.
- BLS: 3.9 in September 2026, in Table 3 (M1).

FAIL or stretch:
- S1: the Tandric integrator line.
- S4: §6 "never as non-adoption".
- S5: §1 reads "not significant" as "not at all".
- S3: Kull et al.'s design (a simulation) is dropped.

Unverifiable: Gartner B2B 17% and 5–6%; the Peer Insights routing mandatory features; GAO para. 10.04; Venkatesh & Davis abstract details.

## 3. Grades

The grades follow SCE1 §10:
- Analyst firm material is graded analyst.
- Keil & Tiwana via Olson et al. is graded practice ("origin not traced"), which is correct; the article itself was not opened.
- The Washington RFI is graded practice.
- BLS is graded independent, as SCE5 grades official statistics.
- Abstract-only readings are stated as such.
- No vendor statement appears.
- The one gap is APQC, which is graded but not in Sources (S2).

## 4. Vendors

PASS. No real vendor is assessed, ranked or mapped. The only real software vendor appears in the domain of the Gartner 2022 reprint URL in Sources; it is not named in the text, and the reprint note is given. No private company's figure appears.

## 5. The case

PASS, with S1 and M5.
- Each case operation and fictional vendor is labelled "(fictional)" on first use.
- The case facts agree with case-facts.md: 60 stores, 4 countries, 140/260 staff, peak ×4, 9 clients (7+2), the billing bases, 2–3-year contracts, 40 vehicles, 600 points, the Sofia/Ilse staging row, Oskar's windows, Edda/Ravi/Marek at the demonstration, K3, K10, and cards 1–15.
- The added facts are listed in the notes.
- The case is never used as evidence.

## 6. Scope and tone

- No AI, no interview framing, no private terms (by grep), no "not X but Y" constructions.
- §6's practices fall within the brief's "kept honest".
- Terms not defined on first use: proof of concept, reference call, site visit, seam, SKU, staging (S6).
- "Settlement" is used in two senses (M2).

## 7. Deliverable and figures

The deliverable matches the brief's field order. Three cases (WMS at Tandric, TMS at Ostrel, OMS at Corvane) are worked in full, followed by a template with every blank explained. "On a site visit" and the 8 Self-check questions are present. The Self-check agrees with the body except Q1, which changes with E1.

Arithmetic checked: 12 × 45 min = 9 h; 3 × 4 = 12 cages; 12 × 5 min = 60 min; 260 − 140 = 120; 140 × 3.9% ≈ 5.5.

Figures:
- Fig 1, decision, §3: PASS
- Fig 2, flow, §4: PASS
- Fig 3, matrix, §5: PASS (eight rows, matching "eight of its ten types")
- Fig 4, matrix, deliverable: PASS

Every label in the four figures traces to the unit's text.

## Brief coverage and flags

All covered except the HCI origin (E1). F131, F132, F134, F144, F145, F146, F149, F152, F180, F181 and F182 are each dealt with in notes.md. F131 can now be partly closed (M3).

## The HCI origin (searched)

**Grudin 1988**, "Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces", Proceedings of the 1988 ACM Conference on Computer-Supported Cooperative Work, Portland, Oregon, 26–28 Sept 1988, pp. 85–93, ACM.
- Sources: the venue is from the IxDF proceedings index; the full text was read in a cs.uml.edu course copy.
- Setting: group-work applications in organisations. It argues from four areas (digitized voice, project management, natural-language interfaces to shared databases, group decision support) using others' reports, and runs no study of its own.
- What it supports: a "disparity between those who will benefit" and those who do extra work, and "decision-makers see the potential benefits for people similar to themselves".
- Limit: its decision-makers commit resources to developing an application. Applying it to purchasing is an inference.

**Grudin 1991 (seed entry U2)**, read in abstract only, compares contract-bid, product and in-house development and the developer–user gaps in each. The 1990 DAIMI report version's abstract adds that the contexts "vary as to when in a project the users and the developers can be identified". Neither states the chooser–user gap.

Whether either is the first statement was not established.

## Findings

**E1.** [error] [coverage] §1, first paragraph.
- Current: "So this unit states nothing of its argument or its setting, does not say whether it, or any other work, first described the gap, and names no origin for the idea. The search it needs is in the notes."
- Problem: the brief requires the HCI description of the gap with its date and setting. The description is findable and opens.
- Fix: "Its abstract, as indexed by Scilit, compares three settings of development (competitive contract bids, commercial products, and in-house or custom work) and the gaps between developers and users in each (doi:10.1109/2.76263, abstract only) [independent]; its full text was not opened. An earlier paper by the same author states the gap between the person who decides and the person who uses: Grudin's "Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces", given at the ACM conference on computer-supported cooperative work in Portland, Oregon, in September 1988 (pp. 85–93). Its setting is applications for group work in organisations, argued from four application areas (digitized voice, project management, natural-language interfaces to shared databases, group decision support) using others' reports; it runs no study of its own. It names a "disparity between those who will benefit" from an application and those who must do additional work, and argues that "decision-makers see the potential benefits for people similar to themselves" ([Grudin, 1988](https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf), full text in a university course copy) [independent: an argument from four application areas]. Its decision-makers commit resources to developing an application, not to buying a package; applying it to a purchase is this unit's inference, and whether it is the first statement of the gap was not established."
- Basis: the cs.uml.edu copy, pp. 85–87; the IxDF index; Scilit for doi 10.1109/2.76263.
- Knock-on replacements:
  - (a) Current: "(the human-computer interaction origin the brief asks for was not opened)". Fix: "(the human-computer interaction statement found is Grudin's 1988 paper on group-work applications, with its date and setting)".
  - (b) Current: "Known gaps: Grudin (1991), the seed's one human-computer interaction work, was not opened, so no origin, date or setting is given for the idea;". Fix: "Known gaps: Grudin (1991) was read in abstract only, and Grudin (1988) concerns developing applications, not buying them; whether it is the first statement of the gap was not established;".
  - (c) Self-check 1. Current: "Nothing: the seed's one HCI work, Grudin (1991), was not opened by any filed unit and search was off, so no origin, date or setting is stated." Fix: "Grudin (1988), a paper at the ACM conference on computer-supported cooperative work in Portland, Oregon, argued from four kinds of group-work application that the people who decide favour applications that benefit people like themselves, while others do the extra work; it concerns developing applications, and whether it was the first statement was not established."
  - (d) Current: "- **The origin.** The HCI work the seed names (Grudin 1991) was not opened; no origin, date or setting is given for the idea (section 1)." Fix: "- **The origin.** The HCI statement opened is Grudin (1988), on developing group-work applications; Grudin (1991) was read in abstract only; whether either first described the gap was not established (section 1)."
  - (e) Current: "- Grudin, J. (1991). Interactive systems: bridging the gaps between developers and users. *Computer* 24(4), 59–69. https://doi.org/10.1109/2.76263 (not opened by any filed unit or by this unit; details from the seed bibliography's Crossref record; carries no claim)". Fix: "- Grudin, J. (1988). Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces. *Proceedings of the 1988 ACM Conference on Computer-Supported Cooperative Work*, Portland, Oregon, 85–93. ACM. Full text read at https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf (a university course copy), 29 Nov 2026; DOI not confirmed at the publisher.\n- Grudin, J. (1991). Interactive systems: bridging the gaps between developers and users. *Computer* 24(4), 59–69, 1 April 1991. https://doi.org/10.1109/2.76263 (abstract only, as indexed by Scilit, 29 Nov 2026)".
  - Also update sources.md and close notes Needs 1.

**S1.** [should-fix] [accuracy] Deliverable B field 2.
- Current: "the integrator carries rate-line set-up at onboarding (row 3, Luis)"
- Problem: SCE14 A row 3 gives rate-line set-up to Luis, and SCE11 Tandric card 6 hands any integrator's work to him.
- Fix: "rate-line set-up at onboarding is Luis's work (row 3), and any integrator's work hands over to him (SCE11 card 6)"
- Basis: filed SCE14 A row 3; SCE11 C card 6.

**S2.** [should-fix] [attribution] Deliverable D field 3, Lena.
- Current: "Promise accuracy; split rate; seller cancellations; store rejection rate [working]; order fill rate (APQC, SCE3 §12) [practice]"
- Problem: APQC is cited and graded, but it is not in Sources or the source log.
- Fix: "Promise accuracy; split rate; seller cancellations; store rejection rate [working] (SCE13 card 12)"
- Basis: sourcing-standard Part 1 and Part 8.

**S3.** [should-fix] [label] §4, error cost.
- Current: "in one distribution centre of a midsize US apparel retailer serving store and direct orders, daily variation"
- Problem: the design (a discrete-event simulation) is missing; Part 8 requires sample, setting and design.
- Fix: "in a simulation built on daily data from one distribution centre of a midsize US apparel retailer serving store and direct orders, daily variation"
- Basis: the Kull et al. abstract (Marquette record); SCE4 §9.

**S4.** [should-fix] [accuracy] §6, practice 6.
- Current: "so a reason to avoid left unsettled shows as a second record or a workaround, never as non-adoption;"
- Problem: "never" is an unsupported universal claim, and the next sentence says the causation is untested.
- Fix: "so where a reason to avoid left unsettled shows at all, it can show only as a second record or a workaround, since declining the system is not open to them (this unit's inference);"
- Basis: the Brown et al. abstract; SCE13 §5.1.

**S5.** [should-fix] [accuracy] §1, "What the eight show together".
- Current: "and weighed ease of use little and ease of implementation not at all, to a significant degree"
- Problem: a non-significant effect is not a zero weight.
- Fix: "and gave ease of use a smaller significant weight and ease of implementation no significant weight"
- Basis: Olson et al. p. 67.

**S6.** [should-fix] [style] §5, opening.
- Current: "The types below are kinds of feature, never claims about any named product."
- Problem: proof of concept, reference call and site visit are used undefined.
- Fix: "The types below are kinds of feature, never claims about any named product. Three stages before signature recur in them, as SCE12 §§7 and 8 define them: a **reference call** is the buyer's conversation with a customer the vendor names; a **site visit** is the committee's visit to see the product running at such a customer; a **proof of concept** is a test of the product on the buyer's own data or processes before the contract."
- Also: Current: "and four things it cannot show: volume and peak, the configuration behind the screen, the seams with other systems, and the shift." Fix: "and four things it cannot show: volume and peak, the configuration behind the screen, the seams with other systems (the handoffs between systems that SCE10 traces), and the shift."
- Also add glossary rows for the four terms after "| Conjoint study | A study in which respondents rate whole product profiles and each attribute's weight is inferred | SCE11 §2 [working] |".
- Basis: SCE12 §§7–8; the brief preamble, Frame.

**M1.** [minor] [figure] BLS table.
- Current: "Tables 3 and 4](https://www.bls.gov". Fix: "Table 3](https://www.bls.gov".
- Current: "Tables 3 and 4. https". Fix: "Table 3. https".
- Basis: the BLS 3 Nov 2026 release. Table 3 is total separations (row 3.9); Table 4 is quits.

**M2.** [minor] [accuracy] Deliverable B field 1.
- Current: "Receiving, picking and storage (SCE1 map steps 5 to 7), billed to the client at settlement (step 11)"
- Problem: step 7 is Pack and ship, and "settlement" collides with the §3 term.
- Fix: "Receiving, storage and picking (SCE1 map steps 5 and 6), billed to the client at the Settle step (step 11)"
- Basis: SCE1 deliverable A.

**M3.** [minor] [attribution] Sources, Keil & Tiwana.
- Current: "Keil, M. & Tiwana, A. (2006). The conjoint study of MIS managers' ratings of software package profiles, as reported by Olson, Johansson and de Carvalho (2012, p. 67). Not opened by any filed unit or by this unit; title, journal and address not confirmed; cited only through Olson et al. (flag F131)."
- Fix: "Keil, M. & Tiwana, A. (2006). Relative importance of evaluation criteria for enterprise systems: a conjoint study. *Information Systems Journal* 16, 237–262 (as given in Olson, Johansson and de Carvalho 2012, reference 22; title, authors, journal and year also in the Sciweavers index). The article was not opened; its findings are cited only as Olson et al. report them (flag F131)."
- Basis: the Springer PDF reference [22]; sciweavers.org/node/263696.

**M4.** [minor] [style] §1 table.
- Current: "[He & King](https://jmis-web.org/articles/493)"
- Fix (after confirming the DOI at doi.org): "[He & King](https://doi.org/10.2753/MIS0742-1222250111)"
- Basis: the DOI is from an index page (fs-ise.github.io) only.

**M5.** [minor] [accuracy] Deliverable D field 2, Edda.
- Current: "The web promise; fears a failure in peak, when web volume is about four times a normal week [register; working]"
- Fix: "The web promise; fears a go-live that stops orders leaving the centre in peak, when web volume is about four times a normal week (SCE11 card 1 [register; working]); a bad rule live in peak is this case's extension of that fear [working]"
- Basis: SCE11 B card 1, field 3.

**M6.** [minor] [style] "Settlement" in two senses. Covered by M2.

## Sourcing standard Part 8, line by line

| Line | Check | Result |
|---|---|---|
| 1 | Sourced where made | yes |
| 2 | Allowed source types | yes |
| 3 | No excluded media | yes |
| 4 | Grades follow SCE1's key | yes (except S2) |
| 5 | Analyst reading stated | yes |
| 6 | No vendor assessed | yes |
| 7 | Real vendors named only as allowed | yes |
| 8 | Fictional vendors only | yes |
| 9 | Peer-review site use | yes |
| 10 | Whose figure, sample, year | yes |
| 11 | Sample, setting and design | S3 |
| 12 | Common claims C13, C14 | yes |
| 13 | Every Sources entry in the log | S2 |
| 14 | Records match | M3 |
| 15 | Case | S1 |
| 16 | Private terms | grep clean; kit/private_terms.py not run (not in the packet) |
| 17 | No AI, interview or method | yes |
| 18 | Search flag | off; filed units' dates carried |
| 19 | Deliverable and template | yes |
| 20 | Site visit and Self-check | Q1 (E1) |
| 21 | Not advice without evidence | yes |
| 22 | Links | M4 |

## As the brief's reader

A product manager or solutions consultant can follow it, assuming they have read SCE11–SCE14 in order. The undefined stage terms (S6) are the main stumble.

## Could not verify

- Gartner B2B: 17% and 5% or 6%
- Gartner Peer Insights routing: mandatory features and "July 2026"
- Gartner WMS Magic Quadrant 2022: authors and the 3PL billing line
- GAO-25-107721 para. 10.04. GAO's own supplement, GAO-26-109325, lists 10.03–10.04 as "Design of Appropriate Types of Control Activities" without the text.
- Venkatesh & Davis abstract details
- Bartholdi & Hackman §3.3
- Kull et al.: 27 SKUs and 10 days (SCE4's full-text reading)
- The He & King DOI
- The Grudin 1988 DOI (10.1145/62266.62273, seen only in a search-result URL). The Grudin quotations came through a fetch tool's extraction; check them against the PDF before applying E1.
- The Keil & Tiwana article's own sample and findings
- That CSCW '88 papers were peer-reviewed

## Findings in one-line form

Made by the main chat from the findings above, for `kit/thin.py fixes` (the checker wrote them in bullet form); the texts are the checker's, unchanged.

[error] [coverage] §1, first paragraph (E1.1); Current: "So this unit states nothing of its argument or its setting, does not say whether it, or any other work, first described the gap, and names no origin for the idea. The search it needs is in the notes."; Problem: see finding E1; Fix: "Its abstract, as indexed by Scilit, compares three settings of development (competitive contract bids, commercial products, and in-house or custom work) and the gaps between developers and users in each (doi:10.1109/2.76263, abstract only) [independent]; its full text was not opened. An earlier paper by the same author states the gap between the person who decides and the person who uses: Grudin's "Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces", given at the ACM conference on computer-supported cooperative work in Portland, Oregon, in September 1988 (pp. 85–93). Its setting is applications for group work in organisations, argued from four application areas (digitized voice, project management, natural-language interfaces to shared databases, group decision support) using others' reports; it runs no study of its own. It names a "disparity between those who will benefit" from an application and those who must do additional work, and argues that "decision-makers see the potential benefits for people similar to themselves" ([Grudin, 1988](https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf), full text in a university course copy) [independent: an argument from four application areas]. Its decision-makers commit resources to developing an application, not to buying a package; applying it to a purchase is this unit's inference, and whether it is the first statement of the gap was not established."; Basis: see finding E1
[error] [coverage] §1, first paragraph (E1.2); Current: "(the human-computer interaction origin the brief asks for was not opened)"; Problem: see finding E1; Fix: "(the human-computer interaction statement found is Grudin's 1988 paper on group-work applications, with its date and setting)"; Basis: see finding E1
[error] [coverage] §1, first paragraph (E1.3); Current: "Known gaps: Grudin (1991), the seed's one human-computer interaction work, was not opened, so no origin, date or setting is given for the idea;"; Problem: see finding E1; Fix: "Known gaps: Grudin (1991) was read in abstract only, and Grudin (1988) concerns developing applications, not buying them; whether it is the first statement of the gap was not established;"; Basis: see finding E1
[error] [coverage] §1, first paragraph (E1.4); Current: "Nothing: the seed's one HCI work, Grudin (1991), was not opened by any filed unit and search was off, so no origin, date or setting is stated."; Problem: see finding E1; Fix: "Grudin (1988), a paper at the ACM conference on computer-supported cooperative work in Portland, Oregon, argued from four kinds of group-work application that the people who decide favour applications that benefit people like themselves, while others do the extra work; it concerns developing applications, and whether it was the first statement was not established."; Basis: see finding E1
[error] [coverage] §1, first paragraph (E1.5); Current: "- **The origin.** The HCI work the seed names (Grudin 1991) was not opened; no origin, date or setting is given for the idea (section 1)."; Problem: see finding E1; Fix: "- **The origin.** The HCI statement opened is Grudin (1988), on developing group-work applications; Grudin (1991) was read in abstract only; whether either first described the gap was not established (section 1)."; Basis: see finding E1
[error] [coverage] §1, first paragraph (E1.6); Current: "- Grudin, J. (1991). Interactive systems: bridging the gaps between developers and users. *Computer* 24(4), 59–69. https://doi.org/10.1109/2.76263 (not opened by any filed unit or by this unit; details from the seed bibliography's Crossref record; carries no claim)"; Problem: see finding E1; Fix: "- Grudin, J. (1988). Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces. *Proceedings of the 1988 ACM Conference on Computer-Supported Cooperative Work*, Portland, Oregon, 85–93. ACM. Full text read at https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf (a university course copy), 29 Nov 2026; DOI not confirmed at the publisher.\n- Grudin, J. (1991). Interactive systems: bridging the gaps between developers and users. *Computer* 24(4), 59–69, 1 April 1991. https://doi.org/10.1109/2.76263 (abstract only, as indexed by Scilit, 29 Nov 2026)"; Basis: see finding E1
[should-fix] [accuracy] Deliverable B field 2 (S1.1); Current: "the integrator carries rate-line set-up at onboarding (row 3, Luis)"; Problem: see finding S1; Fix: "rate-line set-up at onboarding is Luis's work (row 3), and any integrator's work hands over to him (SCE11 card 6)"; Basis: see finding S1
[should-fix] [attribution] Deliverable D field 3, Lena (S2.1); Current: "Promise accuracy; split rate; seller cancellations; store rejection rate [working]; order fill rate (APQC, SCE3 §12) [practice]"; Problem: see finding S2; Fix: "Promise accuracy; split rate; seller cancellations; store rejection rate [working] (SCE13 card 12)"; Basis: see finding S2
[should-fix] [label] §4, error cost (S3.1); Current: "in one distribution centre of a midsize US apparel retailer serving store and direct orders, daily variation"; Problem: see finding S3; Fix: "in a simulation built on daily data from one distribution centre of a midsize US apparel retailer serving store and direct orders, daily variation"; Basis: see finding S3
[should-fix] [accuracy] §6, practice 6 (S4.1); Current: "so a reason to avoid left unsettled shows as a second record or a workaround, never as non-adoption;"; Problem: see finding S4; Fix: "so where a reason to avoid left unsettled shows at all, it can show only as a second record or a workaround, since declining the system is not open to them (this unit's inference);"; Basis: see finding S4
[should-fix] [accuracy] §1, "What the eight show together" (S5.1); Current: "and weighed ease of use little and ease of implementation not at all, to a significant degree"; Problem: see finding S5; Fix: "and gave ease of use a smaller significant weight and ease of implementation no significant weight"; Basis: see finding S5
[should-fix] [style] §5, opening (S6.1); Current: "The types below are kinds of feature, never claims about any named product."; Problem: see finding S6; Fix: "The types below are kinds of feature, never claims about any named product. Three stages before signature recur in them, as SCE12 §§7 and 8 define them: a **reference call** is the buyer's conversation with a customer the vendor names; a **site visit** is the committee's visit to see the product running at such a customer; a **proof of concept** is a test of the product on the buyer's own data or processes before the contract."; Basis: see finding S6
[should-fix] [style] §5, opening (S6.2); Current: "and four things it cannot show: volume and peak, the configuration behind the screen, the seams with other systems, and the shift."; Problem: see finding S6; Fix: "and four things it cannot show: volume and peak, the configuration behind the screen, the seams with other systems (the handoffs between systems that SCE10 traces), and the shift."; Basis: see finding S6
[minor] [figure] BLS table (M1.1); Current: "Tables 3 and 4](https://www.bls.gov"; Problem: see finding M1; Fix: "Table 3](https://www.bls.gov"; Basis: see finding M1
[minor] [figure] BLS table (M1.2); Current: "Tables 3 and 4. https"; Problem: see finding M1; Fix: "Table 3. https"; Basis: see finding M1
[minor] [accuracy] Deliverable B field 1 (M2.1); Current: "Receiving, picking and storage (SCE1 map steps 5 to 7), billed to the client at settlement (step 11)"; Problem: see finding M2; Fix: "Receiving, storage and picking (SCE1 map steps 5 and 6), billed to the client at the Settle step (step 11)"; Basis: see finding M2
[minor] [attribution] Sources, Keil & Tiwana (M3.1); Current: "Keil, M. & Tiwana, A. (2006). The conjoint study of MIS managers' ratings of software package profiles, as reported by Olson, Johansson and de Carvalho (2012, p. 67). Not opened by any filed unit or by this unit; title, journal and address not confirmed; cited only through Olson et al. (flag F131)."; Problem: see finding M3; Fix: "Keil, M. & Tiwana, A. (2006). Relative importance of evaluation criteria for enterprise systems: a conjoint study. *Information Systems Journal* 16, 237–262 (as given in Olson, Johansson and de Carvalho 2012, reference 22; title, authors, journal and year also in the Sciweavers index). The article was not opened; its findings are cited only as Olson et al. report them (flag F131)."; Basis: see finding M3
[minor] [style] §1 table (M4.1); Current: "[He & King](https://jmis-web.org/articles/493)"; Problem: see finding M4; Fix: "[He & King](https://doi.org/10.2753/MIS0742-1222250111)"; Basis: see finding M4
[minor] [accuracy] Deliverable D field 2, Edda (M5.1); Current: "The web promise; fears a failure in peak, when web volume is about four times a normal week [register; working]"; Problem: see finding M5; Fix: "The web promise; fears a go-live that stops orders leaving the centre in peak, when web volume is about four times a normal week (SCE11 card 1 [register; working]); a bad rule live in peak is this case's extension of that fear [working]"; Basis: see finding M5
