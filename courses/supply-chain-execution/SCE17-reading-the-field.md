---
code: SCE17
title: Reading the field
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-29
search: on
intro: How to sort the vendors of an execution-software market by kind and build a competitor sheet from public evidence, every line graded. It defines four kinds of vendor (execution specialists, ERP vendors with execution modules, mid-market and provider-focused products, automation suppliers with their own software) from Gartner's 2022 warehouse evaluation read in a copy, one filer's own grouping of its competitors and the review sites' segments; gives the vendors named by the current analyst reports for warehouse, transport and order management as dated lists, every vendor alike, with what could not be read said plainly; shows how Gartner, Forrester, Nucleus Research and IDC each sort a market, from their own published methods and the reports' criteria tables, why two firms sort one market differently, and what one ethnographic study found about the Magic Quadrant (C10 set against it); says what a vendor's pages, a release, a filing, a peer-review page and an analyst report can each tell, and what none can; names the public signals worth tracking (acquisitions, ownership changes, launches, filings) and where each is filed in the United States, Australia and the United Kingdom; and gives a method for comparing one capability across vendors without taking a vendor's word for it. Deliverable: the competitor sheet as a method and form; three sheets worked on Halvern Systems, Varnby Software and Kestrow (all fictional); a single-capability comparison (returns) on the same three; templates; the steps for a real market; glossary lines. Written 29 Nov 2026 by a fresh claude-opus-5-5 writer with search on; every reference opened that day. Known gaps: Gartner's 2026 warehouse evaluation, its method page, its FAQ, its content compliance policy and four abstracts refused the fetch; the transport and warehouse Peer Insights pages could not be read; no reprint of the 2026 order-management evaluation was found; IDC's 2026 transport assessment was not found at IDC; Nucleus's 2026 warehouse and transport matrices open on Nucleus's site only as summary pages that name the vendors Nucleus calls leading, so their full lists were not read.
---

# SCE17 · Reading the field

SCE6, SCE8 and SCE9 each gave one dated analyst list and a method for mapping a product line from its own pages. SCE16 read two vendors' audited filings. This unit puts those pieces into one tool: a **competitor sheet**, a page per vendor of one market that records what the public record says about it, line by line, each line with its source and grade. A **vendor kind** is a group of vendors that sell a similar scope of software to a similar buyer and tend to make similar claims; sorting by kind tells you who a product is competing with before you read any one vendor's pages.

Grades follow SCE1's key (section 10 there): [independent], [analyst], [vendor-reported], [practice]. A line that rests on no opened source is the course's **working description**, graded nothing; a line marked as this unit's inference rests on the graded sources it names. In a filing, the filer's audited figures are graded independent and its own descriptions vendor-reported, the rule SCE16 applied (SCE16, opening; flag F223). Lines about the case vendors carry the form value **case**, which SCE1 §10 says is no grade of evidence. Every reference was found by search and read on 29 November 2026; the source log gives the address and how much was read. A source cited "as SCE6 read it" was opened by that filed unit and not re-read.

Three limits hold throughout.

- **The 2026 warehouse evaluation could not be read.** Gartner's abstract page for its *Magic Quadrant for Warehouse Management Systems* of 29 April 2026 returned a client error, and no copy of the report's text was found; two vendors' pages that cite it hold no report text, one behind a form and one "available upon request" [vendor-reported]. The newest warehouse edition read here is the 1 June 2022 edition, in a copy on a vendor's host.
- **Gartner's own method page, FAQ and content compliance policy refused the fetch** on 29 November 2026, as they did for SCE1 on 21 November 2026 (flags F3, F4). Gartner's method is described here from the evaluation-criteria sections of two reports and from two Gartner pages that did open. Gartner's buying-guide and market-guide document pages (6046867, 5206663, 7369930; flag F142) were tried again on 29 November 2026 and each returned a client error, as did the 2026 warehouse abstract (7780053) and its Critical Capabilities abstract (7786153); SCE12 §3 and §4 stand as filed.
- **Analyst copies read here were posted by vendors.** Whatever a firm's terms, a vendor chose to post the copy (section 4).

## 1. The kinds of vendor

The course sorts vendors into four kinds, named by its brief. Each is defined below from what could be opened, with what it tends to sell on. The analyst source behind most of the definitions is one report four years old; the kinds are the course's frame, and the report's types are the evidence that analysts draw similar lines.

**What the analyst evaluation opened uses.** Gartner's 2022 warehouse evaluation splits that market into five types of vendor and covers the first four ([Gartner, Magic Quadrant for WMS, 1 June 2022, ID G00755323, copy on a vendor's host](https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a), Market Definition/Description, read through a fetch tool's paraphrase) [analyst]:

- **Application mega vendors** offer broad portfolios across most application categories, ERP and supply chain among them, and may not offer an integrated platform;
- **SCM suite vendors** offer a holistic warehouse system plus two or more other supply chain applications (logistics, planning or customer service), without finance, customer relationship or human-resources software;
- **Specialist WMS suite vendors** are independent software vendors (ISVs: companies that sell software and nothing else) focused mainly on holistic warehouse suites, other products being a modest share of their business;
- **Material handling equipment/automation vendors** focus mainly on the electromechanical side of automated warehouses and offer some warehouse system capability; the report includes them only if they routinely sell the warehouse system independently of their equipment;
- **Independent WMS component vendors**, not covered, offer stand-alone add-ons such as labour management, slotting or yard management.

The same report, on what buyers choose (as the fetch tool paraphrased it): customers increasingly favour suites that can support end-to-end supply chain and logistics orchestration, and buyers with lower-complexity warehouses (Levels 2 and 3) would be satisfied with a mega-vendor-provided warehouse system or a less functionally robust ISV offering [analyst]. SCE6 §2 gives the report's five levels of warehouse complexity, most operations sitting at Level 3 or below.

