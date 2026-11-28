---
code: SCE14
title: Implementers and administrators
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-28
search: off
intro: The months between signature and daily use: the eight phases of an implementation (design, configuration, integration, data loading, testing, training, go-live, close support), what each does in the product and how it commonly fails, with what US public buyers put in writing for each phase; critical success factors as far as the opened research reaches, mostly about ERP; common claim C7, left untested; the implementer as a user of the product; partners and integrators; the customer's administrator after go-live; why implementation effort feeds price, risk and references. Deliverable: the timeline for Tandric Logistics (fictional) bringing a new client live, role cards for Luis and Dario, conflict K10 and the effort lines SCE16 prices. Written with search off by a fresh Opus 5.5 agent, so every source is cited as the filed unit that opened it read it; fresh-checked (fix, 18 findings, 16 applied) and quality-reviewed (keep, 16 findings, 15 applied) by fresh agents. Known gaps: no vendor's or integrator's published method and no vendor statement on shortening implementation was opened, so sections 1 and 8 state the gap; the seed's compilation of critical success factors (Finney and Corbett 2007) and two leads (Verville, Bernadas and Halingten 2005; Hada et al.) are named and not opened, and Keil and Tiwana are cited only as Olson et al. report them; Light 2001, He and King 2008, Howcroft and Light 2008, Grosse and Glock 2013 and Jalkala and Salminen 2009 were read in abstract only; the body runs to 6,827 words, over the brief's 6,000 (flag F175).
---

# SCE14 · Implementers and administrators

SCE6 described the warehouse system as a product and listed the work it needs before it runs; SCE12 followed a selection to the signature and found that the plan and the partner are part of what is bought. This unit follows the signature into the work, and treats the people who do that work, and the person who keeps the system running after it, as users of the product. Grades follow SCE1's key (section 10 there): **independent**, **analyst**, **vendor-reported**, **practice**. A line that rests on no opened source is a **working description**: the course's own account, graded nothing, never used as evidence. A line marked as this unit's inference rests on the graded sources it names. Case facts are marked [register]; facts this unit adds to the case are listed in its notes.

Search was off for this unit. Every source cited here was opened and read by an earlier, filed unit, and is cited as that unit read it: "as SCE12 read it" means the claim, the reading (abstract, full text, a reprint, a truncated copy) and the date are SCE12's; nothing was re-read by the writer, and the two points the fresh check re-read are marked where they stand. Where the brief asks for something no filed unit opened, the unit says "not opened by any filed unit" and the gap goes to the notes with the search it needs.

Three limits hold through the unit.

- **No vendor's or integrator's published implementation method was opened by any filed unit.** The brief asks for them, attributed and graded; this unit can give none, and the phases below rest on what public buyers ask for in writing and on the course's own working sequence.
- **The research on implementation that the filed units opened is about ERP and packaged software in general.** None of it studies a warehouse, transport or order system being implemented. Applying it to execution software is this unit's inference each time.
- **No figure for how long an implementation takes, what it costs or how often it fails was opened for execution software.** Section 3.1 says what was opened on common claim C7.

## 1. The phases, and where the sequence comes from

**Implementation** is the work that takes a system from signed contract to daily use: deciding how it will run, setting it up, joining it to the other systems, loading the operation's data, testing, training the people, switching it on, and supporting the first weeks. **Go-live** is the day the operation starts working in the new system. **Close support** is the period after go-live when the people who implemented the system stay with the operation to fix what the first real orders expose; the course's working term.

The brief names eight phases. The course takes them as its working sequence. No source opened by a filed unit sets out phases for execution software, and no vendor's or integrator's method was opened, so the sequence itself is a working description. What the sources do give is the items public buyers demand for each phase before they sign, and that is evidence of what buyers expect the work to contain.

