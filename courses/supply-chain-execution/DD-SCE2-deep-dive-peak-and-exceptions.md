---
code: DD-SCE2
title: "Deep dive: peak and exceptions"
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-29
search: off
intro: The course's last unit. What peak is at a retailer, a food distributor and a logistics provider, and what it changes in volume, staffing and tolerance for failure, from the case register and the filed units' sources; temporary staff and what the research on learning in picking work found, with its settings; what a site does before peak (freezes, devices, layout, rehearsals), each sourced or marked; eight daily exceptions across the order, warehouse and transport systems (a truck that does not arrive, a short or damaged delivery, a short pick, an order changed after picking, a count that does not match, a carrier refusing a load, a missed cut-off, an outage), each with who sees it first, by which means, how soon, who can fix it and what they need; working when the system is down; how exceptions are measured; what follows for software. Deliverable: an exception catalogue of 24 rows across Corvane, Ostrel Foods and Tandric Logistics (fictional) on the course's role cards, one new role card for Tandric's floor operator, a peak readiness checklist for Corvane, the Deep-dive rows of SCE18's memo template for parts 1 and 7, the templates and glossary lines. Written 29 Nov 2026 by Opus 5.5 with search off: every source is cited as the filed unit that opened it read it. Fresh check by a second Opus 5.5 agent (fix: 1 error, 8 should-fix, 15 minor) and a quality review by a third (fix: 0 errors, 8 should-fix, 10 minor), both applied before filing. Known gaps: no filed unit opened a source that measures peak volume in any sector, the share of agency staff in warehouses or the time a new worker takes to reach standard (F50; the fresh check added one US occupational figure and one learning study, section 2), change freezes, peak rehearsals, testing or close support (F184), the frequency or handling of system outages, or the time any exception takes to reach the person who can fix it; those lines are working descriptions or this unit's inference, and say so.
---

# DD-SCE2 · Deep dive: peak and exceptions

SCE4 traced how a stock record goes wrong, SCE5 and SCE13 carded the people, and SCE10 named the handoffs that break. This unit puts them under load. It asks, of the things that go wrong every day, who finds out first and who can put them right, and then what changes when, at Corvane (fictional), web volume quadruples and up to nearly half the people are new to the site.

Grades follow SCE1's key (section 10 there): every claim that carries a number, a mechanism or a recommendation ends with [independent], [analyst], [vendor-reported] or [practice]. A line marked as this unit's inference, reading, arithmetic or a working description carries no grade. Case facts are marked [register]. Search was off: every source below was opened by a filed unit and is cited "as SCEn read it", with that unit's reading (abstract, full text, page) and grade; the writer re-read nothing, and three sources added by this unit's fresh check (29 Nov 2026) are marked so. Where no filed unit opened a source for a point the brief asks for, the unit says so.

An **exception** is an event in which the physical work and the plan or the record part company, so that someone must act outside the normal flow (working definition, built on SCE10's seams and SCE4's record errors; no source opened defines it). The course's rule from SCE10 §7 holds throughout: the system that records the physical event owns the fact of the event, and the system that decides from it owns the decision (course's working rule).

## 1. What peak is, and what it changes

A **peak** is a period in which the work an operation must do rises well above its normal level (working definition). No filed unit opened a source that measures peak volume or staffing in retail, food distribution or logistics services (SCE5 §2), and no common claim on the course's list concerns peak. Each peak's shape is the register's; the sources give only the mechanisms they measured.