Gartner's 2026 transport evaluation, read in a copy on a vendor's host, does not sort vendors into types in its Market Definition or Market Overview; it describes transport software as serving shippers of different sizes, complexity levels, industries and regions, the landscape as highly fragmented, and consolidation as continuing ([Gartner, Magic Quadrant for TMS, 30 Mar 2026, ID G00832918](https://lp.shipsy.ai/hubfs/Shipsy%20Content%20Library/Gartner/Gartner%20MQ%20TMS%202026.pdf), read through a fetch tool's paraphrase) [analyst].

**How one filer groups its own competitors.** Manhattan Associates' Form 10-K for 2025 groups the companies it competes with into five kinds: customers' own IT departments that could build the software, ERP vendors, supply chain execution and planning vendors, point-of-sale vendors, and smaller independent companies building execution or planning software for global or single-country markets; it names companies in three of the five, which this unit does not repeat; it lists principal competitive factors that include industry expertise, functionality, integration with ERP and material handling providers, ease of implementation and total cost of ownership ([Form 10-K FY2025, Item 1, SEC EDGAR](https://www.sec.gov/Archives/edgar/data/1056696/000119312526037138/manh-20251231.htm)) [vendor-reported: the filer's own description]. WiseTech Global's 2026 Annual Report, in the part read, names no competitors and describes no competitive landscape (section 4).

The four kinds, as this course uses them:

| Kind | Definition (the course's) | Nearest type in Gartner 2022 | What it tends to sell on | Grade of that column |
|---|---|---|---|---|
| **Execution specialist** | Sells order, warehouse or transport software, one or several, and no ERP; a vendor that sells mainly to smaller or single-site operations, or mainly to logistics providers, is the third kind | SCM suite vendors; specialist WMS suite vendors | Depth in the operation; one vendor across execution (suites); end-to-end orchestration, which Gartner says buyers increasingly favour | analyst (the buyer preference); working description (the rest) |
| **ERP vendor with execution modules** | Sells an ERP (the system of record for finance, purchasing and the item master, SCE1 §3); warehouse or transport is a module of it | Application mega vendors | One vendor and the ERP already in place; Gartner says lower-complexity buyers would be satisfied with a mega vendor's warehouse system | analyst (the buyer statement); working description (the rest) |
| **Mid-market and provider-focused product** | Sells to smaller or single-site operations, or to logistics providers (a provider runs warehousing or freight for other companies, SCE8 §4), with a narrower scope | Specialist ISVs below the inclusion thresholds; no Gartner type | Speed to go live, lower cost, fit to one kind of customer (many clients in one system, client billing) | working description |
| **Automation supplier with its own software** | Sells warehouse equipment (conveyors, sorters, shuttles, robots) and the software that runs it, sometimes a warehouse system too | Material handling equipment/automation vendors | Control of the equipment layer and the layers above it (SCE5 §7: who owns release and task assignment is disputed) | analyst (the type); working description (the claim) |

The third column is this unit's reading of the report's types against the course's kinds. The last column is mostly working description: no source opened measures what any kind sells on. The one claim of this kind on the course's list, that one platform from one vendor lowers total cost (common claim C9), stays at "no independent source found" (SCE10 §12, SCE16 §5); this unit tried Gartner's 2026 suites abstract again (flag F215) and it refused the fetch.

**Two more groups to put on any sheet.** Component vendors (labour, slotting, yard) sell one module beside someone else's warehouse system, and Gartner's 2022 report excludes them by rule [analyst]. And the customer's own IT department, which the 10-K above lists as a competitor [vendor-reported], is the alternative of building; it appears on no analyst list.

**Where size enters.** The analyst reports read do not sort products by customer size (SCE6 §2; flag F55), though Gartner's page says a client can view a Magic Quadrant by company size in its interactive version (section 3), which this unit could not see. Two places in this unit's reading do. G2, a review site, publishes segment pages: on its mid-market warehouse page, a product must have at least 10 reviews from reviewers at a medium-sized business, and the reviewer tag reads "Mid-Market (51-1000 emp.)" ([G2, mid-market WMS page, last updated 1 Nov 2026](https://www.g2.com/categories/warehouse-management/mid-market)) [vendor-reported]. That sorts products by who reviewed them, which is a different thing from who the product was built for. And Nucleus Research's matrix has a quadrant it calls Core Providers, products of limited functionality at lower cost for budget-limited buyers (section 3) [analyst]; that is a placement on its two axes, and the firm does not call it a tier. Gartner's "Midmarket Context", named in the 2022 report, was not opened.

## 2. The vendors the current analyst reports name, by market

The course names real vendors only in a dated list from a named analyst report or an audited filing, every vendor on the list given alike, with no vendor assessed, ranked, compared or recommended (course brief). Each Gartner list below is given in the order the source gives it, which is alphabetical. Each Nucleus list is given in alphabetical order, because Nucleus's releases name vendors quadrant by quadrant, so that no placement can be read from the order. A list says who met one firm's inclusion rules on one date (section 3); it says nothing about who is missing for other reasons.

### 2.1 Warehouse management

**Gartner, 29 April 2026: not reproduced.** Gartner's abstract page (document 7780053) returned a client error on 29 November 2026, as it did for SCE6 on 24 November 2026 (flags F56, F57), and no copy of the text was found. Two vendors' pages give the report's date as 29 April 2026 and its analysts as S. Tunstall, R. Narang and F. Stufano ([Oracle](https://www.oracle.com/scm/logistics/warehouse-management/analyst-report/); [Infor, de-de](https://www.infor.com/de-de/resources/gartner-magic-quadrant-for-warehouse-management-systems)) [vendor-reported]. The newest Gartner list read is the 2022 edition's 17 vendors, in SCE6 §8, dated 1 June 2022 and four years old.

**Nucleus Research, *WMS Technology Value Matrix*, 11 November 2025.** The vendors named in Nucleus's release, read on Nucleus's site ([Nucleus Research, release, 11 Nov 2025](https://nucleusresearch.com/?p=40300)) [analyst, release only; the matrix itself was not read]:

- Blue Yonder
- Deposco
- e2open
- Erhardt Partner Group
- Hardis Group
- Infios
- Infor
- Logiwa
- Made4Net
- Manhattan Associates
- Mantis
- Mecalux
- Microsoft
- Nextworld
- NorthStar
- Oracle
- Reply
- SAP
- Savant Software
- Softeon
- Synergy Logistics
- Tecsys
- Vinculum

The spellings are the release's. Nucleus's own research index lists *Warehouse Management System Technology Value Matrix 2026*, dated 10 November 2026, document 26201 ([Nucleus Research, research index, read 29 Nov 2026](https://nucleusresearch.com/research/)) [analyst, index entry only], so the 2025 list above is superseded. The document's own page opened on 29 November 2026 as a summary with a "Get Access" button; it names only the vendors Nucleus calls leading providers, not every vendor evaluated, so naming them here would give a placement, and none is named ([Nucleus Research, document page, 10 Nov 2026](https://nucleusresearch.com/research/single/warehouse-management-system-technology-value-matrix-2026/)) [analyst, summary page only]. Its 2026 list is not given here, and is to be read in the matrix itself. IDC's 2026 MarketScapes for warehouse management, for retail and for manufacturing, are named in vendors' releases and trade-press items only; no IDC page for either was found by search on 29 November 2026, and nothing from them is given.

### 2.2 Transportation management

**Gartner, *Magic Quadrant for Transportation Management Systems*, 30 March 2026** (ID G00832918; analysts B. Johns, O. Sanchez Duran, M. Jain). The 16 vendors, as SCE8 §8 read them in a copy on 27 November 2026; this unit re-opened the same copy on 29 November 2026 for its method sections [analyst]:

- Alpega
- Bluerock TMS
- Blue Yonder
- C.H. Robinson
- E2open
- Infios
- Manhattan Associates
- Oracle
- Pando
- SAP
- Shipsy
- Shipwell
- Tesisquare
- TMSfirst
- Uber Freight
- vTradEx

The report says no vendors were added and one was dropped (SCE8 §8) [analyst].

**Nucleus Research, *Transportation Management Technology Value Matrix 2025*, 14 October 2025.** The vendors named in Nucleus's release, read on Nucleus's site on 29 November 2026 ([Nucleus Research, release, 14 Oct 2025](https://nucleusresearch.com/?p=40296)) [analyst, release only; the matrix itself was not read]. In alphabetical order:

- Alpega
- Aptean
- BlueRock
- Blue Yonder
- Blume Global
- CH Robinson
- Descartes
- e2open
- FreightPOP
- Infios
- Infor
- Kinaxis
- Manhattan Associates
- Oracle
- Pando
- Princeton TMX
- SAP
- Shipsy
- Shiptify
- Shipwell
- Turvo
- Uber Freight

The spellings are the release's. Nucleus's site lists *TMS Technology Value Matrix 2026*, dated 13 October 2026, document 26186, so the 2025 list above is superseded; the document's page opened on 29 November 2026 as a summary with a "Get Access" button and names only the vendors Nucleus calls leading providers, so, as for warehouse, none is named here ([Nucleus Research, document page, 13 Oct 2026](https://nucleusresearch.com/research/single/tms-technology-value-matrix-2026/)) [analyst, summary page only]. No release of Nucleus's own for the 2026 edition was found by search that day. IDC's *MarketScape* for transportation management systems in 2026 (seed A7) has no page of IDC's own that this unit's searches returned; vendors' releases about it were found and not used, so nothing from it is given.

### 2.3 Order management

**Gartner, *Magic Quadrant for Distributed Order Management*, 12 November 2026.** The vendors listed on Gartner's abstract page under "Included in Full Research", read on 29 November 2026; the report itself was not read and no copy was found ([Gartner, abstract](https://www.gartner.com/en/documents/8617033)) [analyst, abstract page only]:

- Blue Yonder
- Fluent Commerce
- fulfillmenttools
- IBM
- Infios
- Kbrw
- KIBO Commerce
- Manhattan Associates
- OneStock
- Oracle
- Pipe17
- Retail Unity
- Salesforce
- SAP

The 14 names match SCE9 §14's reading of 27 November 2026 (flag F111). The abstract's summary says a convergence across B2B and B2C channels is shaping the market [analyst].

**Nucleus Research, *OMS Technology Value Matrix 2026*, 21 April 2026.** The vendors named in Nucleus's release, read on Nucleus's site ([Nucleus Research, release, 21 Apr 2026](https://nucleusresearch.com/news/nucleus-research-releases-2026-oms-technology-value-matrix/)) [analyst, release only]:

- Aptean (Logility)
- Blue Yonder
- Deposco
- fabric
- Fluent Commerce
- Fulfillmenttools
- IBM Sterling Order Management
- Infios
- Infor
- KBRW
- Kibo
- Manhattan Associates
- NetSuite
- NewStore
- OneStock
- Oracle Fusion
- Salesforce
- SAP

**Forrester** published *The Forrester Wave™: Order Management Systems, Q1 2025*; a post on Forrester's site by an analyst and a research associate names it as Forrester's most recent evaluation of order management providers and gives no vendor list ([Pfeiffer & Gonzalez, Forrester blog, 8 May 2025](https://www.forrester.com/blogs/highlight-reel-insights-from-the-latest-oms-forrester-wave)) [analyst]. The post says the evaluation also reviewed vendors' generative AI work, which this course does not treat. No list from it is given here.

## 3. How an analyst report sorts vendors, and why two firms sort differently

An analyst evaluation has the same parts whoever makes it: **inclusion criteria**, the rules that decide which vendors are evaluated; **evaluation criteria**, what each included vendor is scored on, with weights; **inputs**, where the evidence comes from; and a **graphic**, which turns the scores into positions. Each firm's choices are set out below from its own published pages.

**Gartner.** A Magic Quadrant places vendors on two measures, Ability to Execute and Completeness of Vision, in four quadrants (SCE1 §8) [analyst]. Gartner's page on using one defines them: "Leaders execute well against their current vision and are well positioned for tomorrow"; "Challengers execute well today or may dominate a large segment" without a clear grasp of market direction; Visionaries "understand where the market is going" or have a vision for changing its rules, and do not yet execute well; "Niche Players focus successfully on a small segment", or are unfocused ([Gartner, "How do I use a Gartner Magic Quadrant?", undated](https://gartner.co.uk/en/methodologies/magic-quadrants-research)) [analyst]. The same page says a client can adjust the weighting of each criterion in the interactive version and view the market by industry, region and company size [analyst].

The criteria and their weights are printed in each report. The two read here use the same fifteen criteria: under Ability to Execute, Product or Service, Overall Viability, Sales Execution/Pricing, Market Responsiveness/Record, Marketing Execution, Customer Experience and Operations; under Completeness of Vision, Market Understanding, Marketing Strategy, Sales Strategy, Offering (Product) Strategy, Business Model, Vertical/Industry Strategy, Innovation and Geographic Strategy. Twelve carry the same weight in both. Three differ: Market Responsiveness/Record is Medium for warehouse in 2022 and High for transport in 2026; Business Model and Vertical/Industry Strategy are Medium in 2022 and Low in 2026 ([2022 WMS](https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a); [2026 TMS](https://lp.shipsy.ai/hubfs/Shipsy%20Content%20Library/Gartner/Gartner%20MQ%20TMS%202026.pdf), Evaluation Criteria, read through a fetch tool) [analyst]. Product or Service, Overall Viability, Customer Experience, Operations, Market Understanding, Offering (Product) Strategy, Innovation and Geographic Strategy are High in both; Sales Execution/Pricing, Marketing Execution, Marketing Strategy and Sales Strategy Medium in both [analyst].

```viz
{"kind": "matrix", "title": "Gartner's criterion weights in two evaluations", "cols": ["WMS 2022", "TMS 2026"], "rows": [{"label": "Market Responsiveness/Record", "cells": [{"mark": "Medium", "tone": 3}, {"mark": "High", "tone": 2}]}, {"label": "Business Model", "cells": [{"mark": "Medium", "tone": 3}, {"mark": "Low", "tone": 4}]}, {"label": "Vertical/Industry Strategy", "cells": [{"mark": "Medium", "tone": 3}, {"mark": "Low", "tone": 4}]}, {"label": "The other 12 criteria", "cells": ["same", "same"]}], "legend": [{"mark": "High", "means": "weighted high", "tone": 2}, {"mark": "Medium", "means": "weighted medium", "tone": 3}, {"mark": "Low", "means": "weighted low", "tone": 4}], "caption": "Section 3 of this unit: the three criteria whose weights differ between Gartner's Magic Quadrant for Warehouse Management Systems (1 June 2022, ID G00755323) and for Transportation Management Systems (30 March 2026, ID G00832918), from their Evaluation Criteria tables, read in copies on vendors' hosts on 29 November 2026. The other twelve criteria carry the same weight in both."}
```

The inclusion rules differ more. The 2022 warehouse evaluation required, among other things, more than 10% of warehouse revenue or of customers outside the home region and resources in three or more regions, and a market-presence path such as warehouse revenue above $20 million (or three-year growth of at least 20%) with at least 100 live references and 10 net new customers in the prior year, and more than 20% of the warehouse business sold independently of other products and services [analyst]. The 2026 transport evaluation required, among other things, a product generally available by 31 October 2025 covering truckload, less-than-truckload, parcel and ocean; customers in at least seven industries; at least $10 million of prior-year stand-alone transport revenue; three-year growth in customers and revenue of at least 20%; at least 50 live customers and 10 new named customers in the previous year; and at least 10 live customers outside the home region, in at least two of six regions [analyst]. Both as the fetch tool paraphrased them. As this unit's inference: a vendor that sells in one country is absent from either list by rule; a small vendor is absent from the 2022 warehouse list unless it grew fast (three-year growth of at least 20%), and a small or slow-growing one from the 2026 transport list, whatever its product does; and a firm can reweight its own criteria between markets, so a position in one Magic Quadrant is not on the same scale as a position in another.

**Forrester.** SCE1 §8 read Forrester's Wave method in full: the analyst sets inclusion criteria, drafts evaluation criteria intended to be differentiating, and weights them at scoring; vendors supply a questionnaire, a strategy and product demonstration, and reference customers, whom Forrester interviews or surveys; the graphic has three bands, Leader, Strong Performer and Contender, and for Waves begun on or after 1 July 2024 and publishing in the fourth quarter of 2024, customer feedback replaced market presence on the graphic ([Forrester Wave Methodology, last modified 28 Apr 2026](https://www.forrester.com/marketing/policies/forrester-wave-methodology.html), as SCE1 read it) [analyst].

**Nucleus Research.** Its *Value Matrix* places products on two axes, **usability** (interface, role-based views, training needed, mobile access, effect on user productivity) and **functionality** (breadth and depth of the core, industry tools, ease of integrating add-ons, investment beyond the core); each product is scored 1 to 10 on each, the scores rebalanced so that "5,5 is the center of the matrix", and the centre, the market's average, is reset at every edition: "The Value Matrix is a relative ranking" ([Nucleus Research, "Understanding the Value Matrix", I. Campbell, August 2025, X222](https://nucleusresearch.com/wp-content/uploads/2023/12/x222-Understanding-the-Value-Matrix.pdf)) [analyst]. Its inputs, in order of preference: customers using the product; customers who considered it and chose a competitor; the analysts' own assessment from vendor briefings and demonstrations [analyst]. Its four quadrants are Leaders, Experts (deep, often industry-specific functionality, more training or consultants), Accelerators (easy to use, quick to deploy, often a niche) and Core Providers (limited functionality at a relatively low cost, for organisations with a limited budget), and it writes that "There is no “bad” quadrant in the Value Matrix" [analyst]. The document does not say how vendors are chosen for a matrix or whether they pay.

**IDC.** Its *MarketScape* places a vendor's offering on two axes, Capabilities and Strategies, in four segments, Leaders, Major Players, Contenders and Participants; vendor market share "is represented by the size of the individual bubble icon" ([IDC, "IDC MarketScape", updated 25 Mar 2026](https://www.idc.com/promo/idcmarketscape)) [analyst]. The page names inclusion criteria without stating them and says nothing of inputs or payment.

```viz
{"kind": "matrix", "title": "How four analyst firms sort a market", "cols": ["What the axes measure", "Main inputs stated", "Categories"], "rows": [{"label": "Gartner Magic Quadrant", "tone": 2, "cells": ["Ability to Execute; Completeness of Vision", "not read (method page refused)", "Leaders, Challengers, Visionaries, Niche Players"]}, {"label": "Forrester Wave", "tone": 3, "cells": ["criteria set per Wave; customer feedback on graphic", "questionnaire, demo, references", "Leader, Strong Performer, Contender"]}, {"label": "Nucleus Value Matrix", "tone": 4, "cells": ["functionality; usability (relative)", "customers first, then briefings", "Leaders, Experts, Accelerators, Core Providers"]}, {"label": "IDC MarketScape", "tone": 5, "cells": ["Capabilities; Strategies; bubble = share", "not stated on page", "Leaders, Major Players, Contenders, Participants"]}], "caption": "Section 3 of this unit, from each firm's own page: Gartner's \"How do I use a Gartner Magic Quadrant?\" and SCE1 §8 (FAQ); Forrester's Wave Methodology as SCE1 §8 read it; Nucleus Research, \"Understanding the Value Matrix\" (August 2025); IDC's MarketScape page (updated 25 March 2026); all read 29 November 2026 except where SCE1 is named."}
```

**Why two firms sort the same market differently**, shown on their methods (this unit's inference from the pages above):

1. **They measure different things.** Vision against execution, functionality against usability, capabilities against strategies: a product strong on one firm's axis has no reason to sit in the same place on another's.
2. **They draw the market's boundary differently.** Gartner's evaluation is of *distributed* order management; Nucleus's and Forrester's are of order management systems. Gartner's own glossary keeps order management outside execution while giving it a Magic Quadrant (SCE1 §6).
3. **They admit different vendors.** Inclusion rules differ by firm and by market (above), and Nucleus's document states none.
4. **They weigh different evidence.** Nucleus ranks customer interviews first; Forrester takes a vendor questionnaire, a demonstration and references; IDC's page does not say.
5. **Some scales are relative.** Nucleus resets its centre at every edition, so a product can move without changing.
6. **They publish on different dates.** The two order lists in section 2.3 are seven months apart.

The two order management lists show the effect, without placing any vendor. Matching names as printed, and counting a product or parent name as the vendor's where the company name is the same (this unit's matching), 12 names appear on both, 2 only on Gartner's and 6 only on Nucleus's.

```viz
{"kind": "compare", "title": "Two analyst lists of one market: names matched", "unit": "", "max": 14, "rows": [{"label": "On both lists", "value": 12}, {"label": "Only on Gartner's DOM list (12 Nov 2026)", "value": 2}, {"label": "Only on Nucleus's OMS list (21 Apr 2026)", "value": 6}], "caption": "Section 2.3 and 3 of this unit: names on Gartner's Magic Quadrant for Distributed Order Management abstract page (14 names) and Nucleus Research's 2026 OMS Technology Value Matrix release (18 names), both read 29 November 2026; matching by company name is this unit's. No vendor is placed or named in the figure."}
```

**What research found about the tool.** Pollock and Williams followed the shaping of the Magic Quadrant for one market sector over about a year, observing one IT manager at a user organisation as he subscribed to Gartner's services and worked with its analysts; they interviewed vendors and practitioners, read Gartner's documents and had access to hundreds of emails between the manager, Gartner analysts and a software vendor ([Pollock & Williams, 2009, *Information and Organization* 19(2), author's version](https://doi.org/10.1016/j.infoandorg.2009.01.001)) [independent: one ethnographic study, enterprise software, not execution software]. They describe the Magic Quadrant as "an attempt to compare and rank software vendors according to a number of predefined measures", a comparative, ordinal tool; they report vendors investing heavily in Gartner's questionnaires and recasting themselves in strategic terms; and they found users sceptical of its accuracy and of analysts' independence who used it all the same: that the tool "was treated as ‘real’" though people knew it "to be a simplified convention" [independent]. Their argument is that the quadrant is "‘performative’": by being used, it shapes the market it describes [independent; the authors' interpretation of their case].

**Common claim C10, "The vendor in the Leaders quadrant is the best choice."** The firms do not make it: Gartner's page calls the Magic Quadrant a first step and says "There are good reasons to consider market challengers" [analyst]; Gartner's 2024 note says not to base a decision on the evaluation only (SCE1 §8, abstract) [analyst]; Nucleus says no quadrant is bad [analyst]; Forrester's required disclaimer says it does not endorse any company in a Wave (SCE1 §8) [analyst]. Pollock and Williams show buyers using the quadrant while doubting it, which is evidence of use and says nothing of outcomes [independent]. This unit's search found no study that tests whether buyers who chose a Leader fared better. **No independent source found.**

## 4. What each public source can tell you, and what none can

| Source | What it can tell you | What it cannot | Grade |
|---|---|---|---|
| A vendor's own pages | What the vendor claims its product does, the modules by its own names, the customers it chooses to name (SCE6 §9) | Whether a feature works, at what volume, in which deployment, standard or customised | vendor-reported |
| A vendor's release | That the vendor said something on a date: a launch, a placement, an acquisition | Anything beyond the vendor's account; a placement claim states only that vendor's position | vendor-reported |
| An audited filing | The filer's own revenue by line, research spending, contracted revenue (SCE16 §3) [independent]; its description of itself, its competitors and its strategy [vendor-reported] | Any one customer's price; anything about private vendors or about competitors' figures | independent (figures); vendor-reported (descriptions) |
| A peer-review page | How many products a site lists and how many ratings each carries, on a date; what a counted number of reviewers say | How a product performs; reviewers are partly invited by vendors (SCE1 §7) | analyst (Gartner's product counts); vendor-reported (ratings counts on any site; G2; what reviewers say) |
| An analyst report | Who met the inclusion rules on a date; the firm's scored view by its own method | What the product does on your floor; the report you can read is often a vendor's chosen copy | analyst |

**What the filings add for sorting by kind.** The two filings SCE16 read each say what the filer is. Manhattan's 10-K says its solutions are "solely focused on enterprise commerce capabilities" and that its supply chain solutions are focused on the distribution and transportation operations of the enterprise; its revenue by line (SCE16 §3.1) shows services as the largest line in 2025 [vendor-reported for the descriptions; independent for the figures]; WiseTech's (SCE16 §3.2) shows Recurring On-Demand License revenue as its largest line in the year to 30 June 2026 [independent]. WiseTech's 2026 Annual Report says "We build mission-critical operating systems that keep the world's supply chains moving", describes its product as "the operating system used by many of the world's leading logistics service providers", and gives "more than 20,000 customers across 193 countries" ([Annual Report 2026, ASX](https://announcements.asx.com.au/asxpdf/20261013/pdf/0757qhq52bcqg2.pdf), pp. 3–5 as extracted) [vendor-reported]. A filing's self-description and its revenue lines are the public record's best evidence of kind; they are still the filer's words about itself.

**Peer-review counts by market (flag F161), read 29 November 2026.**

- Gartner Peer Insights, distributed order management market (features updated July 2025): 71 products listed; no total count of reviews shown; the 20 listings on the first page carried 69 ratings between them (this unit's sum of the counts shown); the other 51 listings were not read; no reviewer filter by role, industry, company size or region appeared on the page ([DOM market page](https://www.gartner.com/reviews/market/distributed-order-management-systems)) [analyst for the product count; vendor-reported for the ratings counts, which vendors can raise by inviting reviewers (SCE1 §10, question 1)].
- Gartner's transport market page returned a client error and its warehouse market page was refused by this session's permission check, so the counts stay as SCE8 §9 (92 products, 27 Nov 2026) and SCE1 §7 and SCE6 §2 (140 products, 21 and 24 Nov 2026) read them [analyst].
- G2, transport category (stats of November 2026): 798 products; "10,300+ Authentic Reviews" in a section about G2 in general, and "10199 verified user reviews" in the page's description; breakdowns by company size appear only per product, as percentages ([G2, TMS category, last updated 14 Nov 2026](https://www.g2.com/categories/transportation-management)) [vendor-reported].
- G2, order management category (stats of November 2026): 876 products; "39,600+ Authentic Reviews" in a section about G2 in general, and "38285 verified user reviews" in the page's description ([G2, order management, page 2](https://www.g2.com/categories/order-management?page=2)) [vendor-reported]. Its category takes in more than the order systems of SCE9 (this unit's reading of the page's title and scope; not measured).
- G2, warehouse category: 680 products in October 2026, as SCE13 §7 gives the quality review's reading [vendor-reported].

No page read gives a count of reviews by reviewer role. As this unit's inference: a review count tells you how many people a vendor and a site brought to the page, and the product counts differ between sites for the same market (transport: 92 products on Gartner's page, SCE8 §9, against 798 on G2's).

**What none of them gives.**

- **Win rates.** No source opened gives a win rate for any vendor of execution software (SCE12 §10), and the course states none for a private company.
- **Prices.** One filer calls the selling price of its cloud subscriptions "highly variable" (SCE16 §3.1) [vendor-reported]; no public figure exists for the price of any line to any customer in what the course opened (SCE16). On a sheet, the price line reads "no public figure".
- **Roadmaps.** Gartner scores Offering (Product) Strategy and Innovation, weighted high in both reports read (section 3), and Forrester takes a strategy session (SCE1 §8) [analyst]; as this unit's inference, the analysts see plans that the reports summarise and the public does not see; Nucleus says its trend arrows rest partly on vendors' roadmaps ("Understanding the Value Matrix", August 2025) [analyst]. A vendor's release about a future product is its own statement of intent [vendor-reported].
- **What the analyst firm's terms allow you to see.** Gartner's reprint guidelines say an organisation must purchase a reprint "if you wish to use any Gartner graphic that evaluates or lists organizations", that content from vendor-profile sections cannot be picked, that competitive usage of content from a report focused on a single vendor or product is not allowed, and that reprint PDFs cannot be shared, prospects being sent to an HTML link ([Gartner, "Reprint Focused Guidelines", Flex Reprints, undated](https://www.gartner.com/en/about/policies/flex-reprints)) [analyst]. The two Gartner copies this course read (SCE6, SCE8) were PDFs on vendors' hosts, and the 2026 copy's own notice forbids reproduction or distribution without Gartner's written permission [analyst]; how those copies relate to Gartner's terms was not established. On SCE1 §8's working assumption, that vendors license the reprints found on their sites (flag F4): Gartner's guidelines confirm that a purchased reprint is required to use a Gartner graphic that evaluates or lists organisations [analyst]; they do not say that a PDF on a vendor's host is a reprint, and they say "sharing the reprint as a PDF is not permitted" [analyst]. As this unit's reading, SCE1 §8 is confirmed as a rule for graphics and not confirmed for the PDF copies found on vendors' hosts; any change to SCE1 §8 goes by the correction route.

## 5. The public signals worth tracking

A **signal** is a dated public event that changes what a vendor is, owns or sells. Four kinds matter for a competitor sheet; each is filed somewhere you can check, and the place depends on the vendor's listing and country.

| Signal | What it can change on a sheet | Where it is filed | Grade |
|---|---|---|---|
| **Acquisition** (the vendor buys or is bought) | Kind (a specialist inside a suite), lines, segments, list names | United States: a Form 8-K, the current report a listed company files "within four business days" of most triggering events; Item 2.01 for completing an acquisition or disposal of significant assets, Item 1.01 for a material agreement outside the ordinary course ([Investor.gov, "How to Read an 8-K", 26 Jan 2021](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/how-read-8)). Australia: an announcement under Listing Rule 3.1, which says an entity aware of information a reasonable person would expect to have "a material effect on the price or value" of its securities must "immediately tell ASX that information" ([ASX Guidance Note 8, amended 5 Jun 2021](https://www.asxonline.com/static/companies/files/listings/guidance/gn08_continuous_disclosure.pdf)). The annual filing afterwards | independent, for the text of Listing Rule 3.1; practice, for the SEC's investor bulletin (a regulator's guidance, which SCE1 §10 does not name; notes, Need 17) |
| **Ownership change** (a new controlling owner, including private equity, SCE16 §8) | Who decides the roadmap and the price; whether the vendor stays listed | United States: Form 8-K Item 5.01, where "the company must identify the persons who have acquired control" (Investor.gov). United Kingdom, for UK companies other than those whose voting shares are admitted to trading on a regulated market in the UK or the European Economic Area, or on specified markets in Switzerland, the USA, Japan and Israel, which are exempt as "subject to other transparency rules" ([gov.uk, *Register of People with Significant Control* (guidance), version 4, published November 2025, para. 1.2.4](https://assets.publishing.service.gov.uk/media/691c2c0c84a267da57d70645/register-of-people-with-significant-control.pdf)): the register of people with significant control, which names any individual holding more than 25% of shares or votes, or the right to appoint or remove most of the board; changes go to Companies House within 14 days, and the register is public ([gov.uk, PSC summary guidance, 19 Nov 2025](https://www.gov.uk/government/publications/people-with-significant-control-summary-guidance/summary-guidance-for-companies-register-of-people-with-significant-control-pscs)) | practice, for the SEC's investor bulletin and the government's guidance (SCE1 §10 names neither; notes, Need 17) |
| **Product launch or retirement** | Lines and modules; what it claims to lead on | The vendor's release and its documentation or release notes | vendor-reported |
| **Filing** (annual report, Form 10-K, interim reports) | Revenue by line, research spending, self-description, competitors named, acquisitions completed | The regulator's site (SEC EDGAR; ASX announcements) or the company's investor page; for US filers, executive departures appear as 8-K Item 5.02 (Investor.gov) | independent (audited figures); vendor-reported (descriptions) |

Two examples from filings already in the course, given alike. Manhattan's 10-K carries a strategy heading "Acquire or Invest in Complementary Businesses" and says it evaluates strategic acquisition opportunities [vendor-reported]. WiseTech's 2026 report says "In August 2025, we significantly expanded the business with the acquisition of e2open", which it says "extends WiseTech from logistics execution into connected supply chain orchestration" [vendor-reported]; that business appears under its own name on the 2025 and 2026 lists in section 2, which were compiled by firms with their own dates and rules. As this unit's inference: an analyst list can name an acquired business under its own name even when the list is dated after the acquisition, as the lists here are, so check each name on a list against the filings dated before and after the list.

A fifth signal is a vendor added to or dropped from an analyst list between editions: the 2026 transport evaluation says none was added and one dropped (SCE8 §8) [analyst]. A drop says the vendor did not meet that edition's rules, which section 3 shows can change.

**Regions.** The filing rules above are United States, Australian and United Kingdom rules. No European Union listing rule or register was opened, and no filing of a European-listed execution vendor was read (flag F222); what a European vendor must disclose, and where, is a question for the relevant exchange's or registry's own pages. Many execution vendors are private (SCE16 §3, working description) and file no accounts that a listing would require; for them, releases and registers are most of the record.

## 6. How to compare one capability across vendors

Comparing vendors on one capability means comparing their evidence for it, line by line, and grading each line. A vendor's page that claims a capability is evidence of the claim (course brief; SCE1 §10). The method below is the course's own; no source opened tests it.

1. **Define the capability as physical work.** Take its line from the capability lists (SCE6 §6 for warehouse lines W1 to W29; SCE8 §7 for transport T1 to T24; SCE9 §13 for order O1 to O25) and write down the event on the floor or at the desk it stands for, and who does it (SCE13's cards).
2. **Record each vendor's claim in its own words**, with the page, the module that claims it and the date [vendor-reported]. Where no page claims it, write "no public claim found", which differs from "not offered".
3. **Read the documentation, where public.** A help page or release note says what fields, screens and rules exist, more specifically than marketing; it is still vendor-reported and may describe a version other than the one sold.
4. **Check whether an analyst scored it.** Gartner publishes Critical Capabilities reports beside its Magic Quadrants (SCE1 §8, SCE6 §8) [analyst]; none was read beyond the abstract page of *Critical Capabilities for Distributed Order Management* (12 Nov 2026), which gives the vendors' names and five use-case headings and no scores (SCE9 §1, §14), so how a capability is scored there is not stated here.
5. **Read what a counted number of reviewers say about it**, with the count, the date and the reviewer kind where the page shows it [vendor-reported].
6. **Mark what only the buyer can observe.** A scripted demonstration on the buyer's own scenario (SCE12 §6, SCE15), a reference call (SCE12 §7) and a proof of concept (SCE12 §8) show the product working; none is public, and each is the buyer's own observation.

As this unit's inference, the result of a public comparison is a table of claims and their grades, which tells you where to look in a demonstration. It does not tell you which product does the work better.

## 7. The limits of doing this from outside

- **Everything public about a product is either the vendor's word or someone's view of it.** The analyst sees briefings and demonstrations, the reviewer sees one site, the filer describes itself (section 4).
- **The lists lag and leave vendors out by rule.** An evaluation is dated, its inclusion rules exclude single-region and component vendors and most small ones (section 3), and the warehouse list this course could read is from 2022.
- **The copy you read was chosen.** Gartner's terms require a purchased reprint to show a graphic that lists organisations (section 4) [analyst]; Forrester's require reprint rights to post a Wave (SCE1 §8) [analyst]. A vendor posts the evaluations it chooses.
- **Review counts measure invitations as much as use.** Vendors can invite their customers to review (SCE1 §7) [analyst].
- **Prices, win rates and roadmaps are missing** (section 4), so a sheet built from outside cannot say who wins or what it costs.
- **The tool shapes the market it describes.** Pollock and Williams's case shows vendors reshaping how they present themselves for an evaluation and buyers acting on it while doubting it [independent: one case].
- **What a public sheet leaves out by design.** As this unit's inference: a sheet built from public sources is checkable because every line carries its source; what is known from inside any vendor has no public source and stays off it (course brief: nothing from inside any vendor appears).

## On a site visit

This unit is about the market, so the questions are for colleagues in sales, services and product.

- **Ask sales** which vendors they meet most often in deals, and which kind each is; set the answer against the sheet's kind lines, since a salesperson's account of a competitor is an account (SCE12 §10).
- **Ask sales** which analyst reports buyers bring to the table, and in what copy; note the date of each.
- **Ask services** which competitor's product they replace most often, and what the customer said triggered it (SCE16 §7).
- **Ask product** which capability lines on the sheet rest on a public claim only, and which have been seen in a demonstration or reference; the second kind cannot go on a public sheet.
- **Ask product** what the team would want to know that no public source gives (prices, win rates, roadmaps) and where that knowledge comes from now.
- **Ask anyone** when the sheet was last checked against filings and releases (section 5).

## Self-check

1. **Name the four kinds of vendor and the two groups that sit beside them.** Execution specialists, ERP vendors with execution modules, mid-market and provider-focused products, automation suppliers with their own software; beside them, component vendors and the customer's own IT department (section 1).
2. **What did Gartner's 2022 warehouse report say buyers favour?** Increasingly, suites that support end-to-end supply chain and logistics orchestration; buyers with lower-complexity warehouses would be satisfied with a mega vendor's system or a less robust ISV offering (section 1) [analyst].
3. **Why is a small or single-country vendor missing from a Magic Quadrant?** Its inclusion rules require revenue or growth (both, in the 2026 transport rules), customer counts and customers outside the home region (section 3) [analyst].
4. **Give two reasons two firms sort the same market differently.** Different axes (vision and execution against functionality and usability), different boundaries, inclusion rules, inputs, relative scales and dates (section 3).
5. **What does Nucleus's centre point do?** It is the market's average, reset at every edition, so the matrix is a relative ranking (section 3) [analyst].
6. **What did Pollock and Williams find about the Magic Quadrant?** In one ethnographic case, users doubted its accuracy and still treated it as real; vendors invested in the questionnaires; the authors call it performative (section 3) [independent].
7. **Which filing reports an acquisition in the United States, and how fast?** A Form 8-K, Item 2.01, within four business days of most triggering events (section 5) [practice: the SEC's investor bulletin].
8. **What goes in a sheet's price line for a private vendor?** "No public figure" (section 4; SCE16).

## Deliverable

### A. The competitor sheet: method and form

**Method** (the course's own; section 6 for one capability, section 5 for signals):

1. **Fix the market and the date.** One market (warehouse, transport, order), one reading date for every line.
2. **Collect the lists.** Every current analyst list for the market, each with its firm, title, date and how it was read; note what could not be opened (section 2).
3. **Add the names no list carries**: component vendors, mid-market products, the customer's own IT (section 1).
4. **Sort each vendor by kind** from its filing's self-description where there is one, else its own pages; grade the line by its source.
5. **Fill the sheet's lines** from the vendor's pages, releases, filings and review pages, each with its source and grade.
6. **Write the gaps**: "no public claim found", "no public figure", "not on any list read".
7. **Check the signals** against filings and registers dated after the lists (section 5), and re-date the sheet.

```viz
{"kind": "flow", "title": "Building a competitor sheet from public sources", "steps": [{"label": "Fix market and date", "note": "one reading date"}, {"label": "Collect the lists", "note": "firm, title, date, how read"}, {"label": "Add unlisted names", "note": "components, mid-market, own IT"}, {"label": "Sort by kind", "note": "filing or own pages"}, {"label": "Fill the lines", "note": "source and grade each"}, {"label": "Write the gaps", "note": "no public claim or figure"}, {"label": "Check the signals", "note": "filings after the list"}], "caption": "Deliverable A of this unit: the seven steps of the competitor sheet method, the course's own; the sources at each step are sections 1 to 5 of this unit."}
```

**Form.** One sheet per vendor; one row per line; each row has a value, a source and a grade.

| Line | What goes in it |
|---|---|
| Vendor | The name as the source prints it; the reading date |
| Kind | One of the four kinds of section 1, or component vendor |
| Segments it names | The industries, sizes and regions the vendor names as its customers |
| Lines and modules | Its product lines and modules in its own names |
| What it claims to lead on | Its own words about itself, quoted |
| Delivery | How the vendor says the product is deployed and implemented (cloud, hosted, own servers; own services or partners) |
| Analyst listing with date | Each list it appears on: firm, title, date, how read; "not on any list read" |
| Peer-review count | Site, market, count of ratings for the product, date |
| Signals | Acquisitions, ownership, launches, filings, with dates |
| Revenue by line | Audited figures for a listed vendor; "no public figure" for a private one |
| Price | A published figure, or "no public figure" |
| Open questions | What a demonstration or reference call would have to settle |

### B. Three sheets worked on the case register (all fictional)

Every line below is fictional, comes from the case register or from a filed unit's register rows, and is evidence of nothing in the world. No fictional vendor stands for a real one. Grade column: **case**, SCE1 §10's form value for a row resting on the register. The case vendors are placed on the course brief's kinds, which the register itself uses, and on no analyst's types (flag F53). SCE6 §2 placed them on Gartner's 2022 types and its register row says this unit inherits that placement; this unit does not, pending the owner's decision on F53, and section 1's third column reads the types against the kinds without placing any case vendor.

**B1. Halvern Systems (fictional)**

| Line | Value | Source | Grade |
|---|---|---|---|
| Vendor | Halvern Systems (fictional); read 29 Nov 2026 | case register | case |
| Kind | Execution specialist: sells order, warehouse and transport software, and nothing else | register, "Kind" | case |
| Segments it names | Retailers, distributors and logistics providers, mid-sized to large | register, "Customers it names" | case |
| Lines and modules | Halvern Warehouse (Labour, Voice, Yard, Slotting, Automation Connect, Client Billing); Halvern Transport (Rating and Tendering, Fleet Routing, Tracking, Freight Audit, Claims); Halvern Order (Availability, Promising, Sourcing Rules, Store Fulfilment, Returns) | register; mapped in SCE6 deliverable B, SCE8 deliverable C, SCE9 deliverable C | case |
| What it claims to lead on | "One vendor for execution" | register, "What it says of itself" | case |
| Delivery | Cloud subscription; implementation by its own services team and by partners | register | case |
| Analyst listing with date | Not on any list read: a fictional vendor appears on no real list | this unit | case |
| Peer-review count | None: fictional | this unit | case |
| Signals | None in the register | register | case |
| Revenue by line | No public figure: fictional; the register gives none | register | case |
| Price | No public figure (SCE16 deliverable A prices no line) | SCE16 | case |
| Open questions | Whether "one vendor" covers carrier labels: SCE6 left it open, and SCE10 placed labels and manifests in the warehouse line by the course's placement rule, not as a register fact (SCE6, SCE10 register rows); what the core systems hold, which the register does not name (SCE6, SCE8, SCE9 assumptions) | register rows | case |

**B2. Varnby Software (fictional)**

| Line | Value | Source | Grade |
|---|---|---|---|
| Vendor | Varnby Software (fictional); read 29 Nov 2026 | case register | case |
| Kind | ERP vendor with execution modules: sells an ERP; warehouse and transport are modules of it | register, "Kind" | case |
| Segments it names | Manufacturers and wholesalers already on its ERP | register | case |
| Lines and modules | Varnby Warehouse and Varnby Transport, sold with the ERP; no separate order system; Varnby Planning, sold with the ERP | register; "from Supply Chain Planning" row | case |
| What it claims to lead on | "No integration to build" | register | case |
| Delivery | Not in the register | register | case |
| Analyst listing with date | Not on any list read: fictional | this unit | case |
| Peer-review count | None: fictional | this unit | case |
| Signals | None in the register | register | case |
| Revenue by line | No public figure: fictional; the register gives none | register | case |
| Price | No public figure | course rule | case |
| Open questions | Whether "no integration" holds for carriers and automation, which sit outside any ERP (SCE6 §5 names the integrations every site needs); whether it sells to a buyer not on its ERP | this unit's reading | case |

**B3. Kestrow (fictional)**

| Line | Value | Source | Grade |
|---|---|---|---|
| Vendor | Kestrow (fictional); read 29 Nov 2026 | case register | case |
| Kind | Mid-market and provider-focused product: a mid-market warehouse specialist selling one warehouse system and nothing else | register, "Kind"; this unit's placement on the brief's kind | case |
| Segments it names | Smaller distributors and online sellers, single-site | register | case |
| Lines and modules | Kestrow WMS, with Mobile, Parcel Shipping, Returns | register | case |
| What it claims to lead on | "Live in weeks" | register | case |
| Delivery | Not in the register | register | case |
| Analyst listing with date | Not on any list read: fictional | this unit | case |
| Peer-review count | None: fictional | this unit | case |
| Signals | None in the register | register | case |
| Revenue by line | No public figure: fictional; the register gives none | register | case |
| Price | No public figure | course rule | case |
| Open questions | Whether "live in weeks" holds for a multi-site or multi-client operation, which its named segments exclude; on Corvane's (fictional) long list beside Halvern (SCE12 register row) | register rows | case |

### C. One capability compared: returns (all fictional)

The capability is **returns**: a customer's or store's goods come back, are received, checked, put back to stock or disposed of, and the customer is refunded (SCE9 §9; SCE6 lists returns among warehouse capabilities). Corvane (fictional) has returns from web and from stores (register). The comparison records evidence only; every row is fictional and graded case.

| Line | Halvern Systems (fictional) | Varnby Software (fictional) | Kestrow (fictional) |
|---|---|---|---|
| Where the claim sits | Returns module of Halvern Order; no returns claim for Halvern Warehouse (SCE6 register row) | No returns module named | Returns module of Kestrow WMS |
| What the claim covers | Module name only; SCE9 placed it at the lifecycle's returns step (register row, placement) | No public claim found | Module name only |
| Customer side (authorisation, refund) | Possibly in Halvern Order (placement); who triggers the refund is open (SCE9 register row) | No public claim found; Varnby has no order system | No public claim found |
| Warehouse side (receive, inspect, restock) | No public claim found | No public claim found | Possibly in Kestrow WMS's module; not stated |
| Store returns | No public claim found (Store Fulfilment covers shipping from store) | No public claim found | No public claim found; single-site focus |
| Documentation | None in the register | None | None |
| Analyst scoring | None: fictional | None | None |
| Reviewer statements | None: fictional | None | None |
| What a demonstration must show | A web return received at the centre, restocked and refunded, across Halvern Order and Halvern Warehouse | Whether the ERP's warehouse module receives a return at all | A web return received, restocked and the refund passed to the order system Kestrow does not sell |
| Grade | case | case | case |

What the comparison shows, as this unit's reading of the register: two of the three name a returns module, in different lines (one in the order system, one in the warehouse system), and nothing public on the sheet says what either does. The boundary between the order and warehouse sides of a return is the question to take into the demonstration (SCE10 handoffs).

### D. Template: the competitor sheet

**Market:** [warehouse, transport or order] · **Read on:** [one date for every line] · **Built by:** [name]

| Line | Value | Source (address, date) | Grade |
|---|---|---|---|
| Vendor | [name as printed by the source; parent if a filing names one] | [page] | [vendor-reported or as source] |
| Kind | [execution specialist; ERP vendor with execution modules; mid-market or provider-focused; automation supplier; component vendor] | [the filing's self-description or the vendor's page] | [vendor-reported] |
| Segments it names | [industries, sizes, regions, in the vendor's words] | [page] | [vendor-reported] |
| Lines and modules | [product lines and modules in the vendor's own names] | [pages] | [vendor-reported] |
| What it claims to lead on | [its own words, quoted, under fifteen words] | [page, date] | [vendor-reported] |
| Delivery | [deployment and implementation, in the vendor's words] | [page, date] | [vendor-reported] |
| Analyst listing with date | [each list: firm, title, date, how read (in full, a copy, abstract, release); or "not on any list read"] | [address] | [analyst] |
| Peer-review count | [site, market, the product's count of ratings, date; "no listing"] | [address] | [vendor-reported for ratings counts on any site and for what reviewers say; analyst for Gartner's product count] |
| Signals | [acquisitions, ownership changes, launches, filings, each with its date] | [8-K item, exchange announcement, register entry, release] | [independent for the filed fact; vendor-reported for the release] |
| Revenue by line | [listed vendors only: audited figures; private: "no public figure"] | [filing, note] | [independent] |
| Price | ["no public figure", unless the vendor published one] | [page] | [vendor-reported] |
| Open questions | [what only a demonstration, reference or proof of concept can settle] | [none] | [none: working description] |

### E. Template: single-capability comparison

**Capability:** [line code and name from SCE6 §6, SCE8 §7 or SCE9 §13] · **Physical work it stands for:** [the event and who does it] · **Read on:** [date]

| Line | [Vendor 1] | [Vendor 2] | [Vendor 3] |
|---|---|---|---|
| Where the claim sits | [module and line, as named; "no public claim found"] | | |
| The claim, in its words | [quoted, with page and date] | | |
| Documentation | [help page or release note; version it describes] | | |
| Analyst scoring | [report, date, how read; "none read"] | | |
| Reviewer statements | [site, count of reviewers who mention it, date] | | |
| What a demonstration must show | [the scenario, on the buyer's own data] | | |
| Grade of each line | [vendor-reported, analyst, as each source] | | |

### F. Steps for building the sheets on a real market

1. Choose the market and set the reading date.
2. Search for each firm's current evaluation of it (Gartner, Forrester, Nucleus Research, IDC and any other named firm); open the firm's own page, record the date and how you read it, and copy the vendor list in the source's order where that order is alphabetical, and in alphabetical order where the source names vendors by placement, every vendor alike, with no placement.
3. Where only an abstract or a release opens, state only what it states; where a vendor's copy opens, say so.
4. Read each firm's own method page and the report's inclusion and evaluation criteria; note what each list leaves out by rule.
5. For each vendor, open its filing if listed (the regulator's page or its investor page) and its own product pages; fill the sheet's lines, each with source and grade.
6. Read the review sites' market pages on the same day; record product counts and each listing's count of ratings; give no ranking.
7. Search each vendor's name with "acquisition", "acquires", "8-K" or the exchange's announcement page, and the UK register for UK companies; add each signal with its date.
8. Compare one capability at a time with template E.
9. Write every gap as a gap, and re-date the sheet whenever a list or a filing changes.

### G. Glossary lines

- **Competitor sheet**: a page per vendor of one market recording what the public record says about it, each line with its source and grade (this unit).
- **Vendor kind**: a group of vendors selling a similar scope to a similar buyer; in this course, execution specialist, ERP vendor with execution modules, mid-market or provider-focused product, automation supplier (section 1).
- **Independent software vendor (ISV)**: a company that sells software and nothing else (section 1, from Gartner 2022's usage).
- **Component vendor**: a vendor selling one stand-alone module (labour, slotting, yard) beside another vendor's system (section 1).
- **Inclusion criteria**: an analyst's rules for which vendors an evaluation covers (section 3).
- **Evaluation criteria**: what each included vendor is scored on, with weights (section 3).
- **Value Matrix**: Nucleus Research's evaluation, on functionality and usability, relative to the market's average (section 3).
- **MarketScape**: IDC's evaluation, on capabilities and strategies, with market share as bubble size (section 3).
- **Reprint**: a copy of an analyst report a vendor has bought the right to show; Gartner requires a purchased reprint to use a graphic that lists organisations (section 4).
- **Signal**: a dated public event that changes what a vendor is, owns or sells (section 5).
- **Form 8-K**: a US listed company's current report on events such as an acquisition or a change in control, filed within four business days of most events (section 5).
- **Person with significant control (PSC)**: in the UK, an individual holding more than 25% of a company's shares or votes, or the right to appoint or remove most of its board, or significant influence or control; recorded on a public register (section 5).
- **Continuous disclosure**: the ASX rule that a listed entity must immediately tell the exchange information a reasonable person would expect to move its share price (section 5).

## Sources

All addresses opened on 29 November 2026 unless an entry says a filed unit opened it; the source log (sources.md) gives what was read at each. The analyst copies read were posted on vendors' hosts; whether each is a licensed reprint was not established (section 4). Each analyst entry says how it was read.

- ASX. *ASX Listing Rules Guidance Note 8: Continuous Disclosure: Listing Rules 3.1 – 3.1B*. Amended 5 June 2021. https://www.asxonline.com/static/companies/files/listings/guidance/gn08_continuous_disclosure.pdf
- Forrester. "The Forrester Wave Methodology". Last modified 28 April 2026. https://www.forrester.com/marketing/policies/forrester-wave-methodology.html (opened by SCE1, 21 Nov 2026)
- G2. "Best Transportation Management Systems (TMS): User Reviews from November 2026". Last updated 14 November 2026. Vendor-reported. https://www.g2.com/categories/transportation-management
- G2. "Page 2 | Best Order Management Software: User Reviews from November 2026". Category stats updated 1 November 2026. Vendor-reported. https://www.g2.com/categories/order-management?page=2
- G2. "Best Warehouse Management Software for Medium-Sized Businesses in 2026". Last updated 1 November 2026. Vendor-reported. https://www.g2.com/categories/warehouse-management/mid-market
- Gartner. "How do I use a Gartner Magic Quadrant?". Undated. https://gartner.co.uk/en/methodologies/magic-quadrants-research
- Gartner. "Reprint Focused Guidelines" (Gartner Flex Reprints). Undated. https://www.gartner.com/en/about/policies/flex-reprints
- Gartner. "Magic Quadrant for Distributed Order Management". 12 November 2026. Abstract page only. https://www.gartner.com/en/documents/8617033
- Gartner. "Magic Quadrant for Transportation Management Systems". B. Johns, O. Sanchez Duran, M. Jain. 30 March 2026, ID G00832918. Read in a copy on a vendor's host. https://lp.shipsy.ai/hubfs/Shipsy%20Content%20Library/Gartner/Gartner%20MQ%20TMS%202026.pdf
- Gartner. "Magic Quadrant for Warehouse Management Systems". S. Tunstall, D. Klappich, R. Narang. 1 June 2022, ID G00755323. Read in a copy on a vendor's host. https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a
- Gartner Peer Insights. "Distributed Order Management Systems (Transitioning to Distributed Order Management) Reviews and Ratings". Updated July 2025. https://www.gartner.com/reviews/market/distributed-order-management-systems
- IDC. "IDC MarketScape". Updated 25 March 2026. https://www.idc.com/promo/idcmarketscape
- Infor. Resource page, "Gartner Magic Quadrant WMS 2026" (de-de). Undated. Vendor-reported. https://www.infor.com/de-de/resources/gartner-magic-quadrant-for-warehouse-management-systems
- Investor.gov (US Securities and Exchange Commission). "How to Read an 8-K". 26 January 2021. https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins/how-read-8
- Manhattan Associates, Inc. Form 10-K for the fiscal year ended December 31, 2025. US Securities and Exchange Commission, signed 4 February 2026. Item 1 read. https://www.sec.gov/Archives/edgar/data/1056696/000119312526037138/manh-20251231.htm
- Nucleus Research. "Nucleus Research Releases 2025 Transportation Management Technology Value Matrix". 14 October 2025. https://nucleusresearch.com/?p=40296
- Nucleus Research. "Nucleus Research Releases 2025 WMS Technology Value Matrix". 11 November 2025. https://nucleusresearch.com/?p=40300
- Nucleus Research. "Warehouse Management System Technology Value Matrix 2026". 10 November 2026, Value Matrix 26201. Summary page only (listed on Nucleus's research index; the matrix is behind "Get Access"). https://nucleusresearch.com/research/single/warehouse-management-system-technology-value-matrix-2026/
- Nucleus Research. "TMS Technology Value Matrix 2026". 13 October 2026, Value Matrix 26186. Summary page only (the matrix is behind "Get Access"). https://nucleusresearch.com/research/single/tms-technology-value-matrix-2026/
- Nucleus Research. "Nucleus Research Releases 2026 OMS Technology Value Matrix". 21 April 2026. https://nucleusresearch.com/news/nucleus-research-releases-2026-oms-technology-value-matrix/
- Nucleus Research. Research index ("The Research"), entry "Warehouse Management System Technology Value Matrix 2026", 10 November 2026, Value Matrix 26201. Read 29 November 2026. https://nucleusresearch.com/research/
- Nucleus Research (Campbell, I.). "Understanding the Value Matrix". August 2025, X222. https://nucleusresearch.com/wp-content/uploads/2023/12/x222-Understanding-the-Value-Matrix.pdf
- Oracle. "Explore why Oracle is named a Leader in Gartner® Magic Quadrant™ for Warehouse Management Systems". Undated. Vendor-reported; cited for the report's date and analysts only. https://www.oracle.com/scm/logistics/warehouse-management/analyst-report/
- Pfeiffer, E. & Gonzalez, D. "Highlight Reel: Insights From The Latest OMS Forrester Wave™". Forrester blog, 8 May 2025. https://www.forrester.com/blogs/highlight-reel-insights-from-the-latest-oms-forrester-wave
- Pollock, N. & Williams, R. (2009). The sociology of a market analysis tool: How industry analysts sort vendors and organize markets. *Information and Organization* 19(2), 129–151. https://doi.org/10.1016/j.infoandorg.2009.01.001 (pages from Crossref's record, read 29 Nov 2026; author's version read at https://era.ed.ac.uk/server/api/core/bitstreams/4dcdefa9-654f-4589-a5d8-c2e0578642de/content; the publisher's page not opened)
- UK Government (gov.uk). *Register of People with Significant Control: Guidance for People with Significant Control over companies, UK Societas, Limited Liability Partnerships and Eligible Scottish Partnerships*. Version 4, published November 2025; para. 1.2.4 read. https://assets.publishing.service.gov.uk/media/691c2c0c84a267da57d70645/register-of-people-with-significant-control.pdf
- UK Government. "Summary guidance for companies: register of people with significant control (PSCs)". Published 19 November 2025. https://www.gov.uk/government/publications/people-with-significant-control-summary-guidance/summary-guidance-for-companies-register-of-people-with-significant-control-pscs
- WiseTech Global Limited. *Annual Report 2026*, year ended 30 June 2026, released to the ASX 13 October 2026. https://announcements.asx.com.au/asxpdf/20261013/pdf/0757qhq52bcqg2.pdf

## Unsure list

# Unsure: SCE17

1. Everything from Gartner's 2022 WMS and 2026 TMS copies (vendor types, buyer preferences, inclusion criteria, criterion weights) came through a fetch tool's paraphrase of long PDFs on vendors' hosts, not re-read against a second copy; the TMS inclusion thresholds in particular ("at least 20%" growth in customers and revenue, $10 million) are as paraphrased.
2. Pollock & Williams (2009) was read in the author's version on the University of Edinburgh repository; the publisher's page was not opened; the pages (129–151) come from Crossref's record read through a fetch tool, and the quotations' pagination in the author's version differs.
3. The vendor names on the Nucleus 2025 WMS and 2026 OMS releases (including "Aptean (Logility)", "IBM Sterling Order Management", "Oracle Fusion", "Erhardt Partner Group") are as the fetch tool extracted them, in its order; the release order may differ.
4. The matching of the two order-management lists (12 on both, 2 and 6 on one only) is this unit's: it counts "IBM Sterling Order Management" as IBM, "Oracle Fusion" as Oracle and "Kibo" as KIBO Commerce, and NetSuite as a separate name.
5. The Gartner Peer Insights DOM count (69 ratings on the first page's 20 listings) is the sum of counts the fetch tool listed; whether the listing order is by rating count is unknown.
6. G2's review figures ("10,300+", "39,600+") sit in a section about G2's rankings and may not be the category's own total; the page descriptions give 10,199 and 38,285.
7. The regulators' and registries' guidance pages (Investor.gov, ASX, gov.uk) are graded practice, as SCE1 §10 has it; whether such guidance should count as independent is the writer's open Need 17 (notes).
8. WiseTech's acquisition is dated "August 2025" from the part read; SCE16 gives 4 August 2025 from note 18, not re-read here.
9. Gartner's "How do I use a Gartner Magic Quadrant?" page carries no date; its quadrant definitions may differ from the wording in current reports' Quadrant Descriptions, which were read only in fragments.
10. That the Flex Reprints page's "Reprint PDFs cannot be shared" applies to the copies SCE6 and SCE8 read is this unit's reading; the page does not name any copy.
11. Nucleus's 2025 TMS list (22 vendors) was read from Nucleus's release, not the matrix; the release groups vendors by quadrant and the unit re-sorts them alphabetically.
12. Nucleus's 2026 TMS (13 Oct 2026, 26186) and WMS (10 Nov 2026, 26201) matrices were read only as summary pages naming six leading providers each; their full vendor lists were not seen, so the 2025 lists are given as superseded.
13. F142: Gartner document pages 6046867, 5206663 and 7369930 were retried on 29 Nov 2026 and gave a proxy refusal and client errors; nothing was read. Gartner's 2026 WMS abstract (7780053) and Critical Capabilities abstract (7786153) gave client errors again.
14. Nucleus's research index was read on its first page only ("Load More" not followed).

Object: the analyst evaluation report (the Magic Quadrant, with the Value Matrix and MarketScape beside it), section 3

Fresh check 2026-11-29 (claude-opus-5-5): fix · 3 errors, 8 should-fix, 11 minor; 29 findings, 19 applied, 10 partly, 0 held; report audits/supply-chain-execution/fresh-check-SCE17.md. Quality review 2026-11-29 (claude-opus-5-5): fix · 0 errors, 6 should-fix, 9 minor; 21 findings, 13 applied, 7 partly, 1 held (the unsure list, added by assemble); report audits/supply-chain-execution/quality-review-SCE17-2026-11-29.md.
