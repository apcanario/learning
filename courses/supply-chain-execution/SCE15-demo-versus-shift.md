---
code: SCE15
title: Demo versus shift
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-29
search: off
intro: The gap between the people who choose execution software and the people who use it: what the opened research on choosing and using enterprise software found, with dates and settings, among it the human-computer interaction statement found, Grudin's 1988 paper on developing group-work applications; what SCE11 and SCE12 established about what buyers see and SCE13 and SCE14 about what users live with; four kinds of feature (buyer only, user only, both, neither) and the test for each; a floor gain stated as labour time, training time, error cost or risk, with the arithmetic and every input sourced or left to the reader; features that demonstrate well and fail in use, and features that work and cannot be demonstrated, as types with reasons; how a feature that sells is kept honest in use; where the evidence stops. Deliverable: the two-sided case form, worked on three roadmap items of Halvern Systems (fictional): activity capture for client billing at Tandric Logistics (warehouse), a route change after picking has begun at Ostrel Foods (transport) and a rule test on past orders at Corvane (order management), all fictional, with the template and glossary lines. Written with search off by a fresh Opus 5.5 agent, every source cited as the filed unit that opened it read it, except the two Grudin papers, found by search at the fresh check, and one Gartner article of 2018, read at the quality review; fresh-checked by a fresh Opus 5.5 agent with live search (fix: 1 error, 6 should-fix, 6 minor); quality-reviewed by another, with live search and not shown the writing (fix: 1 error, 5 should-fix, 10 minor); the corrections applied, two held (the He and King DOI; a second unsure list). Known gaps: Keil and Tiwana (2006) are known secondhand, cited only as Olson, Johansson and de Carvalho (2012) report them, and the article was not opened; Grudin (1991) was read in abstract only; Grudin (1988) concerns developing applications, not buying them, its DOI and pages are as Scilit indexes them and not confirmed at ACM, and whether it is the first statement of the gap was not established; Gartner's 17% and 5% figures were verified only in its 2018 article (the "6%" is not in it), the undated buying-journey page refusing every later fetch; the mandatory features of Gartner Peer Insights' vehicle routing market are SCE8's reading, unverified since; no source opened says what a warehouse system records for each task (the task-record claim was not found in Bartholdi and Hackman §3.3 and is not made); no independent study of the gap in execution software, no study of the demonstration's weight, no time per step, no cost per error and no cross-site training time was opened by any filed unit; the four kinds, the tests and the arithmetic form are the course's own working tools; the Unsure list is the writer's at hand-in, and four of its items predate the corrections.
---

# SCE15 · Demo versus shift

SCE11 and SCE12 followed the people who choose execution software; SCE13 and SCE14 the people who use it, set it up and keep it running. This unit sets the two sides against one feature at a time. A **feature** here is one thing a product does that a user can work with or a buyer can be shown: a screen, a rule, a message, a check. A **two-sided case** is the written argument for a feature that gives each buyer's reason to pay for it and each user's reason to use it or avoid it, with the evidence and its grade. SCE18's strategy memo is built on it.

Grades follow SCE1's key (section 10 there): **independent**, **analyst**, **vendor-reported**, **practice**. A line that rests on no opened source is a **working description**: the course's own account, graded nothing and never used as evidence. A line marked as this unit's inference or arithmetic rests on the graded sources and inputs it names. Case facts are marked [register]; facts this unit adds to the case are listed in its notes and marked "case assumption".

Search was off for this unit. Every source cited here was opened and read by an earlier, filed unit, and is cited as that unit read it: "as SCE11 read it" means the claim, the reading (abstract, full text, page) and the date are SCE11's, and nothing was re-read. The exceptions are the human-computer interaction work in section 1, found by search at the unit's fresh check on 29 Nov 2026, and one Gartner article in section 2, read at the unit's quality review on 29 Nov 2026; each is cited with its reading stated. Where the brief asks for something no filed unit opened, the unit says so and the gap goes to the notes with the search it needs.

Three limits hold through the unit.

- **No independent study of this gap in execution software was opened** by any filed unit, and this unit could not search. Section 7 says what that leaves.
- **The research the course has opened on choosing and using enterprise software is small and set elsewhere**: mostly abstracts, mostly enterprise resource planning (ERP) or other packaged software, in banking, consulting and supermarkets. Applying it to warehouse, transport and order software is this unit's inference each time.
- **The four kinds of feature, their tests and the arithmetic form are the course's own.** No source opened proposes them. They are working tools, and a case built with them is as good as the cards and figures put into it.

## 1. The person who chooses and the person who uses: where the research starts