**Retail: Corvane (fictional), a fashion retailer.** Peak runs from mid-November to early January, with web volume about four times a normal week; the distribution centre adds a third shift and goes from about 140 staff to about 260, the difference from agencies [register]. A daily peak is likely too: of a consumer-electronics manufacturer's European distribution centre, Kim's report states that "Such cut-off rules induce order peaks just before the cut-off time" and imbalanced workloads ([Kim, 2018, report version](https://repub.eur.nl/pub/112492), as SCE3 §8 read it) [practice]; applying it to a fashion retailer's web orders is this unit's inference, and Corvane's cut-off times are not in the register (SCE3 §8).

**Food: Ostrel Foods (fictional), a food distributor.** Its demand has a strong weekly pattern, holiday peaks and supplier promotions several times a year, and chilled items have shelf lives counted in days [register]. The register gives no size for its peaks. Two features change what a peak means there, as this unit's reading of the register: every night is a short peak, because picking starts in the evening after a late-afternoon cut-off for delivery next morning; and a chilled line that misses its vehicle cannot simply wait a day. Picking in the cold has one study behind it: from warehouse-system log data on 514,953 storage-location visits by 40 pickers in one German grocery retailer's frozen-food warehouse at −21 °C, Ranasinghe, Loske and Grosse found a horizontal S-shaped relation between work time since a rest break and picking time, with longer breaks associated with more fluctuation ([2025](https://doi.org/10.1016/j.ijpe.2025.109560), full text, as SCE13 §6 read it) [independent: one site, observational]. The authors also write that, despite protective clothing, prolonged exposure "can lead to cold stress" (as SCE13 §6 read it). EU-OSHA's OSHwiki gives chilled rooms as typically +1 to +5 °C and frozen storage as −20 to −30 °C, and advises work-rest cycles with recovery in warmer spaces ([Van den Broek, "Working in the cold", OSHwiki, published 30 Oct 2025, updated 8 Jan 2026](https://oshwiki.osha.europa.eu/en/themes/working-cold), read by the fresh check, 29 Nov 2026) [practice: an agency's knowledge page, Europe]. Whether peak hours in Ostrel's chilled zone change breaks is not in the register.

**A provider: Tandric Logistics (fictional).** The register gives Tandric no peak, only how it is paid: by activity for warehousing and at a margin on freight [register]. On DD-SCE1 §2.3's reading of the filings it opened, under activity pricing the provider carries cost risk and its revenue moves with the client's volume. As this unit's reading, a provider's peak is then the sum of nine clients' peaks in one building, two of them online sellers needing single-item picking [register]; whether the nine share one labour pool is not in the register. In Jamili, van den Berg and de Koster's model of a shared multi-client warehouse, whether to share labour and pick space depends largely on the clients: low-demand clients generally did better sharing all resources, high-demand clients with all resources dedicated ([2025](https://doi.org/10.1080/24725854.2024.2322097), abstract, as DD-SCE1 §4 read it) [independent: a model study; the abstract gives no figures]; applying it to Tandric's mix is this unit's inference, as in DD-SCE1 §4. On the freight side, carriers refuse more when capacity is short: across 1,933,299 US dry-van long-haul loads from 71 shippers, the average weekly share of loads accepted by the primary carrier was 81.9% in a soft market (April 2016 to April 2017) and 68.5% in a tight one (October 2017 to September 2018), and the average accepted price after a refusal was 1.009 (soft) and 1.182 (tight) times the price on acceptance ([Acocella, Caplice & Sheffi, 2020](https://doi.org/10.1016/j.tre.2020.102073), full text, as SCE7 §4 read it) [independent]. Those are year-long market phases in the US; that a seasonal peak tightens capacity the same way is this unit's inference, untested.

| | Volume | Staffing | Tolerance for failure |
|---|---|---|---|
| Corvane (fictional) | Web about four times a normal week, mid-November to early January [register]; a daily peak before each cut-off (Kim) [practice; applied by inference] | About 140 to about 260, the difference from agencies; a third shift [register] | A fault live for the same number of days exposes about four times as many web orders (SCE15 §4, that unit's arithmetic); go-live is planned after peak [register, added by SCE16] |
| Ostrel Foods (fictional) | Holiday peaks and promotions; size not in the register [register] | Not in the register | Chilled shelf lives counted in days [register]; a missed vehicle is a missed day (reading) |
| Tandric Logistics (fictional) | Not in the register; nine clients' volumes in one building [register] | Not in the register; shared labour is a design choice in one model study (Jamili et al.) [independent] | Revenue and cost move with volume under activity pricing (DD-SCE1 §2.3, reading); refusals rise in a tight freight market (Acocella et al.) [independent] |

```viz
{"kind": "bars", "title": "Corvane's centre (fictional): a normal week against peak", "mode": "grouped", "unit": "", "series": [{"name": "Normal week", "tone": 2}, {"name": "Peak", "tone": 4}], "rows": [{"label": "Staff", "values": [140, 260]}, {"label": "Handhelds", "values": [150, 270]}, {"label": "Web lines reported short a week", "values": [30, 120]}], "caption": "Sections 1, 3 and 4.3 of this unit. Case register only, fictional, never a benchmark: staff from the register; 150 owned handhelds plus 120 rented for peak, added by SCE16; 30 shorts a week, added by SCE18, and about 120 in peak, SCE18's arithmetic on the register's fourfold web volume, an untested assumption."}
```

## 2. Temporary staff: how fast they must become useful

**The need.** At Corvane about 120 agency staff join each peak [register, added by SCE16, that unit's arithmetic on the register's 140 and 260], and all of them learn the work if every agency worker is new to the site (SCE15 §4, that unit's arithmetic), and the cost model of SCE16 assumes 2 hours of training per agency starter each peak [register, case assumption added by SCE16]. A **time to standard** is how long a new worker takes to reach the work standard, the expected rate for a task (SCE5 §4; working definition). No filed unit opened a training time or a time to standard for warehouse roles across sites (SCE5 §2; flag F50). On the share of temporary staff, this unit's fresh check found one US figure, seen from the other side: laborers and hand freight, stock, and material movers "made up 17 percent of all national temp employment by 2018" ([Luo, Mann & Holden, *Monthly Labor Review*, February 2021](https://www.bls.gov/opub/mlr/2021/article/temp-help.htm), page read by the fresh check, 29 Nov 2026) [independent: US, one occupation, all industries]. That is the occupation's share of temporary-help work, not the share of temporary workers in warehouses; no figure for that share, and no European figure, was found.

**What the research on learning found, with its setting.**

- **Learning occurs and can be modelled.** In an experimental study at one manufacturer of household products, Grosse and Glock found that "learning occurs in order picking"; several learning-curve models fitted the data and two gave unrealistic results ([2013](https://doi.org/10.1108/JMTM-03-2012-0036), abstract, as SCE5 §2 read it) [independent: one site; the abstract gives no learning rates].
- **Search is where experience shows.** In online and multichannel retail fulfilment with chaotic storage, where dissimilar items share one location, Batt and Gallino found pick times rose by as much as 16% as search got harder and that the rise was smaller for experienced pickers; in simulation, assignment and routing that used picker experience could raise productivity by about 5% ([2019](https://doi.org/10.1287/mnsc.2018.3059), abstract, as SCE3 §9 read it) [independent; the abstract states no sample].
- **A work method can need almost no training.** At one chain retailer the authors described the bucket-brigade rule in fifteen minutes and "within a half-hour they were picking comfortably"; they write that temporary workers "can become productive more quickly" under the method ([Bartholdi & Eisenstein, 1996](https://www2.isye.gatech.edu/~jjb/bucket-brigades/papers/bbwh.pdf), as SCE5 §2 read it) [practice: one site, the authors' report].
- **An incentive moves the starting point, not the learning rate.** In controlled field-lab experiments in two case studies, Sgarbossa, Glock, Grosse, Calzavara and de Koster found that a monetary incentive on picking time and errors improved picking time but not pick quality, and that "The incentive influences initial productivity, but not the learning rate" ([2022](https://doi.org/10.1108/IJOPM-11-2021-0730), abstract, read by the fresh check, 29 Nov 2026) [independent: experiments; the abstract states no sample].

None measures how long a new worker takes to learn a screen or device, the gap SCE15 §4 found too. Applying Batt and Gallino's finding to Corvane's web picking in peak is this unit's inference, and holds only if Corvane's web locations mix dissimilar items, which the register does not say.

**Turnover.** In the United States, total separations in transportation, warehousing and utilities were 3.9 per 100 employees in September 2026, seasonally adjusted and preliminary ([BLS, JOLTS release of 3 November 2026, Table 3](https://www.bls.gov/news.release/archives/jolts_11032026.htm), as SCE13 §6 read it) [independent: US only, one month, an industry group wider than warehousing]. No European figure was opened. Whether agency workers in a given country must be paid or treated like permanent staff is a question for that country's labour ministry or inspectorate (SCE5 §2).

## 3. What a site does before peak

The brief names four preparations.

**Freezes on change.** A **change freeze** is a period in which no change is made to systems, rules or layout (working definition). No filed unit opened a source that describes change freezes in execution operations. The case points the other way for one kind of change: Oskar changes Corvane's order rules before each season and before peak [register, added by SCE9], three change windows a year (SCE15, that unit's arithmetic). A rule changed just before peak runs first at four times the volume (reading of SCE15 §4's exposure arithmetic). Going live with a new system is the largest change of all, and Corvane's go-live is planned after peak [register, added by SCE16]; no source opened says how far from a peak a go-live should be (SCE14 §2.7).

**Extra devices.** Corvane owns 150 handhelds and rents 120 more for peak, 270 in all [register, added by SCE16; the total is this unit's arithmetic]. No source opened gives device counts per worker, and no filed unit searched shared devices: log-in per shift and one person's settings on another's device are "not searched here" (SCE13 §6).

**Layout changes.** **Slotting** is the placement of SKUs in locations; Bartholdi and Hackman's aims include putting popular or heavy items at waist level (ch. 9, as SCE4 §6 read it) [practice], and de Koster, Le-Duc and Roodbergen name the weakness of placing fast movers nearest the depot: demand and the assortment keep changing, so each change means "a large amount of reshuffling of stock" ([2007, §4](https://doi.org/10.1016/j.ejor.2006.07.009), as SCE4 §6 read it) [practice]. A re-slot before peak is a move transaction for every unit moved, and a move is where a location record can split (SCE4 §6, that unit's inference); Carla counts locations after re-slots at Corvane [register, added by SCE4]. Restocks can be made on another shift, when timing is less critical (Bartholdi & Hackman §8.2, as SCE3 §10 read it) [practice], so replenishment ahead of release is one way to move work out of the hours before a cut-off (SCE3 §8, that unit's inference).

**Rehearsals.** No filed unit opened a source on peak rehearsals, or on how execution systems are tested (SCE14 §2.5; flag F184, still open). The nearest the course has is SCE14's working description of a complete test: an order passed from receipt to shipment confirmation and, at a provider, to the activity record the client is billed from. What one public buyer put in writing is an availability target: its requirements for food distribution software set 99.98% ([Mississippi Department of Education, RFP 4459, Attachment A](https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf), as SCE12 §4 read it) [practice: one public buyer]. Training before peak commonly fails in SCE14's way: the people trained are not the people on shift (SCE14 §2.6, working).

## 4. The daily exceptions

Each exception below follows the course's operations pattern: the event, who sees it first and how, how soon, who can fix it with what, how it fails, and the measure. **Time to know** is the time from the event to the moment a person can know of it (working definition). No filed unit opened a source that measures it, so the times given are the point at which knowledge can first arrive (this unit's reading); the one figure is the case's.

### 4.1 A truck that does not arrive

**Event.** A supplier's truck misses its appointment at the receiving dock, or a carrier's vehicle misses its collection. "It is not unusual for warehouses to schedule trucks to within 30-minute time windows" (Bartholdi & Hackman §3.1, as SCE2 §3.2 read it) [practice].

**First to know.** Whoever holds the dock: at the end of the window, by an empty door. Neither Corvane's nor Ostrel's register entry names the person who books appointments or assigns doors (SCE2 §3.2). For an outbound collection, the shift with the staged goods, at the collection time. **What the software holds.** The appointment calendar and the door assignment, in the warehouse system where it holds them (SCE2 §3.2; for the operation's own doors, SCE10 §7's placement), so a missed inbound truck shows in the system only if it was booked (this unit's reading).

**Who can fix it, with what.** Inbound, the buyer who owns the supplier, with the supplier's contact and the list of orders waiting on the goods (working; at Ostrel, buyers each own a set of suppliers [register, from the planning course]). Outbound, for bought freight, the person who tenders: the shipper re-offers the load down its **routing guide** (the ordered list of backup carriers per lane, section 4.6) and then to the **spot market**, where the price is set load by load (Acocella et al., as SCE7 §3 read it) [practice: the paper's description].

**How it fails.** Unbooked or late trucks queue at the gate or take a door planned for another (SCE2 §3.2, named, not measured). The reverse case is measured from the driver's side: in the US regulator's 2014 study, drivers met detention, delay in the start of loading or unloading, at about 1 in 10 stops, averaging 1.4 hours beyond a 2-hour standard ([FMCSA, last updated 3 Oct 2025](https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations), as SCE7 §9 read it) [practice: the agency's summary; sample not stated on the page].

**Measure.** On Time Receipts - Supplier (WERC's name, as SCE2 §8 read it) [practice]; on-time pickup (SCE7 §11, the course's definition).

### 4.2 A short or damaged delivery

**Event.** Goods arrive with fewer units than the notice says, or damaged. At receipt, product is inspected and exceptions noted, "such as damage, incorrect counts, wrong descriptions" (Bartholdi & Hackman §3.1, as SCE2 §3.4 read it) [practice]. At the other end, the consignee checks what the driver delivers.

**First to know.** The receiving checker, at the count, by comparing what arrived with the order and the notice (SCE2 §3.4). Where pallets carry GS1 labels, a scanned SSCC (Serial Shipping Container Code) should match the information in the despatch advice ([GS1, Logistic Label Guideline, release 1.3, July 2019](https://gs1.org/standards/gs1-logistic-label-guideline), as SCE10 §3 read it) [independent], so a missing logistic unit (a pallet or case with its own SSCC) can show at the scan; a short inside a unit still needs the count (this unit's reading). At delivery to a customer, the consignee and the driver, at the door.

**Who can fix it, with what.** On the stock record, the inventory controller; on the money, whoever claims against the supplier or the carrier (working). For international road carriage under the CMR, if the consignee takes delivery without a **reservation**, a notice of loss or damage (at delivery if apparent; in writing within seven days, Sundays and public holidays excepted, if not apparent), taking delivery is prima facie evidence that the goods arrived as the consignment note describes ([CMR, Art. 30(1)](https://treaties.un.org/doc/Treaties/1961/07/19610702%2001-56%20AM/Ch_XI_B_11.pdf), as SCE7 §6 read it) [independent, for what the text says]. Europe and other CMR states only; whether a claim lies is a question for the claims handler and counsel.

**How it fails.** A count accepted without checking puts an error into the record that every later promise inherits (SCE2 §3.4, that unit's inference); a signature without a check weakens a later claim (SCE7 §6, inference from Art. 30). At Ostrel the failure is at the customer's door: drivers return with refused goods, recorded on a paper note only on some routes [register; SCE10 deliverable B row 8].

**Measure.** Percent of Supplier Orders Received Damage Free (WERC's name, as SCE2 §8 read it) [practice]; claims ratio (SCE7 §11, the course's).

### 4.3 A short pick

**Event.** A **short pick** finds less at the location than the line asks for (SCE3 §10). The record shows stock the shelf lacks (phantom stock), or the pick face holds less than the line.

**First to know.** The picker, at the empty location, on the handheld; the warehouse system knows when the picker reports it, and the order system only when a message carries it across (SCE10 §8, that unit's reading). Time to know for the picker: the moment of the pick.

**Who can fix it, with what.** The order: whoever runs the order exceptions re-sources, cancels or tells the customer (SCE10 deliverable B row 3; SCE9 card 3, working). The record: the inventory controller counts the location and adjusts it, which needs the transactions since the last count and an approver other than the person who counted or picked; the internal-control standard SCE5 opened lists separating "the responsibilities for authorizing transactions, processing and recording them, reviewing the transactions" and physical control over inventories ([GAO-25-107721, para. 10.04](https://www.gao.gov/products/gao-25-107721), as SCE5 §1.3 read it) [independent, for what the text says]; its use in a warehouse is SCE5's inference. In the case, Corvane's centre has 30 web lines reported short in a normal week, about 120 in peak on SCE18's untested arithmetic, and a short-picked location is counted on average 3 days after the short [register, case assumptions added by SCE18].

**How it fails.** The short is confirmed as full, so phantom stock persists while the order ships short (SCE4 §4); the short is reported and not passed back, so the order shows lines that will never ship (SCE10 §2, inference). Until the count, the next order can be promised the same phantom units (SCE4 §9, inference).

**Measure.** Backorders as a percentage of total lines and order picking accuracy (WERC's names, as SCE4 §10 read them) [practice].

### 4.4 An order changed after picking

**Event.** The customer cancels or changes an order whose work is already released, picked or packed, or the plan the picking was released to changes.

**First to know.** The person who takes the change: a customer service agent for a consumer; for a client of a provider, the system that receives its message. X12's 940 Warehouse Shipping Order lets a **depositor** (the owner of goods held in a warehouse) tell a warehouse to make a shipment, to confirm one, or to change or cancel one sent earlier ([X12, 940](https://x12.org/node/4444), as SCE10 §2 read it) [independent, for what the standard says]. The people holding the work learn of it only if the change reaches their screen: a change is easy before release and hard after it, because after release the order is work on someone's device (SCE9 §8, working description).

**Who can fix it, with what.** The supervisor of the shift holding the work, who needs to know which tote, cart, cage or parcel carries the order (working); whoever owns the interface, if the change never arrives (SCE10 deliverable B row 2). At Ostrel the change is the planner's: when Sofia changes a route after picking has begun, Ilse sees it first at staging and moves cages [register, added by SCE10].

**How it fails.** The cancellation reaches the order system and not the location, so the parcel ships and comes back as a return (SCE9 §8, inference).

**Measure.** Cancellation rate and late changes, those received after release (SCE9 §8, the course's definitions).

### 4.5 A count that does not match

**Event.** A counter finds a quantity that differs from the record.

**First to know.** The counter, at the location, on a handheld (SCE5 card 3, working). Time to know is the time to the next count of that location, which the count plan sets: on a schedule, at a zero or low balance, after a short, after a move (SCE4 §5, that unit's working list).

**Who can fix it, with what.** The inventory controller investigates and adjusts with a reason code, with approval above a value or quantity limit (SCE4 §5's working arrangement, unsourced). What they need is the history of the location since the last count. Records drift between counts: in the ECR report's experiment at one retailer, "negative inaccuracies clearly accumulate over time" ([Rekik, Syntetos & Glock, October 2019](https://orca.cardiff.ac.uk/142664/1/84486%20ECR%20Inventory%20Inaccuracy%20Report.pdf), as SCE4 §5 read it) [independent: stores]. Which locations to count is measured in stores too: rules favouring high activity or past errors found over twice the discrepancies random selection found, and ranking by low recorded stock found over eight times the unknown out-of-stocks ([DeHoratius et al., 2023](https://doi.org/10.1287/msom.2022.1119), full text, as SCE4 §5 read it) [independent: ten stores of one drugstore chain]. Applying either to a warehouse is this unit's inference.

**How it fails.** An adjustment made to match a miscount makes a correct record wrong (SCE4 deliverable A, cause 4.3). In a multi-client warehouse, every record needs its owner, because two clients may stock the same product code (SCE4 §1, working); who may approve an adjustment to a client's stock is a question for the contract. The order system's sellable figure is computed from the warehouse's location records (SCE10 §7, the course's placement), so an adjustment changes what can be promised (this unit's reading).

**Measure.** Inventory Count (Percent by Location) (WERC's name, as SCE4 §10 read it) [practice], with SCE4's four questions: by what unit, with what tolerance, netted or absolute, counted how.

### 4.6 A carrier refusing a load

**Event.** The carrier offered a load (**tendered** it) rejects it. Both studies below are of US truckload; applying the cascade to Europe is SCE7 §3's inference. In US for-hire truckload contracts "there is typically no legally binding obligation or penalty for either party to offer or accept a load" ([Scott, Parker & Craighead, 2017](https://doi.org/10.1287/trsc.2016.0677), abstract, as SCE7 §3 read it) [practice: the abstract's description of the market].

**First to know.** The person who tendered, from the carrier's answer: an X12 990, a portal, or a call (SCE8 §5); with no answer, at the tender's deadline (working).

**Who can fix it, with what.** The same person, with the routing guide and the spot market (section 4.1). Spot is dearer: in one large national shipper's data, spot truckload prices averaged about 62% above contract rates (Scott et al., abstract, as SCE7 §3 read it) [independent]. A shipper with its own fleet has no tender to refuse (SCE7 §8).

**How it fails.** The guide runs out and the load moves late or at spot (SCE7 §10).

**Measure.** Primary carrier acceptance ratio and its complement, the tender rejection rate (Acocella et al.'s definition and the course's, SCE7 §11) [practice]; backup premium (Acocella et al.) [practice].

### 4.7 A missed cut-off

**Event.** The vehicle leaves without an order, which waits for the next departure (SCE3 §8). An **order cut-off** is the latest time an order is accepted for a given dispatch (SCE3 §8, working definition).

**First to know.** The shift supervisor or team lead watching the backlog against the departure, before the departure if the screen shows progress by vehicle, at the departure if it does not (reading of SCE13 card 2 and DD-SCE1 card 17; Tobias has no card). The customer learns at the promised date unless told.

**Who can fix it, with what.** Before the departure, the supervisor, by moving people or holding the vehicle; after it, whoever keeps the promise, by re-promising and telling the customer (working). When the number and timing of waves are not planned systematically, missed orders result ([Çeven, 2013](https://etd.auburn.edu/handle/10415/3716), abstract, as SCE3 §10 read it) [practice].

**How it fails.** Orders arriving in the pre-cut-off peak meet a fixed departure (Kim, as SCE3 §10 read it) [practice].

**Measure.** On-time shipments (WERC's name, as SCE3 §12 read it) [practice]; routes picked complete by departure (Ilse's measure, SCE13 card 2, working).

### 4.8 A system or network outage

**Event.** A system, its devices or the network between systems stops. No filed unit opened a source on how often execution systems or networks fail.

**First to know.** The people on devices, at their next task: a handheld that shows nothing, a label that will not print (working). Messages across seams stop silently, so the systems on the other side may not know (reading of SCE10 §8).

**Who can fix it.** It depends on who runs the system. In NIST's definition of software as a service, the customer "does not manage or control the underlying cloud infrastructure including network, servers, operating systems, storage" ([Mell & Grance, NIST SP 800-145, 2011](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf), as SCE6 §3 read it) [independent, for what the standard defines], so on a subscription the fix for the cloud infrastructure is the provider's, while the site's own handhelds, printers and local network stay the customer's; on the customer's own servers the whole fix is the customer's IT and its vendor's support (this unit's inference). Corvane's warehouse system runs on its own servers, near the end of its vendor's support [register].

**Measure.** An availability target, where the contract sets one (Mississippi RFP 4459, as SCE12 read it) [practice: one public buyer]. No source opened measures downtime at sites.

```viz
{"kind": "matrix", "title": "Where each exception is first recorded, and where the fix is decided", "cols": ["Warehouse system", "Order system", "Transport system or carrier", "Outside any system"], "rows": [{"label": "4.1 Truck does not arrive", "tone": 3, "cells": ["dock, if booked", null, "tender, collection", "the gate"]}, {"label": "4.2 Short or damaged delivery", "tone": 3, "cells": ["receipt", null, "reservation", "the door"]}, {"label": "4.3 Short pick", "tone": 4, "cells": ["recorded", "decided", null, null]}, {"label": "4.4 Order changed after picking", "tone": 4, "cells": ["work to stop", "recorded", null, "the call"]}, {"label": "4.5 Count does not match", "tone": 4, "cells": ["recorded, decided", "sellable figure", null, null]}, {"label": "4.6 Carrier refuses a load", "tone": 5, "cells": [null, null, "recorded, decided", "the call"]}, {"label": "4.7 Missed cut-off", "tone": 5, "cells": ["backlog", "re-promise", "departure", null]}, {"label": "4.8 Outage", "tone": 1, "cells": ["stops", "stops", "stops", "paper"]}], "caption": "Section 4 of this unit: for each of the eight exceptions, where the event first shows (in a system, or outside any: the gate, the door, a call, paper) and the system in which the fix is decided, read by SCE10 section 7's working rule (the system that records the physical event owns its fact; the one that decides from it owns the decision). The placements are this course's working readings of SCE2, SCE3, SCE4, SCE7, SCE9 and SCE10, not a source's."}
```

## 5. Working when the system is down

No filed unit opened a source on downtime procedures; what follows is inference, marked as such.

**Every move made off the system is a record owed to it.** Bartholdi and Hackman's rule is that product should be "scanned at all key decision points" so that the record keeps up with the goods (ch. 3, as SCE1 §2 read it) [practice]. Work done on paper during an outage breaks that rule for every pick, put-away and receipt, so each must be keyed in afterwards (inference). Keying is itself an error source: SCE10 §3 names a label re-keyed from a carrier's portal as a failure at the warehouse-to-transport seam (citing SCE3 deliverable C's reading of the register).

**What a fallback has to carry** (working description): a printed list per picker with location, item, quantity and order; the order of work by departure; a way to mark what was done; and a log of every move, to be keyed back in before new work is released on the restored system, so the next promise is not made from a record hours behind.

**Paper already exists in the case.** Ostrel's refused goods come back on paper delivery notes on some routes (section 4.2) [register]. A paper form a site still uses every day is the one its people already know (inference).

**A second record can outlive the outage.** In one Dutch supermarket chain, interviews in four stores and a survey of 292 team managers confirmed workarounds such as "Using a shadow administration for restocking planning" (159 respondents) and "Still using the previous, outdated platform" (247) ([van de Weerd et al., 2019](https://aisel.aisnet.org/ecis2019_rp/183), full text, as SCE10 §11 read it) [independent: stores, one chain]. The study is not about outages; that a fallback list kept after recovery becomes such a second record is this unit's inference.

## 6. How exceptions are measured, if they are

The measures the filed units opened count some exceptions; the one that times an exception is detention, the driver's wait beyond a 2-hour standard (FMCSA, section 4.1), and none times how long an exception takes to reach the person who can fix it.

| Exception | Measure opened | Whose name or definition | Grade |
|---|---|---|---|
| Truck does not arrive | On Time Receipts - Supplier; on-time pickup; detention | WERC's name; course's; FMCSA's 2014 study | [practice] |
| Short or damaged delivery | Percent of Supplier Orders Received Damage Free; claims ratio | WERC's name; course's | [practice] |
| Short pick | Backorders as a percentage of total lines; order picking accuracy | WERC's names, definitions the course's (SCE4 §10) | [practice] |
| Order changed after picking | Cancellation rate; late changes | Course's (SCE9 §8) | working |
| Count does not match | Inventory Count (Percent by Location) | WERC's name; definition the course's (SCE4 §10) | [practice] |
| Carrier refuses a load | Primary carrier acceptance ratio; tender rejection rate; backup premium | Acocella et al. 2020; course's | [practice]; values [independent] |
| Missed cut-off | On-time shipments; routes picked complete by departure | WERC's name; Ilse's card | [practice]; working |
| Outage | Availability target | One public buyer's requirement | [practice] |

WERC's survey document gives the names only; the definitions sit in its online tool, which no filed unit found, and it states no sample or values (SCE4 §10) [practice]. Of SCE7's twelve shipment failures, only refusal has been measured in the research that unit opened (SCE7 §10). No source opened records who saw an exception first.

The case has one measure built for an exception: SCE18's memo set a **count yield**, counts after a short that find the record above the shelf over all counts after a short, read by Carla (SCE18 deliverable A, part 7, with a fictional threshold). It shows the form: a measure of an exception names the event, who reads it and when.

## 7. What follows for software

- **The first to know is usually on the floor, at a scan or a door; the fixer is usually at a desk.** In the catalogue below the first to know is a picker, counter, checker, driver or dock in most rows; eight of SCE13's thirteen cards work mainly at a desktop (SCE13 §1). The exception starts its life at the point of the event (this unit's reading).
- **The exception crosses a seam.** A short pick is known to the warehouse system before any other (SCE10 §8); a cancellation is recorded in the order system and must stop work in the warehouse (SCE9 §8). The message that carries the exception to the system where the fix is decided is product work, because until it arrives the two systems disagree (inference from SCE10 §§7 and 8).
- **Peak multiplies exposure and dilutes experience.** Four times the web orders are exposed to a fault, and up to about 120 of about 260 staff may be new (sections 1 and 2, SCE15's arithmetic); the rise in pick times from hard search was smaller for experienced pickers (Batt & Gallino, as SCE3 read it) [independent: online and multichannel retail fulfilment]. How simple an exception entry must be for a first-week worker is therefore untested (section 2; SCE15 §4).
- **A count raised by the exception is where record errors are found.** Count rules favouring past errors and high activity found the most discrepancies in stores (section 4.5); a count triggered by a short pick is SCE4 §5's inference, untested in any setting opened.
- **A refusal is a transport-system event with a known sequence.** Primary, backups, then spot, and acceptance falls in a tight market (sections 1, 4.6). The guide and the fallback belong in the record the refusal lands in (inference).
- **Time stamps make exceptions measurable.** With no source measuring time to know or to fix, only a record of the event's time, the time it reached the fixer and the time it closed can measure them (inference).

## On a site visit

Look for and ask:

- **Ask a picker to show you how they report a short.** How many steps, and where does it go? Then ask the order desk when it saw the last one (sections 4.3, 7).
- **At the dock, ask who knows a truck is late, and how.** Is there an appointment calendar, and does the transport desk see it (section 4.1)?
- **At receiving, watch one count against the notice.** Is the label scanned and matched, or the count keyed (section 4.2)?
- **Ask what happens to an order cancelled after release.** Who stops the parcel, and how do they find it (section 4.4)?
- **Ask what triggers a count, and how long after a short the location is counted.** Who approves the adjustment (sections 4.3, 4.5)?
- **On the freight desk, ask what happens after a refusal.** Where is the routing guide, and who decides to go to spot (section 4.6)?
- **Ask to see the paper used when the system is down.** Who keys it back in, and when (section 5)?
- **Ask what changes for peak: people, shifts, devices, rules, layout.** When is the last change allowed, and who decides (sections 1 to 3)?
- **Ask which exceptions are counted, and whether any is timed** (section 6).

## Self-check

1. **What does Corvane's peak change, by the register?** Web volume about fourfold, mid-November to early January; staff from about 140 to about 260, from agencies; a third shift (section 1).
2. **What did Batt and Gallino find about search, and in what setting?** In online and multichannel retail fulfilment with chaotic storage, pick times rose by up to 16% with harder search, less for experienced pickers; no sample stated (section 2).
3. **Is there a source for how long a new warehouse worker takes to reach standard?** None opened. The nearest are single sites: learning occurs in picking (Grosse and Glock); a work method was learned in half an hour (Bartholdi and Eisenstein) (section 2).
4. **At a short pick, who knows first and who fixes what?** The picker, on the handheld. Whoever runs order exceptions fixes the order; the inventory controller fixes the record, by a count and an adjustment someone else approves (section 4.3).
5. **What happens after a carrier refuses a truckload tender?** To the next backup carrier in the routing guide, then the spot market, which in one shipper's data averaged about 62% above contract (section 4.6).
6. **Why does an outage leave work after the system returns?** Every move done on paper must be keyed in, and keying is itself an error source (section 5).
7. **Which exceptions do the opened measures time?** Only one: detention, the driver's wait at the dock beyond a 2-hour standard (FMCSA). WERC's names count shorts, damage, accuracy and on-time work; the transport studies measure refusal; no source measures time to know (sections 4.1 and 6).

## Deliverable

Six parts: A, the exception catalogue across the three case operations; B, one new role card; C, a peak readiness checklist for Corvane; D, the Deep-dive rows of SCE18's memo template for parts 1 and 7; E, the templates; F, glossary lines. Card numbers are the course's: 1 to 13 from SCE13, 14 and 15 from SCE14, 16 to 19 from DD-SCE1, 20 from part B here. Each cell ends with its mark: [register], a section with its grade, or [working]. A row is an exception to look for; it is no claim that the operation has it, unless it says "known trouble".

### A. Exception catalogue: Corvane, Ostrel Foods and Tandric Logistics (fictional)

Corvane (fictional): fashion retailer, 60 stores, one website, one distribution centre, an order system, a warehouse system on its own servers near the end of support, carriers booked in their own portals [register]. Ostrel Foods (fictional): food distributor, one three-zone warehouse, its own 40 vehicles, an ERP with a warehouse module, a routing tool, paper delivery notes on some routes [register]. Tandric Logistics (fictional): logistics provider, one shared warehouse for nine clients, a freight desk with no trucks, a shared warehouse system, a transport system and a client portal [register]. "Time to know" is the point in the work at which the first person can know (section 4, working); the one measured-looking figure is a case assumption.

| # | Exception | Operation | First to know | How they know | Time to know | Who can fix | What they need |
|---|---|---|---|---|---|---|---|
| 1 | Truck does not arrive: carrier collection | Corvane | Tobias's outbound shift (Tobias has no card; SCE13 §1) [register] | Staged parcels at the collection time, no vehicle [working] | At the collection time [working] | The carrier, through its own portal; Tobias re-stages [register; working] | The carrier's contact in its portal; parcels staged by carrier; Lena told, so promises can be changed (card 12) [working] |
| 2 | Truck does not arrive: producer delivery | Ostrel | Whoever receives at night (not in the register); Bram finds nothing to put away (no card) [register; working] | An empty door at the delivery's time [working] | At the end of the window (§4.1) [working; windows of 30 minutes not unusual, B&H, practice] | The buyer who owns the producer, such as Greta for chilled [register, from the planning course; working] | The producer's contact; which next-day orders wait on the goods, for Sofia's routes (card 4) [working] |
| 3 | Truck does not arrive: carrier for a client load | Tandric | Anke's dock (card 17), then Priya (card 8) [working] | No vehicle at the agreed time; no status event (SCE8 §5) [working] | At the collection time [working] | Priya re-tenders down the routing guide or goes to spot (§4.6) [practice] | Backup carriers; the spot price; Olu told, so the client hears first from Tandric (card 9) [working] |
| 4 | Short or damaged delivery received | Corvane | The receiving checker (not in the register) [working] | Count against the order and the notice at receipt (§4.2) [practice] | At receipt [working] | Carla records the difference on the stock record (card 3) [register, SCE1] | The order and notice lines; a reason code; who claims against the supplier is not in the register [working] |
| 5 | Short or damaged delivery at the customer's door | Ostrel | The driver (no card), then Nuno by phone (card 6) [register, SCE8] | The customer refuses goods at the door; the driver calls [register: known trouble] | At the stop [working] | Nuno records the refusal; who books goods back into stock and credits the customer is not in the register (SCE10 B row 8) [register, SCE8; open] | A refusal entered at the door on the route record (card 6 field 8) [working] |
| 6 | Short or damaged delivery for a client | Tandric | A site operator (card 20) [working] | Count or scan of the client's goods against the client's notice (§4.2) [independent: GS1, for the standard] | At receipt [working] | The client decides; Olu tells it (card 9) [working] | The client's expected receipt; pallets in recorded as received, since the client is billed per pallet in [register] |
| 7 | Short pick | Corvane | Mina, at the location (card 1) [register, SCE4] | The handheld's short entry [working] | At the pick [working] | Lena re-sources or cancels (card 12); Carla counts, today on average 3 days after the short [register, added by SCE18] | The short passed to the order system (SCE10 B row 3); a count by someone who did not pick the location [register, added by SCE18] |
| 8 | Short pick | Ostrel | Ilse's picker; Ilse (card 2) [register] | The picker reports it [working] | At the pick [working] | Bram's replenishment if the pick face is empty; a substitute agreed through Nuno (cards 2, 6) [register, SCE5; working] | Replenishment before release; the substitute recorded at the pick (card 2 field 8) [working] |
| 9 | Short pick | Tandric | A site operator (card 20) [working] | The handheld's short entry [working] | At the pick [working] | Anke, under the client's own rule for shorts (card 17) [register: each client wants its own rules] | Each client's rule (ship short or hold); Olu told (card 9) [working] |
| 10 | Order changed after picking: cancellation | Corvane | Jonas takes it (card 10); the work's holder learns only if it reaches the screen [register, SCE9] | A customer call or the web [working] | Unknown: at packing if anyone notices (SCE10 B row 2) [working] | Tobias's shift stops the parcel [working]; Ravi owns the interface [register, added by SCE10] | The cancellation reaching released work; which tote or parcel holds the order [working] |
| 11 | Order changed after picking: route change | Ostrel | Ilse, at staging (card 2) [register, added by SCE10] | Cages staged for the old route [register] | At staging [register] | Ilse moves cages; Sofia re-plans (cards 2, 4) [register] | A warning when a change hits a route being picked (card 4 field 8) [working]; in SCE15's arithmetic 12 cages a week [register, case assumptions added by SCE15] |
| 12 | Order changed after picking: client change | Tandric | The shared warehouse system, if the client's file arrives (X12 940, §4.4) [independent, for the standard]; Olu, if by e-mail [working] | A change message or an e-mail [working] | When the message is read [working] | Anke's team stops the work (card 17) [working] | The change applied to released work; the picks already done kept as billable activity [working, from the register's activity billing] |
| 13 | Count does not match | Corvane | The counter, on a handheld (card 3) [working] | The count against the record [working] | At the next count of the location [working] | Carla adjusts with a reason code (card 3) [register, SCE4] | The location's history; an approver other than the counter (§4.3) [independent: GAO, for the text; its use SCE5's inference] |
| 14 | Count does not match | Ostrel | A daytime counter, before evening picking [register, added by SCE4] | The scheduled or trigger count [register, added by SCE4] | Daytime for scheduled counts; within the shift for trigger counts [register, added by SCE4] | Aart, or someone he names, approves adjustments above a limit [register, added by SCE4] | Lot and date on the record (SCE4 §1) [working] |
| 15 | Count does not match | Tandric | A site operator (card 20) [working] | The count against the client's record [working] | At the next count [working] | Anke, with the client told by Olu; who may approve an adjustment to a client's stock is a question for the contract [working] | The owner on every record (SCE4 §1) [working] |
| 16 | Carrier refuses a load | Corvane | Whoever books store transport (not in the register; SCE7 open) [open] | The road carrier's portal [register: portals] | At the booking [working] | Book with the other road carrier [register, added by SCE16: two road carriers] | Both carriers' portals; the store's delivery window [working] |
| 17 | Carrier refuses a load | Ostrel | Not applicable: own fleet, no tender (SCE7 §8) | | | | |
| 18 | Carrier refuses a load | Tandric | Priya (card 8); the carrier representative answers (card 7) [register, SCE8] | X12 990, the portal, or a call (SCE8 §5) [independent, for the standard] | At the answer, or the tender's deadline [working] | Priya: next backup, then spot (§4.6) [practice] | The routing guide; the spot price; the client's freight price, so the margin can be seen [register: freight at a margin] |
| 19 | Missed cut-off | Corvane | Tobias's shift [register] | Orders not packed at the carrier's departure [working] | At the departure, unless progress shows by departure [working] | Tobias moves people; Lena re-promises (card 12) [working] | Progress by departure; Jonas told before the customer calls (card 10) [working] |
| 20 | Missed cut-off | Ostrel | Ilse (card 2) [register] | A route not complete at its departure [working] | Before departure, if the route view shows it (card 2 field 8) [working] | Ilse moves pickers; Nuno tells the customer (cards 2, 6) [working] | Backlog by route and departure time [working] |
| 21 | Missed cut-off | Tandric | Anke (card 17) [working] | A client's backlog against its service level (card 17) [working] | Within the shift, if the backlog view shows it [working] | Anke moves people between clients (card 17) [working] | Each client's backlog against its service level in one view (DD-SCE1 §4) [working] |
| 22 | Outage | Corvane | Mina and the pickers, at the next task (card 1) [working] | The handheld shows nothing [working] | At the next task [working] | Ravi's IT team, with the old system's vendor, which gives extended support until go-live [register, added by SCE16] | A paper fallback; the moves logged and keyed back in before new release (§5) [working] |
| 23 | Outage | Ostrel | Sofia, if the routing tool stops (card 4); Ilse's pickers, if the warehouse module stops [working] | The screen or device stops [working] | At the next task [working] | Not in the register: Ostrel has no named IT role; Aart decides the fallback [register; working] | The paper delivery notes already used on some routes [register] |
| 24 | Outage | Tandric | The site, then the clients, whose calls reach Olu (cards 9, 20) [working] | All nine clients' work stops at once [register: one shared system] | At the next task; the clients when their portal stops [working] | Dario administers the shared systems and keeps order files and carriers' status feed running (card 15) [register, added by SCE14] | The provider's or vendor's support; one message to all nine clients through Olu [working] |

Below the table: twenty-four rows; one is not applicable (17); four rest on the register's known trouble or its added rows for the event itself (5, 7, 11, 14), and the rest on working readings. The first to know works on the floor, at the dock or at the door in seventeen of the twenty-three applicable rows (rows 1 to 9, 11, 13 to 15, 19, 20, 22 and 23), and the fixer works mainly at a desk in most (this unit's reading of the cards' field 4, not counted).

### B. Card 20 · A site operator, Tandric Logistics (fictional; not named)

In SCE13's eleven-field form. It meets flag F202: the catalogue needs the person at Tandric who first meets shorts, counts and client receipts.

| # | Field | Content |
|---|---|---|
| 1 | Who | A member of Anke's site team, which exists unnamed in the register's added rows and records billable activity through its scans [register, added by SCE14 and SCE15]; card set by DD-SCE2 |
| 2 | Measured on | Not in the register; working: picks per person-hour against a standard (Bartholdi & Hackman §3.3, as SCE5 read it) [practice] and every activity scanned, since clients are billed by activity [register] |
| 3 | Conditions | One shift's work across clients; two online sellers need single-item picking, seven store pallets and cases [register] |
| 4 | Device | A handheld [working] |
| 5 | Top tasks | Receive, put away, pick and load for several clients in one shift [working] |
| 6 | What goes wrong | Each client's own rules [register]; shorts, counts and short receipts (deliverable A rows 6, 9, 15) [working] |
| 7 | What they do about it | Reports to Anke [working] |
| 8 | What they would ask of the software | The client shown on every task; the client's rule for a short shown at the short [working, from DD-SCE1 §4] |
| 9 | Hands to and depends on | Depends on Luis's configuration and Anke's assignment (cards 14, 17); hands activity to billing (card 19) [working] |
| 10 | Working pattern | Task on a device (SCE13 §2) [working] |
| 11 | Standing conflicts | K1 (speed against control), on the activity record [working] |

### C. Peak readiness checklist: Corvane (fictional)

Setting: peak from mid-November to early January, web volume about four times a normal week, a third shift, about 140 staff to about 260 [register]; the warehouse system is the old one, on its own servers, with Halvern Warehouse (fictional) to go live after peak [register, added by SCE16]. Each line says what is checked, by whom and on what it rests. Dates are not in the register; they are Corvane's to set.

| # | Check | Owner (card) | What it rests on |
|---|---|---|---|
| 1 | The last date for any change to warehouse and order system configuration before peak, and who may grant an exception | Marek (card 5), Ravi | No source opened on change freezes (§3) [working] |
| 2 | Oskar's pre-peak order-rule changes made, and tested on past orders where the system allows, before that date | Oskar (card 13) | Rules changed before peak [register, added by SCE9]; three change windows (SCE15 arithmetic); exposure four times in peak (SCE15 §4) |
| 3 | The third shift's rota and about 120 agency starters booked | Marek (card 5) | Third shift; 140 to 260 [register]; 120 is SCE16's arithmetic [register, added by SCE16], repeated in SCE15 §4 |
| 4 | Two hours' training per agency starter, given to the people who will be on shift | Marek, Tobias | 2 hours [register, added by SCE16]; trained people not on shift is SCE14 §2.6's failure [working]; no time to standard opened (§2) |
| 5 | Where agency starters pick first: if any web locations mix dissimilar items (not in the register), away from them, where search costs most for the new | Tobias | Batt & Gallino, as SCE3 read it [independent; setting online retail; applying it here is inference] |
| 6 | 120 rented handhelds received, enrolled and charged; log-in per person per shift | Ravi | 150 owned plus 120 rented [register, added by SCE16]; shared devices not searched (SCE13 §6) [working] |
| 7 | Re-slot of fast movers finished before the freeze, every moved location counted afterwards | Carla (card 3) | Slotting aims (B&H ch. 9) [practice]; reshuffling (de Koster et al.) [practice]; Carla counts after re-slots [register, added by SCE4] |
| 8 | Forward locations replenished ahead of release each shift | Tobias | Restocks on another shift (B&H §8.2) [practice]; SCE3 §8's inference |
| 9 | Counts after shorts brought forward from 3 days, with peak shorts at about 120 a week | Carla | 3 days and 30 a week [register, added by SCE18]; 120 in peak is SCE18's untested arithmetic; records drift between counts (ECR report, as SCE4 §5 read it) [independent: stores; applied here by inference] |
| 10 | Each carrier's collection times and Corvane's order cut-offs written down for peak | Tobias, Lena (card 12) | Cut-off and collection times not in the register (SCE3 §8); three parcel and two road carriers [register, added by SCE16] |
| 11 | Store caps for ship-from-store orders set for busy hours | Oskar | Freya's card asks for a cap in busy hours (card 11 field 8) [working]; K4 (SCE13 §4) |
| 12 | Lena's exception queue and Jonas's desk staffed for the peak's web volume, about four times a normal week's | Lena, Jonas (cards 12, 10) | Fourfold volume [register]; staffing not in the register [working] |
| 13 | A paper fallback for picking and shipping, and who keys it back in | Ravi, Tobias | No source opened on downtime (§5) [working] |
| 14 | The old system's vendor's support contact and hours through peak | Ravi | Extended support until go-live [register, added by SCE16] |
| 15 | One rehearsal: an order from release to the carrier's collection on the peak set-up, with a short and a cancellation | Tobias, Lena, Ravi | No source opened on rehearsals (§3); SCE14 §2.5's complete-test description [working] |
| 16 | The measures read daily in peak: shorts, backorders, on-time shipments, "where is my order" contacts | Marek, Lena | WERC's names (§6) [practice]; Jonas's measure (card 10) [working] |

### D. Deep-dive rows for SCE18's memo template: peak and exceptions

SCE18's template places this unit's rows in parts 1 and 7 (SCE18 §6 and deliverable B; flag F279). This unit's brief names no parts, so the placement stands. Fill these in addition to the template's own lines.

**Part 1 · The operation and the problem (peak and exception rows)**

- The peak: ______ (dates, volume against a normal week, staff and the share from agencies, shifts added; the operation's figures, from part C's setting line; "not known" where the operation has none)
- The exception the bet touches: ______ (its row from part E1: first to know, how they know, time to know, who can fix, what they need)
- How the exception changes in peak: ______ (more events, newer people, a frozen system or a changed one; each marked: the operation's figure, an arithmetic on it, or a source with its grade)

**Part 7 · What would show the bet was wrong (peak and exception rows)**

| # | Test | Measure (card; definition) | Read when | Drop or change if |
|---|---|---|---|---|
| ______ | Does the exception reach the fixer sooner? | ______ (time from the event to the fixer's screen, from the record's time stamps; section 6) | ______ (a normal week and the first peak after go-live) | ______ (the threshold, set now) |
| ______ | Does it hold in peak? | ______ (the same measure, and the exception count, per 1,000 lines in peak against a normal week) | ______ (the first peak) | ______ (the threshold, set now) |
| ______ | Can a new worker use it? | ______ (exception entries made by agency starters in their first week against permanent staff; the role card's field 2) | ______ (the first peak) | ______ (the threshold, set now) |

### E. Templates

**E1. Exception catalogue.** One row per exception and operation; fill it from a site visit and the operation's records, dated.

Operation: ______ (name; kind: retailer, distributor, manufacturer or provider; region) · Date: ______ · Systems: ______ (each system and who runs it: own servers, hosted, subscription)

| # | Exception | First to know | How they know | Time to know | Who can fix | What they need | Mark |
|---|---|---|---|---|---|---|---|
| ______ | ______ (the event, in physical terms, from section 4's eight or the operation's own) | ______ (the role and its card, from SCE13 deliverable D's form) | ______ (the device, screen, document or call that tells them) | ______ (the point in the work, or a measured time with its record and date) | ______ (each person who fixes a part: the order, the record, the money) | ______ (the facts and permissions the fix needs, and the system that holds each) | ______ (the source and its grade, "register", "the operation's record" or "working") |

**E2. Peak readiness checklist.** One row per check.

Operation: ______ · Peak: ______ (dates; volume against a normal week, the operation's figure) · Staff: ______ (normal, peak, share from agencies) · Systems and their state: ______ (including any change planned near peak)

| # | Check | Owner (card) | What it rests on |
|---|---|---|---|
| ______ | ______ (one preparation: a change freeze, staff, training, devices, layout, replenishment, cut-offs, rules, fallback, rehearsal or measures; with its date) | ______ (the role, by card) | ______ (the source and grade, the operation's figure, or "working": no source opened) |

### F. Glossary lines

| Term | Definition | Region | Source |
|---|---|---|---|
| Exception | An event in which the physical work and the plan or record part company, so someone must act outside the normal flow | Both | Working; this unit |
| Peak | A period in which an operation's work rises well above its normal level | Both | Working; this unit |
| Time to know | The time from an exception's event to the moment a person can know of it | Both | Working; this unit |
| Time to standard | How long a new worker takes to reach the work standard for a task | Both | Working; standard from SCE5 §4 |
| Agency staff | Workers supplied by an agency for a period, such as a peak | Both; their treatment is a question for the country's labour ministry or inspectorate (section 2) | Register (Corvane); working |
| Change freeze | A period in which no change is made to systems, rules or layout | Both | Working; no source opened |
| Fallback | The way work is done and recorded while a system is down | Both | Working; this unit |
| Reservation (CMR) | The consignee's notice of loss or damage, at delivery or within seven days if not apparent | International road, CMR | CMR Art. 30, as SCE7 read it [independent] |
| Routing guide | The ordered list of primary and backup carriers for a lane | US truckload in the source | Acocella et al. 2020, as SCE7 read it [practice] |
| Count yield | Counts after a short that find the record above the shelf, over all counts after a short | Both | SCE18 deliverable A, part 7 (a measure that memo set) |
| Availability target | The share of time a system must be usable, written into a contract | Both | Mississippi RFP 4459, as SCE12 read it [practice] |

## Sources

Every reference below was opened by the filed unit named, on the date that unit gives, and is cited here as that unit read it; the writer re-read nothing (search off). Three entries were opened by DD-SCE2's fresh check, 29 Nov 2026, and say so.

- Acocella, A., Caplice, C. & Sheffi, Y. (2020). Elephants or goldfish?: An empirical analysis of carrier reciprocity in dynamic freight markets. *Transportation Research Part E: Logistics and Transportation Review* 142, 102073. https://doi.org/10.1016/j.tre.2020.102073 (full text in the author's copy; opened by SCE7, 24 Nov 2026)
- Bartholdi, J. J., III & Eisenstein, D. D. *Bucket Brigades: A Self-Balancing Order-Picking System for a Warehouse*. 1 August 1996. https://www2.isye.gatech.edu/~jjb/bucket-brigades/papers/bbwh.pdf (opened by SCE5, 24 Nov 2026)
- Bartholdi, J. J., III & Hackman, S. T. *Warehouse & Distribution Science*, release 0.98, revised 28 August 2017. Chapters 3, 8, 9. https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf (opened by SCE1, SCE2, SCE3 and SCE4, 21 and 24 Nov 2026)
- Batt, R. J. & Gallino, S. (2019). Finding a Needle in a Haystack: The Effects of Searching and Learning on Pick-Worker Performance. *Management Science* 65(6), 2624–2645. https://doi.org/10.1287/mnsc.2018.3059 (abstract; opened by SCE3, 24 Nov 2026)
- Çeven, E. (2013). *Wave Release Strategies for Order Fulfillment Systems with Deadlines*. Dissertation, Industrial and Systems Engineering, Auburn University. https://etd.auburn.edu/handle/10415/3716 (abstract; opened by SCE3, 24 Nov 2026)
- de Koster, R., Le-Duc, T. & Roodbergen, K. J. (2007). Design and control of warehouse order picking: A literature review. *European Journal of Operational Research* 182(2), 481–501. https://doi.org/10.1016/j.ejor.2006.07.009 (version of record; opened by SCE4, 24 Nov 2026)
- DeHoratius, N., Holzapfel, A., Kuhn, H., Mersereau, A. J. & Sternbeck, M. (2023). Evaluating Count Prioritization Procedures for Improving Inventory Accuracy in Retail Stores. *Manufacturing & Service Operations Management* 25(1), 288–306. https://doi.org/10.1287/msom.2022.1119 (full text; opened by SCE4, 24 Nov 2026)
- European Agency for Safety and Health at Work. OSHwiki, "Working in the cold", by K. Van den Broek, published 30 October 2025, updated 8 January 2026. https://oshwiki.osha.europa.eu/en/themes/working-cold (page; opened by DD-SCE2's fresh check, 29 Nov 2026)
- GS1. *GS1 Logistic Label Guideline*, release 1.3, July 2019. https://gs1.org/standards/gs1-logistic-label-guideline (opened by SCE10, 28 Nov 2026)
- Grosse, E. H. & Glock, C. H. (2013). An experimental investigation of learning effects in order picking systems. *Journal of Manufacturing Technology Management* 24(6), 850–872. https://doi.org/10.1108/JMTM-03-2012-0036 (abstract; opened by SCE5, 24 Nov 2026)
- Jamili, N., van den Berg, P. L. & de Koster, R. (2025). The impact of resource sharing on the design of multi-client warehouses. *IISE Transactions* 57(3), 336–350. https://doi.org/10.1080/24725854.2024.2322097 (abstract at the EconPapers record; opened by DD-SCE1, 29 Nov 2026)
- Kim, T. Y. (2018). Improving warehouse responsiveness by job priority management: A European distribution centre field study. Econometric Institute Report EI2018-02, Erasmus University Rotterdam. https://repub.eur.nl/pub/112492 (full text; opened by SCE3, 24 Nov 2026)
- Luo, T., Mann, A. & Holden, R. J. (2021). What happened to temps? Changes since the Great Recession. *Monthly Labor Review*, US Bureau of Labor Statistics, February 2021. https://www.bls.gov/opub/mlr/2021/article/temp-help.htm (page; opened by DD-SCE2's fresh check, 29 Nov 2026)
- Mell, P. & Grance, T. *The NIST Definition of Cloud Computing*. NIST Special Publication 800-145, September 2011. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf (opened by SCE6, 24 Nov 2026)
- Mississippi Department of Education. "Attachment A to RFP No. 4459: MDE Food Distribution Software Technical Requirements". Undated. Section VIII, Maintenance and Support, "Service Availability and Restoration" (99.98%, measured monthly; confirmed at the document by DD-SCE2's fresh check, 29 Nov 2026). https://rfps.its.ms.gov/Procurement/rfps/4459/4459attachmenta.pdf (opened by SCE12, 28 Nov 2026)
- Ranasinghe, T., Loske, D. & Grosse, E. H. (2025). Cold storage, warm breaks: The effects of rest breaks on order picking performance in cold-storage environments. *International Journal of Production Economics* 283, 109560. https://doi.org/10.1016/j.ijpe.2025.109560 (full text; opened by SCE13's quality review, 28 Nov 2026)
- Rekik, Y., Syntetos, A. A. & Glock, C. H. *Inventory Inaccuracy in Retailing: Does it Matter?* ECR Community Shrinkage & On-Shelf Availability Group, October 2019. https://orca.cardiff.ac.uk/142664/1/84486%20ECR%20Inventory%20Inaccuracy%20Report.pdf (opened by SCE4, 24 Nov 2026)
- Scott, A., Parker, C. & Craighead, C. W. (2017). Service Refusals in Supply Chains: Drivers and Deterrents of Freight Rejection. *Transportation Science* 51(4), 1086–1101. https://doi.org/10.1287/trsc.2016.0677 (abstract; opened by SCE7, 24 Nov 2026)
- Sgarbossa, F., Glock, C. H., Grosse, E. H., Calzavara, M. & de Koster, R. (2022). The impact of monetary incentives and regulatory focus on worker productivity and learning in order picking. *International Journal of Operations & Production Management* 42(11), 1793–1816. https://doi.org/10.1108/IJOPM-11-2021-0730 (abstract; opened by DD-SCE2's fresh check, 29 Nov 2026)
- United Nations. Convention on the Contract for the International Carriage of Goods by Road (CMR), Geneva, 19 May 1956. Art. 30. https://treaties.un.org/doc/Treaties/1961/07/19610702%2001-56%20AM/Ch_XI_B_11.pdf (opened by SCE7, 24 Nov 2026)
- US Bureau of Labor Statistics. Job Openings and Labor Turnover Survey, news release for September 2026, 3 November 2026, Table 3. https://www.bls.gov/news.release/archives/jolts_11032026.htm (opened by SCE13's quality review, 28 Nov 2026)
- US Federal Motor Carrier Safety Administration. "Impact of Driver Detention Time on Safety and Operations". Last updated 3 October 2025. https://www.fmcsa.dot.gov/research-and-analysis/impact-driver-detention-time-safety-and-operations (opened by SCE7, 24 Nov 2026)
- US Government Accountability Office. *Standards for Internal Control in the Federal Government*, GAO-25-107721, May 2025. https://www.gao.gov/products/gao-25-107721 (product page; para. 10.04 read in a copy at https://www.thompsongrants.com/sites/grants/files/advisory_files/gao-25-107721.pdf; opened by SCE5, 24 Nov 2026)
- van de Weerd, I., Vollers, P., Beerepoot, I. & Fantinato, M. (2019). Workarounds in Retail Work Systems: Prevent, Redesign, Adopt or Ignore? *Proceedings of the 27th European Conference on Information Systems (ECIS)*. https://aisel.aisnet.org/ecis2019_rp/183 (full text at Utrecht University's repository; opened by SCE10, 28 Nov 2026)
- WERC. "WERC DC Measures Survey - 2025". https://wercmetrics.werc.org/WERC-DC-Measures-Survey-2025.pdf (opened by SCE2, SCE3 and SCE4, 24 Nov 2026)
- X12. "940 Warehouse Shipping Order". https://x12.org/node/4444 (opened by SCE10, 28 Nov 2026)

## Unsure list

# Unsure: DD-SCE2

1. Ranasinghe, Loske and Grosse (2025): the 514,953 visits, 40 pickers, −21 °C and the S-shaped relation are taken from SCE13 §6's account of its quality review's reading; not re-read (search off).
2. Kim (2018): the quotation "Such cut-off rules induce order peaks just before the cut-off time" is SCE3's, from a fetch tool's extraction of the report version; not re-read against the PDF.
3. Bartholdi and Hackman's "scanned at all key decision points" is placed in ch. 3 on SCE18's citation of SCE1 §2's reading; the chapter was not checked here.
4. Scott, Parker and Craighead (2017): the spot premium of about 62% and the "no legally binding obligation" quotation rest on SCE7's reading of the abstract alone; the abstract does not state the sample size.
5. Jamili, van den Berg and de Koster (2025): DD-SCE1's text says the abstract was read at the RePEc index, its Sources at the EconPapers record; this unit gives the EconPapers record.
6. Mississippi RFP 4459, Attachment A: the 99.98% availability target is SCE12's reading; the section of the attachment that holds it is not given there or here.
7. GS1's matching rule (a scanned SSCC should match the despatch advice) is SCE10 §3's paraphrase of the Logistic Label Guideline, not a quotation re-read here.
8. WERC measure names ("Inventory Count (Percent by Location)", "On Time Shipments", on-time receipts, damage-free receipts) are as SCE2, SCE3 and SCE4 give them; WERC's own definitions were never found by any unit.
9. The count in deliverable A's closing line (first to know on the floor, dock or door in 17 of 23 applicable rows) is this unit's count of its own working rows, and depends on how rows 21 and 24 are read.
10. The NIST quotation is SCE6 §3's; SCE6's own source line gives no read date beyond its filing date of 24 Nov 2026.

Object: the picker's handheld scanner (sections 2, 3, 4.3 and 4.8; deliverable C row 6)

fix · 1 error, 8 should-fix, 15 minor; quality review fix · 0 errors, 8 should-fix, 10 minor
