---
code: SCE18
title: Capstone: one strategy memo
course: supply-chain-execution · SCE · Supply Chain Execution for Product Teams
model: Opus 5.5
written: 2026-11-29
search: off
intro: How to argue one product opportunity in a strategy memo built from the course's own deliverables, every line marked as sourced or assumed. It says what a product strategy memo is for and who reads it (the course's working definitions; no source opened defines a memo or its parts), with Grudin's 1988 argument on what decision-makers see as SCE15 read it; ties each of the memo's seven parts (the operation and the problem, the users by role card, the buyers by buyer card, what the problem costs today, how the field handles it, the bet, what would show the bet wrong) to the earlier deliverable that fills it, by code; shows how each kind of line is marked, a claim about the world graded by SCE1's key, a claim about the operation from its own records or the register, the bet, with a claim the memo can source (record errors that leave phantom stock on sale, from the store studies and one distribution centre's data) beside one it must mark as an assumption (how many of an operation's shorts are phantom stock); how one memo carries both a product leader's and a sales leader's reading; how an opportunity is found by reading the three case operations' known trouble against the deliverables that touch it; and what the reader's own memo needs that the course cannot hold. Deliverable: a worked memo on the short-pick loop, Halvern Systems at Corvane (all fictional), with seven tests set before the results exist; the memo template, each blank naming the earlier deliverable that fills it; a one-page checklist; glossary lines. Written 29 Nov 2026 by a fresh claude-opus-5-5 writer with search off, every source cited as the filed unit that opened it read it; fresh-checked by a fresh Opus 5.5 agent with live search (keep: 0 errors, 5 should-fix, 12 minor) and quality-reviewed by another, with live search and not shown the writing (fix: 0 errors, 4 should-fix, 10 minor); every finding applied, none held. Known gaps: no source opened defines a strategy memo or tests whether a memo form improves decisions; no price, cost per error or time per step is public; no independent source gives a warehouse's share of records wrong (C4) or the demonstration's weight in a selection (C13); counts triggered by short picks and availability buffers are untested; Grudin's (1988) DOI and Pollock and Williams's (2009) pages are not confirmed; Gartner's order-visibility wording was confirmed only through a fetch tool's summary; which parts of the template the deep dives fill is this unit's working placement.
---

# SCE18 · Capstone: one strategy memo

SCE1 to SCE17 each ended with a deliverable: a map, a flow, a card, a table, a model, a sheet. This unit puts them to one use. A **product strategy memo** is, in this course's working definition, a short written argument that a product should make one bet on one opportunity, with the evidence for the bet and against it, written so that the people who decide what is built and the people who sell it can each act on it. A **bet** is a decision to build, change or drop one capability, made before the evidence that would settle it exists. An **opportunity** is a recurring problem in an operation that a product could remove, together with the people who would pay for its removal. The three definitions are the course's own; no filed unit opened a source that defines a strategy memo or sets out its parts.

Grades follow SCE1's key (section 10 there): **independent**, **analyst**, **vendor-reported**, **practice**. A line that rests on no opened source is a **working description**: the course's own account, graded nothing and never used as evidence. A line marked as this unit's inference or arithmetic rests on the graded sources and inputs it names. Case facts are marked [register]; facts this unit adds to the case are listed in its notes and marked "case assumption" or "(fictional)".

Search was off for this unit. Every source cited here was opened and read by an earlier, filed unit, and is cited as that unit read it: "as SCE4 read it" means the claim, the reading (abstract, full text, page) and the date are SCE4's, and nothing was re-read. No new reference is cited.

Three limits hold through the unit.

- **The memo's form is the course's.** The seven parts below are the brief's; the rules for filling them come from the filed units. No source opened tests whether a memo built this way leads to better products.
- **The worked memo is fictional.** It argues an opportunity at Corvane (fictional) for Halvern Systems (fictional) from the case register and from public evidence the filed units opened. Its counts are fictional, and the world-facts behind it are mostly from retail stores, other industries or other kinds of software. Each such step is marked as inference.
- **No price, no cost per error and no time per step is public** in anything the course opened (SCE4 §9; SCE15 §4; SCE16 §1). The memo's arithmetic shows its form with fictional inputs and leaves every price to the operation and the vendor.

## 1. What a product strategy memo is for, and who reads it

**What it is for.** A memo of this kind does three things, as the course uses it (working description). It names one opportunity in a real operation and the physical work behind it. It makes one bet on it and says who gains and who loses on each side, the floor and the committee. And it says in advance what would show the bet was wrong, so that the bet can be dropped on evidence. A memo that cannot say what would show it wrong reads as advice without evidence, which the course's sourcing standard counts as a failed unit (Part 8) and which this unit applies to the memo.

**Who reads it.** The course's brief names two readers: a product leader and a sales leader. SCE12 §11 defines the **product team** as the people who decide what the product does: product managers, designers and engineers (working). The product leader reads the memo to decide what is built, in which release, with which settlement for the people who lose by it. The sales leader reads it to decide whether the bet gives a buyer a reason to pay, at which stage of a selection it can be seen, and what a salesperson may and may not claim for it. A third reader stands behind both: the services team that implements the product, whose effort SCE14 described and SCE16 priced as a line with no public figure.

**Why the cards are in it.** Grudin's 1988 paper on group-work applications argues that "decision-makers see the potential benefits for people similar to themselves" and miss the extra work an application asks of others ([Grudin, 1988](https://doi.org/10.1145/62266.62273), as SCE15 §1 read it) [practice: an argument from others' reports, about developing applications]. A memo's readers are decision-makers too. That a memo read only by a product leader and a sales leader will see the buyers' gains and miss the floor's costs is this unit's inference from Grudin's argument; the role cards (SCE5, SCE13) are in the memo to put the floor's costs on the page.

**What it is not.** It is not a price quote: no price for any execution system to any customer was found (SCE16 §1). It is not a ranking of real vendors: the course ranks, compares and recommends none, and maps no real vendor's product line (brief; SCE17). It is not a forecast of sales: no win rate of any vendor of execution software was found (SCE12 §10).

## 2. The parts of the memo, and the deliverable that fills each

The brief names seven parts. Each answers one question, and each draws on the deliverable of an earlier unit, named by code. The template in the deliverable gives the same parts with one blank per field.