| Phase | What happens | What a public buyer put in writing (each one buyer's document, as SCE12 read it) |
|---|---|---|
| Design | The operation's rules are decided: how goods are stored, picked and shipped in the new system, which reports exist | A preliminary project management plan and a system design document with the proposal (Mississippi Department of Education, Attachment A to RFP 4459, Section V) [practice: one public buyer] |
| Configuration | The rules are set in the product's settings | Each requirement coded "Standard", "Available with Configuration", "Available with Customization", "Available through a 3rd-party" or "Not Available" (City of Birmingham, RFP Section 4, 2024) [practice: one public buyer; truncated copy] |
| Integration | The system is joined to the ERP, carriers, customers or clients, automation | Integration with the buyer's ERP among the requirements (Alabama ABC Board RFP, 17 July 2024, §3.2) [practice: one public buyer] |
| Data loading | Items, locations, addresses and opening stock are moved in | A data migration plan with the proposal (Mississippi, as above) [practice] |
| Testing | The configured system is run on the operation's cases before it is used | A user acceptance testing plan with the proposal (Mississippi) [practice]; the delivered system subject to any test the board may determine, which SCE12 read as acceptance after award (Alabama §7.1) [practice] |
| Training | The people who will use and run it learn it | A train-the-trainer programme for three to five administrators (Mississippi) [practice]; training among the deliverables (Alabama §5.7, as the RFP was read at the fresh check; not in §3.2, where SCE12 §5 places it) [practice] |
| Go-live | The operation starts working in the system | A completion window of 14 months (Alabama §5) [practice]; payments tied to milestones from kick-off to final acceptance (Pinellas County Sheriff's Office, RFP 24-01, 12 January 2024, Section B) [practice: one public buyer; truncated copy] |
| Close support | The implementers stay until the system runs without them | Maintenance and support with an availability target of 99.98% (Mississippi) [practice]; software maintenance not to increase during the first five years of live operation (Pinellas) [practice] |

All four buyers are US public bodies. Alabama bought warehouse automation with software integration, its requirements including warehouse-system rows such as cross-docking and perpetual cycle counting (SCE12 §§4–5); Pinellas bought an inventory management system and Mississippi food distribution software, both near an execution system without being one; Birmingham's matrix is for a city's ERP (SCE12 §§4–5). A retailer's or a logistics provider's contract may contain none of these items; that public-sector practice describes a private company's is this unit's inference, and SCE12's notes record that no European or private-sector template was opened (flag F145).

```viz
{"kind": "flow", "title": "The phases of an implementation", "steps": [{"label": "Design", "note": "design document"}, {"label": "Configuration", "note": "settings, not code"}, {"label": "Integration", "note": "ERP, carriers, clients"}, {"label": "Data loading", "note": "migration plan"}, {"label": "Testing", "note": "acceptance testing plan"}, {"label": "Training", "note": "train-the-trainer"}, {"label": "Go-live", "note": "milestones to acceptance"}, {"label": "Close support", "note": "maintenance and support"}], "caption": "Section 1 of this unit: the eight phases the brief names, in the course's working order (no source opened sets out phases for execution software). The notes give, for six phases, what one US public buyer asked for (the Mississippi document and Pinellas's milestones, as SCE12 read them, 2024 and undated) and, for configuration and integration, the work itself as section 1's table describes it; evidence of what those buyers asked, not of how any implementation runs."}
```

**Two kinds of implementation in this course's case.** Corvane (fictional), a fashion retailer with one distribution centre, is deciding whether to replace a warehouse system about twelve years old on its own servers [register]: that is an implementation of a new system, done once. Tandric Logistics (fictional), a logistics provider running one warehouse shared by nine clients, expects a new client to be live within weeks of signature [register]: that is a client brought onto a system already running, done every time a contract is signed. The eight phases apply to both, at different scales (this unit's inference). At Tandric the implementer is a standing role (this unit's reading): Luis, the onboarding lead, configures the system for each new client [register]. The deliverable works the second kind.

*Grades in this section:* practice (the Mississippi, Birmingham, Alabama and Pinellas documents, as SCE12 read them); the phase sequence and the terms working; the two kinds this unit's inference from the register.

## 2. What each phase does in the product, and how it commonly fails

### 2.1 Design

The physical event is a meeting: the people who run the operation and the people who will set up the system agree how each flow will work. Its output is a document the configuration follows (Mississippi's "system design document", as SCE12 §9 read it [practice]). The decision that matters most for the product is how much of the operation the product's settings can hold and how much needs new code.

**Configuration** changes what the software does by setting the parameters its maker provides; **customisation** changes or adds code (SCE6 §4). Light's abstract states, as its premise, that most organisations reengineer their processes to fit the software "to avoid invalidating maintenance and development support from the ERP vendor" and that some customisation is typically required; his two case studies of ERP projects suggest that whether a customisation is viable needs careful consideration "given its potential impact upon future maintenance" (Light 2001, abstract, as SCE6 read it) [independent: two cases, abstract only]. A systematic review of ERP customisation found that heavy technical modification increases cost in implementation and in the maintenance after it, and that cloud ERPs, "especially SaaS solutions, often have limited opportunities for deep customization" (Abendroth, Bender & Gronau 2024, as SCE6 read it, full text) [independent]. For warehouse systems, Bartholdi and Hackman write that most vendors will customise for a price and usually keep the intellectual property in the customisation (§4.6.1, read by SCE6 through a summary) [practice].

The design is also where the **gap lines** of a capability map are settled: the capabilities the operation needs that no module claims (SCE6 §7 and deliverable B). Each is configured, customised, built outside the product and joined by an interface, or left out (this unit's inference from SCE6 §4).

**How it commonly fails**, as this unit's inference from those sources: a design that copies the old system's way of working where the new product works differently produces customisations, and each one is carried through every later upgrade (section 6). No source opened measures how often designs fail or why.

### 2.2 Configuration

The implementer sits at a desktop and sets the rules the design names: storage and picking rules, order rules, labels, reports, users and permissions. Bartholdi and Hackman list configurability among the features of high-end warehouse systems (as SCE6's capability line W29 cites them) [practice]. Gartner's definition of distributed order management has the order system's fulfilment rules set by "configuration of business rules in a hierarchical manner" (Gartner Peer Insights DOM page, as SCE9 read it) [analyst]. In a shared cloud service, NIST's definition leaves the customer no control of the application's capabilities, apart from limited user-specific configuration settings (NIST SP 800-145, as SCE6 read it) [independent, for what the standard defines]: what cannot be set there is built outside the product and joined by an interface (SCE6 §4's inference from Abendroth et al. and NIST) or left out (this unit's inference).

**How it commonly fails** (working): a rule set for one flow changes another; at a multi-client site, a change for one client reaches another client's work. Dario's fear on his buyer card is exactly that, "a change for one client that breaks another's" (SCE11 Tandric card 3 [working]).

### 2.3 Integration

Four connections recur at every warehouse site: the ERP, carriers, automation, and labels and printing (SCE6 §5). SCE10 §9 gives the four styles a product person meets: file transfer, shared database, remote procedure invocation and messaging (Hohpe & Woolf, *Enterprise Integration Patterns*, 2003, ch. 2, introduction by Woolf, as SCE10 read it) [practice]. Between companies the facts often cross in standard messages. X12 publishes the **940 Warehouse Shipping Order**, by which a **depositor** (the owner of goods held in a warehouse) tells a warehouse to make, confirm, change or cancel a shipment, and the **945 Warehouse Shipping Advice**, the warehouse's reply, "used to reconcile order quantities with shipment quantities" (X12, 940 and 945, as SCE10 read them) [independent, for what the standard says]. X12 describes itself as chartered by the American National Standards Institute (X12, "About X12", as SCE10 read it) [practice: a standards body's statement about itself]; which regions use X12 and which UN/EDIFACT is not sourced in the course (SCE10 §9, flag F79).

**How it commonly fails.** At Tandric, some clients' orders arrive in a form the shared warehouse system does not take and are keyed by hand, and Luis or the warehouse team sees it first (SCE10 deliverable B row 10 [register, working]). One study of control tower implementation, combining a scoping review of 32 articles with interviews of four employees at three large multinational companies in Brazil, found that legacy systems, data quality and interoperability mean "full integration remains a distant goal" (Staudt, Lopes, Corrêa, Bouzon & Di Mascolo 2026, as SCE8 read it, full text) [independent: mixed methods, three companies, one country]; a control tower is not an execution system, and applying the finding here is this unit's inference.

### 2.4 Data loading

The system cannot direct work until it holds the operation's data. A typical warehouse system knows every item, its dimensions and how the vendor packs it, and every storage location with its address and dimensions (Bartholdi & Hackman, ch. 4 introduction, as SCE2 §7 read it) [practice]; SCE2 §7 lists the data each inbound step needs, from purchase order lines to replenishment triggers (that unit's working list). Five kinds of fact are held in every system at once: items, locations, customers, carriers and units of measure (SCE10 §6). GS1's keys identify them: the GTIN for products at any packaging level, the GLN for locations such as ship-to points, the SSCC for logistic units (GS1 reference card, as SCE10 read it) [independent]. UN/CEFACT's Recommendation No. 20 sets one list of codes for units of measure because trade needs "the greatest possible clarity in the use of units of measure" (as SCE10 read it) [independent].

**Labels and printing (flag F60).** In GS1's guideline the SSCC is "the single mandatory element for all logistic labels", and usually "the shipper of the goods will create the logistic label" (GS1 Logistic Label Guideline, release 1.3, July 2019, §§3.2, 9.1, as SCE6 read it) [independent, for what the guideline says]. So the label format, the SSCC numbering and the printers at each packing station are set up before go-live; that printer set-up is a site configuration task is SCE6 §5's inference, and no filed unit opened a source on printer formats or printing integration.

**How it commonly fails**, from SCE10 §6's table (that unit's inference; no source opened measures any of them): an order for 12 read as 12 cases, or 12 cases picked as 12 units; an item the warehouse cannot find by its number; a label printed for a service the carrier does not run.

### 2.5 Testing

The configured system is run on the operation's own cases before the operation depends on it. Mississippi asks for a user acceptance testing plan with the proposal (as SCE12 read it) [practice: one public buyer]; **user acceptance testing** is the course's working term for the buyer's own test that the system does what was agreed. No source opened describes how execution systems are tested, how long testing takes, or what it commonly misses. A working description: at a warehouse, a test is only complete when an order has passed from receipt of the order to the shipment confirmation and, at a logistics provider, to the activity record the client is billed from, because Tandric's invoices are disputed when activity was not recorded [register].

### 2.6 Training

Two groups learn the system: the people who will work in it every day, and the administrators who will run it. Mississippi asks for train-the-trainer for three to five administrators (as SCE12 read it) [practice]. On the floor, no source opened gives a training time for warehouse roles across sites (SCE5 §2). Grosse and Glock's experimental study at one manufacturer of household products found that "learning occurs in order picking", and that several learning-curve models fitted the data (2013, abstract, as SCE5 read it) [independent: one site]. At one chain retailer, Bartholdi and Eisenstein explained the bucket-brigade rule in fifteen minutes and the workers were "picking comfortably" within half an hour (1996, as SCE5 read it) [practice: one site, the authors' report]; that is a work method, not a system, and it is the only training time any filed unit opened.

**How it commonly fails** (working): the people trained are not the people on shift at go-live. Corvane's centre goes from about 140 staff in a normal week to about 260 in peak, the difference from agencies [register], so a go-live near peak meets people the training never reached.

### 2.7 Go-live

The operation starts working in the system. Alabama sets a 14-month completion window (§5) and scores proposals 20% on ability to meet the timeline (§6.0, as SCE12 §4 read it) [practice: one public buyer]; Pinellas ties payment to milestones up to final acceptance (as SCE12 read it) [practice]. When to go live is a choice against the operation's calendar: Corvane's peak runs from mid-November to early January, with web volume about four times a normal week [register], and SCE12 §9 left the date as "a question for the plan". No source opened says how far from a peak a go-live should be.

**How it commonly fails.** No source opened says how go-lives commonly fail or how often they slip. In the case, a new client's go-live at Tandric slipped [register]; the register gives no cause, and the case is an illustration, not evidence.

### 2.8 Close support

After go-live the implementers stay while the first real orders, invoices and reports expose what testing missed. No source opened describes close support for execution systems or how long it lasts. What buyers put in writing for the period after go-live is maintenance and support: Mississippi's availability target of 99.98% and Pinellas's maintenance price held for the first five years of live operation (as SCE12 read them) [practice: one public buyer each]. Close support ends when the work passes to the customer's administrator (section 6).

*Grades in this section:* independent (Light 2001, abstract, and Abendroth et al. 2024, as SCE6 read them; NIST SP 800-145 and GS1's label guideline, for what they say, as SCE6 read them; X12 940 and 945, GS1's reference card and UN/CEFACT Recommendation No. 20, as SCE10 read them; Staudt et al. 2026, as SCE8 read it; Grosse and Glock 2013, abstract, as SCE5 read it); analyst (Gartner's DOM definition, as SCE9 read it); practice (Bartholdi and Hackman, as SCE2 and SCE6 read them; Hohpe and Woolf, as SCE10 read it; Bartholdi and Eisenstein 1996 and the public buyers' documents, as SCE5 and SCE12 read them); the failure lines working or this unit's inference.

## 3. Critical success factors: what the opened research shows, and how far it travels

A **critical success factor** is a condition that research associates with a project's success. The research that compiles them for enterprise systems is mostly about ERP. The seed bibliography lists one compilation of ERP critical success factors (seed B4, Finney and Corbett, 2007); no filed unit opened it, so this unit states nothing from it. What the filed units did open bears on five factors. Each is from ERP or packaged-software research unless the line says otherwise, and its transfer to warehouse, transport and order systems is this unit's inference.

| Factor | What was found | Setting and grade |
|---|---|---|
| Fit the process to the software before changing the software | The abstract's premise: most organisations reengineer processes to fit the package to keep the vendor's maintenance and support; the two cases: a customisation's viability needs careful consideration for its impact on future maintenance (Light 2001, abstract, as SCE6 read it) | ERP, two cases [independent: abstract only] |
| Keep technical modification low | Heavy modification increases cost in implementation and in maintenance; customisation has shifted from code to interfaces and integration (Abendroth et al. 2024, as SCE6 read it) | ERP, systematic review of 26 papers [independent] |
| Users take part | User participation is "minimally-to-moderately beneficial" to information systems development, with stronger effects on attitudes and behaviour than on productivity (He & King 2008, abstract on the journal's editorial site, as SCE11 read it) | Meta-analysis of 82 studies of systems being developed, not packages bought [independent: no effect sizes in the abstract] |
| Watch whose interests outside parties serve | Salesmanship directed by the vendor or consultant at senior management's interests marginalised users' needs and secured the purchase (Howcroft & Light 2008, abstract, as SCE11 read it) | One small consultancy buying a CRM package [independent: one case] |
| Data and legacy systems ready for integration | Legacy systems, data quality and interoperability kept full integration "a distant goal" (Staudt et al. 2026, as SCE8 read it) | Control towers: a scoping review of 32 articles and interviews at three companies in Brazil [independent: mixed methods] |

One analyst line points the same way without measuring it: Gartner wrote in 2022 that service "contributes to implementation success and overall customer satisfaction" (Magic Quadrant for WMS, 1 June 2022, Evaluation Criteria, read by SCE6 in a reprint; vendors license Gartner's reprints) [analyst]. And one study reports buyers weighing implementation less than it might deserve: in Keil and Tiwana's conjoint study of MIS managers, as Olson, Johansson and de Carvalho report it, ease of implementation was not significant in their ratings of software packages (2012, p. 67, as SCE11 read it) [practice: Keil and Tiwana's article not opened, so the origin is not traced].

What the opened research does not give: a ranked list of factors for execution software; any study of a logistics provider bringing clients onto a shared system; any measure of how a factor changes a project's time or cost. Every implementation lesson a vendor or integrator states from its own projects would be vendor-reported, and none was opened.

### 3.1 Common claim C7: "Most warehouse or ERP system implementations fail or overrun"

**The claim as it circulates.** Most warehouse or ERP system implementations fail or overrun (course list, C7; SCE1 §11 marked it "not searched here").

**What the filed units opened.** No filed unit opened a source that states a failure rate or an overrun rate for warehouse or ERP implementations, so this unit can name no origin for any such figure. Two sources come nearest, and neither measures the claim:

- Gartner's survey of 1,120 respondents at manager level or above, involved in evaluating or selecting technology, in North America, Western Europe and Asia/Pacific, fielded in November and December 2021, found 56% reporting a high degree of regret over their largest technology purchase of the past two years, regret highest among those who had not yet started implementation, and high-regret purchases taking 7 to 10 months longer on average "to complete that purchase" (press release, 12 July 2022, as SCE12 read it; wording checked at the release by the fresh check) [analyst]. That is technology purchases in general, regret rather than failure, the time to complete the purchase rather than the implementation, and a press release's account of the survey.
- The one comparative case SCE10 opened, a record company's best-of-breed system, had taken about 36 months when the paper was written, which the authors judged comparable to a similarly sized single-vendor ERP implementation (Light, Holland, Kelly & Willis, ECIS 2000, full text, as SCE10 read it) [independent: one case, two interviewees]. It reports no plan the 36 months overran.

**What the evidence shows.** No source for the claim was opened by any filed unit, and this unit could not search. C7 is untested here: neither shown nor refuted. The search it needs is in the notes.

*Grades in this section:* independent (Light 2001 and Abendroth et al., as SCE6 read them; He and King 2008 and Howcroft and Light 2008, abstracts, as SCE11 read them; Staudt et al., as SCE8 read it; Light et al. 2000, as SCE10 read it); analyst (Gartner's 2022 WMS evaluation, reprint, as SCE6 read it; Gartner's press release of 12 July 2022, as SCE12 read it); practice (Keil and Tiwana as Olson et al. report them, as SCE11 read it); the transfer to execution software this unit's inference; C7 untested.

## 4. The implementer as a user

**Who the implementer is.** Three kinds of person do the work: the vendor's own services consultants, an outside integrator's consultants, and the customer's own staff. Halvern Systems (fictional) implements through its own services team and through partners [register]; at Tandric, Luis is the customer's own implementer, configuring the system for each new client [register]. No source opened describes the implementer's job; the lines below are working descriptions drawn from the phases of section 2 and from the cards the course already holds.

**What they do in the product.** They work in the parts of the product that daily users rarely see: the configuration screens where storage, picking, order and billing rules are set; the screens or files through which items, locations and addresses are loaded; the interface settings where a client's or carrier's message is mapped to the product's fields; the user and permission screens; and a test copy of the system, where there is one (working). SCE13 §2 placed this work in the **rule-setting** pattern: the person changes the rules other people's work runs on, at intervals, and sees the effect only afterwards in others' measures; Oskar, who sets Corvane's order rules, is that unit's carded case, and SCE13 named Luis as the same pattern at Tandric (SCE13 §2 [working]).

**How long they spend in it.** No source opened measures it, for any vendor's implementers or any customer's. Two points follow from the register and the phases, as this unit's inference. A one-time implementer, such as a partner's consultant at Corvane, spends weeks or months in the configuration screens and then leaves. A logistics provider's implementer, such as Luis, returns to the same screens with every new client, under a deadline of weeks [register], so the product's set-up path is his daily tool, and its speed is his measure.

**What they need from the product.** Each item below follows from the phase it serves and is a working line until a study of implementers supports it.

- **Settings for what would otherwise be code.** Every customisation is carried through every later upgrade (SCE6 §4's inference from Light 2001 and Abendroth et al. [independent]); a product that holds a rule in settings moves that cost out of the customer's future.
- **One client's or one site's configuration kept apart from another's**, listed, and changeable without touching the rest: Dario's question in a demonstration, "How is one client's configuration kept apart from another's" (SCE11 Tandric card 3 [working]). Whether a product lets one client's rules be set without touching another's is not in any source opened (SCE13 K6).
- **A configuration that can be copied.** At a provider, a new client's set-up starting from an existing client's (working).
- **A test of a rule on past data before it goes live, and a record of who changed what and when**: Oskar's requests on his card (SCE9 card 4 [working]), which apply to any rule setter.
- **Data loads that take the standard keys** (GTIN, GLN, SSCC; SCE10 §6) and say which rows were rejected and why (working).
- **Interface mapping a person can read**, for each message a client or carrier sends (X12 940 in, 945 out, as SCE10 read them), with the files received and rejected visible to the implementer (working).

*Grades in this section:* independent (Light 2001 and Abendroth et al., as SCE6 read them, through SCE6's inference); every other line working or register.

## 5. Partners and integrators, and why vendors rely on them

An **integrator** (systems integrator) is a firm that implements software for the customer, alongside or in place of the vendor's own services (SCE11 §3.6, working definition). A **partner**, in this course, is a firm with an agreement with the vendor to implement, resell or extend its product (working definition; no source opened defines the agreement).

**What the analysts' rules show.** Gartner's 2022 warehouse evaluation required, among its inclusion criteria, "direct or affiliate sales and implementation resources in three or more geographical regions" (wording checked at the reprint by the quality review, 28 Nov 2026) (Inclusion and Exclusion Criteria, read by SCE6 through a summary of the reprint) [analyst]: implementation capacity was a condition of being evaluated at all. Gartner's 2026 transport evaluation counts a customer as a single legal entity holding a contract directly with the vendor, and "Gartner does not count customers of reseller partners or service provider clients" (Magic Quadrant for TMS, 30 March 2026, read by SCE8 in a reprint posted by a listed vendor) [analyst]: some vendors sell through resellers, and those customers are outside the count.

**Why vendors rely on them.** No source opened gives a vendor's reasons or measures how much implementation work partners do. As this unit's inference from the inclusion rule and the phases of section 2: implementation is labour that rises with every customer signed, and a vendor that must show implementation resources in three regions can hire them or contract them; a partner adds people in a region without adding them to the vendor's payroll, and brings knowledge of the customer's other systems, such as its ERP.

**What a buyer is warned about.** In Howcroft and Light's case, salesmanship by a vendor or consultant aimed at senior management's interests marginalised users' needs (2008, abstract, as SCE11 read it) [independent: one case]; their practical implications note that external parties may have interests that differ from the organisation's (as SCE11 §3.6 read it) [independent: one case]. In one US state's procurement guidance, outside experts "may provide information to the ET but cannot score" (VITA 24.3.1, as SCE12 read it) [practice: US state guidance]. Alabama asks for profiles of the supplier's key personnel (§4, as SCE12 read it) [practice: one public buyer]: the named people are part of what is bought (SCE12 §9's inference).

**At the handover.** Whoever implements, the customer's staff run the system afterwards. At Tandric, any outside integrator's work hands over to Luis (SCE11 Tandric card 6 [working, from the register]); at Corvane, an outside partner would be proposed with a vendor's bid, and none is named (SCE11 Corvane card 6 [working]).

*Grades in this section:* analyst (Gartner's 2022 WMS and 2026 TMS evaluations, reprints, as SCE6 and SCE8 read them); independent (Howcroft and Light 2008, as SCE11 read it); practice (VITA 24.3.1 and the Alabama RFP, as SCE12 read them); the definitions and the reasons working or this unit's inference.

## 6. The customer's administrator after go-live

The **system administrator** keeps the system running for the people who use it: users and permissions, configuration changes, interfaces, upgrades, and the first answer when something breaks (working definition). At Tandric that is Dario [register], who administers the client portal and the configuration Luis builds (SCE10 deliverable B rows 10 and 14 [working]). Mississippi's train-the-trainer for three to five administrators (as SCE12 read it) [practice] shows that at least one buyer expected its own administrators, once trained, to offer training to the system's external users, such as distributors (Mississippi, Section V, User Training and Documentation; this unit's reading).

The work comes in four kinds.

**Changes.** Rules change after go-live: a season, a new carrier, a new label. Each change is configuration (section 2.2), made by someone other than the person who built it, usually without the implementer's test set (working). The administrator needs what the implementer needed (section 4): a test on past data, a record of who changed what, one site's or client's rules kept apart.

**New sites.** A second building is a second implementation of design, configuration, data and training (this unit's inference). Bartholdi and Hackman list a "Multi-DC view" among advanced warehouse features (as SCE6's capability line W27 cites them) [practice]; the register gives no case operation a second site.

**New clients.** At a logistics provider, each new client is the work of section 2 done again inside the running system (section 1). Gartner's 2022 evaluation lists "Third-party logistics (3PL) billing" among warehouse capabilities (as SCE6 read it, reprint) [analyst]; every new client's billable activities are set up before its first invoice (working).

**Upgrades.** Who applies a new version, and who chooses when, depends on how the system is run (SCE6 §3):

- **Shared cloud subscription.** The customer controls neither the servers nor the application's capabilities (NIST SP 800-145, as SCE6 read it) [independent], so the provider applies a new version to everyone on the service and decides when (SCE6 §§3 and 10, that unit's inference); Gartner wrote in 2022 that some vendors' architecture "allows continuous upgrades" (reprint, as SCE6 read it) [analyst]. Since customisation in SaaS has moved to interfaces and integrations (Abendroth et al., as SCE6 read it) [independent], what the administrator tests at each release is the configuration and the interfaces (SCE6 §10's inference).
- **Dedicated hosting.** NIST's private cloud is infrastructure for one organisation's exclusive use, run by the organisation, a third party or both (as SCE6 read it) [independent]; so whoever runs it applies the new version, and the instance can run a version of its own (SCE6's inference and this unit's); whether a provider lets a hosted customer stay on an older version is a contract question, unsourced. What the administrator tests is the configuration, the interfaces and any customisation the instance carries (this unit's inference).
- **The customer's own servers.** The customer, or a partner it pays, installs each upgrade (SCE6 §3 [working]) and chooses when (this unit's inference); the configuration, the interfaces and each customisation are tested and carried again (this unit's inference from Light 2001 [independent: abstract only]). Corvane runs its warehouse system on its own servers near the end of its vendor's support [register].

```viz
{"kind": "matrix", "title": "Upgrades by deployment: who acts (SCE6 section 3)", "cols": ["Applies the new version", "Chooses when", "Customer tests"], "rows": [{"label": "Shared cloud subscription", "tone": 3, "cells": ["provider", "provider", "configuration, interfaces"]}, {"label": "Dedicated hosting", "tone": 2, "cells": ["whoever runs it", "contract question", "configuration, interfaces, customisations"]}, {"label": "Customer's own servers", "tone": 4, "cells": ["customer or a partner", "customer", "configuration, interfaces, customisations"]}], "legend": [{"mark": "provider", "means": "SCE6's inference from NIST SP 800-145 (SaaS: the customer controls neither servers nor capabilities)"}, {"mark": "contract question", "means": "unsourced: whether a hosted customer may stay on an older version"}, {"mark": "configuration, interfaces", "means": "SCE6 section 10's inference from Abendroth et al. 2024 (customisation moved to interfaces)"}], "caption": "Section 6 of this unit: who applies an upgrade, who chooses its timing and what the customer tests, under each deployment, as SCE6 section 3 and section 10 read NIST SP 800-145 (2011), Gartner's 2022 WMS evaluation (reprint), Abendroth et al. (2024) and Light (2001, abstract). Every cell is SCE6's inference, this unit's inference or a working line; no source opened measures upgrade effort under any deployment."}
```

**Common claim C8 (flag F59).** SCE6 §10 found no source saying upgrades end in the cloud, and no independent source measuring upgrade effort or cost in the cloud against the customer's own servers. With search off this unit opened none either; C8 stays "no independent source found", and the search goes to the notes. One buyer asks for it before buying: Washington State's RFI asks for the product's roadmap "for enhancements, upgrades, and end of life/support" (7 February 2024, as SCE12 read it) [practice: one public buyer]. In the one best-of-breed case, some managers were concerned that with a single ERP vendor they "may be left waiting for the next upgrade" (Light et al. 2000, as SCE10 read it) [independent: one case, two interviewees].

*Grades in this section:* independent (NIST SP 800-145, Abendroth et al. and Light 2001, as SCE6 read them; Light et al. 2000, as SCE10 read it); analyst (Gartner's 2022 WMS evaluation, reprint, as SCE6 read it); practice (Bartholdi and Hackman, as SCE6 read them; the Mississippi and Washington documents, as SCE12 read them); the administrator's work working; the upgrade cells SCE6's inference.

## 7. Why the effort to implement feeds price, risk and references

**Price.** The public buyers price the implementation in the contract. Pinellas asks for a fixed price broken out by component, each marked one-time or annual, will not consider time-and-materials pricing, and ties payments to milestones from kick-off to final acceptance; Alabama asks for itemised fixed prices and a firm fixed cost (as SCE12 §9 read them) [practice: one public buyer each]. Pinellas weights implementation services at 20% of its score, as much as the technology, and pricing with the five-year total cost at 10% (§2.4.B, as SCE12 read it) [practice]. No filed unit opened a price for implementing any execution system: no public figure. What the effort costs grows with what the design customises: heavy technical modification increases cost in implementation and in maintenance (Abendroth et al., as SCE6 read it) [independent; ERP].

**Risk.** A fixed price moves the risk of an overrun to the supplier, and milestone payments hold money back until acceptance (this unit's reading of the Pinellas and Alabama terms). Gartner's regret survey found high-regret technology purchases taking 7 to 10 months longer on average to complete the purchase (section 3.1) [analyst]; that delay is in the buying decision, and the release gives no measure of implementation overruns. Which terms protect a buyer, and whether they are enforceable where it operates, are questions for its legal counsel (SCE12 §9).

**References.** A buyer reads a vendor's past implementations through its references. Pinellas asks for at least five clients of equal or greater size and complexity, each with the project's scope, dates, contract length and unanticipated delays (Section C.5); Alabama asks for five reference projects, each with a contact and a summary of the software and system configuration (§4) (as SCE12 §7 read them) [practice: one public buyer each]. Alabama scores experience with similar projects at 20% of its five criteria (§6.0, as SCE12 §4 read it) [practice]. Suppliers, in one interview study of four companies, use references to "concretize and demonstrate complex solutions" and to "provide indirect evidence of their experience" (Jalkala & Salminen 2009, abstract, as SCE12 read it) [practice: conference paper, supplier-side interviews]. As this unit's inference: a customer becomes a reference only once it is live, so a long implementation delays the vendor's next reference, and a slipped one may lose it.

**What SCE16 takes.** The effort lines of deliverable D: one line per phase, whose time it is, and "no public figure" for every price.

*Grades in this section:* independent (Abendroth et al., as SCE6 read it); analyst (Gartner's press release of 12 July 2022, as SCE12 read it); practice (the Pinellas and Alabama documents and Jalkala and Salminen, as SCE12 read them); the reading of risk and the reference delay this unit's inference.

## 8. What vendors say about shortening implementation

The brief asks what vendors currently say about shortening implementation, graded vendor-reported. No filed unit opened a real vendor's page, release or documentation on implementation time, and this unit could not search, so no vendor statement is given here, and the gap goes to the notes. Claims about AI features that shorten implementation are out of scope for this course and would not be treated if found.

The case register shows the claim's forms in fictional vendors: Kestrow (fictional) says of itself "Live in weeks", Varnby Software (fictional) "No integration to build" [register]. Each is evidence of what a fictional vendor claims and of nothing about any real vendor. A vendor's description of itself is evidence of what it claims, never of what its implementations take; set against the phases of section 2, a claim to shorten implementation is a claim about which phase is shortened (design, configuration, integration, data, testing or training) and for which kind of operation, and a reader asks for both (this unit's inference).

*Grades in this section:* no claim made; the register lines case facts.

## On a site visit

This unit is not about one operation, so the questions are for colleagues in services and product, and for the customer's implementer and administrator where you can meet them.

- **For our last few implementations, how long did each phase take, against the plan, and who did the work: our services team, a partner, or the customer?** (Sections 1, 5.)
- **What did the design decide to customise, and who carries each customisation through the next upgrade?** (Sections 2.1, 6.)
- **Which interfaces took longest, and in which message standards did the customer's partners send their data?** (Section 2.3.)
- **What data was loaded, from where, and what share of it was rejected or corrected after go-live?** (Section 2.4; no source opened gives such a share.)
- **What was tested end to end before go-live, and what did the first real week find that testing missed?** (Sections 2.5, 2.8.)
- **Ask the implementer:** which screens do you spend most time in, what do you do outside the product (spreadsheets, scripts, files), and what would you copy from one customer or client to the next? (Section 4.)
- **Ask the administrator:** what changed in the configuration since go-live, who changed it, how was it tested, and what did the last upgrade break? (Section 6.)
- **Which customers are references, and how long after go-live did each become one?** (Section 7.)

## Self-check

1. **Name the eight phases and the item one public buyer asked for at three of them.**
   Design, configuration, integration, data loading, testing, training, go-live, close support. Mississippi asked for a system design document, a data migration plan, a user acceptance testing plan and train-the-trainer for three to five administrators; Alabama set a 14-month completion window; Pinellas tied payment to milestones up to final acceptance (section 1).
2. **Why does the line between configuration and customisation matter after go-live?**
   Every customisation is carried through each later upgrade; Light's two ERP cases found its viability needs careful consideration for its impact on future maintenance, and Abendroth et al.'s review found heavy modification raises implementation and maintenance cost (sections 2.1, 6).
3. **What do the critical success factors opened here rest on, and how far do they travel?**
   ERP and packaged-software research: two cases (Light), a review of 26 papers (Abendroth et al.), a meta-analysis of 82 development studies (He and King), one case (Howcroft and Light), three control-tower companies (Staudt et al.). Applying them to execution software is this unit's inference (section 3).
4. **What is the course's verdict on C7, and why?**
   Untested here: no filed unit opened a source giving a failure or overrun rate, and this unit could not search. Gartner's regret survey (high-regret purchases 7 to 10 months longer to complete the purchase) concerns technology purchases in general, regret rather than failure, and the purchase rather than the implementation (section 3.1).
5. **Why does a logistics provider's implementer use the product differently from a partner's consultant at a retailer?**
   The provider brings a new client live within weeks of each signature, so the same person returns to the set-up screens with every client; a partner's consultant implements once and leaves (sections 1, 4).
6. **What does Gartner's 2022 warehouse evaluation show about implementation capacity?**
   Its inclusion criteria required sales and implementation resources in three or more regions, so implementation capacity was a condition of being evaluated (section 5).
7. **Under a shared cloud subscription, who applies an upgrade and what does the customer test?**
   The provider, since the customer controls neither the servers nor the application's capabilities (NIST); the customer tests its configuration and interfaces, where customisation has moved (SCE6's inference from Abendroth et al.) (section 6).
8. **How does effort to implement show in price, risk and references in the public documents?**
   Price: fixed prices by component, no time-and-materials, milestones to final acceptance, implementation services weighted 20% (Pinellas); risk: the fixed price and milestones move overrun risk to the supplier (this unit's reading); references: Pinellas asks each reference's unanticipated delays, Alabama scores experience with similar projects at 20% (section 7).

## Deliverable

Six parts: A, the implementation timeline built for Tandric Logistics (fictional) bringing a new client live; B, role cards for Luis and Dario in SCE13's eleven-field form; C, one new standing conflict in SCE13's conflict matrix form; D, the effort lines SCE16 prices; E, the templates; F, glossary lines. Every line ends with its source in brackets: a section of this course with its grade, "register" for a case fact, or "working" for a working description. "As SCE10 read it" means the source was opened by that unit. SCE16 takes A and D; SCE15, SCE18 and DD-SCE1 take B and C.

### A. Implementation timeline: Tandric Logistics (fictional) brings a new client live

Tandric Logistics (fictional) runs one warehouse shared by nine clients, seven storing pallets and cases and two online sellers needing single-item picking, and a freight desk that arranges full and part loads with outside carriers and owns no trucks; it is paid by activity for warehousing (per pallet in, per pick, per pallet stored per week) and at a margin for freight; contracts run two to three years and a new client is expected live within weeks of signature; its systems are a warehouse system shared by all clients, a transport system for the freight desk and a client portal; a new client's go-live slipped [register]. Its people here: Karin, commercial director; Anke, site manager; Luis, onboarding lead; Dario, system administrator; Priya, freight desk; Olu, client services [register].

**The new client in this timeline** (this unit's assumptions, listed in the notes): a tenth client that stores pallets and cases, as seven of the nine do; it sends its orders as files, and it also buys freight through the freight desk. Its name, its region and the number of weeks to go-live are not given: the register gives none. The register names no vendor for Tandric's systems, and none is named here. The register does not say whether Tandric has a test copy of its systems; rows 6 and 10 assume one and say so.

| # | Phase | Who | What they do in the product | What goes wrong |
|---|---|---|---|---|
| 1 | Handover from the sale | Karin signs [register]; Luis receives [working] | Luis reads the contract's rules, reports, activity rates and go-live date; nothing is set yet [working] | Rules promised in the contract that the shared site does not run; a go-live date set before Luis has seen the client's data [working; the slipped go-live register] |
| 2 | Design | Luis, with the client, Anke and Olu; Priya for freight [register for the roles; working] | Decides the client's storage and picking rules, its labels, its billable activities and rates, its reports and its freight lanes; writes them down for configuration [working]; a design document is what one buyer asked for at this phase (Mississippi, as SCE12 read it [practice]) | A rule that needs code, which every later upgrade carries (Light 2001, abstract; Abendroth et al. 2024, as SCE6 read them [independent; ERP]); each client wants its own rules and reports [register] |
| 3 | Configuration | Luis; Priya in the transport system; Olu for reports [register; working] | Sets up the client as a depositor (the owner of the goods held; X12 940's term, as SCE10 read it) in the warehouse system, with its order and picking rules and each billable activity at its rate (3PL billing, Gartner 2022 [analyst]); Priya sets the client's freight prices against carriers' rates in the transport system (this unit's working placement, from SCE8 deliverable B row 3, where a provider holds the client's price and the carrier's rate on every load [working]); Olu defines the client's reports and portal views [working] | A billable activity not set up is not recorded, and the client's invoice is disputed [register for disputed invoices; working for the cause]; a change for this client reaches another client's work (SCE11 Tandric card 3 [working]) |
| 4 | Integration | Luis, with the client's IT; Dario [register for Luis and Dario; working] | Maps the client's order file to the system: an X12 940 in and a 945 back, or another form (X12, as SCE10 read them [independent, for the standard]); sets the client's portal access; checks that carriers' status reaches the record for this client's loads [working] | The client's orders arrive in a form the system does not take and are keyed by hand (SCE10 deliverable B row 10 [register, working]); the client asks about a load before Tandric knows (SCE10 row 14 [register]) |
| 5 | Data loading | Luis; the client supplies the data [working] | Loads the client's item master (identifiers such as GTINs, pack, dimensions), units of measure, ship-to addresses and, if stock moves in from another warehouse, its opening stock (SCE2 §7, B&H [practice]; GS1 reference card and UN/CEFACT Rec. 20, as SCE10 read them [independent]); sets the SSCC label format (GS1 label guideline, as SCE6 read it [independent]) [working for the steps] | A unit of measure read as a case, or a case as a unit; an item the warehouse cannot find by its number (SCE10 §6, that unit's inference); label printer set-up, for which no source was opened (SCE6 §5) |
| 6 | Testing | Luis, Anke's team, Olu, Priya; Dario for the other clients [working] | Runs sample orders in a test copy, if one exists (assumption), from order file to 945, through the activity record to a test invoice and a test report; runs a freight load from tender to the client's freight price; Dario checks the other nine clients' work is untouched [working]; a user acceptance testing plan is what one buyer asked for (Mississippi, as SCE12 read it [practice]) | A test that stops at the shipment and never reaches the invoice, so disputes appear only after go-live [working, from the register's disputed invoices] |
| 7 | Training | Anke's team on the floor (no one named in the register); Olu, Priya; the client's users on the portal [working] | Floor staff learn the client's picking and labelling rules on their devices; Olu and Priya learn its reports and rates; the client's users learn the portal [working]; learning occurs in order picking (Grosse & Glock 2013, abstract, as SCE5 read it [independent: one site]) | The people trained are not the ones on shift at go-live [working]; no source opened gives a training time for warehouse roles (SCE5 §2) |
| 8 | Go-live | Anke runs the site; Luis on hand; Karin holds the contract date [register for roles; working] | The first receipts and the first order files are processed live; the first freight loads are tendered [working] | A new client's go-live slipped [register]; the register gives no cause |
| 9 | Close support | Luis, Olu and Dario; then Dario alone [working] | Watches rejected order files, short picks and unrecorded activity; checks the first invoice against the contract's rates and the first report against what the client asked; passes the client's configuration to Dario as live [working] | The first invoice disputed because activity was not recorded [register]; reports for the new client built by hand (SCE8 card 5 [working]), since each client wants its own reports [register] |
| 10 | After close support | Dario; Olu; Luis for the next client [register; working] | Dario keeps the client's configuration and interfaces through changes and upgrades, testing this client's rules with the others' at each release, in a test copy if one exists [working] | An upgrade or a change for another client that breaks this one's rules (SCE11 Tandric card 3 [working]) |

Below the table: ten rows; the register's known troubles appear in rows 1 and 8 (the slipped go-live), row 2 (each client's own rules and reports) and rows 3, 6 and 9 (the disputed invoices); the rest are this unit's or an earlier unit's working readings. No row gives a duration: the register says only "within weeks of signature".

```viz
{"kind": "matrix", "title": "Who works in each phase: Tandric's new client (fictional)", "cols": ["Design", "Configure", "Integrate", "Load data", "Test", "Train", "Go-live", "Close support"], "rows": [{"label": "Luis, onboarding lead", "tone": 3, "cells": ["leads", "leads", "leads", "leads", "leads", null, "on hand", "leads"]}, {"label": "Dario, system administrator", "tone": 2, "cells": [null, null, "takes part", null, "takes part", null, null, "takes over"]}, {"label": "Anke and the site team", "tone": 4, "cells": ["takes part", null, null, null, "takes part", "takes part", "leads", null]}, {"label": "Olu, client services", "tone": 5, "cells": ["takes part", "takes part", null, null, "takes part", "takes part", null, "takes part"]}, {"label": "Priya, freight desk", "tone": 6, "cells": ["takes part", "takes part", null, null, "takes part", "takes part", null, null]}, {"label": "The client", "tone": 1, "cells": ["takes part", null, "takes part", "supplies", null, "takes part", null, null]}], "legend": [{"mark": "leads", "means": "does most of the phase's work in the product"}, {"mark": "takes part", "means": "works in the phase, or is trained"}, {"mark": "takes over", "means": "receives the live configuration"}, {"mark": "supplies", "means": "sends the data Luis loads"}, {"mark": "on hand", "means": "present to answer problems, not running the phase"}], "caption": "Deliverable A of this unit: who works in each phase of Tandric Logistics' (fictional) new-client timeline, drawn from the table's Who column. The people are the case register's; their placement in each phase is this unit's working description, and no source describes who does what in a logistics provider's onboarding."}
```

### B. Two role cards: Tandric Logistics (fictional)

The form is SCE13's eleven fields (SCE13 deliverable A): SCE5's nine fields with field 10, working pattern, and field 11, standing conflicts. SCE13 numbered its cards 1 to 13; these are cards 14 and 15.

**Card 14 · Luis, onboarding lead (implementer), Tandric Logistics (fictional)**

| # | Field | Content |
|---|---|---|
| 1 | Who | Luis; onboarding lead, configures the system for each new client [register]; at Tandric the implementer is a permanent role (section 1, this unit's reading); any outside integrator's work hands over to him (SCE11 Tandric card 6 [working]); card set by SCE14 |
| 2 | Measured on | New clients live by the date in the contract; first invoices to a new client undisputed; client rules set without custom work [working, from the register's expectation of weeks, its slipped go-live and its disputed invoices] |
| 3 | Conditions | Desk, with time on the floor at testing and go-live; work arrives with each contract Karin signs, under a deadline of weeks [register]; each client wants its own rules and reports [register] |
| 4 | Device | Desktop: the warehouse system's configuration, data-load and interface screens; the transport system for freight clients; the client portal; a test copy if one exists (not in the register) [working] |
| 5 | Top tasks | Turn the contract's rules into a design; set the client up as a depositor with its rules, labels and billable activities, and map its order file; load its items, units and addresses; test to a sample invoice; support the first weeks (deliverable A rows 1 to 9 [working]) |
| 6 | What goes wrong | A go-live slipped [register]; orders in a form the system does not take, keyed by hand (SCE10 deliverable B row 10 [register, working]); a billable activity missed, so the invoice is disputed [register; working for the cause]; a rule that needs code (section 2.1) |
| 7 | What they do about it | Keys orders by hand until the file is mapped (SCE10 row 10 [working]); asks Karin to move the date [working]; asks Olu to build the client's report by hand (SCE8 card 5 [working]) |
| 8 | What they would ask of the software | A new client's set-up copied from an existing client's; each client's configuration listed and kept apart; a test on the client's sample orders through to the invoice; billable activities checked against the contract's rate lines; order files mapped in settings, not code (section 4 [working]) |
| 9 | Hands to and depends on | Depends on Karin's contract terms, the client's data and files, and Dario's systems [register; working]; hands the live client to Anke's site, its reports to Olu, its freight prices to Priya and its configuration to Dario [register; working] |
| 10 | Working pattern | Rules in configuration (main), as SCE13 §2 placed him; exceptions at a desk during close support (second) [working] |
| 11 | Standing conflicts | K10; stands between the two sides of K6 (SCE13: Anke against Karin), not a side of it |

**Card 15 · Dario, system administrator, Tandric Logistics (fictional)**

| # | Field | Content |
|---|---|---|
| 1 | Who | Dario; system administrator [register]; administers the client portal and the configuration Luis builds (SCE10 deliverable B rows 10 and 14 [working]); also holds SCE11's buyer card 3 as the IT voice in a purchase; card set by SCE14 |
| 2 | Measured on | The shared warehouse system, the transport system and the portal up for all clients; changes and upgrades made with no client's rules broken; new clients configured without custom work [working, from SCE11 Tandric card 3 fields 2 and 4] |
| 3 | Conditions | Desk; one system shared by nine clients, so a change for one is made in the system all use [register; working]; how Tandric's systems are deployed (cloud, hosted, own servers) is not in the register |
| 4 | Device | Desktop: the administration screens of the warehouse system, the transport system and the portal [register for the systems; working] |
| 5 | Top tasks | Users and permissions for staff and for clients' portal users; take Luis's configuration live; keep the client order files and carriers' status feed running; test each client's rules at each upgrade; answer faults (section 6; deliverable A row 10 [working]) |
| 6 | What goes wrong | A change for one client that breaks another's (SCE11 card 3 [working]); order files rejected or keyed by hand (SCE10 row 10); a client asking about a load before Tandric knows, when the status feed fails (SCE10 row 14 [register]) |
| 7 | What they do about it | Holds a change until it is tested; reverses it if a client's work breaks; raises the fault with the vendor's support [working] |
| 8 | What they would ask of the software | Each client's configuration kept apart, with a record of who changed what and when; a test copy holding every client's rules to run before a change or an upgrade; release notes that say which settings an upgrade changes; a view of files received and rejected per client (sections 4 and 6 [working]) |
| 9 | Hands to and depends on | Depends on the vendor's releases and support, and on Luis's configuration [working]; hands working systems to Luis, Olu, Priya and Anke's site, and portal access to the clients [register; working] |
| 10 | Working pattern | Exceptions at a desk (main: faults, rejected files); rules in configuration (second: permissions, changes) [working] |
| 11 | Standing conflicts | K10 |

### C. New standing conflict: K10, in SCE13's conflict matrix form

SCE13 deliverable C holds K1 to K9. This unit adds one row, with both sides' measures written on cards 14 and 15. SCE13's K6 (Anke against Karin) is unchanged; Anke and Karin still hold only SCE11 buyer cards, and their role cards remain open (flag F158).

| Code | Side A | Side B | The conflict | A measured on | B measured on | Where it shows in the case | How products commonly settle it |
|---|---|---|---|---|---|---|---|
| K10 | Luis, onboarding lead | Dario, system administrator | Onboarding speed against the shared system's stability: each new client's rules are set fast in a system every client uses | New clients live by the contract date; first invoices undisputed (card 14) | Systems up for all clients; no client's rules broken by a change (card 15) | A go-live slipped; each client wants its own rules [register] | Configurability (SCE6 W29: Bartholdi & Hackman [practice]); one client's rules set without touching another's: no source (SCE13 K6) [working]; a test copy before a change [working] |

### D. Effort lines for SCE16: Tandric's new client (fictional)

One line per phase of deliverable A: whose time it is and what a price would need. No filed unit opened a price for any implementation, so every price cell is "no public figure".

| Phase | Effort line | Whose time (case) | Public figure |
|---|---|---|---|
| Design | Turning the contract into the client's rules, reports and rates | Luis, Anke, Olu, Priya [register; working] | No public figure |
| Configuration | Setting up the client, its rules and its billable activities; freight prices | Luis, Priya, Olu [register; working] | No public figure |
| Integration | Mapping the client's order and confirmation files; portal access | Luis, Dario, the client's IT [working] | No public figure |
| Data loading | Items, units, addresses, opening stock, label format | Luis; the client [working] | No public figure |
| Testing | Sample orders to invoice and report; other clients checked | Luis, Anke's team, Olu, Priya, Dario [working] | No public figure |
| Training | Floor staff, client services, freight desk, the client's portal users | Anke's team, Olu, Priya, the client [working] | No public figure |
| Go-live and close support | The first weeks watched and corrected | Luis, Olu, Dario [working] | No public figure |
| Customisation, where the design needs one | Code written, then carried through each upgrade (section 2.1) | The vendor or a partner, priced by them (B&H §4.6.1, as SCE6 read it [practice]) | No public figure |
| The software for one more client | Whether adding a client changes the subscription (SCE11 Tandric card 4 [working]) | Not effort; a licence line | No public figure |

### E. Templates

**The implementation timeline.** Copy one row per phase; add rows where the operation has a phase of its own. Every cell ends with its source in brackets.

| # | Phase | Who | What they do in the product | What goes wrong |
|---|---|---|---|---|
| 1 | Handover from the sale | ______ (who signed; who receives the contract and plan) | ______ (what the contract fixes: scope, rules, date, price form) | ______ (promises the operation or product cannot keep; a date set before the data was seen) |
| 2 | Design | ______ (implementer; the operation's people who decide each flow) | ______ (the rules decided; the design document; what is configured and what customised) | ______ (rules that need code; the old system's habits copied) |
| 3 | Configuration | ______ (who sets each part: warehouse, transport, order, portal) | ______ (the screens used; the rules, labels, billing and reports set) | ______ (a rule that changes another flow, site or client) |
| 4 | Integration | ______ (implementer; the other systems' owners) | ______ (each interface: partner, message or file, standard, direction) | ______ (messages not taken; facts keyed by hand; status that arrives late) |
| 5 | Data loading | ______ (who supplies and who loads) | ______ (items, units, locations, addresses, carriers, opening stock; the keys used) | ______ (unit and pack errors; missing dimensions; rejected rows) |
| 6 | Testing | ______ (who tests; who signs acceptance) | ______ (cases run end to end; where the test stops; a test copy or not) | ______ (what the test did not reach) |
| 7 | Training | ______ (each group trained; who trains them; train-the-trainer or not) | ______ (devices and screens each group learns) | ______ (people on shift at go-live who were not trained; peak or agency staff) |
| 8 | Go-live | ______ (who decides the date; who runs the first shift) | ______ (the first live transactions) | ______ (slips, and their recorded causes; go-live against the operation's peak) |
| 9 | Close support | ______ (who stays, for how long, with what exit test) | ______ (what is watched: rejected files, shorts, invoices, reports) | ______ (what the first weeks expose) |
| 10 | After close support | ______ (the administrator; the vendor's support) | ______ (changes, new sites or clients, upgrades) | ______ (what an upgrade or change breaks) |

**The role card.** SCE13's eleven-field template (SCE13 deliverable D) applies unchanged. For an implementer or an administrator, fill these fields with particular care:

| # | Field | Fill in |
|---|---|---|
| 1 | Who | ______ (vendor's consultant, partner's consultant or customer's own staff; one-time or recurring; who hands over to whom) |
| 2 | Measured on | ______ (go-live against the plan; acceptance; first invoices or orders clean; for an administrator, systems up and changes without breakage; whose definition) |
| 4 | Device | ______ (the configuration, data-load, interface and administration screens; a test copy or not) |
| 5 | Top tasks | ______ (by phase, for an implementer; by kind of change, for an administrator) |
| 8 | What they would ask of the software | ______ (settings in place of code; separation of sites or clients; tests on past data; change records; readable interface mapping; mark working until implementers confirm) |
| 10 | Working pattern | ______ (rules in configuration, exceptions at a desk, or both; what starts their next piece of work) |
| 11 | Standing conflicts | ______ (the codes of the conflict matrix; at a provider, check K6 and K10) |

**Effort lines.** One line per phase, plus customisation and licence lines.

| Phase | Effort line | Whose time | Public figure |
|---|---|---|---|
| ______ (phase) | ______ (the work, in one line) | ______ (vendor, partner or customer; by role) | ______ (a published figure with its source and date; otherwise "no public figure") |

### F. Glossary lines

| Term | Definition | Source |
|---|---|---|
| Implementation | The work that takes a system from signed contract to daily use | This unit, section 1 [working] |
| Go-live | The day the operation starts working in the new system | This unit, section 1 [working] |
| Close support | The period after go-live when the implementers stay to fix what the first real work exposes | This unit, section 1 [working] |
| Design document | The written record of the rules the configuration follows | Mississippi, Attachment A to RFP 4459, as SCE12 read it [practice]; definition working |
| User acceptance testing | The buyer's own test that the system does what was agreed | Mississippi, as SCE12 read it [practice]; definition working |
| Data migration | Moving the operation's data from the old system or files into the new one | Mississippi, as SCE12 read it [practice]; definition working |
| Train-the-trainer | Training a few people, such as administrators, who then train the users | Mississippi, as SCE12 read it [practice]; definition working |
| Critical success factor | A condition research associates with a project's success | This unit, section 3 [working] |
| Implementer | The person who designs, configures, integrates, loads and tests a system for an operation | This unit, section 4 [working] |
| Partner | A firm with an agreement with a vendor to implement, resell or extend its product | This unit, section 5 [working] |
| Systems integrator | A firm that implements software for the customer, beside or instead of the vendor's services | SCE11 §3.6 [working] |
| Reseller | A firm that sells a vendor's product to customers; Gartner's 2026 TMS evaluation does not count its customers | Gartner 2026 TMS, as SCE8 read it [analyst]; definition working |
| System administrator | The person who keeps a system running after go-live: users, changes, interfaces, upgrades | This unit, section 6 [working]; register (Dario) |
| Depositor | The owner of goods held in a warehouse, who tells the warehouse to ship | X12 940, as SCE10 read it [independent, for the standard]; definition working |
| Test copy | A separate instance of the system where changes are tried before they reach the live one | This unit, sections 4 and 6 [working] |
| Milestone payment | Payment tied to a completed stage of the work, up to final acceptance | Pinellas RFP 24-01, as SCE12 read it [practice]; definition working |

## Sources

No reference was opened by the writer (search off). Each entry below was opened by the filed unit named in brackets, on the date that unit gives, and was read as stated there; the source log (sources.md) gives what each carries here.

- Abendroth, A., Bender, B. & Gronau, N. (2024). The Evolution of Original ERP Customization: A Systematic Literature Review of Technical Possibilities. In *Proceedings of the 26th International Conference on Enterprise Information Systems (ICEIS 2024)*, vol. 1, 17–27. https://doi.org/10.5220/0012305500003690 (full text, read at https://scitepress.org/Papers/2024/123055/123055.pdf; opened by SCE6, 24 Nov 2026)
- Alabama Alcoholic Beverage Control Board. "Request for Proposal: Warehouse Automation with Software Integration". 17 July 2024. https://alabcboard.gov/sites/default/files/2024-07/ABC%20RFP%20final%20July%2017%202024.pdf (opened by SCE12, 28 Nov 2026)
- Bartholdi, J. J., III & Eisenstein, D. D. *Bucket Brigades: A Self-Balancing Order-Picking System for a Warehouse*. 1 August 1996. https://www2.isye.gatech.edu/~jjb/bucket-brigades/papers/bbwh.pdf (opened by SCE5, 24 Nov 2026)
- Bartholdi, J. J., III & Hackman, S. T. *Warehouse & Distribution Science*, release 0.98, revised 28 August 2017. Chapter 4. https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf (opened by SCE2 and SCE6, 24 Nov 2026; §4.6.1 read by SCE6 through a summary)
- City of Birmingham, Alabama. "RFP Section 4: Requirements Matrix". 2024 (the page shows no title or date; year from the address). https://birminghamal.gov/wp-content/uploads/2024/08/RFP-Section-4.pdf (truncated copy; opened by SCE12, 28 Nov 2026)
- Gartner. "Gartner Survey Finds That Majority of Technology Purchases Come with High Degree of Regret". Press release, 12 July 2022. https://www.gartner.com/en/newsroom/press-releases/2022-07-12-gartner-finds-that-majority-of-technology-purchases-come-with-high-degree-of-regret (opened by SCE12, 28 Nov 2026)
- Gartner. "Magic Quadrant for Transportation Management Systems". B. Johns, O. Sanchez Duran, M. Jain. 30 March 2026, ID G00832918. Read by SCE8 in a reprint posted by a listed vendor, 27 Nov 2026; vendors license Gartner's reprints. https://lp.shipsy.ai/hubfs/Shipsy%20Content%20Library/Gartner/Gartner%20MQ%20TMS%202026.pdf
- Gartner. "Magic Quadrant for Warehouse Management Systems". S. Tunstall, D. Klappich, R. Narang. 1 June 2022, ID G00755323. Read by SCE6 in a reprint, 24 Nov 2026 (inclusion criteria through a summary); vendors license Gartner's reprints. https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a?v=d2e94df6
- Gartner Peer Insights. "Distributed Order Management Systems (Transitioning to Distributed Order Management) Reviews and Ratings". Mandatory features updated July 2025. https://www.gartner.com/reviews/market/distributed-order-management-systems (opened by SCE9, 27 Nov 2026)
- Grosse, E. H. & Glock, C. H. (2013). An experimental investigation of learning effects in order picking systems. *Journal of Manufacturing Technology Management* 24(6), 850–872. https://doi.org/10.1108/JMTM-03-2012-0036 (abstract; opened by SCE5, 24 Nov 2026)
- GS1. *GS1 Identification Keys at Your Finger Tips* (reference card). Undated. https://www.gs1.org/sites/default/files/docs/idkeys/gs1_id_keys_reference_card.pdf.pdf (opened by SCE10, 28 Nov 2026)
- GS1. *GS1 Logistic Label Guideline*, release 1.3, ratified July 2019. https://ref.gs1.org/guidelines/logistic-label (opened by SCE6, 24 Nov 2026)
- He, J. & King, W. R. (2008). The Role of User Participation in Information Systems Development: Implications from a Meta-Analysis. *Journal of Management Information Systems* 25(1), 301–331. https://jmis-web.org/articles/493 (abstract on the journal's editorial site; DOI not confirmed at the publisher; opened by SCE11, 28 Nov 2026)
- Hohpe, G. & Woolf, B. (2003). *Enterprise Integration Patterns*. Addison-Wesley, ch. 2, "Integration Styles"; introduction by Woolf read at https://www.enterpriseintegrationpatterns.com/IntegrationStylesIntro.html (opened by SCE10, 28 Nov 2026)
- Howcroft, D. & Light, B. (2008). IT consultants, salesmanship and the challenges of packaged software selection in SMEs. *Journal of Enterprise Information Management* 21(6), 597–615. https://doi.org/10.1108/17410390810911203 (abstract; opened by SCE11, 28 Nov 2026)
- Jalkala, A. & Salminen, R. T. (2009). The Practices and Functions of Customer Reference Marketing – Leveraging Customer References as Marketing Assets. IMP Group conference, Marseille. https://impgroup.org/?p=4961 (abstract; opened by SCE12, 28 Nov 2026)
- Light, B. (2001). The maintenance implications of the customization of ERP software. *Journal of Software Maintenance and Evolution: Research and Practice* 13(6), 415–429. https://doi.org/10.1002/smr.240 (abstract, read at https://salford-repository.worktribe.com/output/1471899/the-maintenance-implications-of-the-customization-of-erp-software; opened by SCE6, 24 Nov 2026)
- Light, B., Holland, C. P., Kelly, S. & Willis, K. (2000). Best of Breed IT Strategy: An Alternative to Enterprise Resource Planning Systems. *ECIS 2000 Proceedings*, 180. https://aisel.aisnet.org/ecis2000/180 (full text read at https://salford-repository.worktribe.com/OutputFile/1499857; opened by SCE10, 28 Nov 2026)
- Mell, P. & Grance, T. *The NIST Definition of Cloud Computing*. NIST Special Publication 800-145, September 2011. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf (opened by SCE6, 24 Nov 2026)
- Mississippi Department of Education. "Attachment A to RFP No. 4459: MDE Food Distribution Software Technical Requirements". Undated. https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf (opened by SCE12, 28 Nov 2026)
- Olson, D. L., Johansson, B. & de Carvalho, R. A. (2012). A Combined Method for Evaluating Criteria When Selecting ERP Systems. In C. Møller & S. Chaudhry (eds.), proceedings of CONFENIS 2011, Lecture Notes in Business Information Processing vol. 105, 64–74. https://doi.org/10.1007/978-3-642-28827-2_5 (read in full at https://rd.springer.com/content/pdf/10.1007/978-3-642-28827-2_5.pdf; opened by SCE11, 28 Nov 2026; cited for its report of Keil and Tiwana, whose article was not opened)
- Pinellas County Sheriff's Office. "Request for Proposal (R.F.P.) 24-01, Inventory Management System (IMS)". 12 January 2024. https://pinellassheriff.gov/WebFormsEntry/UploadedFiles/567/RFP%2024-01.pdf (truncated copy; opened by SCE12, 28 Nov 2026)
- Staudt, F. H., Lopes, E. de J., Corrêa, A. C., Bouzon, M. & Di Mascolo, M. (2026). Supply chain control tower implementation: overcoming challenges and driving success in large multinational companies. *Production* 36, e20250126. https://doi.org/10.14488/1980-5411.20250126 (full text read at https://scielo.br/j/prod/a/99Lvbdfx9npmc998DYb57yc/?lang=en; opened by SCE8, 27 Nov 2026)
- UN/CEFACT. Recommendation No. 20: Codes for Units of Measure Used in International Trade, TRADE/CEFACT/2001/20, 15 January 2001. https://digitallibrary.un.org/record/431844/files/%5BE_ECE_%5DTRADE_CEFACT_2001_20-EN.pdf (opened by SCE10, 28 Nov 2026)
- Virginia Information Technologies Agency (VITA). "24.3.1 Putting together the procurement project team (PPT) and evaluation team (ET)", in chapter 24, "Requests for Proposals and Competitive Negotiations". Undated. https://www.vita.virginia.gov/procurement/buy-it-manual/chapter-24---requests-for-proposals-and-competitive-negotiations/2431-putting-together-the-procurement-project-team-ppt-and-evaluation-team-et.html (opened by SCE12, 28 Nov 2026)
- Washington State Department of Enterprise Services. "Request for Information (RFI): Asset Management Software Solution" (the title block's words; "Survey" is in the running header only). 7 February 2024. https://des.wa.gov/sites/default/files/2024-02/FPS-asset-management-software-RFI.pdf (opened by SCE12, 28 Nov 2026)
- X12. "About X12". Undated. https://x12.org/about/about-x12 (opened by SCE10, 28 Nov 2026)
- X12. "940 Warehouse Shipping Order" and "945 Warehouse Shipping Advice". Undated. https://x12.org/node/4444 ; https://x12.org/node/4447 (opened by SCE10, 28 Nov 2026)

## Unsure list

# Unsure: SCE14

1. Every reading here is a filed unit's: the quotations from Light (2001), Abendroth et al. (2024), NIST SP 800-145, Gartner's 2022 WMS reprint and GS1's label guideline are SCE6's; the RFP details (Mississippi, Alabama, Pinellas, Birmingham, Washington) and VITA are SCE12's; none was re-read with search off.
2. Gartner's 2022 inclusion criterion "sales and implementation resources in three or more regions" was read by SCE6 through a summary of the reprint, not in the report's own words; the fresh check confirmed "direct or affiliate sales and implementation resources in three or more geographical regions" in the reprint.
3. Gartner's 2026 TMS line that it "does not count customers of reseller partners or service provider clients" comes from SCE8's fetch-tool passes over a reprint posted by a listed vendor.
4. Alabama's scoring (five criteria of 20%, among them ability to meet the timeline and experience with similar projects) is cited to SCE12 §4 and to the RFP's §6.0 (confirmed by the fresh check); the training pointer is §5.7, not §3.2 (SCE12 §5 holds the old pointer, held for the correction pass).
5. Bartholdi and Hackman's configurability (high-end) and "Multi-DC view" (advanced) are cited through SCE6's capability lines W29 and W27; the section numbers in the book were not checked.
6. Light (2001): the journal's title differs between SCE6's text, its Sources and the Salford record (notes, contradiction 3); SCE14 uses SCE6's Sources.
7. Staudt et al. (2026): "full integration remains a distant goal" and the three obstacles are SCE8's extraction of the full text, whose reference list was truncated.
8. The reading that Mississippi's train-the-trainer shows the buyer expected its own administrators, once trained, to offer training to external users is this unit's reading; the fresh check read it at Section V of the RFP, and the timing (after go-live) is not claimed.
9. The body runs to about 6,800 words, over the brief's 6,000 (notes, length).
10. The figures were rendered against a stub theme.css (notes, figures); label wrapping may differ with the real theme.
Quality review 2026-11-28: keep, 0 errors, 4 should-fix, 12 minor; 15 applied, 1 held; Hohpe and Woolf not checked by the reviewer (its fetch was refused).
Object: the implementation timeline, sections 1 and 2 and deliverable A

Fresh check 2026-11-28 (Opus 5.5 (claude-opus-5-5)): fix · 2 errors, 9 should-fix, 7 minor; report `audits/supply-chain-execution/fresh-check-SCE14.md`
