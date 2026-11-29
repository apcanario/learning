---
code: DD-SCE1
title: "Deep dive: the logistics provider's business"
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-29
search: on
intro: How a logistics provider makes money and why it buys and uses software differently from a shipper: what third-party logistics is and how three literature reviews and the annual Third-Party Logistics Study describe it; how a provider wins a contract (the tender, solution design, five pricing models); margins and contract lengths only from three listed filers' 2025 Forms 10-K (C.H. Robinson, GXO, RXO) and the 2025 study, dated; many clients in one building; billing for what was done; bringing a new client live; the broker and managed-transport side, with the US broker record rule read on 29 November 2026; the client as a second set of users; the system as part of what a provider sells; how its buying committee and roles differ from a retailer's. Deliverable: a contract-to-cash flow for Tandric Logistics (fictional) and its tenth client, two buyer cards and four role cards, Tandric's onboarding effort lines carried from SCE14, the Deep-dive rows of SCE18's memo template for a provider, templates and glossary lines. Written 29 Nov 2026 by Opus 5.5 with search on; fresh check by a second Opus 5.5 agent (fix: 1 error, 9 should-fix, 12 minor) and a quality review by a third (2 errors, 6 should-fix, 11 minor), both applied before filing. Known gaps: not opened: Lieb and Bentz (2004) and Lieb and Randall (1996), cited through Maloni; the publishers' pages of every paper read at a repository or index; the 2026 and 2027 Third-Party Logistics Studies (gated, landing pages only); the eCFR's 49 CFR §371.3 (read in the Legal Information Institute's copy) and the reginfo.gov record of the broker rule (refused), so a reported supplemental proposal of 27 Aug 2026 rests on trade press; MIT's thesis behind its 2023 summary. Read in abstract only, at a repository or index record rather than the publisher's page, pending the owner's decision whether that counts: Selviaridis and Spring (2007), Marasco (2008), Andersson and Norrman (2002), Selviaridis and Norrman (2014), Lukassen and Wallenburg (2010) and Jamili, van den Berg and de Koster (2025). Whether Maloni's journal is peer-reviewed was not confirmed. No audited filing gives a margin per load or per client; the 2025 study states no total respondent count; no European-listed provider's filing was read. Naming three listed logistics providers as filers departs from SCE16's cautious reading and waits for the owner's decision (F72, F218).
---

# DD-SCE1 · Deep dive: the logistics provider's business

SCE8 split the customers of a transport system into two kinds: the shipper, for whom freight is a cost, and the provider, for whom freight is what it sells. This unit takes the provider's side as a business: what it sells, how it wins the work, how it is paid, what it earns, and why each becomes a requirement on the software.

Grades follow SCE1's key (section 10 there): every claim that carries a number, a mechanism or a recommendation ends with [independent], [analyst], [vendor-reported] or [practice]. A line marked as this unit's inference, reading, arithmetic or working description carries no grade; it rests on the graded sources it names. Case facts are marked [register]; facts this unit adds to the case are listed in its notes and marked "case assumption". Sources cited "as SCEn read it" were opened by that filed unit and not re-read. Every other reference was found by search and read on 29 November 2026.

Three rules hold through the unit.

- **Filings.** SCE16's rule is applied to every filer: figures in the audited financial statements and their notes are graded independent; its descriptions of its business, pricing and plans (Items 1, 1A and 7 of a US Form 10-K), unaudited, are graded vendor-reported. A logistics provider selling its services is a vendor under SCE1's key (question 1).
- **Naming providers.** Three listed logistics companies are named below, and only to attribute what their dated filings say (section 3): their descriptions graded vendor-reported, their audited figures independent, as SCE16 did for two listed software vendors. They are not a list taken from any report; they are the filings this unit's searches returned. Each is given in the same form, with the same fields; no comparison is drawn between them, and none is assessed or recommended. GXO is quoted more often in section 2.3 because it is the one filer of the three whose filing, in the parts read, describes warehouse pricing; the other two do not. The three file audited accounts in English with the US regulator; private providers publish no accounts.
- **The study.** The *Third-Party Logistics Study* is sponsored by an IT services firm and a logistics provider, and its sample is chosen by the study, so its figures are graded vendor-reported, as SCE8 graded them.

## 1. What third-party logistics is, and what the research says about it

A **third-party logistics provider** (3PL) is a company that runs logistics work for other companies: warehousing, arranging transport, or both (SCE1 §5; SCE7 §1). The company whose goods they are is the **client** (the 3PL's customer; in shippers' language, the shipper). **Contract logistics** is the warehousing side of the business, run under a multi-year contract (working definition; GXO's filing uses the term for its business, section 3).

**What the reviews say the field is.** Three literature reviews were opened.

- Maloni reviews the 3PL literature for managers. He adopts Murphy and Poist's description of 3PL as a relationship with more customised offerings and a longer-term, mutually beneficial character than basic services, and notes that the term emerged in the late 1980s ([Maloni, 2006, *Journal of Transportation Management* 17(1), 31–51](https://doi.org/10.22237/jotm/1143849900), published version read in full; whether the journal is peer-reviewed was not confirmed) [practice: peer review not confirmed]. His table of functions providers perform runs from transportation, warehousing, inventory and order management to customs brokerage, international freight forwarding, reverse logistics and e-commerce [practice]. Fourth-party logistics (a provider that manages other providers, also called a lead logistics provider) appears, and Maloni observes that it had not seemed to gain significant traction by 2006 [practice: no measurement given].
- Selviaridis and Spring reviewed 114 peer-reviewed journal papers from 1990 to 2005 and found 3PL research mostly empirical and descriptive, weak in theory and reliant on surveys; they called for more work on how 3PL arrangements are designed and implemented, and on fourth-party logistics ([Selviaridis & Spring, 2007, *The International Journal of Logistics Management* 18(1), 125–150](https://doi.org/10.1108/09574090710748207), read at a repository record, abstract only; the publisher's page refused the fetch) [independent].
- Marasco reviewed 152 articles published between 1989 and 2006 in 33 international journals and classified them by content and method ([Marasco, 2008, *International Journal of Production Economics* 113(1), 127–147](https://doi.org/10.1016/j.ijpe.2007.05.017), repository record read, abstract only; DOI unverified) [independent].

**Growth.** Maloni cites a North American 3PL market of about $65 to 70 billion a year and roughly 80% of companies outsourcing at least some logistics functions (both from 2004 sources, among them Lieb and Bentz, not opened here) [practice: figures repeated]. In the *2025 Third-Party Logistics Study* (29th annual; survey closed July 2024), shippers reported outsourcing an average of 82% of their freight transportation expenditure and 61% of their warehousing expenditure ([2025 Third-Party Logistics Study, p. 12](https://us.nttdata.com/en/-/media/nttdataamerica/files/gated-asset/1555533-NTT-DATA-3PL-Study-2025.pdf)) [vendor-reported: a sponsored survey]. Its respondent section, read in full, gives shares, not a count: shippers that use 3PLs 44%, shippers that do not 9%, 3PL or 4PL providers 27%; shippers most often in the US (73%) and Europe (58%), with several regions allowed [vendor-reported]. The three shares sum to 80%, and the text read does not say what the rest are. The University of Tennessee, to which the study moved after its founder retired, and whose Global Supply Chain Institute now collaborates on it, says on its page of 8 June 2026 that the study entered its 31st edition and gives no number of respondents ([University of Tennessee, "Annual 3PL Study"](https://haslam.utk.edu/gsci/news/annual-3pl-study-university-of-tennessee/)) [practice]. The *2026* study is gated behind a marketing form ([NTT DATA, 2026 landing page](https://us.nttdata.com/en/engage/transforming-the-supply-chain)). So is the *2027* study (the 31st edition, counting from the 2025 study's 29th), whose [NTT DATA page](https://www.nttdata.com/en-us/insights/reports/the-2027-third-party-logistics-study) is dated 6 October 2026 and was not read beyond that page.

As this unit's reading, the figures carry no rate of growth.

**The kinds, by asset.** Rodrigue calls a 3PL "an asset-based company" and a fourth-party provider non-asset-based, mainly selling organisational expertise (6th edition, 2024, ch. 7, as SCE8 read it) [practice]. Maloni lists asset against non-asset only as one factor buyers weigh in choosing a provider [practice]. In the case, Tandric Logistics (fictional) runs one multi-client warehouse for nine clients and a freight desk that arranges full and part loads with outside carriers and owns no trucks [register]: asset-based in warehousing and not in freight, by Rodrigue's test (SCE8 §4's reading).

## 2. How a provider wins a contract

### 2.1 The tender

A **tender** is the client's formal request for providers to propose and price a defined piece of logistics work, and the provider's written answer (working definition; SCE12 covered the same process from the software buyer's side, as an RFP).

- Andersson and Norrman set out "to describe and compare the purchasing process for advanced versus basic logistics services", and argue that buying logistics services must become more differentiated, and that a buyer needs the resources, routines and competence to do it ([Andersson & Norrman, 2002, *European Journal of Purchasing & Supply Management* 8(1), 3–14](https://doi.org/10.1016/S0969-7012(01)00018-1), repository record read, abstract only) [independent: the abstract gives no sample].
- Maloni's review reports that cost and service dominate how buyers evaluate providers, and cites Lieb and Bentz (2004) that cost mostly drives the first selection while service most influences renewals (2006, Table 5) [practice: repeated from a source not opened].
- On the provider's side, Hong Kong's competency standard for the logistics industry has a unit titled "Design and prepare tenders" (LOCUOM402B, level 4, for sea freight, air freight and express operators): identify each requirement and special service and answer it, check the completed tender against every requirement, and coordinate partners so that sections do not overlap ([HKQF, unit LOCUOM402B](https://hkqf.gov.hk/files/record/logistics-scs/1/EN/LOCUOM402B.pdf); the page shows no date) [practice: one jurisdiction's standard of work, Hong Kong].

### 2.2 Solution design

**Solution design** is the provider's work, between the tender and the price, of deciding how the operation will be run: the site, the space, the storage and picking methods, the staffing and the systems, and costing it (working definition). Two published sources mention it by name or by content, neither in depth.

- Hong Kong's tender unit asks the practitioner to add new technologies to proposals as value-added services, weighed with IT and operations staff, and to know the company's own resources (LOCUOM402B) [practice].
- A university research project on service engineering in contract logistics (TU Darmstadt, May to December 2019, with a logistics provider as partner) states that for the partner's tender preparation "There is no structured and standardised decision support", proposes simulation to test solutions' cost and performance under uncertain demand, and refers to the partner's planning processes of Solution Design ([TU Darmstadt, SyD3 project page](https://www.log.tu-darmstadt.de/forschung_log/forschungsprojekte_log/abgeschlossene_forschungsprojekte_log/syd3___systematische_dienstleistungsentwicklung_in_der_kontraktlogistik.en.jsp)) [practice: one company, a project page; Germany].

What follows for software, as this unit's inference: the solution design is a forecast of activity (pallets in, picks, pallets stored, loads) that the price is built on. The same activity types later become the billable lines (section 5), so the design's assumptions are what the first invoices are checked against. No source opened says how often a design's volumes match the live operation.

### 2.3 The pricing models

Lukassen and Wallenburg, reviewing the logistics and industrial-services pricing literature, argue that the **price model** (the rule that sets how the provider is paid) is central to a logistics contract, and that contracts often fail to govern the relationship and can create wrong or misleading incentives for one or both parties ([Lukassen & Wallenburg, 2010, *Transportation Journal* 49(2), 24–43](https://doi.org/10.2307/40904872), abstract read at the RePEc index) [independent: a literature review]. The abstract lists no models; the five below each come from a published source.

**By activity.** The client pays a rate for each unit of work: per pallet received, per pick, per pallet stored per week. Tandric is paid this way for warehousing [register]. In GXO's audited accounting-policies note (Note 2, its revenue-recognition policy), contracts carry a fixed component, which "represents reimbursement for warehouse, technology and equipment costs" and is recognised straight-line over the term, and a variable component, which "is recognized over time based on the level of activity"; the note names cost reimbursement, per-unit pricing and time and materials among the variable components ([GXO Logistics, Form 10-K for 2025, Note 2](https://www.sec.gov/Archives/edgar/data/1852244/000185224426000007/gxo-20251231.htm)) [independent, for the filer's own contracts].

**By transaction.** Each load or shipment is priced on its own, at the market rate of the day (the **spot** market); a rate agreed for a period is a **contract** rate (SCE7 §3). C.H. Robinson's filing says that on the buying side it purchases most of its truckload services "on a spot market, or transactional basis", even where its customer terms are contractual ([C.H. Robinson Worldwide, Form 10-K for 2025, Item 1](https://s21.q4cdn.com/950981335/files/doc_financials/2025/ar/CHRW-2025-Annual-Report-10-K.pdf)) [vendor-reported]; RXO's says "We price our service on either a contract or a spot basis" ([RXO, Form 10-K for 2025, Item 1](https://s201.q4cdn.com/733042408/files/doc_financials/2025/ar/RXO-2025-Q4-10K.pdf)) [vendor-reported].

**Cost-plus (open book).** The client pays the provider's allowable costs, shown to it, plus a specified margin. GXO's management discussion distinguishes "cost-plus contracts (open book contracts)" from fixed-price ones (Form 10-K for 2025, Item 7) [vendor-reported].

**Fixed price (closed book or hybrid).** The provider agrees to do specified work for a price set in advance, and earns more or less profit as its actual costs differ from the estimates the price was built on (GXO, Item 7, which calls these "closed book or hybrid contracts") [vendor-reported].

**With gain share.** The provider's pay moves with results against agreed targets. GXO's Note 2 says pricing can be adjusted under contract provisions on achieving agreed performance metrics [independent, for the filer's own contracts]. Selviaridis and Norrman studied what makes a provider willing to bear the financial risk that **performance-based contracting** (pay tied to measured results) creates, in two logistics service supply chains (food retail and automotive; semi-structured interviews of 30 managers, 35 documents); they found four factors: attributing performance within the chain, relational governance, balancing risk and reward, and passing risk to subcontractors ([Selviaridis & Norrman, 2014, *Supply Chain Management* 19(2), 153–172](https://doi.org/10.1108/SCM-06-2013-0216), repository record read, abstract) [independent: two cases]. A master's capstone at MIT, with one global consumer-goods company, compared a pain/gain share contract (cost savings and budget overruns shared with the 3PL) with a value-sharing contract under which about two-thirds of the 3PL's pay depended on cost measures; with a difference-in-differences model of cost per pallet, it "found no causal link" between the new contract and the 3PL's cost-per-pallet performance ([MIT CTL, 7 Mar 2023](https://scm.mit.edu/news-and-events/better-contract-better-3pl-performance)) [practice: a student project summary, one company; sample size not given].

The figure sets out who carries which risk and what the system must count.

```viz
{"kind": "matrix", "title": "Five pricing models: who carries the risk, and what must be counted", "cols": ["Who carries cost risk", "Who carries volume risk", "What the system must count"], "rows": [{"label": "By activity", "tone": 1, "cells": ["provider", "provider", "each billable activity"]}, {"label": "By transaction", "tone": 2, "cells": ["provider", "provider", "each load, two rates"]}, {"label": "Cost-plus (open book)", "tone": 3, "cells": ["client", "client", "costs, shown to client"]}, {"label": "Fixed price (closed book)", "tone": 4, "cells": ["provider", "set in contract", "the work against scope"]}, {"label": "With gain share", "tone": 5, "cells": ["shared", "shared", "the agreed measures"]}], "caption": "Section 2.3 of this unit: the five pricing models, from GXO's Form 10-K for 2025 (Note 2 and Item 7), C.H. Robinson's and RXO's Forms 10-K for 2025 (Item 1), Selviaridis and Norrman (2014) and MIT CTL (2023). The risk and counting columns are this unit's reading of those sources, not a finding of any of them; GXO's Item 7 says profit under a fixed price moves with actual costs against estimates."}
```

This unit's reading of the risk columns: under activity and transaction pricing the provider's margin is the rate less its cost per unit, so it carries cost risk and its revenue moves with the client's volume; under cost-plus the client carries both and the margin is the agreed mark-up; under a fixed price the provider carries cost risk for the agreed scope, the contract sets what happens when volume leaves that scope, and the system must count the work done against the scope; with gain share part of both is shared by formula. No source opened measures how common each model is.

## 3. Margins and contract lengths, from filings and the annual study

The 2025 study gives no margin and, in the text read, no contract length. Each filing gives the filer's own figures across all its clients and lines of business for one year. Three were read on 29 November 2026, in parts (the source log says which), and are given in alphabetical order; the arithmetic lines are this unit's.

**C.H. Robinson Worldwide, Form 10-K for the year ended 31 December 2025** (auditor Deloitte & Touche LLP, report dated 13 February 2026).

- Total revenues $16,232,763 thousand (2024: $17,724,956 thousand); purchased transportation and related services $12,235,163 thousand (2024: $13,719,935 thousand); purchased products sourced for resale $1,268,190 thousand (2024: $1,240,007 thousand); income from operations $794,961 thousand (2024: $669,141 thousand) [independent: the filer's own figures in the audited consolidated statements of operations, read 29 November 2026].
- Revenues less the two purchased lines: $2,729,410 thousand, 16.8% of revenues (2024: 15.6%); income from operations 4.9% of revenues (2024: 3.8%) (this unit's arithmetic). The filer calls the first figure adjusted gross profit and says it is a non-GAAP measure (one calculated outside US generally accepted accounting principles, GAAP) (Item 7) [vendor-reported, for the label].
- How it says it earns: from the difference between what it charges customers and what it pays carriers (Item 1) [vendor-reported].
- Contract length: "Most of our contractual rate commitments are for one year or less", and they allow for renegotiation (Item 1) [vendor-reported].
- Managed transport: "In our Managed Solutions business, we are often acting as the shipper's agent", a fee-based business (Item 1) [vendor-reported].

**GXO Logistics, Form 10-K for the year ended 31 December 2025** (auditor KPMG LLP, report dated 25 February 2026).

- Revenue $13,178 million (2024: $11,709 million); operating income $245 million (2024: $218 million) [independent].
- Operating income 1.9% of revenue in both years (this unit's arithmetic). The filing shows no purchased-transportation line in the parts read.
- How it says it earns: fixed-price and cost-plus contracts (Item 7) [vendor-reported]; fixed and variable components (Note 2) [independent] (section 2.3).
- Contract length: contract terms "ranging from a few months to a few years" (Note 2) [independent]; "The vast majority of our contracts with customers are long-term in nature", with warehouse leases generally aligned to contract length (Item 7) [vendor-reported].

**RXO, Form 10-K for the year ended 31 December 2025** (auditor Deloitte & Touche LLP, report dated 9 February 2026).

- Revenue $5,742 million (2024: $4,550 million); cost of transportation and services (exclusive of depreciation and amortisation) $4,611 million (2024: $3,565 million); operating loss $79 million (2024: loss of $56 million) [independent: the filer's own figures in the audited consolidated statements of operations, read 29 November 2026].
- Revenue less cost of transportation and services: $1,131 million, 19.7% of revenue (2024: 21.6%); operating loss 1.4% of revenue (2024: 1.2%) (this unit's arithmetic).
- How it says it earns: it "operates as an intermediary between shippers and carriers", and prices on a contract or spot basis (Item 1) [vendor-reported].
- Contract length: carrier agreements are typically a "non-exclusive, one-year, renewable agreement"; customer contract lengths are not given in the part read (Item 1) [vendor-reported].
- Managed transport: a managed transportation service described as asset-light (owning few or no trucks or buildings), with load planning and procurement, performance monitoring and a control tower (a team and screens watching shipments across carriers) (Item 1) [vendor-reported].

**What the filings show, and what they cannot.** They show how much of each filer's revenue for the year was paid out again and how much was left as operating income, across every client, segment and country. They cannot show a margin on one load, client or site: the cost lines mix segments, and no filing read reports a per-load figure. Revenue less purchased transport still pays the provider's own people, systems and buildings, which is why operating income is a much smaller share (this unit's reading). A listed filer's accounts are no evidence of a private provider's margin, and the course states none. C.H. Robinson's filing (Item 1) and GXO's (Item 1A) mention AI; the course does not treat it.

**Contract lengths together**, as this unit's reading: about a year for broker rate and carrier commitments; months to years, mostly long-term, for contract logistics. Tandric's two to three years [register] is a case fact and evidence of nothing.

## 4. Many clients in one building

A **multi-client warehouse** (also called shared-user) is one building in which a provider stores and handles the goods of several clients (working definition). Tandric runs one, with nine clients: seven store pallets and cases and two are online sellers needing single-item picking [register].

**Separate stock.** Each client owns its own goods. In the X12 standard's warehouse messages (X12 is one of two message families, with UN/EDIFACT; which regions use which was not sourced, SCE10 §9), the owner of goods held in a warehouse is the **depositor**, who sends the warehouse a shipping order (940) and receives a shipping advice (945) (as SCE10 read them) [independent, for the standard]. A system that runs several depositors keeps each item, lot and location quantity under its owner: two clients may stock the same product code and they are different stock (working description).

**Separate rules.** Each client wants its own rules and reports [register]. Gartner's 2022 warehouse evaluation lists "Third-party logistics (3PL) billing" among the extended capabilities of a warehouse system (SCE6 W26, as SCE6 read it in a reprint; vendors license Gartner's reprints) [analyst], and configurability is a textbook capability (SCE6 W29, Bartholdi and Hackman [practice]); no source opened describes how a system keeps one client's rules from touching another's (SCE13 K6, SCE14 K10).

**Shared labour and space.** Jamili, van den Berg and de Koster model how a provider running a shared multi-client warehouse divides two resources among clients, labour (order pickers and sorters) and pick storage space (zones), to meet clients' service-level agreements at least cost. Whether to share depends largely on client characteristics: in their results low-demand clients generally do better sharing all resources, and high-demand clients with all resources dedicated; it also depends on the warehouse and on how alike the clients' products and picking are ([Jamili, van den Berg & de Koster, 2025, *IISE Transactions* 57(3), 336–350](https://doi.org/10.1080/24725854.2024.2322097), abstract read at the RePEc index) [independent: a model study; the abstract gives no figures]. Applying it to Tandric's mix is this unit's inference.

What sharing does to the record, as this unit's inference: when a picker works for several clients in one shift, each task must carry its client, so hours and activities can be split by client for billing and reports. A shared resource is cheaper only if the system can still say whose work it was.

## 5. Billing a client for what was done

Under activity pricing the invoice is a count. For each billing period the provider multiplies each client's count of each billable activity by its rate in the contract's **rate card** (the table of activities and prices; working definition) and adds any fixed charges and agreed extras. Tandric's rates are per pallet in, per pick and per pallet stored per week [register]; its known trouble is invoices disputed because activity was not recorded [register].

**What the record must hold**, as this unit's working description from the sources named:

- **Each activity, as it happens**: client, activity type, quantity and unit, time, user and location. GXO recognises variable revenue "based on the level of activity" (Note 2) [independent, for the filer]; a provider paid this way must count activity to invoice it (inference).
- **Storage, at the point of measure**: how many pallets each client held, counted at the time the contract says (a weekly count, a peak or an average; the register does not say which).
- **The rate in force on the day**, by client: rates change at renewal and by agreement.
- **Extras**, agreed and evidenced: SCE7 found detention and extra charges not passed on to the client as a common failure (deliverable B, row 10, reading).
- **For freight, two rates and two invoices on every load**: the client's price and the carrier's rate, the carrier's bill to the provider and the provider's bill to the client (SCE8 §4).
- **For a broker in the United States, the transaction record the rule requires**: see section 7.

**Why disputes follow**, as this unit's inference: an activity done and not scanned is unbilled; an activity scanned against the wrong client is billed to the wrong client; a rate missed at configuration is billed at nothing. Each is found by the client on the invoice.

## 6. Bringing a new client live, and why speed matters

SCE14 laid out the onboarding of Tandric's tenth client in ten rows, from handover to close support (SCE14 deliverable A). A new client at Tandric is expected to be live within weeks of signature, and one go-live slipped [register].

**What the filings say about start-ups.** GXO's liquidity discussion says "The timing and magnitude of our new contract start-ups can vary" (Item 7) [vendor-reported]; neither C.H. Robinson's nor RXO's filing, in the parts read, describes start-ups.

**Why speed matters**, as this unit's inference:

- **Revenue starts with activity.** Under activity pricing, nothing is billed until goods arrive and orders flow; site and system preparation costs come first.
- **The term is short against the start-up.** Tandric's contracts run two to three years [register], 104 to 156 weeks; each week of delay is about 1% of a two-year term and 0.6% of a three-year one (this unit's arithmetic). The renewal falls due before a slow start has been earned back.
- **The first invoice is the first test.** The onboarding's billing set-up is checked by the client only when the first invoice arrives (SCE14 deliverable A, rows 3, 6 and 9).

No source opened gives how long onboarding takes at any provider or what a week of delay costs.

## 7. The broker and managed-transport side, and the margin on a load

**Brokerage.** In US law a broker arranges motor carrier transportation for compensation and is not itself the motor carrier (49 U.S.C. §13102(2), as SCE7 read it) [independent]. Tandric's freight desk arranges loads with outside carriers and is paid at a margin over what the carrier is paid [register]; in US terms that is what §13102(2) calls brokering (SCE7 §1's reading), and whether Tandric is a broker in law is a question for its legal advisers and the national regulator. In Europe and internationally, FIATA describes forwarding as a wider service that can include arranging carriage (as SCE7 read it) [practice]; whether a European desk like Tandric's is sold as forwarding is this unit's inference; no European legal term for a broker was sourced in this course.

**The margin on a load.** On each load the provider earns the client's price less the carrier's rate (SCE8 §4; Tandric [register]). If the carrier refuses a tender and the load goes down the routing guide (the ordered list of carriers for a lane, SCE7 §3) or to spot at a higher rate, a provider with a fixed client price loses margin on that load (SCE7 §4 and deliverable B row 4, reading). For Tandric the margin per load is a case fact with no number, and for any private provider it is no public figure.

**The record the US rule requires.** The current text of 49 CFR §371.3, read on 29 November 2026 in the Legal Information Institute's copy, which shows the section's history (amended 1 April 1997) and no currency date ([LII, 49 CFR §371.3](https://www.law.cornell.edu/cfr/text/49/371.3)) [independent, for the text]:

- a broker keeps a record of each transaction, showing the consignor's (the sender's) name and address; the originating motor carrier's name, address and registration number; the bill of lading or freight bill number; the broker's compensation for the brokerage service and who paid it; any non-brokerage services, their compensation and who paid; and any freight charges the broker collected and the date paid to the carrier (§371.3(a));
- the records are kept for three years (§371.3(b));
- each party to a brokered transaction has the right to review the record of it (§371.3(c)).

The eCFR, the government's current edition, was not returned by search, so the text was not confirmed against it (flag F95 met in part).

**The rule's status.** In November 2024 the agency proposed to require the records in electronic form, itemise every charge and payment, record the dates of payment from shipper to broker and from broker to carrier, and provide the records within 48 hours of a request ([FMCSA, docket FMCSA-2023-0257 page](https://www.fmcsa.dot.gov/regulations/docket-no-fmcsa-2023-0257-rin-2126-ac63-transparency-property-broker-transactions), read 29 November 2026) [independent, for what the proposal says]. The Federal Register notice of 18 February 2025 reopened the comment period on that proposal for 30 days, to 20 March 2025, and the page lists no later document ([Federal Register, 2025-02707, 90 FR 9702](https://www.federalregister.gov/documents/2025/02/18/2025-02707/transparency-in-property-broker-transactions)) [independent, for the notice]. No final rule or supplemental proposal was found on the Federal Register pages read; trade press reported that FMCSA sent a supplemental proposal to the Office of Management and Budget on 27 August 2026 ([CCJ, 31 August 2026](https://www.ccjdigital.com/regulations/article/15833662/broker-transparency-proposal-heads-to-omb)) [practice: trade press]; the reginfo.gov record refused the fetch, so the government's record was not read. What a provider must keep or disclose is a question for its legal advisers.

**For the software**, as this unit's inference from the rule's text: a broker's transport system holds, per load, the carrier's identity, the bill of lading, the carrier charges and when they were paid, the client's charges and who paid them, and the broker's own compensation; and because a party may ask to review it, that record is also an output of the product, beside its use for the invoice.

**Managed transport.** A provider can also run a client's transport as its agent, buying carriage in the client's name for a fee, without taking the margin between two rates. C.H. Robinson's and RXO's filings describe managed businesses of this kind (section 3) [vendor-reported]. What that changes for the system, as this unit's inference: the provider works in the client's rates and carriers and earns a fee, so the record of value is the client's freight cost and service, with no spread to record.

## 8. The provider's own clients as a second set of users

A shipper's system is used by the shipper's staff. A provider's is used by its staff and by its clients. Tandric has a client portal, and Olu answers the clients' questions and sends their reports [register]; SCE8 carded him as the analyst who builds each client's freight report by hand (card 5).

**What clients say they want.** In the 2025 study, shippers named as must-have technologies from their 3PLs control tower visibility (68%), transportation management planning (54%) and scheduling (53%) and warehouse and distribution centre management (53%); 55% of 3PL respondents said their IT offerings include control tower visibility; and 87% of shippers said they were satisfied with 3PLs' IT capabilities (pp. 4, 12–13) [vendor-reported: a sponsored survey]. The 2026 study's landing page reports 57% of shippers satisfied with their providers' IT capabilities and 88% describing successful partnerships (NTT DATA landing page, read 29 November 2026) [vendor-reported: no sample stated]. The editions' samples are unknown, so the two satisfaction figures are not a trend (this unit's reading).

**A user who can choose**, as this unit's inference from the mandated-use research SCE11 read (Brown et al. 2002, abstract [independent: one field study in banking]): Tandric's own staff use the system because the job requires it; the client's staff can use the portal or e-mail Olu. The portal's users are the one group in the case whose use is voluntary, which the technology-acceptance research treats as a different setting from mandated use.

## 9. Why a provider treats the system as part of what it sells

For a shipper the system is a cost of running its own operation. For a provider, its clients see the system's output in every report, portal view and invoice, and they choose providers partly on it.

- Each filer read names and describes a technology platform of its own in Item 1 [vendor-reported].
- Maloni lists technology among the reasons companies outsource logistics, users relying on providers' technology to improve the flow of information (2006, Table 2; the text cites Lieb and Randall 1996) [practice: repeated from sources not opened]; technology also appears among the criteria buyers use to evaluate providers (Table 5) [practice].
- Among small Italian 3PLs, Evangelista, McKinnon and Sweeney found relatively low IT spending and IT products seen as not aligned with small providers' needs (2013, as SCE8 read it, 153 usable survey responses, focus groups and seven cases) [independent]; applying it outside Italy is inference.

What this does to the purchase, as this unit's inference: a provider buying a warehouse or transport system is also choosing what its clients will be shown, so the requirements include its clients' reports, portal and invoices, and weak client-facing output is a sales problem as well as an operating one. It is also why the cost of the system is weighed against client contracts: SCE11's card for Tandric's finance function fears a system cost that outlasts a two-to-three-year client contract (card 4, working).

## 10. How the committee and the roles differ from a retailer's

Set side by side, from SCE11's six buyer cards each for Corvane (fictional), a fashion retailer, and Tandric, and SCE13's and SCE14's user cards (this unit's reading, with the register):

| | Retailer: Corvane (fictional) | Provider: Tandric Logistics (fictional) |
|---|---|---|
| Who sponsors | Edda, vice-president supply chain, also the operations executive; can veto (SCE11 card 1) | Karin, commercial director, who also signs client contracts; can veto (SCE11 Tandric card 1) [register] |
| What the purchase is for | Running its own stores and website | Serving nine clients now and the clients it will sign |
| Who carries the operations voice | Marek, site manager, no formal veto, works from warehouse reports (SCE11 card 4; SCE13 card 5) | Anke, site manager of a shared site; no operations executive is named above her (SCE11 Tandric card 2) |
| IT | Ravi, IT director, veto on technical grounds | Dario, system administrator, the nearest named role; can veto on technical grounds, through Karin (SCE11 Tandric card 3); works in the systems daily as their administrator (SCE14 card 15) |
| A voice with no seat | E-commerce operations (Lena) and the rule setter (Oskar) (SCE9) | The nine clients, whose contracts and reports set requirements and who sign nothing with the software vendor (SCE11 §4) |
| Roles a retailer does not have | | Luis, onboarding lead (SCE14 card 14); Olu, client services (SCE13 card 9); Priya, freight desk on both sides of each load (SCE13 card 8), each working in the system every day (SCE11 deliverable C); the client's portal users (deliverable B) |
| The measure that decides | Cost and service in its own operation | Client contracts won and kept at a margin; first invoices undisputed; clients live by the contract date (SCE11 Tandric card 1; SCE14 card 14) |
| Standing conflicts | K1, K2, K4, K5 and K9 (SCE13; K1 also involves Ostrel's Ilse) | K6 (Anke against Karin) and K10 (Luis against Dario) (SCE13, SCE14) |

```viz
{"kind": "matrix", "title": "Who is in the room, and who uses the system: retailer and provider (fictional)", "cols": ["Sponsors", "Can veto", "Uses daily", "Outside the company"], "rows": [{"label": "Corvane: Edda", "tone": 1, "cells": ["yes", "yes", null, null]}, {"label": "Corvane: Ravi", "tone": 1, "cells": [null, "technical", null, null]}, {"label": "Corvane: Marek", "tone": 1, "cells": [null, null, "reports", null]}, {"label": "Tandric: Karin", "tone": 3, "cells": ["yes", "yes", null, null]}, {"label": "Tandric: Dario", "tone": 3, "cells": [null, "technical, through Karin", "yes", null]}, {"label": "Tandric: Luis, Olu, Priya", "tone": 3, "cells": [null, null, "yes", null]}, {"label": "Tandric's clients", "tone": 4, "cells": [null, null, "portal", "yes"]}], "legend": [{"mark": "yes", "means": "holds the role"}, {"mark": "technical", "means": "can stop the purchase on technical grounds"}, {"mark": "portal", "means": "uses the client portal"}, {"mark": "reports", "means": "works from warehouse reports"}], "caption": "Section 10 of this unit: committee roles and daily use for Corvane and Tandric Logistics (both fictional), from SCE11's buyer cards (deliverables B and C), SCE13's card set and SCE14's cards 14 and 15; the placements are those units' working readings of the case register."}
```

As this unit's inference: at a retailer the deciders and the users share one company's measures; at a provider a third party, the client, sets requirements through its contract, uses part of the product through the portal, and is never in the room.

## On a site visit

At a provider's site or office, or with colleagues in sales and services who work with providers:

- **Ask to see one client's invoice and trace one line back.** Which activity record, rate and scan produced it (section 5)?
- **Ask how storage is measured for billing**: a weekly count, a peak or an average (section 5).
- **Ask which pricing model each client is on.** Each changes what the system must count (section 2.3).
- **Watch one picker's shift.** Does the picker work for several clients, and does each task carry its client (section 4)?
- **Ask how long the last client took to go live, and what slipped** (section 6).
- **Ask the freight desk to show both rates on one load**, and what happens to the margin when the carrier refuses the tender (section 7).
- **For a US broker, ask how a party's request to review a transaction record is answered**, and from which system (section 7).
- **Ask a client user what they open the portal for**, and what they still e-mail client services about (section 8).

## Self-check

1. **How does a filing's "revenue less purchased transportation" differ from a margin on a load?**
   It is a company-wide total for a year and still has to pay the provider's own people, systems and buildings. No filing read reports a per-load figure (section 3).

2. **What contract lengths do the filings read state?**
   C.H. Robinson: most rate commitments one year or less. RXO: carrier agreements typically one-year and renewable. GXO's Note 2: terms from a few months to a few years; its Item 7: the vast majority long-term (section 3).

3. **Name the five pricing models and where each comes from.**
   By activity (GXO Note 2); by transaction (RXO's contract or spot pricing; C.H. Robinson's spot buying from carriers); cost-plus and fixed price (GXO Item 7); with gain share (GXO Note 2; Selviaridis and Norrman 2014; MIT CTL 2023) (section 2.3).

4. **What did the MIT capstone find about a gain-share contract?**
   No causal link between the new contract and the 3PL's cost per pallet, in a student project summary on one company (section 2.3).

5. **What does the 2025 Third-Party Logistics Study say about its respondents?**
   Shares only: shippers using 3PLs 44%, non-users 9%, 3PL or 4PL providers 27%, no total count in the text read; a sponsored survey (section 1).

6. **What must a US broker's record show under 49 CFR §371.3?**
   Each transaction's consignor, originating carrier and its registration number, bill of lading or freight bill number, the broker's compensation and who paid it, and freight charges collected with the date paid to the carrier; kept three years; open to each party's review (section 7).

7. **Why does onboarding speed matter to a provider paid by activity?**
   Nothing is billed until activity starts, start-up costs come first, and each week of delay is about 1% of a two-year term (section 6, inference and arithmetic).

8. **Who is a user of a provider's system who is not on its payroll, and why does it matter?**
   The client's staff, through the portal. Their use is voluntary where Tandric's staff's is mandated, and they never sit on the software committee (sections 8 and 10).

## Deliverable

Six parts: A, the contract-to-cash flow built for Tandric Logistics (fictional) and its tenth client; B, buyer cards and role cards for the roles a provider adds; C, Tandric's onboarding effort lines, carried from SCE14 deliverable D; D, the Deep-dive rows of SCE18's memo template, for a provider; E, the templates; F, glossary lines. Every line ends with its basis in brackets: a section of this unit or another unit with its grade, "register" for a case fact, "case assumption" for a fact this unit adds (listed in the notes), or "working" for a working description.

### A. Contract-to-cash flow: Tandric Logistics (fictional) and its tenth client

**The setting.** Tandric Logistics (fictional) runs one multi-client warehouse for nine clients and a freight desk with no trucks; it is paid by activity for warehousing (per pallet in, per pick, per pallet stored per week) and at a margin for freight; contracts run two to three years; a new client is expected live within weeks of signature; its systems are a shared warehouse system, a transport system and a client portal [register]. The client is SCE14's tenth client: it stores pallets and cases, sends its orders as files and buys freight through the freight desk; its name, region and weeks to go-live are not given [register, SCE14]. This unit adds: the client chose Tandric through a tender to which Karin's team responded, with Anke and Luis in the solution design; it is priced by activity for warehousing and per load for freight, with no gain share; the billing period is not given [case assumptions]. No vendor is named for Tandric's systems.

| # | Stage | Who | What the system must record | Common failure | Basis |
|---|---|---|---|---|---|
| 1 | Tender received | The client's buyer (card B1) issues it; Karin receives it | The client's volumes and service levels as stated in the tender, kept for the design to cite | Requirements missed or answered twice (LOCUOM402B) | §2.1 [practice]; case assumption |
| 2 | Solution design | Karin's team, with Anke for the site and Luis for the system | Forecast activity by type (pallets in, picks, pallets stored, loads), the storage and picking rules proposed, the space and labour assumed | No structured decision support for the design (one provider, TU Darmstadt page); volumes that do not match the live operation, untested | §2.2 [practice]; working |
| 3 | Price | Karin; Priya for freight lanes | The rate card: each billable activity with its unit and rate; freight prices by lane against carrier rates | A rate for an activity that the site cannot count; a freight price set without the carrier rate known (SCE7 B row 2) | §2.3 [independent; vendor-reported]; SCE7 [reading] |
| 4 | Contract | Karin signs [register]; the client's procurement (card B2) | Term, rate card, go-live date, service levels, reports; the contract's rate lines as the master for billing | A go-live date set before Luis has seen the client's data (SCE14 A row 1) | Register; SCE14 [working] |
| 5 | Onboarding | Luis leads; Dario, Anke, Olu, Priya, the client (SCE14 A) | The client as depositor; its rules; each billable activity at its rate; its order file mapping; its portal users and reports | A billable activity not set up, so it is never recorded (SCE14 A row 3); go-live slipped [register] | SCE14 deliverable A [working]; §6 |
| 6 | Receive and store | Anke's site team | Each pallet in, by client, time and user; each pallet's location under the client's stock | A receipt scanned to the wrong client, or not scanned (working) | §4, §5 [working]; X12 940 as SCE10 read it [independent] |
| 7 | Storage measured | The warehouse system, at the time the contract sets | Pallets held by the client at each point of measure for "per pallet stored per week" | The point of measure not agreed, so the count is disputed (working) | Register; §5 [working] |
| 8 | Pick, pack and ship | Anke's site team, shared with other clients | Each pick by client, order, quantity, user and time; the shipment and its confirmation (945) | Picks for the client done by a picker on another client's task and not attributed (working) | §4 [independent, for the model]; §5 [working] |
| 9 | Freight load | Priya; the carrier | Client price and carrier rate on the load; tender and acceptance; bill of lading; for a US broker, the record of §371.3 | Tender refused, load moved to spot, margin shrinks (SCE7 B row 4); proof of delivery not returned (SCE7 B row 8) | §7 [independent, for the rule]; SCE7 [reading] |
| 10 | Billing run | Tandric's billing (card 19); Priya for freight extras | Counts by activity × rates in force, fixed charges, agreed extras with evidence, freight charges per load | An activity not recorded is unbilled; an extra not passed on (SCE7 B row 10) | §5 [working]; register |
| 11 | Dispute | The client's operations user or buyer; Olu; Karin settles (SCE11 Tandric card 1) | For each disputed line, the activity records and the rate behind it, and the outcome | Invoices disputed because activity was not recorded [register] | Register; SCE11 Tandric card 1 [working] |
| 12 | Cash | The client pays Tandric; Tandric pays the carrier | Payment received by invoice; carrier paid and the date (§371.3(a) for a US broker) | Carrier paid before the client pays (SCE7 B row 11) | §7 [independent]; SCE7 [reading] |
| 13 | Review and renewal | Karin; the client's buyer | Activity and service by period against the design's forecast and the contract's service levels; reports sent | The renewal falls due before the start-up is earned back (inference); reports built by hand (SCE13 card 9) | §6 [inference]; register (two to three years) |

Below the table: thirteen rows; the register's known troubles appear in rows 5 (the slipped go-live), 1 to 4 and 13 (each client's own rules and reports) and 10 and 11 (the disputed invoices). No row carries a duration or a price: the register gives none, and no public source gives an onboarding time or a provider's margin per load.

```viz
{"kind": "flow", "title": "Contract to cash: Tandric and its tenth client (fictional)", "steps": [{"label": "Tender", "note": "client's volumes"}, {"label": "Solution design", "note": "forecast activity"}, {"label": "Price", "note": "rate card"}, {"label": "Contract", "note": "term, go-live date"}, {"label": "Onboarding", "note": "rates set up"}, {"label": "Receive and store", "note": "pallets in"}, {"label": "Storage measured", "note": "per week"}, {"label": "Pick, pack and ship", "note": "picks by client"}, {"label": "Freight load", "note": "two rates"}, {"label": "Billing run", "note": "count × rate"}, {"label": "Dispute", "note": "records behind a line"}, {"label": "Cash", "note": "client pays, carrier paid"}, {"label": "Review and renewal", "note": "two to three years"}], "caption": "Deliverable A of this unit: the thirteen stages of Tandric Logistics' (fictional) contract-to-cash flow, drawn from the table's Stage column; the stages are this unit's working description, built on sections 2 to 7 and SCE14 deliverable A, and the case facts are the register's."}
```

### B. Buyer cards and role cards for the roles a provider adds

A retailer buys software for its own operation. A provider adds two kinds of people: the client's people, who buy the provider's service and use its portal, and the provider's own people who sell and bill that service. SCE11 carded Tandric's software committee (Karin, Anke, Dario, finance, procurement, an integrator) and SCE13 and SCE14 carded Priya, Olu, Luis and Dario as users. The cards below are the ones still missing. The buyer cards use SCE11's seven-field form (SCE11 deliverable A); the role cards use SCE13's eleven-field form and continue its numbering after SCE14's cards 14 and 15.

The buyer cards are for a different purchase from SCE11's: the client buying Tandric's logistics service. SCE11's cards are for Tandric buying software. Software requirements reach the provider through this purchase (section 10).

**Buyer card B1 · The client's logistics buyer: the tenth client's head of logistics (fictional; not named)**

| # | Field | Content |
|---|---|---|
| 1 | Who | The person at Tandric's tenth client who decided to outsource and chose Tandric; no name in the register; committee roles 3.1 and 3.7 of SCE11 (operations executive and sponsor), on the client's side [case assumption]; card set by DD-SCE1 |
| 2 | Accountable for | The client's logistics cost and service to its own customers [working] |
| 3 | Fears | A go-live that slips and leaves the client's customers unserved; invoices it cannot check (register: Tandric's slipped go-live and disputed invoices) [working] |
| 4 | Rewarded for | Lower logistics cost and stable service across the two-to-three-year term [register for the term; working] |
| 5 | Trusts | Cost and service in the first selection, service at renewal (Maloni 2006, citing Lieb and Bentz 2004 [practice]); the reports and portal it sees [working] |
| 6 | Asks in a solution presentation (SCE11's "Asks in a demonstration", for a service purchase) | Show me my stock and orders in your portal; show me the activity behind one invoice line; how long until we are live [working, from sections 5, 6 and 8] |
| 7 | Can veto | Yes: it awards the contract and decides the renewal [case assumption] |

**Buyer card B2 · The client's procurement (fictional; not named)**

| # | Field | Content |
|---|---|---|
| 1 | Who | The tenth client's purchasing function, if it has one; committee role 3.4 of SCE11, on the client's side [case assumption]; card set by DD-SCE1 |
| 2 | Accountable for | The tender process and the contract's commercial terms: the rate card, term and service levels [working, from §2.1] |
| 3 | Fears | A price model that creates the wrong incentives (Lukassen & Wallenburg 2010, abstract [independent]); rates it cannot compare across bidders [working] |
| 4 | Rewarded for | Comparable bids and a rate card that can be checked [working] |
| 5 | Trusts | Written answers that address each requirement (LOCUOM402B, from the provider's side [practice]) [working] |
| 6 | Asks in a solution presentation | Usually not present; asks for the price in the tender's format, by activity [working] |
| 7 | Can veto | On process [working]; contract law is for the client's counsel |

**Card 16 · Karin, commercial director (seller of the service), Tandric Logistics (fictional)**

| # | Field | Content |
|---|---|---|
| 1 | Who | Karin; commercial director, signs client contracts and sponsors software purchases [register]; also holds SCE11 Tandric buyer card 1; card set by DD-SCE1 (flag F158) |
| 2 | Measured on | Client contracts and their margin; clients signed and renewed (SCE11 Tandric card 1, fields 2 and 4 [working]) |
| 3 | Conditions | Desk and client meetings; work arrives with each tender [case assumption] |
| 4 | Device | Desktop: the client reports Olu sends her (SCE8 card 5 [working]); the warehouse and transport systems' reports; whether she works in the systems is not in the register |
| 5 | Top tasks | Answer tenders; lead the solution design and price; sign contracts; settle disputed client invoices (SCE10 B row 11 [working]); review clients at renewal (deliverable A rows 1 to 4, 11, 13 [working]) |
| 6 | What goes wrong | A slipped go-live; disputed invoices [register]; a price built on volumes the client does not send (§2.2, untested) |
| 7 | What they do about it | Moves the go-live date at Luis's request (SCE14 card 14 [working]); settles disputes [working] |
| 8 | What they would ask of the software | The design's forecast activity set against actual activity by client; each client's margin by period; the activity behind each disputed line [working, from §§2, 5] |
| 9 | Hands to and depends on | Hands the signed contract to Luis (SCE14 A row 1) and client terms to Anke [working]; depends on Olu's reports and Priya's freight figures [working] |
| 10 | Working pattern | Watching and deciding (main); exceptions at a desk, for disputes (second) [working] |
| 11 | Standing conflicts | K6 (against Anke, SCE13) |

**Card 17 · Anke, site manager of a shared site, Tandric Logistics (fictional)**

| # | Field | Content |
|---|---|---|
| 1 | Who | Anke; site manager [register]; also holds SCE11 Tandric buyer card 2; card set by DD-SCE1 (flag F158) |
| 2 | Measured on | The shared site for nine clients; every billable activity recorded; clients' work done to their rules (SCE11 Tandric card 2, fields 2 and 4 [working]) |
| 3 | Conditions | One building, nine clients, two kinds of work: seven pallet-and-case clients and two single-item online sellers [register] |
| 4 | Device | Desktop for the warehouse system's reports; time on the floor [working] |
| 5 | Top tasks | Staff the shift across clients; watch each client's backlog against its service level; train her team on each new client's rules (SCE14 A row 7 [working]); run go-live (SCE14 A row 8 [working]) |
| 6 | What goes wrong | Activity done and not recorded, so invoices are disputed [register]; loads not ready when the carrier arrives (SCE10 B row 12 [working]) |
| 7 | What they do about it | Moves people between clients' work; no source says how [working] |
| 8 | What they would ask of the software | Each task carrying its client, so shared labour is split by client; one view of all clients' backlogs against their service levels [working, from §4] |
| 9 | Hands to and depends on | Depends on Luis's configuration and Karin's contract terms; hands recorded activity to billing and dock times to Priya [register; working] |
| 10 | Working pattern | Watching and deciding (main); exceptions at a desk (second) [working] |
| 11 | Standing conflicts | K6 (against Karin, SCE13) |

**Card 18 · The client's portal user, the tenth client (fictional; not named)**

| # | Field | Content |
|---|---|---|
| 1 | Who | A member of the tenth client's staff who uses Tandric's client portal; not named in the register; employed by the client [case assumption]; card set by DD-SCE1 |
| 2 | Measured on | By the client, on its own customers' service and its stock; no source gives the measure [working] |
| 3 | Conditions | Away from the site; uses the portal when it chooses (§8, inference) |
| 4 | Device | A browser on the portal; e-mail to Olu (§8 [working]) |
| 5 | Top tasks | Check stock and order status; download reports; query invoice lines [working, from §8] |
| 6 | What goes wrong | Asks about a load before Tandric knows (SCE10 B row 14 [working]); the report it wants is built by hand (SCE13 card 9) |
| 7 | What they do about it | E-mails or calls Olu [working] |
| 8 | What they would ask of the software | Its own stock and orders only; status before it asks; the activity behind each invoice line; its contracted report on its schedule [working, from §8] |
| 9 | Hands to and depends on | Depends on Olu and on the portal's data from the shared systems; hands questions and disputes to Olu [register; working] |
| 10 | Working pattern | Watching and deciding (main); its use is voluntary [working] |
| 11 | Standing conflicts | None in SCE13's matrix; its questions are Olu's work (card 9) |

**Card 19 · Billing, Tandric Logistics (fictional; not named)**

| # | Field | Content |
|---|---|---|
| 1 | Who | Whoever issues Tandric's client invoices; the register names no billing or finance person (SCE11 Tandric card 4: finance, no one named) [case assumption]; card set by DD-SCE1 |
| 2 | Measured on | Invoices issued on time; disputed lines [working, from the register's disputed invoices] |
| 3 | Conditions | Desk; at the end of each billing period, nine clients' invoices [register for nine; working] |
| 4 | Device | Desktop: the warehouse system's billing data, the transport system's freight charges, the finance system [working] |
| 5 | Top tasks | Run each client's counts against its rate card; add freight charges and agreed extras from Priya; issue the invoice; answer disputes with Olu [working, from §5 and deliverable A rows 10 to 12] |
| 6 | What goes wrong | Activity not recorded, so the line is missing or disputed [register]; a billable activity or rate not set up at onboarding (SCE14 A row 3) |
| 7 | What they do about it | Holds the invoice; asks Anke's site and Luis for the record [working] |
| 8 | What they would ask of the software | Counts by client and activity that match the rate card's lines; the rate in force on each date; each line traceable to its scans [working, from §5] |
| 9 | Hands to and depends on | Depends on Anke's site's scans, Luis's rate set-up and Priya's freight figures; hands invoices to the clients and disputes to Karin [register; working] |
| 10 | Working pattern | Exceptions at a desk (main) [working] |
| 11 | Standing conflicts | K1's shape on money (SCE13: the fast path skips the record) |

**Who is still uncarded (working).** The carrier's staff beyond SCE13's card 7; Anke's site team, which records billable activity through its scans (SCE15 register row) and has no card.

### C. Onboarding effort lines: Tandric's tenth client (fictional), carried from SCE14

SCE14 deliverable D gave one line per phase for Tandric's tenth client; SCE16 took its form for Corvane (flag F210), and this unit carries Tandric's lines, unchanged except for the stage column, which places each line on deliverable A. No source opened gives a price for any line.

| Phase | Effort line | Whose time (case) | Stage in A | Public figure |
|---|---|---|---|---|
| Design | Turning the contract into the client's rules, reports and rates | Luis, Anke, Olu, Priya [register; working] | 5 (from 2 and 3) | No public figure |
| Configuration | Setting up the client, its rules and its billable activities; freight prices | Luis, Priya, Olu [register; working] | 5 | No public figure |
| Integration | Mapping the client's order and confirmation files; portal access | Luis, Dario, the client's IT [working] | 5 | No public figure |
| Data loading | Items, units, addresses, opening stock, label format | Luis; the client [working] | 5 | No public figure |
| Testing | Sample orders to invoice and report; other clients checked | Luis, Anke's team, Olu, Priya, Dario [working] | 5 (tests 10) | No public figure |
| Training | Floor staff, client services, freight desk, the client's portal users | Anke's team, Olu, Priya, the client [working] | 5 | No public figure |
| Go-live and close support | The first weeks watched and corrected | Luis, Olu, Dario [working] | 6 to 11, first period | No public figure |
| Customisation, where the design needs one | Code written, then carried through each upgrade | The vendor or a partner, priced by them (B&H §4.6.1, as SCE6 read it [practice]) | 5 | No public figure |
| The software for one more client | Whether adding a client changes the subscription (SCE11 Tandric card 4 [working]) | Not effort; a licence line | 4 | No public figure |

### D. Deep-dive rows for SCE18's memo template: a logistics provider

SCE18's template marks DD-SCE1's place in parts 3 and 4, for a provider (SCE18 §6 and deliverable B, flag F279). This brief names no other parts, so the placement stands. Fill these rows in addition to the template's own when the operation is a logistics provider.

**Part 3 · The buyers who would pay, by buyer card (provider rows)**

| Buyer card | Answers for, or fears | Reason to pay, and the term | Arithmetic and inputs | Can veto |
|---|---|---|---|---|
| ______ (the provider's sponsor, often the commercial director; from SCE11 deliverable D's form and this unit's card 16) | ______ (client contracts and their margin; fears a slipped go-live and disputed invoices) | ______ (onboarding time, disputed lines, client-facing reports; the term set against the provider's client contracts, from section 3's contract lengths) | ______ (events per period × change per event × price, each input marked; "no public figure" for any provider's margin) | ______ (yes, no, or on what grounds, from the buyer card's field 7) |
| ______ (the client's buyer of the provider's service; deliverable B card B1) | ______ (its own logistics cost and service) | ______ (what it sees: portal, reports, invoices; section 8) | ______ (none: the client does not pay for the software; mark "not a payer") | ______ (awards and renews the provider's contract, not the software's) |
| ______ (the provider's finance: SCE11 Tandric card 4) | ______ (a system cost that outlasts a client contract) | ______ (the cost of adding one client) | ______ ("no public figure" for any subscription term) | ______ (yes, no, or on what grounds, from the buyer card's field 7) |

Below the table: the pricing model of the clients the bet touches (______, from section 2.3: activity, transaction, cost-plus, fixed price, gain share) and whether the bet changes what can be billed (______).

**Part 4 · What it costs the customer today (provider rows)**

| Link | Who bears it | What prices it |
|---|---|---|
| ______ (an activity done and not recorded: unbilled revenue or a disputed line; from deliverable A rows 6 to 11) | ______ (billing, card 19; client services, SCE13 card 9; the client) | ______ (the operation's figure, or "no public figure") |
| ______ (a week of onboarding delay; from section 6 and deliverable C) | ______ (Luis, card 14; Karin, card 16) | ______ (the contract's rates × the client's forecast activity, the operation's figures; the share of the term, this unit's arithmetic form) |
| ______ (a refused tender moved to spot on a fixed client price; from section 7) | ______ (Priya, card 8) | ______ (the spot premium, the operation's figure) |

- The margin the problem lands on: ______ (per activity, per load or per client; the operation's figure only; a listed filer's company-wide figure is not a substitute, section 3)
- For product: ______ · For sales: ______ (one line each, drawn from the part above)

### E. Templates

**The contract-to-cash flow.** One row per stage; add or merge stages to fit the provider. Every line ends with its basis.

| # | Stage | Who | What the system must record | Common failure | Basis |
|---|---|---|---|---|---|
| 1 | Tender received | ______ (the client's buyer; the provider's seller) | ______ (the tender's stated volumes and service levels) | ______ (requirements missed) | ______ (the source and its grade, "register", or "working") |
| 2 | Solution design | ______ (who designs the site and the system) | ______ (forecast activity by type; rules; space and labour assumed) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 3 | Price | ______ (the person or team at this stage, provider or client side) | ______ (the pricing model, from section 2.3; the rate card or cost basis) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 4 | Contract | ______ (who signs on each side) | ______ (term, rates, go-live date, service levels, reports) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 5 | Onboarding | ______ (from SCE14 deliverable E's timeline) | ______ (the client as depositor; rules; billable activities; files; portal) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 6 | Receive and store | ______ (the person or team at this stage, provider or client side) | ______ (each receipt by client, time, user) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 7 | Storage measured | ______ (the person or team at this stage, provider or client side) | ______ (the point of measure the contract sets) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 8 | Pick, pack and ship | ______ (the person or team at this stage, provider or client side) | ______ (each pick by client; shared labour attributed) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 9 | Freight | ______ (the person or team at this stage, provider or client side) | ______ (two rates per load; for a US broker, the record of 49 CFR §371.3, checked current on the date) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 10 | Billing run | ______ (the person or team at this stage, provider or client side) | ______ (counts × rates in force; fixed charges; extras with evidence) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 11 | Dispute | ______ (the person or team at this stage, provider or client side) | ______ (the records behind each line; the outcome) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 12 | Cash | ______ (the person or team at this stage, provider or client side) | ______ (payment in; carrier paid and when) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |
| 13 | Review and renewal | ______ (the person or team at this stage, provider or client side) | ______ (actual against forecast; service levels) | ______ (what goes wrong at this stage, from a source or marked working) | ______ (the source and its grade, "register", or "working") |

Below the table: the provider's region and which documents and rules follow from it (______; the broker rule above is US only), and the pricing model per client (______).

**The buyer card and the role card.** Use SCE11 deliverable D's seven fields for a buyer, and SCE13 deliverable D's eleven fields for a user, with these blanks added for a provider:

| Card | Added line | Fill in |
|---|---|---|
| Buyer | Which purchase | ______ (the client buying the provider's service, or the provider buying software; the two have different committees) |
| Buyer | Paid by | ______ (who pays the provider: activity, transaction, cost-plus, fixed price, gain share) |
| Role | Employer | ______ (the provider or the client; a client user is outside the provider's payroll) |
| Role | Use mandated | ______ (yes for the provider's staff; for a client user, whether it can choose another channel) |

### F. Glossary lines

| Term | Definition | Source |
|---|---|---|
| Third-party logistics provider (3PL) | A company that runs warehousing, arranges transport, or both, for other companies | SCE1 §5; SCE7 §1 [working]; Maloni 2006 [practice] |
| Client | The 3PL's customer, the company whose goods it handles | This unit, section 1 [working] |
| Contract logistics | Warehousing run by a provider for a client under a contract of months to years | This unit, section 1 [working]; GXO Note 2 [independent] |
| Fourth-party logistics (4PL) | A provider that manages other providers for a client, mainly selling expertise | Maloni 2006 [practice]; Rodrigue, as SCE8 read it [practice] |
| Tender | A client's formal request for providers to propose and price defined work, and the provider's answer | This unit, section 2.1 [working]; LOCUOM402B [practice] |
| Solution design | The provider's work of deciding and costing how a client's operation will run | This unit, section 2.2 [working]; TU Darmstadt project page [practice] |
| Price model | The rule that sets how the provider is paid | Lukassen & Wallenburg 2010, abstract [independent] |
| Activity-based pricing | A rate for each unit of work, such as per pallet in or per pick | Register; GXO Note 2 [independent] |
| Transactional (spot) pricing | Each load priced on its own at the day's market rate | RXO, Item 1 [vendor-reported]; C.H. Robinson, Item 1, for its buying from carriers [vendor-reported]; SCE7 §3 |
| Cost-plus (open book) | The client pays allowable costs, shown to it, plus a specified margin | GXO Item 7 [vendor-reported] |
| Fixed price (closed book) | A price set in advance for specified work; the provider gains or loses as costs differ from the estimate | GXO Item 7 [vendor-reported] |
| Gain share (pain/gain share) | Savings and overruns against targets shared between client and provider | MIT CTL 2023 [practice] |
| Performance-based contracting | Pay tied to measured results | Selviaridis & Norrman 2014 [independent] |
| Rate card | The contract's table of billable activities and their rates | This unit, section 5 [working] |
| Multi-client (shared-user) warehouse | One building in which a provider handles several clients' goods | This unit, section 4 [working]; Jamili et al. 2025 [independent] |
| Start-up | Bringing a new contract or site into operation | GXO Item 7 [vendor-reported]; definition working |
| Managed transportation | A provider running a client's transport as its agent, for a fee | C.H. Robinson and RXO, Item 1 [vendor-reported]; definition working |
| Broker's transaction record | The record a US broker keeps of each transaction under 49 CFR §371.3 | LII copy of §371.3 [independent] |
| Routing guide | Per lane, the primary carrier and backups in order, with their prices | SCE7 §3; Acocella et al. 2020, as SCE7 read it [practice] |
| Consignor | The party that sends the goods; the first party named in a US broker's transaction record | §371.3(a), LII copy [independent, for the term's use]; definition working |
| GAAP | US generally accepted accounting principles; a "non-GAAP" measure is one a filer calculates outside them | C.H. Robinson, Item 7 [vendor-reported, for the label]; definition working |
| Client portal | The provider's web pages through which a client sees its own stock, orders, reports and invoices | Register; this unit, section 8 [working] |

## Sources

- Andersson, D. & Norrman, A. (2002). Procurement of logistics services: a minutes work or a multiple year project? *European Journal of Purchasing & Supply Management* 8(1), 3–14. https://doi.org/10.1016/S0969-7012(01)00018-1 (read at Lund University's repository record, https://lup.lub.lu.se/search/publication/702210, abstract)
- C.H. Robinson Worldwide, Inc. Form 10-K for the fiscal year ended 31 December 2025. https://s21.q4cdn.com/950981335/files/doc_financials/2025/ar/CHRW-2025-Annual-Report-10-K.pdf
- CCJ. "Broker transparency proposal heads to OMB". 31 August 2026. https://www.ccjdigital.com/regulations/article/15833662/broker-transparency-proposal-heads-to-omb
- Federal Motor Carrier Safety Administration. "[Docket No. FMCSA-2023-0257] RIN 2126-AC63 Transparency in Property Broker Transactions". https://www.fmcsa.dot.gov/regulations/docket-no-fmcsa-2023-0257-rin-2126-ac63-transparency-property-broker-transactions
- Federal Register. "Transparency in Property Broker Transactions", notice of proposed rulemaking; reopening of comment period, document 2025-02707, 90 FR 9702, 18 February 2025. https://www.federalregister.gov/documents/2025/02/18/2025-02707/transparency-in-property-broker-transactions
- GXO Logistics, Inc. Form 10-K for the fiscal year ended 31 December 2025. https://www.sec.gov/Archives/edgar/data/1852244/000185224426000007/gxo-20251231.htm
- Hong Kong Qualifications Framework. Specification of Competency Standards for the Logistics Industry, Unit of Competency LOCUOM402B, "Design and prepare tenders". Undated. https://hkqf.gov.hk/files/record/logistics-scs/1/EN/LOCUOM402B.pdf
- Jamili, N., van den Berg, P. L. & de Koster, R. (2025). The impact of resource sharing on the design of multi-client warehouses. *IISE Transactions* 57(3), 336–350. https://doi.org/10.1080/24725854.2024.2322097 (read at the EconPapers record, https://econpapers.repec.org/RePEc:taf:uiiexx:v:57:y:2025:i:3:p:336-350, abstract)
- Legal Information Institute. 49 CFR §371.3, Records to be kept by brokers. https://www.law.cornell.edu/cfr/text/49/371.3
- Lukassen, P. J. H. & Wallenburg, C. M. (2010). Pricing Third-Party Logistics Services: Integrating Insights from the Logistics and Industrial Services Literature. *Transportation Journal* 49(2), 24–43. https://doi.org/10.2307/40904872 (read at the IDEAS/RePEc record, https://ideas.repec.org/a/wly/transj/v49y2010i2p24-43.html, abstract)
- Maloni, M. (2006). Management guidelines for third-party logistics. *Journal of Transportation Management* 17(1), 31–51. https://doi.org/10.22237/jotm/1143849900 (published version read at https://core.ac.uk/download/225001217.pdf; journal page https://digitalcommons.wayne.edu/jotm/vol17/iss1/14, which also shows DOI 10.22237/jotm/1143849840; the DOI given is the one printed on the article)
- Marasco, A. (2008). Third-party logistics: A literature review. *International Journal of Production Economics* 113(1), 127–147. https://doi.org/10.1016/j.ijpe.2007.05.017 (read at the CNR IRIS record, https://iris.cnr.it/handle/20.500.14243/39730, abstract; the DOI is not shown on the records read and was not confirmed at Crossref)
- MIT Center for Transportation & Logistics, Supply Chain Management program. Oleksyn, M. & Kook, T. "Better contract = Better 3PL performance". 7 March 2023. https://scm.mit.edu/news-and-events/better-contract-better-3pl-performance
- NTT DATA. "2026 Annual Third-Party Logistics Study" (landing page). https://us.nttdata.com/en/engage/transforming-the-supply-chain
- NTT DATA. "The 2027 Third-Party Logistics Study" (landing page, gated), 6 October 2026. https://www.nttdata.com/en-us/insights/reports/the-2027-third-party-logistics-study
- NTT DATA, Penske Logistics, C. John Langley Jr. *2025 Third-Party Logistics Study: Navigating Change: Insights Into Evolving Dynamics in Supply Chain* (29th annual study). https://us.nttdata.com/en/-/media/nttdataamerica/files/gated-asset/1555533-NTT-DATA-3PL-Study-2025.pdf
- RXO, Inc. Form 10-K for the fiscal year ended 31 December 2025. https://s201.q4cdn.com/733042408/files/doc_financials/2025/ar/RXO-2025-Q4-10K.pdf
- Selviaridis, K. & Norrman, A. (2014). Performance-based contracting in service supply chains: a service provider risk perspective. *Supply Chain Management* 19(2), 153–172. https://doi.org/10.1108/SCM-06-2013-0216 (read at Lancaster University's repository record, https://eprints.lancs.ac.uk/id/eprint/70832, abstract)
- Selviaridis, K. & Spring, M. (2007). Third party logistics: a literature review and research agenda. *The International Journal of Logistics Management* 18(1), 125–150. https://doi.org/10.1108/09574090710748207 (read at Lancaster University's repository record, https://eprints.lancs.ac.uk/id/eprint/45111/, abstract)
- TU Darmstadt, Fachgebiet Unternehmensführung und Logistik. "SyD3: Systematic service engineering in contract logistics". Project page, 2019. https://www.log.tu-darmstadt.de/forschung_log/forschungsprojekte_log/abgeschlossene_forschungsprojekte_log/syd3___systematische_dienstleistungsentwicklung_in_der_kontraktlogistik.en.jsp
- University of Tennessee, Haslam College of Business, Global Supply Chain Institute. "Annual 3PL Study". 8 June 2026. https://haslam.utk.edu/gsci/news/annual-3pl-study-university-of-tennessee/

Sources opened by earlier units and cited "as SCEn read it" are listed in those units' Sources: 49 U.S.C. §13102 and FIATA (SCE7); Rodrigue, 6th ed., Evangelista, McKinnon & Sweeney (2013) and FMCSA's docket page as first read (SCE8); Gartner's 2022 WMS Magic Quadrant reprint and Bartholdi & Hackman (SCE6); X12 940 and 945 (SCE10); Brown et al. (2002) (SCE11).

## Unsure list

# Unsure: DD-SCE1

1. C.H. Robinson's figures (§3): matched against the audited consolidated statements of operations at the fresh check on 29 November 2026 (resolved).
2. RXO's figures (§3): matched against the audited consolidated statements of operations at the fresh check on 29 November 2026 (resolved).
3. GXO's quotations from Note 2 and Item 7 (§§2.3, 3, 6) were taken from the fetch tool's extraction and not re-read against a second copy; the note's number ("Note 2") is as the extraction gave it.
4. Lukassen & Wallenburg (2010): the DOI 10.2307/40904872 is as RePEc gives it and was not checked at Crossref or the publisher; the abstract was read at an index, not the publisher's page.
5. Selviaridis & Spring (2007), Marasco (2008), Andersson & Norrman (2002), Selviaridis & Norrman (2014) and Jamili et al. (2025) were read only in abstract at repository or index records (notes, Needs 7); journal details are as those records give them.
6. Maloni (2006) was identified as the published version of *Journal of Transportation Management* 17(1) by the fetch tool; whether that journal is peer-reviewed was not checked, so the independent grade for his classification is uncertain.
7. The HKQF document shows no issuer and no date; "Hong Kong Qualifications Framework" is taken from its address.
8. The 2025 study's respondent shares sum to 80%; what the other 20% are is not in the text read.
9. The current text of 49 CFR §371.3 was confirmed only in the Legal Information Institute's copy, not the eCFR; and no final rule or supplemental proposal was found, but the reginfo.gov record was not read.
10. The risk columns of section 2.3's figure (who carries cost and volume risk under each model) are this unit's reading; only GXO's Item 7 sentence on fixed-price profit supports one cell directly.

Object: none

Fresh check 2026-11-29 (Opus 5.5 (claude-opus-5-5)): fix · 1 errors, 9 should-fix, 12 minor; report `audits/supply-chain-execution/fresh-check-DD-SCE1.md`