| # | Part | The question it answers | Filled by (unit and deliverable) | What it cannot hold |
|---|---|---|---|---|
| 1 | The operation and the problem in it | What physical work goes wrong, where, and which system holds the fact that is wrong | SCE1 deliverable D (map); SCE2 C, SCE3 E, SCE7 C and SCE9 D (flow maps and lifecycles); SCE4 C (cause tree); SCE10 C (system-of-record table, failure catalogue) | How often it goes wrong: the operation's own record |
| 2 | The users it touches, by role card | Who works the problem, on what measure, and who gains or loses | SCE5 C, SCE8 D, SCE9 D (cards); SCE13 D (card set, conflict matrix); SCE14 C and E (K10; the implementer's card) | Whether a card's lines are true of a real person: most lines are working (SCE13 §1) |
| 3 | The buyers who would pay, by buyer card | Who decides, on what measure, who can veto, at which stage | SCE11 D (buyer cards); SCE12 C (stage sheet) | Who was in a real room or vetoed: no public record (SCE11 §7) |
| 4 | What it costs the customer today | Which cost lines the problem lands on, with what driver | SCE16 B (cost model); SCE15 §4 (arithmetic form); SCE4 §9 (error chain); SCE14 E (effort lines) | Any price or cost per error: no public figure (SCE16 §1; SCE4 §9) |
| 5 | How the field handles it | Which kinds of vendor claim the capability, in what words, with what grade | SCE6 C, SCE8 D, SCE9 D (capability maps); SCE17 D and E (competitor sheet, single-capability comparison) | What any product does on the floor: public pages are claims (SCE17 §4) |
| 6 | The bet | What to build, for whom, with which settlement, and of which kind | SCE15 E (two-sided case) | Proof that it works: the bet is the memo's assumption |
| 7 | What would show the bet was wrong | Which measure, read when, would make the team drop or change it | SCE15 E field 6 (acceptance measure, after go-live); SCE13 cards' field 2; SCE4 D (count plan); SCE12 C (what to ask) | A result before the test is run |

SCE1's grade key (deliverable C) and the course's glossary lines run through every part. SCE15 is the core: its two-sided case already holds the feature, each buyer's reason to pay, each user's reason to use or avoid, the kind, the evidence and what to do (SCE15 deliverable A). The memo adds what the case leaves out: the operation's problem in full (part 1), its cost (part 4), the field (part 5) and the test (part 7).

```viz
{"kind": "matrix", "title": "The memo's parts and the deliverables that fill them", "cols": ["1 Problem", "2 Users", "3 Buyers", "4 Cost", "5 Field", "6 Bet", "7 Test"], "rows": [{"label": "SCE1", "tone": 1, "cells": ["map", null, null, null, null, null, null]}, {"label": "SCE2, SCE3, SCE7", "tone": 1, "cells": ["flow maps", null, null, null, null, null, null]}, {"label": "SCE4", "tone": 1, "cells": ["cause tree", null, null, "error chain", null, null, "count plan"]}, {"label": "SCE5", "tone": 2, "cells": [null, "cards", null, null, null, null, null]}, {"label": "SCE8", "tone": 2, "cells": [null, "cards", null, null, "capability map", null, null]}, {"label": "SCE6", "tone": 4, "cells": [null, null, null, null, "capability map", null, null]}, {"label": "SCE9", "tone": 1, "cells": ["lifecycle", "cards", null, null, "capability map", null, null]}, {"label": "SCE10", "tone": 1, "cells": ["SOR table, failures", null, null, null, null, null, null]}, {"label": "SCE11", "tone": 3, "cells": [null, null, "buyer cards", null, null, null, null]}, {"label": "SCE12", "tone": 3, "cells": [null, null, "stage sheet", null, null, null, "what to ask"]}, {"label": "SCE13", "tone": 2, "cells": [null, "card set, conflicts", null, null, null, null, "cards' field 2"]}, {"label": "SCE14", "tone": 2, "cells": [null, "implementer card, K10", null, "effort lines", null, null, null]}, {"label": "SCE15", "tone": 5, "cells": [null, null, null, "arithmetic", null, "two-sided case", "acceptance"]}, {"label": "SCE16", "tone": 6, "cells": [null, null, null, "cost model", null, null, null]}, {"label": "SCE17", "tone": 4, "cells": [null, null, null, null, "sheets, comparison", null, null]}], "caption": "Section 2 of this unit: which earlier unit's deliverable fills each of the memo's seven parts, from the table in that section. The parts are the brief's; the assignment of deliverables to parts is this unit's working description. SOR: system of record (SCE10)."}
```

## 3. A claim the memo can source, and one it must mark as an assumption

Every sentence in a memo is one of three things: a claim about the world, a claim about the operation or product, or the bet. Each is marked differently.

**Claims about the world** carry a grade by SCE1's key, the source's own terms, whose figure it is, the sample and the year. A finding from one setting applied to another is labelled inference: every study of record accuracy that SCE4 opened and that reports a share of records wrong was carried out in retail stores, so a memo that uses one for a warehouse says so (SCE4, opening). A claim on the course's list of common claims is named as a claim and set against its evidence. Four bear on most memos in this market: one platform from one vendor lowers total cost (C9: no independent source found, SCE10 §12, SCE16 §5); the vendor in the Leaders quadrant is the best choice (C10: no independent source found for outcomes, SCE17 §3); buyers decide on the demonstration (C13: no independent source found, SCE12 §6, SCE15 §7); users will work around any system they dislike (C14: not tested in the setting, SCE13 §5.1).

**Claims about the operation or the product** come from the operation's own records, its people or the product's own documentation. In a real memo they are "the operation's figure" with the record named and dated; in the course's case they are [register] or a case assumption. A count of events, a time per step and a cost per error are always the operation's: the course opened none (SCE15 §4). A price is always the vendor's quote: no public figure exists for the price of any line to any customer in what the course opened (SCE16 §1). A line on a buyer or role card is a working description until the person it describes confirms it (SCE11 §7; SCE13 §1).

**The bet** is an assumption by definition. What the memo can do is split it into its premises and mark each: this premise is sourced, at this grade; this one is the operation's figure; this one is the course's working description; this one has no source anywhere. A bet whose premises are all working descriptions can still be made; the memo then says so in its first paragraph.

Five marks cover everything a memo writes, in this course's working rule:

| Mark | Used for | Example from the filed units |
|---|---|---|
| A grade: [independent], [analyst], [vendor-reported], [practice] | A claim about the world from an opened source | Store studies found 31% to 65% of records wrong, on different definitions (SCE4 §4) [independent] |
| [register], or "the operation's figure" | A fact about the operation, from its own record | Web orders promised from stock the centre cannot find [register] |
| Case assumption, or "(fictional)" | A figure set for the arithmetic, in the course's case only | 12 disputed client invoice lines a month (SCE15 deliverable B) |
| Working | The course's own account, with no source behind it | The four kinds of feature and their tests (SCE15 §3) |
| "No public figure"; "no independent source found" | A gap, said plainly | Cost of one short or wrong pick (SCE4 §9) |

```viz
{"kind": "decision", "title": "Sourced, or marked?", "root": {"q": "Is the line about the world?", "tone": 3, "branches": [{"label": "yes", "to": {"q": "Was a source opened that says it?", "tone": 2, "branches": [{"label": "yes", "to": {"outcome": "Grade it by SCE1's key", "tone": 2}}, {"label": "no", "to": {"outcome": "No independent source found", "tone": 5}}]}}, {"label": "no", "to": {"q": "Is it about the operation or product?", "tone": 4, "branches": [{"label": "yes", "to": {"outcome": "The operation's figure, or no public figure", "tone": 4}}, {"label": "no", "to": {"outcome": "The bet: split into premises, mark each", "tone": 1}}]}}]}, "caption": "Section 3 of this unit: the course's working rule for marking each line of a memo, for three of the five marks in that section's table (a grade, the operation's figure, a stated gap) and for the bet; case assumptions and working lines are marked as that table says; the grades are SCE1's key (SCE1 section 10). No source opened sets out this rule."}
```

## 4. Writing it for a product leader and a sales leader at once

The two readers read the same evidence for different decisions. What each needs is already in the filed units.

**What the product leader needs.**

- The settlement: the change to the feature that removes its cost to the card that loses (SCE15 §3). A feature that passes the buyer test and fails the user test sells and then lands its cost on a card (SCE15 §6).
- The acceptance measure: the touched card's field 2, written into the feature's definition and watched in close support (SCE15 §6, practices 1 and 5).
- The cost lines the feature moves, and which of them product design can move: most are paid in the customer's own hours, which no invoice shows (SCE16 §9, inference).
- The implementation effort: what configuration, integration and data the feature needs, and where the seam with another system falls (SCE10; SCE14 §2).

**What the sales leader needs.**

- The buyer card that gains, in its own term (labour time, training time, error cost, risk), and every card that can veto (SCE11; SCE15 §4).
- The stage at which the feature can be seen. A scripted demonstration, in which the buyer writes the scenarios ([Info-Tech, "ERP Vendor Demonstration Script Template"](https://www.infotech.com/research/erp-vendor-demonstration-script-template), as SCE12 §6 read it) [analyst], cannot show volume and peak, the configuration behind the screen, the seams or the shift (SCE12 §6, inference). A feature that works across a seam is seen only if the script stages the exception, or in a proof of concept (SCE15 §5).
- What may be claimed. A vendor's description of itself is evidence of what it claims (SCE1 §9), and a salesperson's account of why a deal was won is the seller's account (SCE12 §10, inference).
- How little time the product gets in the room: Gartner's 2018 article, from a survey of 750 business-to-business buyers in complex purchases, gives 17% of buying time spent meeting potential suppliers and about 5% with each of three ([Gartner, "How B2B Sales Reps Maximize Customer Interactions", 15 Aug 2018](https://gcom.pdo.aws.gartner.com/smarterwithgartner/b2b-sales-reps-maximize-customer-interactions), as SCE15 §2 read it) [analyst].

**Where the two pull apart**, as this unit's inference from the units named:

- **A buyer-only feature.** SCE15's case at Ostrel Foods (fictional) showed a route change on a map that sells on the operations director's measure and moves its cost to the team lead at staging (SCE15 deliverable C, version A). The sales line wants it; the product line, holding Ilse's card, does not.
- **Implementation effort and services revenue.** A feature that cuts implementation effort cuts the revenue of a vendor paid for that effort, while it may raise the number of customers a services team can bring live; no source shows which effect is larger (SCE16 §3.3, inference).
- **Demonstrability.** Features that demonstrate well and fail in use, and features that work and cannot be demonstrated, are different lists: the first sells in the room where the buyer cards sit, and the second shows on the shift and at the next upgrade, where the role cards sit (SCE15 §5, inference).
- **The users' place.** In one small consultancy's purchase of a customer relationship management package, salesmanship "directed by the vendor/consultant and focussed on the interests of senior management" marginalised users' needs and secured the purchase ([Howcroft & Light, 2008](https://doi.org/10.1108/17410390810911203), abstract, as SCE11 §2 read it) [independent: one case]. A sale can succeed on the committee's cards alone; whether the product then holds on the floor is a separate question, which part 7 tests.

**How the memo carries both.** The worked memo uses three devices, each the course's working description. It opens with a summary that states the bet, its kind (SCE15 §3), its weakest premise and its test. Each of parts 1 to 6 ends with one line for product and one for sales, drawn from the same evidence. And the evidence table at the end lists every premise with its mark, so neither reader can quote a working line as a finding.

## 5. Finding an opportunity in the case operations

The worked memo had to be argued from the case register and from public evidence the filed units opened. Its opportunity was chosen by reading each operation's known trouble [register] against the deliverables that already touch it.

| Operation and trouble | Deliverables that touch it | What is missing |
|---|---|---|
| Corvane: web orders promised from stock the centre cannot find [register: known trouble] | SCE1 A rows 2, 3, 6; SCE4 A and §9; SCE10 A rows 6, 7, 9 and B rows 1, 3; SCE11 B cards 1 to 6; SCE12 B; SCE13 cards 1, 3, 5, 10 to 13 and K1, K2, K5, K9; SCE15 §3 (the one-step short-pick entry); SCE16 A; SCE17 B | No register count of short picks or of their cost |
| Ostrel Foods: routes changed after picking began (a register row added by SCE5 and SCE10) | SCE13 card 4 and K3; SCE15 C | Full buyer cards for Ostrel were never built (SCE15 notes; flag F201); no cost model |
| Tandric Logistics (fictional): invoices disputed because activity was not recorded [register: known trouble] | SCE10 B row 11; SCE11 C; SCE14 A to D; SCE15 B | No cost model; Tandric's systems' vendor is not in the register (SCE15 deliverable B) |

Corvane's trouble has the most deliverables behind it, and two register rows make it a live question for a vendor of the case: Corvane signs with Halvern Systems (fictional) for Halvern Warehouse, and Halvern Order and Halvern Transport are priced as options whose purchase is left open (SCE16's register row, a case assumption there). SCE15 §3 already named the feature at the centre of it as its example of a feature that serves both sides: a short-pick entry that takes one step and raises a count of the location (working). The worked memo takes that feature from an example to a bet. Ostrel's buyer cards are not built here, because the memo does not need them (flag F201).

## 6. The memo that matters

The worked memo is written on a fictional retailer, for a fictional vendor, with fictional counts. It shows the form. The memo that matters is the one you write next, on a real opportunity in a real operation or product, and that memo needs knowledge this course does not hold:

- **The operation's own counts**: how many short picks, splits, declines, disputes or late changes it has a week, from its own records (SCE15 §4).
- **The operation's own costs**: its loaded hourly cost, its cost of a shipment, of a service call, of a lost sale (SCE15 §4; SCE16 §1).
- **The vendor's own figures**: its prices, its win and loss record, its implementation effort per customer, none of which is public for a private company (SCE12 §10; SCE16 §1).
- **The product's own design**: what it records, which system holds which fact, what its interfaces carry, from its documentation and its engineers (SCE10 §7; SCE17 §6).
- **The people's own view**: whether the lines on the role and buyer cards hold for the people they describe, from site visits and from colleagues who were in the selections (SCE11 §7; SCE13 §1).

The course gives the questions and the marks. The answers come from the people and the records the course has no access to, which is why every unit's "On a site visit" section is a list of questions.

The template in the deliverable is also the form the two deep dives' deliverables can be added to (course map). Which parts each bears on is this unit's working reading: DD-SCE1's account of the logistics provider's business on parts 3 and 4 for a provider, and DD-SCE2's exceptions and peak on parts 1 and 7; the rows are left open in the template.

## On a site visit

This unit is about the memo, so the questions are for colleagues in product, sales and services, about a real opportunity you are writing up.

- **Ask product** which customer problem the last three roadmap items were meant to remove, and where the record of that problem lives (part 1).
- **Ask product** which role's measure each of those items was accepted on, and who reads it after go-live (part 7; SCE15 §6).
- **Ask sales** which buyer asked for the capability, in which stage, and in whose words; and whether any committee member could have vetoed it (part 3; SCE12).
- **Ask sales** which scenarios buyers write into scripted demonstrations for this capability, and which the team steers away from (part 6; SCE15 §5).
- **Ask services** how long the capability takes to configure for a new customer, and what it needs from the customer's other systems (part 4; SCE14).
- **Ask anyone** what figure would make the team drop the item, and whether that figure is being collected (part 7).
- **Ask anyone** where the customer keeps a second record beside the product for this work (part 7; SCE13 §5).

## Self-check

1. **Name the memo's seven parts and the unit whose deliverable fills each.**
   The operation and the problem (SCE1, SCE4, SCE10, with the flow maps); the users by role card (SCE5, SCE8, SCE9, SCE13, SCE14); the buyers by buyer card (SCE11, with SCE12's stage sheet); what it costs today (SCE16, with SCE15 §4 and SCE4 §9); how the field handles it (SCE6, SCE8, SCE9, SCE17); the bet (SCE15); what would show it wrong (SCE15's acceptance measure, the cards' measures, SCE4's count plan) (section 2).
2. **Which lines of a memo can never be sourced from the public record, and how are they marked?**
   Counts of events, times per step, costs per error and prices: the operation's figure or the vendor's quote, or "no public figure" where neither is in hand; the course opened none (sections 3 and 6; SCE15 §4; SCE16 §1).
3. **What does the course's evidence say about the demonstration's weight, and what follows for the memo's sales line?**
   No independent source found for C13; Gartner's 2018 article gives 17% of buying time spent with suppliers [analyst]. The sales line cannot rest on a claim that the demonstration decides; it states the scenario a buyer would have to script to see the capability (sections 3 and 4; deliverable A, part 6).
4. **Why does the worked memo not argue Halvern Order on lower total cost?**
   Because C9, that one platform from one vendor lowers total cost, has no independent source; the one comparative study is a single ERP case. The memo argues on the seam the purchase would move (section 3; deliverable A, part 5; SCE10 §12).
5. **What do the opened studies show about record accuracy, and where were they done?**
   In stores, 31% to 65% of records did not match the shelf, on different definitions; the one distribution-centre study, daily data from one apparel retailer's centre and a simulation built on them, found daily variation in inaccuracy raising inventory and lowering service; no study gives a warehouse share, and C4 has no independent source (deliverable A, part 1; SCE4 §§4, 9, 10).
6. **In the worked memo, why is the hold on a short-picked location a cost to anyone?**
   If the short was a picker's error and the units are there, the hold keeps real stock off sale until the count, the cost an availability buffer also carries; the settlement is a count in the same shift (deliverable A, part 6).
7. **What is the memo's test of its own bet?**
   Seven tests named in advance, each with a measure, a date and a threshold; among them whether counts after shorts find discrepancies, whether the promise failure rate at the centre falls from one peak to the next, whether shorts are still reported, and whether a second record appears (deliverable A, part 7).
8. **What does a real memo need that this course does not hold?**
   The operation's counts and costs, the vendor's prices and record, the product's design, and the people's own view of the cards (section 6).

## Deliverable

Four parts: A, one complete worked memo; B, the memo template, each blank naming the earlier deliverable that fills it; C, a one-page checklist for your own memo; D, glossary lines. In A, every operation, person and vendor is the case register's and fictional; every figure is marked [register], (fictional) for a case assumption this unit sets (notes), or sourced to a filed unit's sourced text with its grade. No figure in A is a benchmark, and none is evidence about the world.

### A. Worked memo: the short-pick loop, Halvern Systems (fictional) at Corvane (fictional)

| | |
|---|---|
| To | Halvern Systems' product leader and sales leader (fictional roles; the register names no one at Halvern) |
| From | The product team for Halvern Warehouse and Halvern Order (fictional) |
| Date | 29 November 2026 |
| Subject | The short-pick loop: a short reported in one step, the location held and counted in the same shift, the line re-sourced |
| Status | A bet, for decision. Every figure is fictional or sourced as marked; every price is "no public figure" |

**Summary.**

- **The bet.** Build the short-pick loop in Halvern Warehouse (version A) as standard, and, once version A's test 1 passes, its order side in Halvern Order (version B), first for Corvane, whose web orders are promised from stock the centre cannot find [register: known trouble].
- **The kind.** Serves both sides (SCE15 §3), on two settlements (three for version B): Mina's rate counts the work done on shorts, and counts triggered by shorts replace scheduled counts of the same locations, made in the same shift by someone who did not pick the location; for version B, store caps for Freya.
- **The strongest evidence.** The mechanism: record errors that leave phantom stock on sale are documented in stores, and their effect on inventory and service in one distribution centre's data and a simulation built on them, with their settings stated (part 1) [independent]; that such errors enter at the pick is the textbook's account [practice] and SCE4's inference.
- **The weakest premise.** How many of Corvane's shorts are phantom stock, and what each costs: no figure in the register and no public figure (part 4).
- **The test.** Seven tests, each with its measure, date and threshold, the first decided eight weeks after go-live and the promise read after the first peak (part 7). The sales line rests on a scenario the buyer scripts, because no source shows that buyers decide on the demonstration (C13; parts 6 and 7).

#### 1 · The operation and the problem

**The operation.** Corvane (fictional) sells own-label clothing and accessories through 60 stores in four European countries and one website, from one distribution centre of 28,000 m² with about 18,000 items counted by size and colour; web orders are one to three items; peak runs from mid-November to early January with web volume about four times a normal week; the centre has about 140 staff in a normal week and about 260 in peak, the difference from agencies [register]. Its systems are an ERP, a warehouse system about twelve years old on its own servers and near the end of its vendor's support, an order system for the website, and carriers booked through each carrier's own portal [register]. Corvane signs with Halvern Systems (fictional) for Halvern Warehouse by cloud subscription over five years; implementation takes twelve months with go-live planned after peak; Halvern Order and Halvern Transport are priced as options, their purchase open [register, case assumptions added by SCE16].

**The problem, as physical work.** The order system promises a web order from the centre's stock; the record shows units at a pick location and the shelf holds none (**phantom stock**: the record above the shelf, DeHoratius et al. 2023, as SCE4 §4 read it [independent]). Mina, who picks web orders [register], finds the location empty and reports the line short. A **short pick** is a pick that finds less at the location than the line asks for (SCE3 §10). What happens next is SCE4 §9's chain: the order system can re-source the missing line to a store, where Freya ships it, and the customer receives two parcels at two times; if no store has the size, the line is backordered or cancelled; the customer calls Jonas [register, added by SCE4; the chain is SCE4's inference]. On SCE1's map the problem starts at the Promise and Source steps and shows at the Pick step (SCE1 deliverable A, rows 2, 3 and 6).

**Where the wrong fact sits.** In SCE10's system-of-record table for Corvane, stock by location in the centre is the warehouse system's (row 7), the stock sellable on the web is the order system's, computed from the warehouse's records (row 6), and the short pick is the warehouse system's (row 9) (SCE10 deliverable A: working placements on Gartner's definitions, the order system's enterprise inventory in its distributed order management page (part 5) and the warehouse system's receiving, storing, counting and picking in its [warehouse management systems page](https://external.pi.gpi.aws.gartner.com/reviews/market/warehouse-management-systems), as SCE10 §2 read them [analyst]). From the short pick to delivery the three systems never agree, and the short line is known only to the warehouse system until a message carries it to the order system (SCE10 §8, that unit's reading). The two handoff failures at this seam are SCE10's catalogue rows 1 and 3: the promise from stock the centre cannot find, and a short not passed back, so the order shows lines that will not ship (SCE10 deliverable B).

**How the record goes wrong.** SCE4's cause tree for Corvane lists eight causes that produce phantom stock: a carton count accepted unchecked or the wrong size recorded at receipt, a carton put to a location other than the one scanned, a forward location restocked from the wrong reserve location, a picker taking from a convenient location, a short pick confirmed as full, a wrong size taken, a damaged unit set aside without a status change, and theft; which dominates at Corvane is not in the register (SCE4 deliverable A, that unit's reading). Bartholdi and Hackman's rule is that product should be "scanned at all key decision points" so the record keeps up with the goods ([*Warehouse & Distribution Science*, release 0.98, ch. 3](https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf), as SCE1 §2 read it) [practice]; with shared storage, pickers taking from convenient locations create "discrepancies between book and physical inventory at two locations" (§2.4, as SCE4 §4 read it) [practice].

**What the research shows, and where.** In 37 stores of one retailer, 65% of nearly 370,000 records were inaccurate ([DeHoratius & Raman, 2008](https://doi.org/10.1287/mnsc.1070.0789), abstract, as SCE4 §4 read it) [independent: stores]; in 91 stores of seven European retailers, about 59.54% of audited SKUs did not match the system, 54.08% in fashion ([Rekik, Syntetos & Glock, ECR, October 2019](https://orca.cardiff.ac.uk/142664/1/84486%20ECR%20Inventory%20Inaccuracy%20Report.pdf), as SCE4 read it) [independent: stores]; in ten stores of one drugstore chain, 31% of items had discrepancies in the week-3 count ([DeHoratius et al., 2023](https://doi.org/10.1287/msom.2022.1119), as SCE4 read it) [independent: stores]. In one distribution centre serving both channels of a midsize US apparel retailer (27 SKUs per channel over 10 business days) and a simulation built on those data, daily variation in record inaccuracy "increases inventory levels while also decreasing service levels" ([Kull, Barratt, Sodero & Rabinovich, 2013](https://doi.org/10.1111/jbl.12019), author's version, as SCE4 §9 read it) [independent: one centre]. No study opened gives a share of warehouse records wrong, and the claim that good sites run at 99.9% accuracy (C4) has no independent source (SCE4 §10). That Corvane's centre has the problem is the register's; how large it is there is unknown.

**Why now.** In a survey of senior information-systems decision makers at US and Canadian organisations, "limited availability of system support" and "system capability shortcomings" were among the key determinants of intentions to replace a system ([Furneaux & Wade, 2011](https://aisel.aisnet.org/misq/vol35/iss3/6), abstract, as SCE16 §7 read it) [independent: abstract only; systems in general]. Corvane's old system is near the end of its vendor's support [register], and its replacement is the moment the loop can be built in the standard product, before Corvane's configuration is set (this memo's inference from SCE6 §4 on configuration and customisation).

- *For product:* the problem is a seam problem between two facts with two owners (SCE10 rows 6 and 9); a fix inside one system can shorten the time the wrong fact is on sale, and only a fix across both can stop the next promise.
- *For sales:* the problem is Corvane's own named trouble and Edda's first demonstration question (part 3); the evidence for the mechanism is in stores and one centre, and nothing public says how often it happens at any warehouse.

#### 2 · The users it touches, by role card

The role cards are SCE13's, in SCE13's form; most of their lines are working descriptions (SCE13 §1). "A" and "B" are the two versions of part 6.

| Role card | Measured on (field 2) | What the loop changes | Reason to use or avoid | Conflict and settlement |
|---|---|---|---|---|
| Mina, operator, picks web orders (card 1) | Picks per person-hour against a standard; picking accuracy (Bartholdi & Hackman §3.3, as SCE5 read it) [practice] | A: a short entered in one step, with a reason, on the handheld | Use: one step where today time spent reporting a short is time against her standard (SCE13 K2) [working]. Avoid if the time spent on shorts still counts against her rate | K1, K2. Settlement: her rate counts the work done on shorts, her card's own ask (field 8) [working] |
| Carla, inventory controller (card 3) | Inventory accuracy by WERC's measures, with definition and netting stated (SCE4 §10) [practice: WERC's names; the definitions the course's] | A: a count task for each short, in the same shift, and an adjustment that, above a limit, is approved by someone other than the counter | Use: the short reported where it happened, while the error is fresh (SCE13 K2) [working]. Avoid if each short adds a count to her queue on top of the scheduled ones | K1, K2. Settlement: triggered counts replace scheduled counts of the same locations, and the count goes to a counter who did not pick the location (part 6) [working] |
| Marek, site manager (card 5) | Cost per unit handled; on-time and accurate shipments; injuries; staff turnover [working] | A: a count yield report (counts after shorts that found an error) | Use: accurate shipments, and labour time on shorts that he can see [working] | K5 with Edda. No new conflict |
| Tobias, outbound shift supervisor (no role card; register) | Not carded (SCE13 §1) | A: a short line no longer silently misses his shift; it shows as held | Neutral [working] | No card: a gap (SCE13 §1; flag F49) |
| Lena, e-commerce operations (card 12) | Promise accuracy; split rate; seller cancellations; store rejection rate; order fill rate [working] | B: the short line arrives in her queue already re-sourced or flagged, with its cause | Use: fewer stuck orders with no cause (card field 8: an exception queue by cause) [working] | K9. A re-sourced line can be a split; the split decision stays in Oskar's rules |
| Jonas, customer service agent (card 10) | Contacts handled; resolved at first contact; "where is my order" contacts [working] | B: the customer told when the date moves | Neutral to use; fewer calls about missing items, which he also answers [register, added by SCE4] | K9 |
| Freya, store associate (card 11) | Web orders packed by collection time; store rejection rate; pickup ready time [working] | B: re-sourced lines may reach her store | Avoid if re-sourcing sends her lines her shelf cannot fill: fashion retailers told Hübner et al. that many sizes and colours leave few units per store and that misplaced items are hard to find ([2016, p. 279](https://doi.org/10.1007/s40685-016-0034-7), as SCE9 §2 read it) [independent: interviews, German-speaking countries, non-food] | K4. Settlement: store caps (SCE9 O18, working) and Freya's decline, which re-sources again (SCE9 card 2) [working] |
| Oskar, sets the order rules (card 13) | Outbound shipping cost per order; split rate; promise accuracy; store workload [working] | B: the held units leave the sellable figure; his availability buffers (SCE9 §2, a working term) cover less | Use: a test of the rule on past orders and a record after are his asks (field 8) [working]; neutral on the loop itself | K5, K9 |

People whose work changes and who hold no card: the counter, if not Carla (this memo sets the count to Carla or someone she names who did not pick the location; fictional), and Tobias. Inputs on the user side: shorts per week and minutes per short entry (part 4, fictional).

- *For product:* two cards decide the user test, Mina's and Carla's, and each needs its settlement in the first release.
- *For sales:* none of the touched cards is on the selection committee except Marek (SCE11 deliverable B); whether Mina, Tobias or Carla attended the scripted demonstration is not in the register (SCE12's register row).

#### 3 · The buyers who would pay, by buyer card

The buyer cards are SCE11's for Corvane, in its seven-field form; their lines are working descriptions (SCE11 §7).

| Buyer card | Answers for, or fears (fields 2 and 3) | Reason to pay, and the term | Arithmetic and inputs | Can veto (field 7) |
|---|---|---|---|---|
| Edda, vice-president supply chain; operations executive and sponsor (card 1) | The web promise; web orders promised from stock the centre cannot find [register]; a go-live that stops orders leaving the centre in peak [working] | Fewer web promises made from phantom stock. Risk, then error cost. Her card's first demonstration ask is "Show a web order promised from stock the centre cannot find, and what happens next" (field 6) [working] | Exposure in part 4; about four times as many web orders exposed per day in peak [register; SCE15 §4 arithmetic] | Yes, as sponsor [working] |
| Marek, site manager (card 4) | Cost per unit handled; on-time and accurate shipments; agency staff who cannot learn the screens before peak [working] | Labour time on shorts; accurate shipments. His card asks to be shown "a short pick on a web order from the handheld" and "counts after short picks" (field 6) [working] | Minutes per short × shorts per week (part 4, fictional) | Not formally; his view reaches Edda [working] |
| Ravi, IT director (card 2) | The interfaces between the ERP, the order system and the warehouse system; owns the order-to-warehouse interface [working; register, added by SCE10] | Version A: the hold and the short must reach Corvane's current order system through his interface; a reason to pay only if the message is standard. Version B: the seam becomes Halvern's (SCE10 deliverable A, rows 5 and 6) [working]. Risk | Interfaces to keep: one fewer in version B (SCE16 deliverable A, rows 4 and 13) [working] | Yes, on technical grounds [working] |
| Helene, chief financial officer (card 3) | Cost over the system's life; what buying order and transport from the same vendor changes in the total (field 6) [working] | Indirect: error cost, as Edda's line. Version B adds Halvern Order's subscription and its implementation (SCE16 row 13); no source shows one vendor lowers the total (C9) | No public figure for any line (SCE16 §1) | Yes, on cost [working] |
| Procurement (card 5) and the integrator (card 6) | Process and contract; delivery of the implementation [working] | None specific; procurement asks for every claim made in a demonstration in writing (card 5 field 6) [working] | None | Procurement on process [working]; the integrator no |

- *For product:* Ravi's card decides version A's form: the hold must travel in a message Corvane's current order system can read, or version A stops at the warehouse wall.
- *For sales:* Edda and Marek have already asked for this scenario on their cards; Helene's question about version B is answered with "no public figure" and the seam, never with a total-cost claim.

#### 4 · What it costs Corvane today

**The links of the chain, and whose figure prices each.** Every price below is Corvane's own; the course opened no public figure for any of them.

| Link (SCE4 §9) | Who bears it | What prices it |
|---|---|---|
| A web line promised from phantom stock | Edda's web promise | The cost of a broken promise: no public figure (SCE4 §9; SCE15 §4) |
| Mina's time on the short | Marek's cost per unit handled | Minutes per short × loaded hourly cost: Corvane's figures |
| Carla's count of the location | Marek's cost per unit handled | Minutes per count × loaded hourly cost: Corvane's figures |
| The line re-sourced to a store: two parcels, two shipments | Lena's split rate; Freya's store work; the shipping cost Oskar is measured on | Price per shipment: Corvane's carrier rates |
| A backorder or a cancellation | Lena's cancellations | The lost sale: Corvane's figure |
| The customer's call | Jonas's contacts | Cost per contact: Corvane's figure |

One store result points the same way without a price: test stores whose records were corrected to a count had higher sales over the next 12 weeks than control stores, by 3.83% to 8.38% by retailer, a simple average of 5.98% (ECR report, as SCE4 §5 read it) [independent: stores]. Applying it to a distribution centre is this memo's inference; SCE4 §5 reads the warehouse form of that result as fewer short picks, also an inference.

**The arithmetic, with fictional inputs.** The form is SCE15 §4's: a count of events from the operation's records, a change per event from a test on the floor, priced by the buyer.

- **Shorts.** 30 web lines reported short a week at the centre in a normal week (fictional). If shorts rise with web volume, about 120 a week in peak (this memo's arithmetic from the register's four times; that shorts scale with volume is an assumption, untested).
- **Labour time at the pick.** 1 minute saved per short entry by the one-step entry (fictional) × 30 = 30 minutes a week; about 120 minutes a week in peak (arithmetic). Small, and stated as small: the loop does not earn its place on Mina's minutes.
- **Days a phantom stays on sale.** Today a short-picked location is counted on average 3 days after the short (fictional; that Carla counts after shorts is a register row added by SCE4 as an assumption). Upper bound on exposure: 30 shorts × 3 days = 90 location-days a normal week in which phantom units can be promised, and 120 × 3 = 360 in peak, if every short is phantom stock (arithmetic). Version A holds the location's recorded units from the moment of the short, so the location stops feeding promises once the hold reaches the current order system in Ravi's stock feed (part 3); version B removes the units from the web's sellable figure at once, without waiting for a stock feed. Web orders promised per location-day: Corvane's figure.
- **The cost of the hold.** When a short was the picker's error and the units are there, the hold keeps real stock off sale until the count: held units × hours until the count, priced at Corvane's lost sales per unit-hour (Corvane's figure). The memo's target is a count within the same shift (fictional target), which caps each wrong hold at one shift.
- **Counts.** One count per short: 30 a week, about 120 in peak (arithmetic, fictional input). They cost Carla's time unless they replace scheduled counts. In ten drugstores, count rules that favour high-activity items or past errors found discrepancies best, the best "over twice the discrepancies detected by random selection" (DeHoratius et al. 2023, as SCE4 §5 read it) [independent: stores]; that a count triggered by a short is such a high-yield count is this memo's inference.

**The system's cost lines the bet touches.** On SCE16's total-cost model for Corvane (deliverable A there), four lines:

| SCE16 row | Line | What the loop does to it |
|---|---|---|
| 4 | Order system and carrier interfaces | Version A adds the hold and the short to the stock feed Ravi's team keeps with the current order system |
| 5 | Customisation | If the loop is standard, Corvane does not build a short-pick process of its own and carry it through every release (SCE6 §4) |
| 11 | Training | One step to learn for each agency starter each peak, about 120 a peak (SCE16's arithmetic from the register's 260 less 140) |
| 13 | Option: Halvern Order | Version B needs it; adds its subscription and implementation; removes row 4's order interface from Corvane's side |

No row carries a price: no public figure (SCE16 §1).

- *For product:* the arithmetic says where the value is, in days of exposure and in counts that find errors, and where it is not, in Mina's minutes.
- *For sales:* nothing in this part may be quoted to a buyer as a saving; every count is fictional and every price is Corvane's own.

#### 5 · How the field handles it

**The capability lines.** No line of the course's capability lists names the loop as a whole. Its parts are named: directed picking on a handheld (W17) and cycle counting and adjustments (W12), each named by Bartholdi and Hackman [practice] and Gartner's glossary [analyst]; stock statuses (W10, Gartner's glossary "inventory management" [analyst], the attributes SCE4's working list) (SCE6 §6); enterprise inventory for available-to-promise, mandatory in Gartner's definition of distributed order management (O5) ([Gartner Peer Insights DOM page, July 2025](https://www.gartner.com/reviews/market/distributed-order-management-systems), as SCE9 §2 read it) [analyst]; re-sourcing a line declined or short (O13) and the availability buffer (O7), both working with no source; order status and notifications (O19; mandatory in Gartner's DOM definition as order visibility, tracking order status and communicating it to other systems and to customers [analyst]; the line's name SCE9's) (SCE9 §§11, 13). By SCE10 §7's working rule, the system that records the physical event owns the fact of the event: the short and the hold are the warehouse's, the sellable figure the order system's.

**Other ways a product can meet the problem** (working types; no source opened measures how common any is):

| Approach | What it does | Its cost | Source |
|---|---|---|---|
| Availability buffer | Holds back units at each location from sale, so a few miscounted units do not become broken promises | Real units held everywhere, all the time | SCE9 §2: a working term; no source opened describes or tests it |
| Scheduled cycle counts | Counts a selected part of the stock on a schedule | Counts the locations with no error too | SCE4 §5; W12 [practice; analyst] |
| Count when the record reaches a threshold | Counts when the recorded quantity falls below a level | Misses phantom stock above the threshold | Kök and Shang's model finds the policy near optimal in a numerical study ([2007](https://doi.org/10.1287/msom.1060.0136), abstract, as SCE4 §5 read it) [independent: a model] |
| The loop (this bet) | Holds and counts the one location the short points to | A wrong hold, for at most a shift (part 4) | This memo; SCE4 §5 lists the short-pick trigger as that unit's inference, untested |

As this memo's inference, the loop is the buffer applied to one location after evidence, for a few hours, in place of every location all the time.

**The three case vendors, on this capability** (SCE17 deliverable B's sheets and E's form; all fictional, marked case):

| Line | Halvern Systems (fictional) | Varnby Software (fictional) | Kestrow (fictional) |
|---|---|---|---|
| Where the claim sits | Halvern Warehouse core, assumed to hold cycle counting (W12) and directed picking (W17) (SCE6's register row); Halvern Order's Availability and Sourcing Rules modules [register] | Varnby Warehouse, a module of its ERP; no order system [register] | Kestrow WMS with Mobile; no order system [register] |
| The claim, in its words | "One vendor for execution" [register] | "No integration to build" [register] | "Live in weeks" [register] |
| On short picks | No claim in the register | No claim in the register | No claim in the register |
| Stock statuses (the hold) | No claim in the register (SCE6's register row) | No claim in the register | No claim in the register |
| What a demonstration must show | A short on the handheld, the hold, the count and the web's sellable figure falling, across Halvern Warehouse and Halvern Order | Whether the ERP's warehouse module passes a short to whichever order system the buyer runs | The short and the hold in Kestrow WMS, passed to an order system Kestrow does not sell |

None of the three is on any real analyst list or has a public price (SCE17's register row). As this memo's reading of the register: a vendor that sells no order system can build version A and must leave version B's order side to the buyer's order system and its interface.

**The real market.** The course maps no real vendor's product line (brief). A reader who writes this memo for a real product builds SCE17's single-capability comparison on "short pick to promise" from vendors' own pages, dated and graded vendor-reported, and writes "no public claim found" where none is found (SCE17 §6). An analyst list will not settle it: the claim that the vendor in the Leaders quadrant is the best choice (C10) has no independent source for outcomes, and the one ethnographic study opened found users treating the Magic Quadrant as real while doubting it ([Pollock & Williams, 2009](https://doi.org/10.1016/j.infoandorg.2009.01.001), author's version, as SCE17 §3 read it) [independent: one case].

**One vendor or two.** Halvern's line "One vendor for execution" is the vendor's own claim about itself [register]. The claim that one platform from one vendor lowers total cost (C9) has no independent source; the one comparative study found is a single best-of-breed case in ERP, which found implementation time comparable and concluded "no one strategy is the 'best' for all contexts" ([Light, Holland, Kelly & Willis, ECIS 2000](https://aisel.aisnet.org/ecis2000/180), as SCE10 §12 read it) [independent: one case, two interviewees]. Version B is therefore argued on the seam it moves: in SCE10's table, the web order and the sellable stock keep their owner and the seam between order and warehouse becomes the vendor's (deliverable A, rows 5 and 6) [working].

- *For product:* the status the hold needs is a line the register gives Halvern Warehouse no claim for; building it is part of the bet.
- *For sales:* no competitor is said to lack the capability, since the register gives no claim for any of them, Halvern included; the sheet supports one sentence, that the scenario is what a demonstration must show.

#### 6 · The bet

In SCE15's two-sided case form (deliverable A there), fields 1 to 6.

**1 · The feature**

| | |
|---|---|
| What it does | **Version A (Halvern Warehouse).** The picker enters a short in one step on the handheld, with a reason (location empty, fewer than asked, damaged). The location's remaining recorded units of that item go to a held status at once. A count task for the location is issued in the same shift to a counter who did not pick it. The adjustment posts with a reason code; above a limit, someone other than the counter approves it. The hold lifts on the count. **Version B (Halvern Order).** Version A, plus: the held units leave the web's sellable figure at once; the short line is re-sourced by the sourcing rules, with the reason recorded; the customer is told if the date moves [working; a roadmap item assumed for this memo, not a register claim that Halvern sells it] |
| Product and module | Halvern Warehouse core (fictional); Halvern Order, Availability and Sourcing Rules modules (fictional) [register for the modules] |
| Physical work | The pick (SCE1 map step 6), the count (SCE4 §5), the promise and the choice of location (map steps 2 and 3; SCE9 §§2, 4) |
| Capability lines | W17, W10, W12 (SCE6 §6); O5, O13, O19 (SCE9 §13), with their grades in part 5 |

```viz
{"kind": "swimlanes", "lanes": [{"id": "mina", "label": "Mina, handheld", "tone": 4}, {"id": "wms", "label": "Halvern Warehouse", "tone": 2}, {"id": "count", "label": "Counter, not the picker", "tone": 3}, {"id": "oms", "label": "Halvern Order", "tone": 5}, {"id": "cust", "label": "Lena and the customer", "tone": 1}], "steps": [{"id": "short", "lane": "mina", "col": 0, "label": "Reports a short", "note": "one step, a reason"}, {"id": "hold", "lane": "wms", "col": 1, "label": "Holds the location", "note": "status: held"}, {"id": "cnt", "lane": "count", "col": 2, "label": "Counts the location", "note": "same shift"}, {"id": "adj", "lane": "wms", "col": 3, "label": "Posts the adjustment", "note": "above a limit, approved by another"}, {"id": "sell", "lane": "oms", "col": 2, "label": "Lowers the sellable figure", "note": "version B"}, {"id": "res", "lane": "oms", "col": 3, "label": "Re-sources the line", "note": "reason recorded"}, {"id": "tell", "lane": "cust", "col": 4, "label": "Told if the date moves", "note": "version B"}], "links": [{"from": "short", "to": "hold"}, {"from": "hold", "to": "cnt", "label": "count task"}, {"from": "cnt", "to": "adj"}, {"from": "hold", "to": "sell", "label": "held units"}, {"from": "sell", "to": "res"}, {"from": "res", "to": "tell"}], "caption": "Deliverable A, part 6 of this unit: the short-pick loop of the worked memo, version A in the first three lanes and version B's order side below; Halvern Systems and Corvane's people are the case register's, all fictional. The steps are the memo's working design, from SCE4 sections 3, 5 and 9, SCE10 section 7 and SCE13 cards 1 and 3; no source opened tests the loop."}
```

**2 · Each buyer card's reason to pay.** Part 3's table: Edda in risk and error cost; Marek in labour time and accurate shipments; Ravi in risk, on the condition that the hold travels in a standard message (A) or that the seam becomes Halvern's (B); Helene indirectly, with no price; procurement and the integrator none specific [working].

**3 · Each role card's reason to use or avoid.** Part 2's table: Mina and Carla use on their settlements and avoid without them; Marek uses (A); Lena uses (B); Jonas, Oskar and Tobias (no card) neutral; Freya avoids if re-sourcing overloads her store, settled by store caps and her decline [working].

**4 · The kind of feature**

| Test | Version A | Version B |
|---|---|---|
| User test | Passes on two settlements: Mina's rate counts shorts; triggered counts replace scheduled counts of the same locations, made by a counter who did not pick (K1, K2) | Passes on A's settlements and on store caps for Freya (K4) |
| Buyer test | Passes: Marek in labour time, Edda in risk; Ravi's veto holds unless the hold reaches the current order system in a message it reads | Passes: Edda in risk, Ravi in risk; Helene's question answered with no price and no C9 claim |
| Kind | Serves both, on the two settlements | Serves both, on three settlements |
| Demonstration type | W1 in part: a short on the handheld shows on prepared data; the count yield, the stock feed and the volume in peak (W2) cannot (SCE15 §5). The adjustment approved by another is W5: asked for in writing (SCE15 §5) | W1: it needs two products and a fault on cue, so it shows only if the script stages a web order promised from stock that is not there; in a proof of concept, partly (SCE15 §5) |

**5 · The evidence and its grade**

- The mechanism of phantom stock and record error: DeHoratius & Raman 2008, ECR 2019, DeHoratius et al. 2023 [independent: stores]; Kull et al. 2013 [independent: one centre]; Bartholdi & Hackman [practice] (part 1).
- Separation of duties: the US federal internal-control standard lists separating "the responsibilities for authorizing transactions, processing and recording them, reviewing the transactions" ([GAO-25-107721](https://www.gao.gov/products/gao-25-107721), para. 10.04, as SCE5 read it) [independent, for what the text says]; applying it to a warehouse is SCE5's inference, and which approvals Corvane's own controls require is a question for its finance team and auditors (SCE4 §5). The ECR report found discrepancies following manual adjustments in one retailer's data (as SCE4 §5 read it) [independent: one retailer].
- Triggered counts as high-yield counts: DeHoratius et al. 2023 [independent: stores]; the trigger itself SCE4 §5's inference, untested.
- The capability lines: Gartner [analyst]; Bartholdi & Hackman [practice]; O7 and O13 working (part 5).
- The cards, the conflicts and the settlements: SCE11, SCE13 [working].
- Not covered by any source opened: how often shorts are phantom stock at any warehouse; the time per short or per count; the cost of a broken promise, a re-sourced line or a call; whether a hold on a short-picked location helps or harms sales; whether buyers decide on the demonstration (C13).

**6 · What to do**

| | |
|---|---|
| Build | Version A as standard in Halvern Warehouse, with both settlements and the held status in the release Corvane goes live on (fictional); the hold and the short carried in a documented stock message for any order system. Version B in Halvern Order once A's test 1 (part 7) passes |
| Script | Offer Edda's own scenario: a web order promised from stock the centre cannot find, followed from Mina's handheld to the count, the adjustment and the web's sellable figure; then a short that was a picker's error, to show the hold lifting on the count [working] |
| Acceptance measure | Carla's field 2: inventory accuracy at the locations of shorts, by WERC's Inventory Count (Percent by Location) with the course's definition (SCE4 §10), read weekly with test 1's count yield beside it (SCE4 §4's sign: record minus physical); and Mina's field 2: picks per person-hour on shifts with shorts, with the time on shorts counted as work (cards 1 and 3) [working] |
| After go-live | Count shorts reported and Jonas's missing-item contacts each week; ask Carla and Lena whether they keep a list of shorts beside the system (SCE13 §5) [working] |

- *For product:* build A first, because every Halvern Warehouse customer can use it whatever order system it runs, and its test decides whether B is worth building.
- *For sales:* the scenario is Edda's and Marek's own ask; offer it in the script, and ask in the requirements list for the approval record in writing (SCE12 §5; SCE15 §5, W5).

#### 7 · What would show the bet was wrong

Each test names its measure, whose card it is, when it is read and the result that would make the team drop or change the bet. The thresholds and reading dates are this memo's decisions, fictional, set before the results exist.

| # | Test | Measure (card; definition) | Read when | Drop or change if (fictional threshold) |
|---|---|---|---|---|
| 1 | Do the shorts point to phantom stock? | Count yield: counts after a short that find the record above the shelf, over all counts after a short (a measure this memo sets, not a field 2 measure, read by Carla, card 3, beside her field 2; phantom as DeHoratius et al. 2023 define it) | Weekly; decided 8 weeks after go-live | Under 1 in 3: the shorts are mostly picker error. Keep the one-step entry and the count; drop the hold and do not build B |
| 2 | Does the promise improve? | Promise failure rate on web lines sourced to the centre: lines promised that could not be filled from the location chosen, over all lines promised (SCE9 §2, the course's working measure; Lena, card 12) | First peak after go-live, against the last peak before | Not lower: the loop's premise for the promise fails; stop B and review A's hold |
| 3 | Are shorts still reported? | Shorts reported per 1,000 lines picked, against Jonas's contacts about missing items (cards 1 and 10) | Weekly from go-live | Shorts reported fall while missing-item contacts do not: shorts go unreported, and Mina's settlement has failed |
| 4 | Does Mina's rate hold? | Picks per person-hour on shifts with shorts, the time on shorts counted as work (card 1) | Monthly | Lower than on shifts without shorts by more than the time the shorts took: the entry costs more than it saves |
| 5 | Is there a second record? | Whether Carla, Lena or Tobias keep a list of shorts beside the system (SCE13 §5) | At close support and after the first peak | Yes: the loop leaves a card's need unmet; find which measure the list protects |
| 6 | Does the hold cost sales? | Units held that the count found present, × hours held (a measure this memo sets, not a field 2 measure, read by Oskar, card 13, whose availability buffers it bears on; Corvane prices it) | Weekly; decided after the first peak | Above the value Corvane puts on the phantom promises the hold prevented (Corvane's figures): shorten the count window or drop the hold |
| 7 | Does it sell? | Whether prospects' requirements lists or demonstration scripts carry a short-pick scenario; whether Corvane buys Halvern Order (SCE12 stage sheet) | At each selection; at Corvane's option decision | No prospect asks in the next selections Halvern takes part in: the sales line fails, the product line stands on tests 1 to 6 |

Two gaps no test above can measure directly. People whose use is mandated cannot decline the system, and their view of it works differently from a voluntary user's ([Brown et al., 2002](https://doi.org/10.1057/palgrave.ejis.3000438), abstract, as SCE11 §5 read it) [independent: one banking field study]; in one supermarket chain's stores, second records and the old platform were widely kept in use beside the prescribed system ([van de Weerd et al., 2019](https://aisel.aisnet.org/ecis2019_rp/183), as SCE10 §11 read it) [independent: one chain], so a failed settlement may show as test 5 before it shows in any measure (this memo's inference). And the demonstration's weight in a selection is unmeasured: no independent source found for C13, and flag F146's search for an independent study of the demonstration in a selection found none (SCE15 §7; flag F194). Test 7 measures whether buyers ask for the scenario, which is what the evidence allows.

**Evidence table: every premise and its mark**

| Premise | Mark |
|---|---|
| Corvane promises web orders from stock the centre cannot find | [register: known trouble] |
| Record errors that leave phantom stock on sale occur, enter at receipt, put-away, replenishment and picking, and hurt service | [independent: stores; one centre]; [practice] for the textbook's mechanism; SCE4 §4's inference for where they enter |
| The short is known to the warehouse first, and the sellable figure is the order system's | SCE10 §§7, 8 [working, on Gartner's definitions, analyst] |
| A count triggered by a short finds errors more often than a random one | Inference from DeHoratius et al. 2023 [independent: stores] |
| Separating the counter from the approver protects the record | GAO-25-107721 [independent, for the text]; its warehouse use SCE5's inference |
| 30 shorts a week; 3 days to count; 1 minute saved per entry | (fictional) |
| Shorts rise with web volume in peak | Assumption, untested; four times the volume [register] |
| Every price and every cost per error | No public figure |
| Mina's and Carla's reasons to use and avoid; the buyers' reasons to pay | [working], on SCE11 and SCE13 cards |
| The register gives no case vendor a claim on short picks | Case, from the register's silence (SCE17) |
| One vendor lowers total cost (C9) | No independent source found |
| Buyers decide on the demonstration (C13) | No independent source found |

### B. The memo template

Copy it for one opportunity. Every line ends with its mark: a grade by SCE1's key (deliverable C there) with its source, "the operation's figure" with the record and date, "your figure" where it is still to be collected, "working", or "no public figure" or "no independent source found". Each blank names the earlier deliverable that fills it.

| | |
|---|---|
| To | ______ (the product leader and the sales leader, by role; this memo's own; no earlier deliverable) |
| From | ______ (the team that owns the product line; this memo's own; no earlier deliverable) |
| Date | ______ (the date every source in the memo was read, or the dates by line; this memo's own; no earlier deliverable) |
| Subject | ______ (the capability, in the operation's words; from SCE15 deliverable E field 1, What it does) |
| Status | ______ (a bet, for decision; the share of premises sourced, working and unknown, counted from this memo's evidence table below; this memo's own; no earlier deliverable) |

**Summary.** ______ (five lines: the bet, from SCE15 deliverable E field 6, Build; its kind, from SCE15 deliverable E field 4; the strongest evidence and its grade, from SCE15 deliverable E field 5 and this memo's evidence table; the weakest premise, from SCE15 deliverable E field 5's line of what no source covers and this memo's evidence table; the test from part 7)

**1 · The operation and the problem**

- The operation: ______ (sites, channels, volumes, peak, staff, systems and their age and support status; from SCE1 deliverable D's header line and SCE16 deliverable B's Setting line)
- The problem as physical work: ______ (the event, the people and the step; from SCE1 deliverable D's rows and the flow map of SCE2 deliverable C, SCE3 deliverable E, SCE7 deliverable C or SCE9 deliverable D)
- Where the wrong fact sits: ______ (the fact, its owner and every copy; from SCE10 deliverable C1, the system-of-record table)
- The handoff failure: ______ (who sees it first and who can fix it; from SCE10 deliverable C2, the failure catalogue)
- How the error enters: ______ (the causes and which dominates, or "not known"; from SCE4 deliverable C, the cause tree)
- What the research shows, and where: ______ (each study with its sample, setting and design; the step from its setting to this operation marked inference; the common claim it meets, from SCE1 §11)
- Why now: ______ (the trigger; from SCE16 §7's table and SCE12 deliverable C's S1 block)
- For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**2 · The users it touches, by role card**

| Role card | Measured on (field 2) | What the bet changes | Reason to use or avoid | Conflict and settlement |
|---|---|---|---|---|
| ______ (name or role; card number; from SCE13 deliverable D's form, with SCE5 deliverable C, SCE8 deliverable D, SCE9 deliverable D's cards, and SCE14 deliverable E's implementer card) | ______ (field 2, with whose definition) | ______ (the step added, removed or changed; from SCE15 deliverable E field 1, set against the card's fields 5 and 6 in SCE13 deliverable D's form) | ______ (use, avoid or neutral, and why; from SCE15 deliverable E field 3) | ______ (the K code from SCE13 deliverable D's conflict matrix or SCE14's K10; the settlement, or "unsettled") |

Below the table: the people whose work changes and who hold no card (______, from SCE15 deliverable E field 3's line below its table and SCE13 §1's list of gaps, each set out in SCE13 deliverable D's role card form), and the user-side inputs with their marks (______, the inputs on the user side and their arithmetic from the same line of SCE15 deliverable E field 3, each marked).
For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**3 · The buyers who would pay, by buyer card**

| Buyer card | Answers for, or fears | Reason to pay, and the term | Arithmetic and inputs | Can veto |
|---|---|---|---|---|
| ______ (name or role; committee role; from SCE11 deliverable D's form) | ______ (fields 2 and 3) | ______ (labour time, training time, error cost or risk; from SCE15 deliverable E field 2) | ______ (count × change per event × price, each input marked; from SCE15 deliverable E field 2's Arithmetic and inputs column, in SCE15 §4's form) | ______ (field 7, on what grounds) |

Below the table: the stage at which each card meets the capability (______, from SCE12 deliverable C's stage sheet, fields 2 and 4).
For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**4 · What it costs the customer today**

| Link | Who bears it | What prices it |
|---|---|---|
| ______ (each link of the chain the problem sets off; from SCE4 deliverable C and §9's form) | ______ (the card whose measure it moves: a role card's field 2 from SCE13 deliverable D or a buyer card's field 2 from SCE11 deliverable D) | ______ (the operation's figure, or "no public figure"; the operation's own record, no earlier deliverable; where the link is a system cost line, SCE16 deliverable B's Public source column) |

- The arithmetic: ______ (events per period, change per event, the result; each input marked; from SCE15 deliverable E field 2's Arithmetic and inputs column, in SCE15 §4's four terms)
- The system's cost lines it touches: ______ (row numbers and what changes; from SCE16 deliverable B, the total-cost model, and SCE14 deliverable E's effort lines)
- For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**5 · How the field handles it**

- The capability lines: ______ (from SCE6 deliverable C, SCE8 deliverable D and SCE9 deliverable D, the capability maps, each line with its grade)
- Other approaches and their costs: ______ (each with its source, or "working"; for counting, from SCE4 deliverable D's scheduled counts and triggers; for availability, from SCE9 deliverable D's capability map, line O7)
- The vendors, on this capability: ______ (from SCE17 deliverable E, the single-capability comparison, built on SCE17 deliverable D's sheets and dated; "no public claim found" where none was found)
- The common claims it meets: ______ (C9, C10 and any other, each with what the evidence shows; from SCE1 §11 and the unit that tests it)
- For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**6 · The bet**

- Fields 1 to 6 of SCE15 deliverable E, the two-sided case: ______ (the feature and its versions; each buyer card's reason to pay; each role card's reason to use or avoid; the kind and its demonstration type; the evidence; what to do)
- For product: ______ · For sales: ______ (one line each, drawn from the part above; this memo's own; no earlier deliverable)

**7 · What would show the bet was wrong**

| # | Test | Measure (card; definition) | Read when | Drop or change if |
|---|---|---|---|---|
| ______ (the test's number; this memo's own; no earlier deliverable) | ______ (the question; this memo's own; no earlier deliverable) | ______ (a role card's field 2 from SCE13 deliverable D, or a measure from SCE3 §12, SCE4 §10 or SCE9 §§2 to 4; the acceptance measure from SCE15 deliverable E field 6) | ______ (the date or the event: weeks after go-live, the first peak; this memo's own; no earlier deliverable, set now) | ______ (the threshold, set now, and what the team does; this memo's own; no earlier deliverable) |

Below the table: the gaps no test can measure directly (______, from SCE15 deliverable E field 5, what no source covers), and the second record to look for (______, from SCE13 §5).

**Evidence table.** One row per premise: ______ (the premise, from SCE15 deliverable E field 5 and parts 1 to 7 above) | ______ (its mark, by SCE1 deliverable C's grade key and section 3's marks).

**Deep-dive rows.** For a logistics provider: ______ (DD-SCE1's deliverable, in parts 3 and 4; this unit's working placement). For peak and exceptions: ______ (DD-SCE2's deliverable, in parts 1 and 7; this unit's working placement).

### C. One-page checklist for your own memo

**Before you write**

- [ ] One opportunity, named as physical work, at one operation or one kind of operation.
- [ ] The operation's own record of the problem found and dated, or written "your figure: to collect".
- [ ] The deliverables of SCE1, SCE4, SCE10, SCE11, SCE13, SCE15, SCE16 and SCE17 filled for this operation, or each gap listed.

**Parts 1 to 3**

- [ ] The wrong fact named, with its owner and every copy (SCE10).
- [ ] Every study cited with its sample, setting and design; every step from its setting to yours marked inference.
- [ ] Every touched role card listed, including the people with no card.
- [ ] Each touched card's reason to use or avoid, and a settlement for every reason to avoid.
- [ ] Every buyer card that can veto, with its reason to pay or to stop it.

**Parts 4 and 5**

- [ ] Every count, time and cost marked as the operation's figure, your figure or no public figure; no price that a private company has not published.
- [ ] The gain counted once: labour time or error cost, never both (SCE15 §4).
- [ ] The cost lines named by SCE16's rows; the hours on no invoice included.
- [ ] No real vendor assessed, ranked, compared or recommended; each vendor line dated and graded vendor-reported; "no public claim found" where none was.
- [ ] C9, C10, C13 and any other common claim met, set against its evidence.

**Parts 6 and 7**

- [ ] The kind decided by SCE15's two tests, with the card that decides each.
- [ ] Where the feature can be seen before signature (SCE15 §5), and the scenario the script must hold.
- [ ] One acceptance measure from a touched card's field 2.
- [ ] Tests named before the results: measure, date, threshold, action.
- [ ] The second record to look for.

**Before you send**

- [ ] A summary a product leader and a sales leader can each act on, with the weakest premise in it.
- [ ] One "for product" and one "for sales" line in each of parts 1 to 6.
- [ ] An evidence table with every premise marked.
- [ ] No legal, tax or employment-law point stated as settled; each put as a question with the body to consult.
- [ ] Nothing in the memo reads as advice without evidence.

### D. Glossary lines

| Term | Working definition | Source |
|---|---|---|
| Product strategy memo | A short written argument that a product should make one bet on one opportunity, with the evidence for and against, written for those who decide what is built and those who sell it | This unit [working] |
| Bet | A decision to build, change or drop one capability, made before the evidence that would settle it exists | This unit [working] |
| Opportunity | A recurring problem in an operation that a product could remove, with the people who would pay for its removal | This unit [working] |
| Premise | One claim the bet rests on, marked by its source or its gap | This unit, section 3 [working] |
| Mark | The label on a memo's line: a grade, the operation's figure, a case assumption, working, or a stated gap | This unit, section 3 [working] |
| Test of the bet | A measure, a date and a threshold, set in advance, whose result would make the team drop or change the bet | This unit, deliverable A part 7 [working] |
| Short-pick loop | The worked memo's feature: a short reported in one step, the location held and counted in the same shift, the line re-sourced | This unit, deliverable A part 6 [working; case] |
| Hold (on a location) | A status that keeps recorded units in the record while stopping their allocation, here until a count | SCE4 §3's status [working]; this unit's use |
| Count yield | Counts that found the record above the shelf, over counts made | This unit, deliverable A part 7 [working]; phantom as DeHoratius et al. 2023 define it [independent] |
| Promise failure rate | Lines promised that could not be filled from the location chosen, over all lines promised | SCE9 §2 [working] |

## Sources

No reference was opened by the writer (search off). Each entry below was opened by the filed unit named in brackets, on the date that unit gives, and was read as stated there; the source log (sources.md) gives what each carries here. Filed units cited for their own sections and deliverables: SCE1 (§§2, 9, 10, 11; deliverables A, C, D), SCE2 (deliverable C), SCE3 (§§10, 12; deliverable E), SCE4 (§§3 to 5, 9, 10; deliverables A, C, D), SCE5 (deliverable C; its readings of Bartholdi and Hackman §3.3 and GAO-25-107721), SCE6 (§§4, 6; register row), SCE7 (deliverable C), SCE8 (deliverable D), SCE9 (§§2, 4, 13; deliverable D), SCE10 (§§2, 7, 8, 11, 12; deliverables A to C), SCE11 (§§2, 5, 7; deliverables B, D), SCE12 (§§5, 6, 10, 11; deliverable C), SCE13 (§§1, 3 to 5; deliverables B to D), SCE14 (§2; deliverables C, E), SCE15 (§§1 to 7; deliverables A to E), SCE16 (§§1, 3.3, 5, 7, 9; deliverables A, B), SCE17 (§§3, 4, 6; deliverables B, D, E).

- Bartholdi, J. J., III & Hackman, S. T. *Warehouse & Distribution Science*, release 0.98, revised 28 August 2017. Ch. 3 introduction, §2.4, §3.3. https://www2.isye.gatech.edu/~jjb/wh/book/editions/wh-sci-0.98.pdf (opened by SCE1, 21 Nov 2026, and SCE4 and SCE5, 24 Nov 2026)
- Brown, S. A., Massey, A. P., Montoya-Weiss, M. M. & Burkman, J. R. (2002). Do I really have to? User acceptance of mandated technology. *European Journal of Information Systems* 11(4), 283–295. https://doi.org/10.1057/palgrave.ejis.3000438 (abstract, read at https://link.springer.com/content/pdf/10.1057%2Fpalgrave.ejis.3000438.pdf; opened by SCE11, 28 Nov 2026)
- DeHoratius, N. & Raman, A. (2008). Inventory Record Inaccuracy: An Empirical Analysis. *Management Science* 54(4), 627–641. https://doi.org/10.1287/mnsc.1070.0789 (abstract, read at https://pubsonline.informs.org/doi/fpi/10.1287/mnsc.1070.0789; opened by SCE4, 24 Nov 2026)
- DeHoratius, N., Holzapfel, A., Kuhn, H., Mersereau, A. J. & Sternbeck, M. (2023). Evaluating Count Prioritization Procedures for Improving Inventory Accuracy in Retail Stores. *Manufacturing & Service Operations Management* 25(1), 288–306. https://doi.org/10.1287/msom.2022.1119 (full text; opened by SCE4, 24 Nov 2026)
- Furneaux, B. & Wade, M. (2011). An Exploration of Organizational Level Information Systems Discontinuance Intentions. *MIS Quarterly* 35(3), 573–598. https://aisel.aisnet.org/misq/vol35/iss3/6 (abstract; opened by SCE16, 29 Nov 2026)
- Gartner. "How B2B Sales Reps Maximize Customer Interactions". Smarter with Gartner, J. Bryan. 15 August 2018. https://gcom.pdo.aws.gartner.com/smarterwithgartner/b2b-sales-reps-maximize-customer-interactions (a Gartner-hosted address; full article read at SCE15's quality review, 29 Nov 2026)
- Gartner Peer Insights. "Distributed Order Management Systems (Transitioning to Distributed Order Management) Reviews and Ratings". Mandatory features updated July 2025. https://www.gartner.com/reviews/market/distributed-order-management-systems (opened by SCE9, 27 Nov 2026)
- Gartner Peer Insights. "Warehouse Management Systems", market definition, features updated May 2026. https://external.pi.gpi.aws.gartner.com/reviews/market/warehouse-management-systems (opened by SCE10, 28 Nov 2026)
- Grudin, J. (1988). Why CSCW Applications Fail: Problems in the Design and Evaluation of Organizational Interfaces. *Proceedings of the 1988 ACM Conference on Computer-Supported Cooperative Work*, Portland, Oregon, 26–28 September 1988, 85–93. ACM. https://doi.org/10.1145/62266.62273 (DOI as indexed by Scilit, not confirmed at the publisher; indexes disagree on the DOI; full text read at https://www.cs.uml.edu/~holly/teaching/91550/spring2012/p85-grudin.pdf at SCE15's fresh check, 29 Nov 2026)
- Howcroft, D. & Light, B. (2008). IT consultants, salesmanship and the challenges of packaged software selection in SMEs. *Journal of Enterprise Information Management* 21(6), 597–615. https://doi.org/10.1108/17410390810911203 (abstract; opened by SCE11, 28 Nov 2026)
- Hübner, A., Holzapfel, A. & Kuhn, H. (2016). Distribution systems in omni-channel retailing. *Business Research* 9(2), 255–296. https://doi.org/10.1007/s40685-016-0034-7 (full text, read at https://link.springer.com/content/pdf/10.1007/s40685-016-0034-7.pdf; opened by SCE9, 27 Nov 2026)
- Info-Tech Research Group. "ERP Vendor Demonstration Script Template". H. Kwok. Published 10 April 2023, last modified 15 October 2026. https://www.infotech.com/research/erp-vendor-demonstration-script-template (public page; opened by SCE12, 28 Nov 2026)
- Kök, A. G. & Shang, K. H. (2007). Inspection and Replenishment Policies for Systems with Inventory Record Inaccuracy. *Manufacturing & Service Operations Management* 9(2), 185–205. https://doi.org/10.1287/msom.1060.0136 (abstract, read at https://pubsonline.informs.org/doi/fpi/10.1287/msom.1060.0136; opened by SCE4, 24 Nov 2026)
- Kull, T. J., Barratt, M., Sodero, A. C. & Rabinovich, E. (2013). Investigating the Effects of Daily Inventory Record Inaccuracy in Multichannel Retailing. *Journal of Business Logistics* 34(3), 189–208. https://doi.org/10.1111/jbl.12019 (author's version, full text, read at https://core.ac.uk/download/213060804.pdf; opened by SCE4, 24 Nov 2026)
- Light, B., Holland, C. P., Kelly, S. & Willis, K. (2000). Best of Breed IT Strategy: An Alternative to Enterprise Resource Planning Systems. *ECIS 2000 Proceedings*, 180. https://aisel.aisnet.org/ecis2000/180 (full text read at https://salford-repository.worktribe.com/OutputFile/1499857; opened by SCE10, 28 Nov 2026)
- Pollock, N. & Williams, R. (2009). The sociology of a market analysis tool: How industry analysts sort vendors and organize markets. *Information and Organization* 19(2), 129–151. https://doi.org/10.1016/j.infoandorg.2009.01.001 (author's version read at https://era.ed.ac.uk/server/api/core/bitstreams/4dcdefa9-654f-4589-a5d8-c2e0578642de/content; pages from Crossref's record as SCE17 gives them, not confirmed at SCE18's fresh check; opened by SCE17, 29 Nov 2026)
- Rekik, Y., Syntetos, A. A. & Glock, C. H. *Inventory Inaccuracy in Retailing: Does it Matter?* ECR Community Shrinkage & On-Shelf Availability Group, October 2019. https://orca.cardiff.ac.uk/142664/1/84486%20ECR%20Inventory%20Inaccuracy%20Report.pdf (opened by SCE4, 24 Nov 2026)
- US Government Accountability Office. *Standards for Internal Control in the Federal Government*, GAO-25-107721, May 2025. https://www.gao.gov/products/gao-25-107721 (product page; para. 10.04 read in a copy at https://www.thompsongrants.com/sites/grants/files/advisory_files/gao-25-107721.pdf; opened by SCE5, 24 Nov 2026)
- van de Weerd, I., Vollers, P., Beerepoot, I. & Fantinato, M. (2019). Workarounds in Retail Work Systems: Prevent, Redesign, Adopt or Ignore? *Proceedings of the 27th European Conference on Information Systems (ECIS)*, Stockholm & Uppsala. https://aisel.aisnet.org/ecis2019_rp/183 (full text read at https://dspace.library.uu.nl/bitstream/handle/1874/384797/ECIS2018_Workarounds_in_Retail_V2.pdf?sequence=1; opened by SCE10, 28 Nov 2026)

## Unsure list

# Unsure: SCE18

1. Every reading is a filed unit's: the quotations from Bartholdi and Hackman, Kull et al., Furneaux and Wade, Howcroft and Light (2008), Grudin (1988), Light et al. (2000) and the GAO standard are as SCE1, SCE4, SCE5, SCE10, SCE11, SCE15 and SCE16 extracted them; none was re-read with search off.
2. The ECR report's 3.83% to 8.38% (average 5.98%) is given, as SCE4 gives it, as higher sales in corrected test stores than in uncorrected control stores over 12 weeks; SCE4's unsure list says the comparison basis was read through an extraction.
3. That a count triggered by a short is a high-yield count in the sense of DeHoratius et al.'s (2023) high-activity rules is this unit's inference; their rules rank items by sales, recorded stock or past error, and none is a short-pick trigger.
4. Gartner's 17% and "about 5%" come from the 2018 article as SCE15's quality review read it; the undated buying-journey page that SCE12 read was not used.
5. Pollock and Williams (2009) are cited for users treating the Magic Quadrant as real while doubting it, in SCE17's reading of the author's version; the paraphrase is SCE17's.
6. Section 2's assignment of deliverables to parts (for example SCE12's stage sheet to part 7, SCE14's deliverable E to parts 2 and 4) is this unit's reading of the filed deliverables' headings and contents.
7. The front matter title contains a colon and is unquoted, in the filed units' style; whether the kit's parser reads it whole was not checked.
8. Grudin (1988): DOI and pages as Scilit indexes them, not confirmed at ACM (SCE15's note); graded practice as SCE15 grades it.
9. The swimlanes figure in deliverable A draws the memo's own working design; its step labels ("Holds the location", "Lowers the sellable figure") are the memo's terms, not a source's.
10. Figures were rendered with viz.py in a scratch folder with a stub theme.css holding only --topo-grow; drawing at filing may differ in styling.
11. The Gartner DOM page's Order Visibility wording (customers included) was confirmed only through a fetch tool's summary on 29 Nov 2026, not from the page text; SCE9 §11 says so and the quality reviewer denied it.
12. The acceptance measure restricts WERC's Inventory Count (Percent by Location) to the locations of shorts: that restriction is the memo's own choice on the course's working definition, not WERC's.
13. Whether the brief's "each blank naming the earlier deliverable that fills it" admits the header, the For product and For sales lines and the test thresholds as the memo's own is a reading of this unit (they say "this memo's own; no earlier deliverable"); two blanks cite a section (SCE1 §11), not a deliverable.
14. Which memo parts the deep dives fill (DD-SCE1: parts 3 and 4; DD-SCE2: parts 1 and 7) is this unit's working placement; the course map does not set it.
15. Pollock and Williams (2009) pages 129–151 and Grudin's (1988) DOI were not reconfirmed at SCE18's check; indexes disagree on Grudin's DOI.

Object: the product strategy memo, sections 1 to 4 and deliverable A

Fresh check 2026-11-29 (claude-opus-5-5): keep · 0 errors, 5 should-fix, 12 minor; 17 findings, 17 applied (15 as written, 2 reworded), 0 held; report audits/supply-chain-execution/fresh-check-SCE18.md. Quality review 2026-11-29 (claude-opus-5-5): fix · 0 errors, 4 should-fix, 10 minor; 19 findings, 19 applied (14 as written, 5 reworded), 0 held; report audits/supply-chain-execution/quality-review-SCE18-2026-11-29.md.