**What the brief asks for, and what can be given.** The brief asks for the gap as the human-computer interaction literature first described it for software bought by organisations, with the date and setting of that work. **Human-computer interaction** (HCI) is the field that studies how people use computer systems and how those systems are designed for their users (working definition). The course's seed bibliography lists one HCI work for this unit: Grudin's "Interactive systems: bridging the gaps between developers and users", *Computer* 24(4), 1991 (seed entry U2, checked by the seed's compiler for existence only). No filed unit opened it; the unit's fresh check, run with search on, 29 Nov 2026, found what follows. Its abstract, as indexed by Scilit, examines three contexts of development (competitively bid contracts, commercial products, and in-house or custom work) and strategies for coping with the gaps between developers and prospective users (doi:10.1109/2.76263, abstract only) [independent]; its full text was not opened. An earlier paper by the same author states the gap between the person who decides and the person who uses: Grudin's "Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces", given at the ACM conference on computer-supported cooperative work in Portland, Oregon, 26 to 28 September 1988 (pp. 85–93; venue as indexed by the Interaction Design Foundation). Its setting is applications for group work in organisations, argued from four application areas (digitized voice, project management, natural-language interfaces to shared databases, group decision support) using others' reports; it runs no study of its own. It names a "disparity between those who will benefit" from an application and those who must do additional work to support it, and argues that "decision-makers see the potential benefits for people similar to themselves" but not the extra work required of others ([Grudin, 1988](https://doi.org/10.1145/62266.62273), DOI and pp. 85–93 as indexed by Scilit, not confirmed at ACM; full text read in a university course copy, https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf) [practice: an argument from others' reports; whether the conference's papers were refereed was not confirmed]. Its decision-makers commit resources to developing an application, not to buying a package; applying it to a purchase is this unit's inference, and whether it is the first statement of the gap was not established.

**What the opened research says, with its dates and settings.** The filed units opened seven studies that bear on the gap, and one report of an eighth (Keil and Tiwana, as Olson et al. give it). They come from information systems research, which studies how organisations choose, build and use systems; none is from HCI in the sense above, and none is set in logistics.

| Year | Study | Setting and sample | What it found about the chooser and the user | Grade, as read |
|---|---|---|---|---|
| 2000 | [Venkatesh & Davis](https://doi.org/10.1287/mnsc.46.2.186.11926) | Four systems at four organisations, two with voluntary and two with mandatory use; N = 156; measured before implementation and one and three months after | Social influence and cognitive factors, among them job relevance, output quality, result demonstrability and perceived ease of use, both significantly influenced acceptance | [independent], abstract, as SCE11 §5 read it; industries not given |
| 2002 | [Brown, Massey, Montoya-Weiss & Burkman](https://doi.org/10.1057/palgrave.ejis.3000438) | One field study in banking | Acceptance research "has been conducted primarily in environments in which adoption was voluntary"; the relationships differ when use is mandated | [independent], abstract, as SCE11 §5 read it; no sample size, and which relationships differed is not said |
| 2002 | [Verville & Halingten](https://doi.org/10.1108/13522750210432995) | Four organisations that had acquired ERP | Among numerous influences on the decision, "among the most notable of which was the influence of users" | [independent], abstract, as SCE11 §2 read it; sectors and countries not given |
| 2006 | Keil & Tiwana, as [Olson, Johansson & de Carvalho](https://doi.org/10.1007/978-3-642-28827-2_5) report them (p. 67) | MIS managers (heads of management information systems) of large organisations rating software package profiles; 126 completed responses; a conjoint study, in which respondents rate whole product profiles and the weight of each attribute is inferred | Reliability and functionality had the largest effects, then cost (negative), then ease of customisation; ease of use a smaller effect; vendor reputation and ease of implementation not significant | [practice]: Keil and Tiwana's article was not opened, so the origin is not traced (SCE11 §2) |
| 2008 | [Howcroft & Light](https://doi.org/10.1108/17410390810911203) | One small management consultancy adopting a customer relationship management package | Salesmanship "directed by the vendor/consultant and focussed on the interests of senior management" marginalised users' needs and secured the purchase | [independent: one case], abstract, as SCE11 §2 read it |
| 2008 | [He & King](https://jmis-web.org/articles/493) | Meta-analysis of 82 empirical studies of systems being developed | User participation is "minimally-to-moderately beneficial", more for attitudes and behaviour than for productivity | [independent], abstract, as SCE11 §5 read it; no effect sizes; systems developed, not packages bought |
| 2010 | [Howcroft & Light](https://doi.org/10.17705/1jais.00224) | One small organisation's selection of packaged software, followed over time | Selection is shaped by various actors; the authors argue against reading it as a rational search for the "best technology solution" | [independent: one longitudinal case], abstract, as SCE11 §2 read it |
| 2019 | [van de Weerd, Vollers, Beerepoot & Fantinato](https://aisel.aisnet.org/ecis2019_rp/183) | 12 team managers observed and interviewed in four stores of one Dutch supermarket chain, March to June 2018; 292 team managers surveyed | 29 workarounds, among them "Using a shadow administration for restocking planning" (159 respondents confirmed it) and "Still using the previous, outdated platform" (247) | [independent], full text, as SCE10 §11 read it |

**What the eight show together**, as this unit's inference. First, in the one conjoint study reported, the managers who choose packages weighed reliability, functionality and cost most, and gave ease of use a smaller significant weight and ease of implementation no significant weight; those are two qualities a shift and an implementation depend on. Second, users' place in a choice varies by case: notable in four ERP acquisitions, marginalised in one consultancy. Third, people whose use is mandated cannot decline the system, and their view of it works differently from a voluntary user's; where the work still has to be done, the one retail study found second records and an old platform kept in use beside the prescribed one. None of the eight was measured in a warehouse, a transport office or an order desk, and the newest finding on the chooser is from 2010.

## 2. What the course has established on each side

**What buyers see (SCE11, SCE12).** A **buyer card** is SCE11's seven-field form for one member of a buying committee: who, accountable for, fears, rewarded for, trusts, asks in a demonstration, can veto (SCE11 deliverable A). SCE11 built six for Corvane (fictional; a fashion retailer with 60 stores in four European countries, one website and one distribution centre [register]), led by Edda, vice-president supply chain and sponsor, and six for Tandric Logistics (fictional; a logistics provider running one warehouse shared by nine clients and a freight desk with no trucks [register]), led by Karin, commercial director and sponsor. Most of their lines are working descriptions, and their accountabilities are written in cost, service and risk: cost per unit handled, the web promise, a cost over five years, interfaces that hold, client contracts and their margin (SCE11 cards).

Buyers meet the product briefly. Gartner's page on the business-to-business buying journey says buyers spend 17% of their buying time meeting potential suppliers, and 5% or 6% with any one supplier's representative when comparing several ([Gartner, "The B2B Buying Journey", undated](https://www.gartner.com/en/sales/insights/b2b-buying-journey), as SCE12 §6 read it) [analyst: no sample stated]; the page refused the fetch at the fresh check and at two later checks. The 17%, and "about 5%" for each of three suppliers, are also in Gartner's "Smarter with Gartner" article of 15 Aug 2018, from a Gartner survey of 750 business-to-business buyers involved in complex purchases ([Gartner, "How B2B Sales Reps Maximize Customer Interactions", 15 Aug 2018](https://gcom.pdo.aws.gartner.com/smarterwithgartner/b2b-sales-reps-maximize-customer-interactions), a Gartner-hosted address, read at the quality review, 29 Nov 2026) [analyst]; the "6%" is not in it. A **demonstration** is a session in which the vendor shows its product working; in a **scripted demonstration** the buyer writes the scenarios ([Info-Tech, "ERP Vendor Demonstration Script Template"](https://www.infotech.com/research/erp-vendor-demonstration-script-template), public page, as SCE12 §6 read it) [analyst]. One public buyer's request for information invited selected responders to a 50-minute virtual demonstration ([Washington State DES RFI, 7 Feb 2024](https://des.wa.gov/sites/default/files/2024-02/FPS-asset-management-software-RFI.pdf), as SCE12 §4 read it) [practice: one US public buyer]. SCE12 §6 drew, as its inference, what a scripted demonstration shows (the product doing the scenario with the vendor's people at the keyboard; how many steps and screens it takes) and four things it cannot show: volume and peak, the configuration behind the screen, the seams with other systems (a **seam** is a point where one system hands a fact to another and stops being the place that changes it, SCE10), and the shift. On common claim C13, "buyers decide on the demonstration", SCE12 found no independent source.

Who is in the room is partly known for the case. At Corvane, Edda, Ravi and Marek attend the scripted demonstration, and whether Mina (a picker), Tobias (outbound supervisor) or Carla (inventory controller) attend is not in the register [register, from SCE12]. At Tandric, Luis, Priya and Olu use the systems daily and are not on the selection committee [register, from SCE11].

**What users live with (SCE13, SCE14).** A **role card** is the course's eleven-field form for one person who works in the system: who, measured on, conditions, device, top tasks, what goes wrong, what they do about it, what they would ask of the software, hands to and depends on, working pattern, standing conflicts (SCE13 deliverable A). The course holds fifteen: SCE13's cards 1 to 13 and SCE14's cards 14 and 15 (Luis, onboarding lead, and Dario, system administrator, at Tandric). Their measures are the ones a demonstration does not run: picks per person-hour against a standard (Mina; SCE5 card 1, working; Bartholdi and Hackman §3.3.1 say most warehouses "can report the average picks per person-hour" [practice]), routes picked complete by departure (Ilse), invoice match rate (Priya), new clients live by the contract date (Luis), the shared systems up for all clients (Dario) (SCE13, SCE14 cards; mostly working). SCE13 §3 read three recurring asks across the cards: people whose work is issued to them on a device ask for fewer steps on the exception path, because their measure counts the clean path; people who work a queue of exceptions at a desk ask to see another system's state on their own screen; people who set rules ask for a test before a change and a record after it (working). An **exception** is a case where the record and the world disagree, or a step did not happen when it should (SCE13 §2). A **standing conflict** is a disagreement between two roles that recurs because each is measured on something the other's work moves; the course names ten, K1 to K10 (SCE13 deliverable C; SCE14 deliverable C).

The two sides, set against each other as this unit's reading of SCE12 §6 and the cards:

| | The demonstration | The shift |
|---|---|---|
| Who works the product | The vendor's people (SCE12 §6, inference) | The operation's people, with agency staff in peak: about 140 at Corvane in a normal week and about 260 in peak [register] |
| What data it runs | A handful of orders on a system the vendor configured (SCE12 §6, inference) | The operation's own volume; Corvane's web volume in peak is about four times a normal week [register] |
| Which path | The scenarios the script names | Every exception the day brings (SCE13 §2) |
| How far it reaches | Usually inside one product (SCE12 §6, inference) | Across order, warehouse and transport systems, the ERP and carriers' portals (SCE10) |
| How long | Under an hour in the one public buyer's document read [practice] | A shift, a season, every upgrade after go-live (SCE14 §6) |
| Whose measure decides | The committee's, on its buyer cards | Each user's field 2 |

## 3. Four kinds of feature, and the test for each

Three terms first. A **reason to pay** is a buyer card's field 2 (accountable for) or field 3 (fears) that the feature moves, stated in a term the card recognises: labour time, training time, error cost or risk (section 4). A **reason to use** is a role card's field 2 (measured on) that the feature moves the right way, or a step in its field 5 or 6 that the feature removes; a **reason to avoid** is a field 2 measure it moves the wrong way, or a step it adds. A **touched card** is a role card whose work the feature changes. All three are the course's definitions (working).

**The test, in order** (the course's; working):

1. Name the physical work the feature stands for, its step on SCE1's map, and every touched card.
2. **User test.** For each touched card, write the reason to use or to avoid, with the measure it moves. The user side passes when at least one touched card has a reason to use and no touched card is left with an unsettled reason to avoid. A **settlement** is a change to the feature, or another capability, that removes the cost to the losing card, in the sense of SCE13 §4's "how products commonly settle it".
3. **Buyer test.** For each buyer card, write the reason to pay in one of the four terms, with the arithmetic of section 4. The buyer side passes when at least one buyer card has a reason to pay in its own terms and no card that can veto (field 7) has a reason to stop the purchase.
4. **Kind.** Both pass: the feature serves both. Only the buyer side: buyer only. Only the user side: user only. Neither passes: neither.

```viz
{"kind": "decision", "title": "The kind of a feature", "root": {"q": "User test: a touched role card gains, and no loss is left unsettled?", "tone": 3, "branches": [{"label": "yes", "to": {"q": "Buyer test: a buyer card gains in its own terms, and no veto stands against it?", "tone": 2, "branches": [{"label": "yes", "to": {"outcome": "Serves both", "tone": 2}}, {"label": "no", "to": {"outcome": "User only: state the gain in a buyer's term", "tone": 4}}]}}, {"label": "no", "to": {"q": "Buyer test: a buyer card gains in its own terms, and no veto stands against it?", "tone": 2, "branches": [{"label": "yes", "to": {"outcome": "Buyer only: find the losing card and its settlement", "tone": 5}}, {"label": "no", "to": {"outcome": "Neither", "tone": 1}}]}}]}, "caption": "Section 3 of this unit: the course's test for the four kinds of feature the brief names, as a decision. The tests and the follow-up in each outcome are this unit's working rules; no source opened proposes them."}
```

**The four kinds, each with an example from the cards** (the examples are working descriptions built on the cards named):

- **Serves both.** A short-pick entry that takes one step and raises a count of the location. Mina's card asks for the one step (her rate counts the picks she completes) and Carla's for the short reported where it happened (SCE13 K2 and cards 1 and 3, working); Edda answers for the web promise and Marek for accurate shipments (SCE11 cards 1 and 4, working).
- **Buyer only.** A summary screen of the site's measures for the executive. Edda and Marek read it; no role card's tasks change; and its figures are only as current as the slowest message behind them, since SCE10 §8 found Corvane's three systems disagreeing about one order from the short pick to delivery (working; SCE10 §8, that unit's reading). The kind also covers a feature that sells on a buyer's measure while a touched card not in the room bears its cost: case 2 of the deliverable is one.
- **User only.** Screen and voice language set per user. SCE13 §6 read a case study at two Dutch warehouses, in which the language at the dock alternated between English and German with each speaker's abilities ([Dijkstra, Coler & Redeker, 2021](https://doi.org/10.1515/multi-2020-0038), opened by SCE13's quality review, full text) [independent: one exploratory case study], and inferred a need for per-user language. No buyer card names language. The feature moves to "both" when its gain is written as training time for agency staff in Marek's terms (section 4), so a user-only verdict often marks a gain not yet stated in a buyer's term (this unit's inference).
- **Neither.** A report on a measure no card is accountable for or measured on, or a second way to do a task a card already does in one step. One route by which such a feature reaches a roadmap, as this unit's inference from SCE12 §5, is a requirements list scored row by row, which rewards the product that can answer yes to the most rows.

Two cautions. One person can hold two cards, as Dario holds SCE11's buyer card 3 and SCE14's role card 15, and each card gets its own line. And a standing conflict splits the user test by design: the feature's kind then depends on its settlement, which is a product decision.

## 4. Stating a floor gain in a buyer's terms

A gain on the floor is a change in a role card's measure or steps. A buyer card recognises it when it is written as one of four quantities the card answers for. The arithmetic is the same each time: a count of events, from the operation's own records, times a change per event, from a test on the floor, priced by the buyer. The course has opened no time per step in any execution system, no cost per error and no price for any execution software or its implementation (SCE4 §9; SCE5 §2; SCE14 §7). So every input below is either sourced, as stated, or marked "your figure".

**Labour time.** Hours saved = events per period × time saved per event. It is the term of Marek's cost per unit handled at Corvane and of Tandric's finance card (SCE11, working).

- *Events per period:* your figure, from the system's own task record. Most warehouses track picker productivity and "so can report the average picks per person-hour" (Bartholdi and Hackman §3.3.1, as SCE5 §4 read it) [practice]; no source opened says what a warehouse system records for each task (working).
- *Time saved per event:* your figure, timed on the floor; no filed unit opened a measured time for any step in an execution system.
- *Money:* hours × loaded hourly cost, the cost of one hour of a person's time with what the employer pays beyond wages (working definition): your figure; no public figure.

One caution, as this unit's inference: hours saved become money only where hours are bought by the hour, as agency hours in Corvane's peak are [register: the difference from agencies], or where the freed time is put to other work. Otherwise give the buyer the hours and let the buyer price them.

**Training time.** Hours saved = people who learn the job per period × hours cut from the time each takes to reach standard. It is the term of Marek's staff turnover and peak staffing (SCE11 card 4; SCE13 card 5, working).

- *People per period:* Corvane's centre goes from about 140 staff to about 260 in peak, the difference from agencies [register], so up to about 120 people learn the work each peak, if every agency worker is new to the site (this unit's arithmetic; how many return is Corvane's figure). Each hour cut from an agency worker's time to reach standard therefore saves up to about 120 hours each peak (this unit's arithmetic). For a site in the United States: in transportation, warehousing and utilities, total separations were 3.9 per 100 employees in September 2026, seasonally adjusted and preliminary ([US Bureau of Labor Statistics, Job Openings and Labor Turnover Survey (JOLTS), release of 3 Nov 2026, Table 3](https://www.bls.gov/news.release/archives/jolts_11032026.htm), opened by SCE13's quality review) [independent: US only, one month, an industry group wider than warehousing]. A US site of 140 staff at that rate would see about 5.5 separations in that month (this unit's arithmetic). No source opened gives the rate for Corvane's four European countries.
- *Hours to reach standard:* your figure. No filed unit opened a training time for warehouse roles across sites (SCE5 §2). Learning occurs in order picking, in an experimental study at one manufacturer of household products ([Grosse & Glock, 2013](https://doi.org/10.1108/JMTM-03-2012-0036), abstract, as SCE5 read it) [independent: one site; no learning rates in the abstract]; at one chain retailer, the bucket-brigade rule was explained in fifteen minutes and workers were "picking comfortably" within half an hour ([Bartholdi & Eisenstein, 1996](https://www2.isye.gatech.edu/~jjb/bucket-brigades/papers/bbwh.pdf), as SCE5 read it) [practice: one site, the authors' report]. That finding is about a work method; no filed unit opened one about learning a screen or a device.

**Error cost.** Cost avoided = errors per period × share the feature prevents × cost per error. It is the term of Edda's web promise and Karin's disputed invoices (SCE11 cards, working).

- *Errors per period* and *share prevented:* your figures, from the operation's records and a test.
- *Cost per error:* no public figure. SCE4 §9 found none for one short or wrong pick. What was opened gives the direction only: in a simulation built on daily data from one distribution centre of a midsize US apparel retailer serving store and direct orders, daily variation in record inaccuracy "increases inventory levels while also decreasing service levels" ([Kull, Barratt, Sodero & Rabinovich, 2013](https://doi.org/10.1111/jbl.12019), author's version, full text, as SCE4 read it) [independent: one centre, 27 SKUs per channel, 10 business days]. In place of a cost per error, write the chain one error sets off and let the operation price each link: phantom stock, a short pick, a line re-sourced to a store, two parcels and two shipments paid, a backorder or a cancellation, a service call (SCE4 §9, that unit's inference on Corvane).

**Risk.** Risk here is the exposure to an outcome a buyer card fears (field 3): how many events are exposed, for how long, with the consequence priced by the buyer. Exposure = events exposed per day × days before the fault is found. It is the term of Edda's go-live in peak, Ravi's interfaces, Dario's change that breaks another client's rules and Karin's lost client (SCE11 cards, working).

- *Events per day* and *days to find the fault:* your figures. Peak changes the first: with Corvane's web volume about four times a normal week in peak [register], a fault live for the same number of days exposes about four times as many web orders (this unit's arithmetic).
- *Probability and consequence:* the buyer's judgement; no source opened measures either for any feature.
- Buyers do carry such outcomes: in Gartner's survey of 1,120 respondents at manager level or above in three regions, fielded in November and December 2021, 56% reported a high degree of regret over their largest technology purchase of the past two years ([Gartner press release, 12 Jul 2022](https://www.gartner.com/en/newsroom/press-releases/2022-07-12-gartner-finds-that-majority-of-technology-purchases-come-with-high-degree-of-regret), as SCE12 §10 read it) [analyst]. That is technology purchases in general, and no measure of any feature.

```viz
{"kind": "flow", "title": "From a floor gain to a buyer's term", "steps": [{"label": "Count the events", "note": "the operation's own record"}, {"label": "Change per event", "note": "timed or tested on the floor"}, {"label": "Hours, errors or exposure", "note": "this unit's arithmetic"}, {"label": "Priced by the buyer", "note": "loaded hourly cost, cost per error: no public figure"}, {"label": "Written on the buyer card", "note": "labour time, training time, error cost, risk"}], "caption": "Section 4 of this unit: the steps by which a role card's gain is written in a buyer card's term. The four terms are the brief's; the steps are this unit's working form; the inputs are the reader's own unless section 4 names a source."}
```

**Rules for the arithmetic** (working). Every input carries its source or "your figure". A vendor's case study supplies no input: it is evidence of what the vendor claims (SCE1 §9). A gain is counted once: minutes saved on a short pick are labour time or error cost, never both. And where a feature's gain at one card is a cost at another, both go on the case, since the standing conflicts of SCE13 §4 are exactly such pairs.

**One gain, four statements.** Take the one-step short-pick entry of section 3. For Mina it is a step removed from her field 6 and time back on her rate. For Marek it is labour time: shorts per shift × seconds saved. For Carla, and for Marek, to whom she reports, it is error cost: the count raised where the error is fresh, before the next order is promised the same phantom units (SCE4 §9, inference). For Edda it is risk: web orders promised from stock the centre cannot find, four times as many exposed per day in peak [register; arithmetic]. Every count and every price in the four is Corvane's own figure; none is in the register.

## 5. Features that demonstrate well and fail in use, and features that work and cannot be demonstrated

The types below are kinds of feature, never claims about any named product. Three stages before signature recur in them, as SCE12 §§7 and 8 define them: a **reference call** is the buyer's conversation with a customer the vendor names; a **site visit** is the committee's visit to see the product running at such a customer; a **proof of concept** is a test of the product on the buyer's own data or processes before the contract. Each reason is drawn from SCE12 §6's four things a demonstration cannot show (volume and peak, the configuration behind the screen, the seams, the shift) and from the cards. Every line is this unit's inference; no study opened measures how often any type occurs.

**Demonstrate well, fail in use.**

| Type | What the demonstration shows | What the shift shows | Reason |
|---|---|---|---|
| D1 The planner's visual board: a map or a timeline where work is moved by dragging | One change made at once, on a large screen | The change lands on another person's work after it was released: at Ostrel Foods (fictional), Ilse sees a route change first at staging and moves cages (SCE10 deliverable B row 7 [register, working]; SCE13 K3) | The seam: the cost falls on a card that is not in the room |
| D2 The summary screen of measures for the executive | The buyer's measures, clean, on prepared data | Figures as current as the slowest scan or message behind them (SCE10 §8) | The seams and the data |
| D3 The clean path in few taps | A task done in three steps | The measure counts the exception path: shorts, declines, mismatches (SCE13 §3) | The script names the clean path |
| D4 The rule builder shown with one rule | A rule set in a minute | A rule set for one flow or one client changes another; at a shared site, one client's change reaches another's work (SCE14 §2.2; K10) | The configuration behind the screen |

**Work, and cannot be demonstrated.**

| Type | Why a scripted demonstration cannot show it | Where it can be seen before signature |
|---|---|---|
| W1 Exception handling across a seam: a short passed to the order system, a cancellation reaching released work | It needs two systems and a fault on cue (SCE10 §§2, 8) | In the script, if the buyer asks for it: Edda's card asks to see a web order promised from stock the centre cannot find (SCE11 card 1, working); in a proof of concept, partly |
| W2 Behaviour at volume and in peak | It needs the buyer's volume (SCE12 §6) | At a reference's site visit, at the reference's volume (SCE12 §7, inference) |
| W3 Isolation and stability: one client's or site's rules kept apart; an upgrade that breaks nothing | It shows over months, at each change and release (SCE14 §6) | From reference customers, who the vendor chooses (SCE12 §7) |
| W4 Learnability for new and agency staff | The vendor's people are at the keyboard (SCE12 §6) | In a proof of concept, if the buyer's own staff use it |
| W5 Records that matter when something goes wrong: who changed a rule, adjustments approved by someone other than the counter | The record is empty until something goes wrong. The US federal internal-control standard SCE5 opened separates authorising, recording and reviewing transactions ([GAO-25-107721](https://www.gao.gov/products/gao-25-107721), para. 10.04, as SCE5 read it) [independent, for what the text says] | Asked for in writing, in the requirements list (SCE12 §5) |
| W6 Tests on the buyer's own history, such as a rule tried on last month's orders | It needs the buyer's data | In a proof of concept, the one stage that runs the product on the buyer's items or orders (SCE12 §8, inference) |

```viz
{"kind": "matrix", "title": "Where each type can be seen before signature (this unit's reading)", "cols": ["Scripted demonstration", "Proof of concept", "Reference site visit", "Reference call"], "rows": [{"label": "D1 Visual planning board", "tone": 5, "cells": ["shows well", null, null, null]}, {"label": "D4 Rule builder, one rule", "tone": 5, "cells": ["shows well", null, null, null]}, {"label": "W1 Exceptions across a seam", "tone": 2, "cells": ["if scripted", "partly", null, null]}, {"label": "W2 Volume and peak", "tone": 2, "cells": [null, null, "reference volume", null]}, {"label": "W3 Isolation and stability", "tone": 2, "cells": [null, null, null, "vendor's choice"]}, {"label": "W4 Learnability", "tone": 2, "cells": [null, "if own staff", null, null]}, {"label": "W5 Change and approval records", "tone": 2, "cells": [null, null, null, null]}, {"label": "W6 Tests on own history", "tone": 2, "cells": [null, "yes", null, null]}], "legend": [{"mark": "shows well", "means": "the type's strength in the room (D types)"}, {"mark": "partly", "means": "on one flow or a sample of data"}, {"mark": "vendor's choice", "means": "the vendor chooses the references"}], "caption": "Section 5 of this unit: for eight of its ten types (D2 and D3 show in the room as D1 and D4 do), the stage before signature at which each can be seen, from the types' tables; W5 is seen at none and is asked for in writing. Stages are SCE12's; every cell is this unit's inference from SCE12 sections 6 to 8 and SCE14 section 6; no source measures any of them."}
```

What follows, as this unit's inference. The first list sells in the room where the buyer cards sit. The second shows on the shift and at the next upgrade, where the role cards sit. Three stages show some of the second list before signature, each in part: the scripted demonstration if the buyer writes the exception into it, the proof of concept on the buyer's own data, and the site visit at a reference running the product at its own volume (SCE12 §§6 to 8).

## 6. Keeping a feature that sells honest in use

A feature that passes the buyer test and fails the user test sells and then lands its cost on a card. Six practices keep the two sides together. Each is this unit's inference from the sources and units named; no study opened tests any of them in execution software.

1. **Write the touched card's measure into the feature's definition.** The feature is done when the role card's field 2 moves: for Luis, first invoices to a new client undisputed (SCE14 card 14, working). That measure is the one watched after go-live.
2. **Put the exception path and the losing card's scenario into the script.** The buyer writes the script (SCE12 §6); a product team can change how many steps a scenario takes and whether exceptions and seams can be shown working (SCE12 §11, inference). An Info-Tech note lists the planning a demonstration needs: which vendors to invite, the requirements to cover (use cases, scripts, bake-offs), a "well-defined, time-boxed demo agenda", stakeholders prepared, scoring and debriefs ([Info-Tech, "Master the Enterprise Application Vendor Demo", 2007, modified 2012](https://www.infotech.com/research/master-the-enterprise-application-vendor-demo), as SCE12 §6 read it) [analyst; the page is nearly twenty years old].
3. **Bring the user, or the user's scenario, into the room.** The evidence for user participation is modest and set elsewhere: minimally-to-moderately beneficial in systems being developed (He and King) [independent]; users' influence notable in four ERP acquisitions (Verville and Halingten) [independent]; users marginalised by salesmanship in one consultancy (Howcroft and Light 2008) [independent: one case] (section 1).
4. **Run the feature on the buyer's data where a proof of concept is run.** It is the one stage that shows the product on the buyer's own items or orders, usually narrow (SCE12 §8, inference).
5. **Watch the touched card's measure in close support.** SCE14's close support watches rejected order files, short picks and unrecorded activity and checks the first invoice and the first report (SCE14 deliverable A row 9, working). The feature's acceptance measure from practice 1 joins that list.
6. **Look for the second record after go-live.** A **second record** is a record kept beside the system by the people who use it: a spreadsheet, a paper list, a phone log, the old system (SCE13 §5, working). People whose use is mandated cannot decline the system (Brown et al., section 1) [independent], so a reason to avoid left unsettled cannot show as declining the system and may show instead as a second record or a workaround (this unit's inference); the one retail study found such records widespread (van de Weerd et al.) [independent: one chain's stores]. Whether dislike causes them is untested, and SCE13 §5.1 found the universal claim C14 unsupported.

What a product team owns among these, from SCE12 §11's table: the feature's definition, its settlement and how many steps its exception path takes. It does not own the script, who is in the room or whether a proof of concept is run.

## 7. Where the evidence stops

- **The gap itself.** No filed unit opened an independent study of the gap between the people who choose warehouse, transport or order software and the people who use it, and this unit could not search. No independent source found. Every claim in this unit that a type of feature exists, or that a demonstration hides what section 5 says it hides, is the course's inference from SCE12 §6 and the cards.
- **The origin.** The HCI statement opened is Grudin (1988), on developing group-work applications; Grudin (1991) was read in abstract only; whether either first described the gap was not established (section 1).
- **The demonstration's weight.** No source opened measures how much a demonstration decides a selection of execution software; C13 stays at no independent source found (SCE12 §6). Flag F146 asked this unit to search again for demonstrations; the writer could not (search off), and one search at the quality review, 29 Nov 2026, returned no independent study. Flag F144's leads and F145's European template were not used here and stay with SCE12's staleness check.
- **The chooser's weights.** The one study of what choosers weigh is known only as Olson et al. report it (section 1) [practice].
- **The inputs.** No time per step in an execution system, no cost per error and no training time across sites was opened (SCE4 §9; SCE5 §2). Every two-sided case built with this unit's form rests on the operation's own figures.
- **The cards.** Most lines on the buyer and role cards are working descriptions (SCE11 §7; SCE13 §1), so a kind decided on them is a hypothesis to check with the operation's people.

## On a site visit

This unit is not about one operation, so the questions are for colleagues in sales, services and product.

- **Which features do we lead with in demonstrations, and whose role card's work does each change? Was that person in the room?** (Sections 2 and 5.)
- **For the last few features we shipped, what did the business case say, in which buyer term, and which inputs were measured and which assumed?** (Section 4.)
- **Which scenarios do we decline or steer away from in a scripted demonstration, and which of section 5's types are they?** (Section 5; SCE12 §6.)
- **Which features do customers ask about in the room and later raise as support cases?** Ask services for the cases, and sales for the demonstrations (section 5).
- **After go-live, whose measure do we check for each feature, and who checks it?** (Section 6, practices 1 and 5.)
- **Where do our customers keep a second record beside our product, and what does it hold?** (Section 6, practice 6; SCE13 §5.)
- **What does our services team configure for each new customer that no demonstration shows?** (Section 5, types D4 and W3; SCE14 §4.)

## Self-check

1. **What does this unit give as the HCI origin of the chooser-user gap, and why?**
   Grudin (1988), a paper at the ACM conference on computer-supported cooperative work in Portland, Oregon, argued from four kinds of group-work application that the people who decide see the benefits for people like themselves and miss the extra work the application requires of others; it concerns developing applications, and whether it was the first statement was not established. The opened research is information systems work from 2000 to 2019, none in logistics (section 1).
2. **In the one conjoint study reported, what did MIS managers weigh?**
   Reliability and functionality most, then cost and ease of customisation; ease of use less; vendor reputation and ease of implementation not significant; 126 responses, Keil and Tiwana (2006) as Olson et al. report them, graded practice because the origin was not opened (section 1).
3. **State the user test and the buyer test.**
   User: at least one touched role card gains on its measure or steps, and no touched card's loss is left unsettled. Buyer: at least one buyer card gains in labour time, training time, error cost or risk, and no card that can veto stands against it. Both pass, both; one, buyer only or user only; none, neither (section 3).
4. **Why is a user-only verdict often a gain not yet stated?**
   A user's gain such as per-user screen language names no buyer's term until it is written as one, for instance training time for the about 120 agency workers Corvane adds each peak; then the feature can pass the buyer test (sections 3 and 4).
5. **How does Corvane's peak change the risk arithmetic, and what stays the reader's figure?**
   With web volume about four times a normal week, a fault live for the same days exposes about four times as many web orders. Orders per day, days to find the fault, the probability and the cost per order stay Corvane's own; no filed unit found a public figure for a cost per error (section 4; SCE4 §9).
6. **Name one type that demonstrates well and fails in use, with its reason.**
   The planner's visual board: one change shows at once, and its cost lands after release on another card, as Ilse moves cages at staging when a route changes; the reason is the seam to a person not in the room (section 5, D1).
7. **Name one type that works and cannot be demonstrated, and where it can be seen before signature.**
   A rule tried on the buyer's own past orders: it needs the buyer's data, so only a proof of concept shows it (section 5, W6).
8. **What does the evidence say about the gap in execution software?**
   No independent source found: no filed unit opened a study of it, the demonstration's weight is unmeasured (C13), and the inputs a case needs (time per step, cost per error, training time) are the operation's own (section 7).

## Deliverable

Six parts: A, the two-sided case form; B to D, three cases worked on the case operations, one each from warehouse, transport and order management; E, the template; F, glossary lines. Each case is a roadmap item of Halvern Systems (fictional), which sells order, warehouse and transport software, cloud by subscription, to retailers, distributors and logistics providers [register], argued against one case operation as the customer it would be sold to. The three features are this unit's worked examples; the register does not say Halvern sells them (notes). Every line ends with its source in brackets: a section of this course with its grade, "register" for a case fact, "case assumption" for a figure this unit adds to the case (notes), or "working". Every figure in a case is fictional and is no benchmark.

### A. The two-sided case form

The fields are the brief's, in its order.

| # | Field | What goes in it |
|---|---|---|
| 1 | The feature | What it does; the product and module; the physical work it stands for and its step on SCE1's map; the capability line it sits on (SCE6, SCE8, SCE9) |
| 2 | Each buyer card's reason to pay | Per buyer card (SCE11 form): the field 2 or 3 the feature moves; the term (labour time, training time, error cost, risk); the arithmetic, each input with its source or "your figure" (section 4) |
| 3 | Each role card's reason to use or avoid | Per touched role card (SCE13 form): the field 2 measure it moves and which way, or the step it adds or removes; the standing conflict it touches and the settlement |
| 4 | The kind of feature | The user test and the buyer test with their results; the kind (section 3); its demonstration type (section 5) |
| 5 | The evidence and its grade | Each source the case rests on with its grade; what no source covers |
| 6 | What to do | Build, change or drop; the settlement to build in; the scenario for the script; the acceptance measure; the check after go-live (section 6) |

### B. Case 1, warehouse: activity capture for client billing at Tandric Logistics (fictional)

Tandric Logistics (fictional) runs one warehouse shared by nine clients, seven storing pallets and cases and two online sellers needing single-item picking; it is paid by activity for warehousing (per pallet in, per pick, per pallet stored per week); invoices are disputed because activity was not recorded; each client wants its own rules and reports; a new client is expected live within weeks of signature; a new client's go-live slipped [register]. The register names no vendor for Tandric's systems; this case argues the feature as if Tandric were a prospect for Halvern Warehouse with its Client Billing module (fictional) (case assumption).

**1 · The feature**

| | |
|---|---|
| What it does | Each billable activity (a pallet received, a pick, a pallet stored for a week) is recorded from the transaction that does the work, against the client's rate line set at onboarding; an activity with no matching rate line goes to a queue before the invoice run [working] |
| Product and module | Halvern Warehouse, Client Billing (fictional) [register for the module] |
| Physical work | Receiving, storage and picking (SCE1 map steps 5 and 6), billed to the client at the Settle step (step 11) [working] |
| Capability line | W26, billing clients by activity: "Third-party logistics (3PL) billing" in Gartner's 2022 warehouse evaluation (Magic Quadrant for WMS, 1 Jun 2022, read by SCE6 in a reprint; vendors license Gartner's reprints) [analyst] |

**2 · Each buyer card's reason to pay** (SCE11 deliverable C)

| Buyer card | What the card answers for or fears | Reason to pay, and the term | Arithmetic and inputs |
|---|---|---|---|
| Karin, commercial director; sponsor; can veto (card 1) | Client contracts and their margin; settles disputed client invoices; fears losing a client over disputed invoices [working; register for the disputes] | Fewer disputes and fewer activities unbilled. Error cost, and risk at renewal | Desk time on disputes = disputed lines a month × time per line = 12 × 45 minutes = 9 hours a month [case assumption for both inputs; this unit's arithmetic]; × Tandric's loaded hourly cost (your figure; no public figure). Revenue recovered = unrecorded activities × the client's rate (Tandric's figures; not in the register). Risk: one client's contract over two to three years [register for the term], the value Tandric's own |
| Anke, site manager (card 2) | Her site records the activity clients are billed for; fears activity done and not recorded [working; register] | Activity recorded by the work itself. Error cost | As Karin's error line; the count of unrecorded activities is the site's own record (your figure) |
| Dario, system administrator; IT voice; can veto on technical grounds through Karin (card 3) | Fears a change for one client that breaks another's [working] | A reason to pay only if each client's rate lines are kept apart; otherwise a reason to stop it. Risk | Exposure = clients sharing the system × rate lines changed per upgrade: 9 clients [register] × the lines changed (your figure) |
| Finance, unnamed; can veto on cost (card 4) | Software cost carried by billable activity [working] | Activity billed that today is not. Error cost | As Karin's revenue line |
| Procurement and integrator (cards 5, 6) | Process and contract; delivery of the implementation [working] | None specific to the feature; rate-line set-up at onboarding is Luis's work (row 3), and any integrator's work hands over to him (SCE11 card 6) | none |

**3 · Each role card's reason to use or avoid** (SCE13, SCE14)

| Role card | Measured on (field 2) | Reason to use or avoid | Conflict and settlement |
|---|---|---|---|
| Olu, client services (card 9) | Reports sent on time; client questions answered [working] | Use: fewer disputes reach him, and the record behind each invoice line answers the client's question [working] | His hand-built reports are the case's second record (SCE13 §5); the feature does not remove them |
| Priya, freight desk (card 8) | Invoice match rate; client invoices disputed [working] | Use in part: she carries agreed freight extras to the client's invoice from the transport system [register, added by SCE8], so they reach the same invoice only if the transport line feeds it (SCE10 deliverable B row 12, working) | A seam between warehouse and transport billing; settlement: one client invoice fed from both lines [working] |
| Luis, onboarding lead (card 14) | New clients live by the contract date; first invoices undisputed; client rules set without custom work [working] | Use: first invoices undisputed. Avoid: every rate line is configuration work at onboarding, under a deadline of weeks [register for the deadline]; at least three activity types per client, from the register's three billing bases (this unit's reading) | K10 (Luis against Dario). Settlement: a new client's rate lines copied from an existing client's and checked against the contract's rate lines (SCE14 card 14 field 8, working) |
| Dario, system administrator (card 15) | Systems up for all clients; changes and upgrades with no client's rules broken [working] | Avoid unless each client's rate lines are kept apart and tested at each upgrade [working] | K10. Settlement: per-client rate lines listed and kept apart; a test copy run before an upgrade, if Tandric has one (not in the register; SCE14) |
| Anke's site team (no role card; unnamed in the register) | Not carded | Use if capture comes from the scans the work already needs; avoid if it adds a scan [working] | No card: a gap (notes) |

**4 · The kind of feature**

| Test | Result |
|---|---|
| User test | Passes on two conditions: rate lines copied at onboarding (Luis) and kept apart per client (Dario); fails if capture adds a scan on the floor [working] |
| Buyer test | Passes: Karin, Anke and finance gain in error cost; Dario's veto holds only if the second condition fails [working] |
| Kind | Serves both, on the two conditions |
| Demonstration type | Partly demonstrable: Karin's demonstration ask, "show the activity record behind one client invoice" (SCE11 card 1, working), can be shown on prepared data; the unmatched-activity queue at volume (W2), the onboarding effort per client (D4) and one client's lines kept apart through an upgrade (W3) cannot (section 5) |

**5 · The evidence and its grade**

- 3PL billing as a warehouse capability: Gartner 2022, reprint, as SCE6 read it [analyst].
- Disputed invoices, billing bases, nine clients, contract term, onboarding within weeks: [register].
- K10, Luis's and Dario's measures and asks: SCE14 cards 14 and 15 and deliverable C [working].
- Not covered by any source opened: how often activity goes unrecorded at any logistics provider, the cost of a dispute, the time to set up a rate line (flag F182), and any study of activity capture for billing.

**6 · What to do**

| | |
|---|---|
| Build | Yes, with both settlements in the first release: rate lines copied from an existing client, and per-client lines listed and kept apart [working] |
| Script | Ask for two scenarios beyond Karin's: a pick for a client with no rate line, followed to the queue; a new client's rate lines copied from another's and checked against a contract [working] |
| Acceptance measure | Luis's: the first invoice to a new client undisputed (SCE14 card 14) [working] |
| After go-live | Count disputed lines a month against the 12 before (case assumption); check whether Olu still rebuilds invoice detail by hand (SCE13 §5) [working] |

### C. Case 2, transport: a route change after picking has begun at Ostrel Foods (fictional)

Ostrel Foods (fictional) buys from producers and delivers to restaurants, canteens and small shops from one warehouse with three temperature zones; it delivers with its own fleet of 40 vehicles to about 600 delivery points a day, on fixed routes adjusted daily; picking by the case onto roll cages starts in the evening for delivery next morning; orders have a late-afternoon cut-off; it uses a routing tool for the fleet; drivers return with refused goods [register]. Picking is released by route after the cut-off, roll cages are staged by route and loaded in reverse order of delivery, and when Sofia changes a route after picking began, Ilse sees it first at staging and moves cages [register, added by SCE3 and SCE10]. This case argues the feature as if Ostrel were a prospect for Halvern Transport's Fleet Routing module (fictional) in place of its routing tool (case assumption). The feature is argued in two versions.

**1 · The feature**

| | |
|---|---|
| What it does | Version A: the planner moves a stop from one route to another on a map after the cut-off; routes and each vehicle's fill are recalculated at once. Version B: version A, plus the warehouse's picking progress by route on the planner's screen and a warning when a change hits a route already being picked [working; version B is Sofia's own ask, SCE13 card 4 field 8] |
| Product and module | Halvern Transport, Fleet Routing (fictional) [register for the module] |
| Physical work | Own-fleet routing and the same-day change (SCE7 §8), joined to the warehouse's release by route (SCE3, SCE10) [working] |
| Capability line | T16 private fleet routing and T17 dispatch and same-day changes; dispatch and real-time, dynamic and static routing are mandatory features of Gartner's vehicle routing market ([Gartner Peer Insights, "Vehicle Routing and Scheduling Reviews and Ratings"](https://www.gartner.com/reviews/market/vehicle-routing-and-scheduling), features updated July 2026, as SCE8 read it) [analyst]; the mandatory features and their date are unverified: the page failed to load at the fresh check and at a later check |

**2 · Each buyer card's reason to pay.** No filed unit built buyer cards for Ostrel. SCE11 §4 read Aart, operations director, as likely both operations executive and sponsor of an execution-software purchase (inference), and the register names Joris as finance director [register, from the planning course]. The lines below are working cards for this case (notes).

| Buyer card (working) | What the card answers for or fears | Reason to pay, and the term | Arithmetic and inputs |
|---|---|---|---|
| Aart, operations director; operations executive and sponsor (SCE11 §4, inference) | The fleet of 40 and the next-morning delivery; drivers returning with refused goods [register]; Sofia's measures of vehicles used and vehicle fill are his costs (SCE13 card 4, working) | A late order placed without adding a vehicle. Labour time: the driver's hours in each vehicle-day saved; the vehicle's own cost is not one of section 4's four terms and is shown beside it | Vehicle-days saved a year (Ostrel's figure) × cost of one vehicle-day with its driver (Ostrel's figure; no public figure) |
| Joris, finance director [register] | The cost of the purchase against what it saves [working] | As Aart's line, priced | As above |

**3 · Each role card's reason to use or avoid** (SCE13)

| Role card | Measured on (field 2) | Version A | Version B | Conflict |
|---|---|---|---|---|
| Sofia, transport and release planner (card 4) | Routes built by the time picking starts; vehicles used of the 40; vehicle fill [register, SCE5; working] | Use: the change is fast and fill shows at once | Use, with the warning she asked for | K3 |
| Ilse, team lead, chilled picking (card 2) | Routes picked complete by departure; picking accuracy by case [working] | Avoid: each change after picking began is cages moved at staging, seen first by her team [register, SCE10] | Use or neutral: the warning lets Sofia leave a route being picked alone, or tells Ilse before staging [working] | K3 |
| Nuno, dispatcher (card 6) | On-time delivery; refused goods per route [working] | Neutral, unless a cage left on the old vehicle becomes a missing line at the door [working] | As version A, and his ask that "a route change reaches the driver" (card 6 field 8) is a separate feature [working] | K7 (neighbouring) |

Arithmetic for Ilse's side (labour time and error cost): cages moved a week = route changes after picking began a week × cages moved per change = 3 × 4 = 12; at 5 minutes a cage, 60 minutes a week of her team's time before departure [case assumption for the three inputs; this unit's arithmetic]. Each cage put on the wrong vehicle is an error whose cost is a missing delivery (Ostrel's figure; no public figure).

**4 · The kind of feature**

| Test | Version A | Version B |
|---|---|---|
| User test | Fails: Ilse's loss is unsettled (K3) | Passes: the warning settles K3 as SCE13's card 4 asks [working] |
| Buyer test | Passes: Aart and Joris gain in labour time, the driver's hours, with the vehicle's cost beside it | Passes, as A |
| Kind | Buyer only | Serves both |
| Demonstration type | D1: demonstrates well and fails in use; the cost lands at staging, after release, on Ilse, whom no buyer card for Ostrel includes | The warning is W1: it needs the warehouse's live picking progress across a seam, so it shows only if the script stages a late order after picking has begun |

**5 · The evidence and its grade**

- Dispatch and real-time routing as mandatory features of the market: Gartner Peer Insights, as SCE8 read it [analyst]; unverified since (field 1).
- The route change seen first at staging, release by route, cages by route: [register, added by SCE3 and SCE10].
- K3 and the two cards' measures and asks: SCE13 [working].
- Not covered by any source opened: how often routes change after picking begins at any distributor, the cost of a cage moved or misloaded, and the cost of a vehicle-day. No capability line opened names a cut-off past which a released route is frozen (SCE13 K3).

**6 · What to do**

| | |
|---|---|
| Build | Version B. Version A alone sells on Aart's measure and moves its cost to Ilse's [working] |
| Script | A late order after picking has begun on its route: show where the warning appears and what Ilse's screen shows [working] |
| Acceptance measure | Ilse's: routes picked complete by departure, on days with changes after picking began, against days without (SCE13 card 2) [working] |
| After go-live | Count cages moved at staging a week against the 12 before (case assumption); ask Ilse whether she keeps her own list of late changes (SCE13 §5) [working] |

### D. Case 3, order management: a rule test on past orders at Corvane (fictional)

Corvane (fictional) sells clothing and accessories through 60 stores in four European countries and one website, from one distribution centre; web volume in peak, mid-November to early January, is about four times a normal week; web orders are promised from stock the centre cannot find; it is deciding whether to replace its warehouse system and whether to buy order and transport systems from the same vendor [register]. Oskar configures the order system's availability, promise and sourcing rules and changes them before each season and before peak [register, added by SCE9]. Halvern Systems and Kestrow (both fictional) are on Corvane's long list [register, added by SCE12]; Kestrow sells one warehouse system and no order system [register], so it has no part in this case. Halvern gives the scripted demonstration to Corvane's committee, attended by Edda, Ravi and Marek (case assumption for Halvern; attendance [register, from SCE12]); whom Corvane signs with is not stated here (notes).

**1 · The feature**

| | |
|---|---|
| What it does | Before a rule change goes live, the order system runs it on last month's orders and stock and shows what it would have changed: locations chosen, orders split, orders sent to each store, promise dates; every change is recorded with who made it and when [working; Oskar's ask, SCE13 card 13 field 8] |
| Product and module | Halvern Order, Sourcing Rules (fictional) [register for the module] |
| Physical work | The choice of the location that ships, and the promise made from it (SCE1 map steps 2 and 3; SCE9 §§3, 4) [working] |
| Capability line | O24, rule administration and testing on past orders: working, no source opened (SCE9 §13). The rules it tests are set by "configuration of business rules in a hierarchical manner" in Gartner's definition of distributed order management ([Gartner Peer Insights DOM page](https://www.gartner.com/reviews/market/distributed-order-management-systems), mandatory features updated July 2025, as SCE9 read it) [analyst] |

**2 · Each buyer card's reason to pay** (SCE11 deliverable B)

| Buyer card | What the card answers for or fears | Reason to pay, and the term | Arithmetic and inputs |
|---|---|---|---|
| Edda, vice-president supply chain; sponsor; can veto (card 1) | The web promise; fears a go-live that stops orders leaving the centre in peak, when web volume is about four times a normal week (SCE11 card 1 [register; working]); a bad rule live in peak is this case's extension of that fear [working] | A bad rule caught before it reaches customers. Risk | Change windows a year: before each of two seasons and before peak = 3 [register, from SCE9; this unit's arithmetic]. Orders exposed by one bad rule = web orders a day (Corvane's figure; not in the register) × days live before it is found (Corvane's figure); the same days in peak expose about four times as many orders [register; arithmetic]. Cost per order sent to the wrong location: no public figure; price the chain of SCE4 §9 (re-sourcing, a split, two shipments, a service call) |
| Ravi, IT director; can veto on technical grounds (card 2) | A system his team can support [working] | The record of who changed what and when, for the first answer when something breaks. Risk | Rule changes a year (3 windows, as above) × time to trace an unrecorded change (Corvane's figure) |
| Marek, site manager; no formal veto (card 4) | Cost per unit handled, on-time and accurate shipments, about 140 staff and about 260 in peak [working; register] | A rule change's effect on the centre's work known before peak. Labour time | Orders a rule moves to or from the centre per day, from the test's own output, × handling time per order (Corvane's figure) |
| Helene, chief financial officer; can veto on cost (card 3) | Cost over the system's life [working] | Indirect: the cost of a bad rule, as Edda's line | As Edda's line, priced |
| Procurement and integrator (cards 5, 6) | Process; delivery [working] | None specific | none |

**3 · Each role card's reason to use or avoid** (SCE13)

| Role card | Measured on (field 2) | Reason to use or avoid | Conflict |
|---|---|---|---|
| Oskar, sets the order rules (card 13) | Outbound shipping cost per order; split rate; promise accuracy; store workload against caps [working]; shipping cost per order is the measure Acimovic and Graves's heuristic lowered (abstract, as SCE9 read it) [independent] | Use: each measure seen before the rule goes live, and a record after (SCE13 §3: rule setters ask for a test before and a record after) [working] | K4, K5, K9 |
| Lena, e-commerce operations (card 12) | Promise accuracy; split rate; seller cancellations; store rejection rate [working] (SCE13 card 12) | Use: fewer exceptions from a bad rule reach her queue [working] | K9 |
| Freya, store associate (card 11) | Web orders packed by collection time; store rejection rate; pickup ready time [working] | Use, indirectly: a rule's load on her store is seen before it lands (K4); she does not work in the feature [working] | K4 |
| Jonas, customer service agent (card 10) | Contacts handled; resolved at first contact; "where is my order" contacts [working] | Neutral to use: fewer split orders and broken promises reach his calls (K9) [working] | K9 |

**4 · The kind of feature**

| Test | Result |
|---|---|
| User test | Passes: Oskar and Lena gain; no touched card loses [working] |
| Buyer test | Passes: Edda in risk, Ravi in risk, Marek in labour time; no veto stands against it [working] |
| Kind | Serves both |
| Demonstration type | W6: works and cannot be shown in a scripted demonstration on the vendor's data, because the test needs Corvane's own orders and stock. Halvern's demonstration can show the rule screen and the change record (D4's risk: one rule set in a minute). Oskar, the card the feature serves most, is not among those the register names as attending; whether Corvane runs a proof of concept is open [register, from SCE12] |

**5 · The evidence and its grade**

- Rules configured in a hierarchy, in the market's definition: Gartner Peer Insights DOM page, as SCE9 read it [analyst].
- Shipping cost per order as a measure a sourcing method can lower: Acimovic and Graves (2015), abstract, as SCE9 read it [independent]; their heuristic is a sourcing method, and they did not test rule changes.
- The change windows, peak multiple, attendance and long list: [register].
- Oskar's ask and the conflicts: SCE13 [working].
- Not covered by any source opened: how often a rule change goes wrong, how long it stays live, and what one misplaced order costs; O24 itself has no source (SCE9 §13).

**6 · What to do**

| | |
|---|---|
| Build | Yes [working] |
| Script and proof of concept | In the demonstration, ask for a rule change and its record; in a proof of concept, if Corvane runs one, run one past season's rule change on that season's orders and compare with what happened [working] |
| Acceptance measure | Oskar's and Lena's: promise accuracy and split rate in the first peak after go-live, against the last peak before (SCE13 cards 12 and 13) [working] |
| After go-live | Ask Oskar whether he keeps his own log of rule changes beside the system's (SCE13 §5) [working] |

The three cases, by their tests:

```viz
{"kind": "matrix", "title": "The three worked cases by their tests (fictional)", "cols": ["User test", "Buyer test", "Kind", "In a scripted demonstration"], "rows": [{"label": "1 Tandric: activity capture", "tone": 3, "cells": ["two conditions", "passes", "both", "partly"]}, {"label": "2 Ostrel: version A, map only", "tone": 5, "cells": ["fails: Ilse", "passes", "buyer only", "shows well"]}, {"label": "2 Ostrel: version B, with warning", "tone": 2, "cells": ["passes", "passes", "both", "if scripted"]}, {"label": "3 Corvane: rule test", "tone": 2, "cells": ["passes", "passes", "both", "screen only"]}], "legend": [{"mark": "two conditions", "means": "rate lines copied at onboarding and kept apart per client"}, {"mark": "screen only", "means": "the rule screen and change record; the test needs Corvane's data"}], "caption": "Deliverable B to D of this unit: each case's field 4, the two tests and the kind (section 3) and its demonstration type (section 5). The operations, people and vendor are the case register's, all fictional; every cell is the case's working reading."}
```

### E. Template: the two-sided case

Copy one per feature. Every line ends with its source in brackets.

**1 · The feature**

| | |
|---|---|
| What it does | ______ (one or two sentences: what the user does and what the system does) |
| Product and module | ______ (the product, module and version or release; the vendor's own page and its date, graded vendor-reported, if the line is a real product's) |
| Physical work | ______ (the event on the floor, at the desk or at the dock; SCE1 map step) |
| Capability line | ______ (the line from SCE6, SCE8 or SCE9's list, with its source and grade; "no line" where none fits) |

**2 · Each buyer card's reason to pay** (one row per buyer card; SCE11 form)

| Buyer card | What the card answers for or fears | Reason to pay, and the term | Arithmetic and inputs |
|---|---|---|---|
| ______ (name or role; committee role; can veto or not, on what) | ______ (field 2 or 3, with its source) | ______ (the gain; labour time, training time, error cost or risk; or "none", or a reason to stop it) | ______ (count × change per event × price; each input with its source, "your figure" or "no public figure"; the arithmetic written out) |

**3 · Each role card's reason to use or avoid** (one row per touched card; SCE13 form)

| Role card | Measured on (field 2) | Reason to use or avoid | Conflict and settlement |
|---|---|---|---|
| ______ (name or role; card number) | ______ (the measure and whose definition) | ______ (the measure moved and which way, or the step added or removed; "use", "avoid" or "neutral") | ______ (the K code; the settlement, or "unsettled") |

Below the table: the people whose work changes and who hold no card (______), and the inputs on the user side, with their arithmetic (______).

**4 · The kind of feature**

| Test | Result |
|---|---|
| User test | ______ (passes, fails, or passes on stated conditions; the card that decides it) |
| Buyer test | ______ (passes or fails; the card that decides it; any veto) |
| Kind | ______ (serves both, buyer only, user only, neither) |
| Demonstration type | ______ (section 5's D or W type; what a scripted demonstration shows of it and what it hides; where it can be seen before signature) |

**5 · The evidence and its grade**

- ______ (each source: author or organisation, title, date, how read, grade)
- Not covered by any source: ______ (each input or claim with no source, said plainly)

**6 · What to do**

| | |
|---|---|
| Build | ______ (build, change or drop; the settlement in the first release) |
| Script | ______ (the scenario to ask for or offer, with the exception path and the losing card's case) |
| Acceptance measure | ______ (the touched card's field 2, and the comparison: before and after, or with and without) |
| After go-live | ______ (what is counted in close support; where to look for a second record) |

### F. Glossary lines

| Term | Definition | Source |
|---|---|---|
| Feature | One thing a product does that a user can work with or a buyer can be shown | This unit [working] |
| Two-sided case | The written argument for a feature: each buyer's reason to pay, each user's reason to use or avoid, the kind, the evidence and what to do | This unit, from the brief [working] |
| Human-computer interaction (HCI) | The field that studies how people use computer systems and how they are designed for their users | Working |
| Buyer card | SCE11's seven-field form for one member of a buying committee | SCE11 deliverable A [working] |
| Role card | The course's eleven-field form for one person who works in the system | SCE13 deliverable A [working] |
| Demonstration; scripted demonstration | A session in which the vendor shows the product working; one whose scenarios the buyer writes | SCE12 §6; Info-Tech [analyst]; definition working |
| Reason to pay | A buyer card's field 2 or 3 that a feature moves, stated as labour time, training time, error cost or risk | This unit, section 3 [working] |
| Reason to use; reason to avoid | A role card's measure a feature moves the right way, or a step it removes; the wrong way, or a step it adds | This unit, section 3 [working] |
| Touched card | A role card whose work a feature changes | This unit, section 3 [working] |
| Settlement | A change to a feature, or another capability, that removes its cost to the losing card | This unit, section 3, after SCE13 §4 [working] |
| Serves both; buyer only; user only; neither | The four kinds of feature, by the user test and the buyer test | Brief; tests this unit's, section 3 [working] |
| Labour time; training time; error cost; risk | The four terms a buyer card recognises a floor gain in | Brief; this unit, section 4 [working] |
| Loaded hourly cost | The cost of one hour of a person's time, with what the employer pays beyond wages | This unit, section 4 [working] |
| Exposure | The events open to a fault, times the days before it is found | This unit, section 4 [working] |
| Conjoint study | A study in which respondents rate whole product profiles and each attribute's weight is inferred | SCE11 §2 [working] |
| Proof of concept | A test of the product on the buyer's own data or processes before the contract | SCE12 §8 [working] |
| Reference call | The buyer's conversation with a customer the vendor names to speak to buyers | SCE12 §7 [working] |
| Site visit | The buying committee's visit to see the product running at a reference customer's operation | SCE12 §7 [working] |
| Seam | A point where one system hands a fact to another and stops being the place that changes it | SCE10, course term [working] |
| Second record | A record kept beside the system by the people who use it | SCE13 §5 [working] |

## Sources

No reference was opened by the writer (search off). Each entry below was opened by the filed unit named in brackets, on the date that unit gives, and was read as stated there; the two Grudin entries were found at the unit's fresh check, 29 Nov 2026, and are read as each states; Keil and Tiwana (2006) is listed as not opened and is cited only as Olson et al. report it. The source log (sources.md) gives what each carries here; it holds both Grudin entries as read at the fresh check, 29 Nov 2026, and the Gartner article of 2018 as read at the quality review, 29 Nov 2026. Filed units cited: SCE1 (§§9, 10; map), SCE3, SCE4 (§9), SCE5 (§§2, 4), SCE6 (W26), SCE7 (§8), SCE8, SCE9 (§§3, 4, 13), SCE10 (§§2, 8, 11; deliverable B), SCE11 (§§2, 4, 5, 7; deliverables A to C), SCE12 (§§4 to 8, 10, 11), SCE13 (§§1 to 6; deliverables A to C), SCE14 (§§2, 4, 6, 7; deliverables A to C).

- Acimovic, J. & Graves, S. C. (2015). Making Better Fulfillment Decisions on the Fly in an Online Retail Environment. *Manufacturing & Service Operations Management* 17(1), 34–51. https://doi.org/10.1287/msom.2014.0505 (abstract; opened by SCE9, 27 Nov 2026)
- Bartholdi, J. J., III & Eisenstein, D. D. *Bucket Brigades: A Self-Balancing Order-Picking System for a Warehouse*. 1 August 1996. https://www2.isye.gatech.edu/~jjb/bucket-brigades/papers/bbwh.pdf (opened by SCE5, 24 Nov 2026)
- Bartholdi, J. J., III & Hackman, S. T. *Warehouse & Distribution Science*, release 0.98, revised 28 August 2017. §3.3. https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf (opened by SCE5, 24 Nov 2026)
- Brown, S. A., Massey, A. P., Montoya-Weiss, M. M. & Burkman, J. R. (2002). Do I really have to? User acceptance of mandated technology. *European Journal of Information Systems* 11(4), 283–295. https://doi.org/10.1057/palgrave.ejis.3000438 (abstract, read at https://link.springer.com/content/pdf/10.1057%2Fpalgrave.ejis.3000438.pdf; opened by SCE11, 28 Nov 2026)
- Dijkstra, B. E., Coler, M. & Redeker, G. (2021). The multilingual workplace realities of Polish truckers: A case study in the Netherlands. *Multilingua* 40(5), 589–616. https://doi.org/10.1515/multi-2020-0038 (full text; opened by SCE13's quality review, 28 Nov 2026)
- Gartner. "The B2B Buying Journey". Undated. https://www.gartner.com/en/sales/insights/b2b-buying-journey (opened by SCE11 and SCE12, 28 Nov 2026)
- Gartner. "Gartner Survey Finds That Majority of Technology Purchases Come with High Degree of Regret". Press release, 12 July 2022. https://www.gartner.com/en/newsroom/press-releases/2022-07-12-gartner-finds-that-majority-of-technology-purchases-come-with-high-degree-of-regret (opened by SCE12, 28 Nov 2026)
- Gartner. "How B2B Sales Reps Maximize Customer Interactions". Smarter with Gartner, J. Bryan. 15 August 2018. https://gcom.pdo.aws.gartner.com/smarterwithgartner/b2b-sales-reps-maximize-customer-interactions (a Gartner-hosted address; full article read at this unit's quality review, 29 Nov 2026)
- Gartner. "Magic Quadrant for Warehouse Management Systems". S. Tunstall, D. Klappich, R. Narang. 1 June 2022, ID G00755323. Read by SCE6 in a reprint, 24 Nov 2026; vendors license Gartner's reprints. https://dam.infor.com/api/public/content/d8957bc1ac164bf1843965deeaa7e26a?v=d2e94df6
- Gartner Peer Insights. "Distributed Order Management Systems (Transitioning to Distributed Order Management) Reviews and Ratings". Mandatory features updated July 2025. https://www.gartner.com/reviews/market/distributed-order-management-systems (opened by SCE9, 27 Nov 2026)
- Gartner Peer Insights. "Vehicle Routing and Scheduling Reviews and Ratings". Features updated July 2026. https://www.gartner.com/reviews/market/vehicle-routing-and-scheduling (opened by SCE8, 27 Nov 2026)
- Grosse, E. H. & Glock, C. H. (2013). An experimental investigation of learning effects in order picking systems. *Journal of Manufacturing Technology Management* 24(6), 850–872. https://doi.org/10.1108/JMTM-03-2012-0036 (abstract; opened by SCE5, 24 Nov 2026)
- Grudin, J. (1988). Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces. *Proceedings of the 1988 ACM Conference on Computer-Supported Cooperative Work*, Portland, Oregon, 26–28 September 1988, 85–93. ACM. Full text read at https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf (a university course copy, which prints no venue), 29 Nov 2026; venue, dates and pages as indexed at https://ixdf.org/literature/conference/proceedings-of-the-1988-acm-conference-on-computer-supported-cooperative-work; DOI 10.1145/62266.62273 as indexed by Scilit, not confirmed at the publisher.
- Grudin, J. (1991). Interactive systems: bridging the gaps between developers and users. *Computer* 24(4), 59–69, 1 April 1991. https://doi.org/10.1109/2.76263 (abstract only, as indexed by Scilit, 29 Nov 2026)
- He, J. & King, W. R. (2008). The Role of User Participation in Information Systems Development: Implications from a Meta-Analysis. *Journal of Management Information Systems* 25(1), 301–331. https://jmis-web.org/articles/493 (abstract on the journal's editorial site; DOI not confirmed at the publisher; opened by SCE11, 28 Nov 2026)
- Howcroft, D. & Light, B. (2008). IT consultants, salesmanship and the challenges of packaged software selection in SMEs. *Journal of Enterprise Information Management* 21(6), 597–615. https://doi.org/10.1108/17410390810911203 (abstract; opened by SCE11, 28 Nov 2026)
- Howcroft, D. & Light, B. (2010). The Social Shaping of Packaged Software Selection. *Journal of the Association for Information Systems* 11(3). https://doi.org/10.17705/1jais.00224 (abstract, read at https://aisel.aisnet.org/jais/vol11/iss3/2; opened by SCE11, 28 Nov 2026)
- Info-Tech Research Group. "ERP Vendor Demonstration Script Template". H. Kwok. Published 10 April 2023, last modified 15 October 2026. https://www.infotech.com/research/erp-vendor-demonstration-script-template (public page; opened by SCE12, 28 Nov 2026)
- Info-Tech Research Group. "Master the Enterprise Application Vendor Demo". A. Hay. Published 18 December 2007, last modified 3 April 2012. https://www.infotech.com/research/master-the-enterprise-application-vendor-demo (opened by SCE12, 28 Nov 2026)
- Keil, M. & Tiwana, A. (2006). Relative importance of evaluation criteria for enterprise systems: a conjoint study. *Information Systems Journal* 16, 237–262 (as given in Olson, Johansson and de Carvalho 2012, reference 22; title, authors, journal and year also in the Sciweavers index). The article was not opened; its findings are cited only as Olson et al. report them (flag F131).
- Kull, T. J., Barratt, M., Sodero, A. C. & Rabinovich, E. (2013). Investigating the Effects of Daily Inventory Record Inaccuracy in Multichannel Retailing. *Journal of Business Logistics* 34(3), 189–208. https://doi.org/10.1111/jbl.12019 (author's version, full text, read at https://core.ac.uk/download/213060804.pdf; opened by SCE4, 24 Nov 2026)
- Olson, D. L., Johansson, B. & de Carvalho, R. A. (2012). A Combined Method for Evaluating Criteria When Selecting ERP Systems. In C. Møller & S. Chaudhry (eds.), proceedings of CONFENIS 2011, Lecture Notes in Business Information Processing vol. 105, 64–74. https://doi.org/10.1007/978-3-642-28827-2_5 (read in full at https://rd.springer.com/content/pdf/10.1007/978-3-642-28827-2_5.pdf; opened by SCE11, 28 Nov 2026; cited for its report of Keil and Tiwana)
- US Bureau of Labor Statistics. Job Openings and Labor Turnover Survey, news release for September 2026, 3 November 2026, Table 3. https://www.bls.gov/news.release/archives/jolts_11032026.htm (opened by SCE13's quality review, 28 Nov 2026)
- US Government Accountability Office. *Standards for Internal Control in the Federal Government*, GAO-25-107721, May 2025. https://www.gao.gov/products/gao-25-107721 (product page; para. 10.04 read in a copy at https://www.thompsongrants.com/sites/grants/files/advisory_files/gao-25-107721.pdf; opened by SCE5, 24 Nov 2026)
- van de Weerd, I., Vollers, P., Beerepoot, I. & Fantinato, M. (2019). Workarounds in Retail Work Systems: Prevent, Redesign, Adopt or Ignore? *Proceedings of the 27th European Conference on Information Systems (ECIS)*, Stockholm & Uppsala. https://aisel.aisnet.org/ecis2019_rp/183 (full text read at https://dspace.library.uu.nl/bitstream/handle/1874/384797/ECIS2018_Workarounds_in_Retail_V2.pdf?sequence=1; opened by SCE10, 28 Nov 2026)
- Venkatesh, V. & Davis, F. D. (2000). A Theoretical Extension of the Technology Acceptance Model: Four Longitudinal Field Studies. *Management Science* 46(2), 186–204. https://doi.org/10.1287/mnsc.46.2.186.11926 (abstract; opened by SCE11, 28 Nov 2026)
- Verville, J. C. & Halingten, A. (2002). A qualitative study of the influencing factors on the decision process for acquiring ERP software. *Qualitative Market Research: An International Journal* 5(3), 188–198. https://doi.org/10.1108/13522750210432995 (abstract; opened by SCE11, 28 Nov 2026)
- Washington State Department of Enterprise Services. "Request for Information (RFI): Asset Management Software Solution". 7 February 2024. https://des.wa.gov/sites/default/files/2024-02/FPS-asset-management-software-RFI.pdf (opened by SCE12, 28 Nov 2026)

## Unsure list

# Unsure: SCE15

1. Every reading is a filed unit's: the quotations from Brown et al., Verville and Halingten, Howcroft and Light (2008), He and King, Kull et al., Grosse and Glock, Bartholdi and Eisenstein and Info-Tech are as SCE4, SCE5, SCE11 and SCE12 extracted them; none was re-read with search off.
2. Keil and Tiwana (2006): the order and significance of effects (126 responses) are Olson et al.'s report, p. 67, as SCE11 read it; the original was not opened, and its title and journal are not given in Sources.
3. Grudin (1991): listed from the seed bibliography's Crossref record only; whether it describes the chooser-user gap at all is not known to this unit.
4. BLS JOLTS (3.9 total separations per 100, September 2026) is a monthly, seasonally adjusted rate for transportation, warehousing and utilities, as SCE13's quality review read Tables 3 and 4; the "about 5.5 a month for 140 staff" line is this unit's arithmetic on it.
5. Gartner's 17% and "5% or 6%" figures come from an undated page, as SCE12 read it; they may predate the reading by years (SCE11 unsure 8).
6. Gartner Peer Insights' vehicle routing market: that dispatch and real-time, dynamic and static routing are mandatory features is SCE8's reading (as SCE13 card 4 repeats it); this unit did not see the page.
7. Venkatesh and Davis: "result demonstrability" is one of the cognitive factors as SCE11 lists them from the abstract; no claim is made from it about demonstrations.
8. The Washington RFI's 50-minute virtual demonstration is SCE12 §6's reading of section 4 of the RFI; it is one public buyer's practice, used only to say a demonstration runs under an hour there.
9. The four kinds, the two tests, the settlement rule and the demonstration types D1 to D4 and W1 to W6 are this unit's working constructions from SCE12 §6 and the cards; a checker may read some type's reason as a stretch of SCE12's inference.
10. Figures were rendered with viz.py copied into a scratch folder with a stub theme.css (only --topo-grow); the scratch copy was deleted; drawing at filing may differ in styling.

Object: the scripted demonstration, sections 2, 5 and 6

Fresh check 2026-11-29 (claude-opus-5-5): fix · 1 error, 6 should-fix, 6 minor; report `audits/supply-chain-execution/fresh-check-SCE15.md`. Quality review 2026-11-29 (claude-opus-5-5): fix · 1 error, 5 should-fix, 10 minor; report `audits/supply-chain-execution/quality-review-SCE15-2026-11-29.md`; all findings applied but two held (a duplicate unsure-list heading, the He and King DOI).
