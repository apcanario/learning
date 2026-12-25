# Warehouse Automation and Robotics · syllabus

Designed on 25 Dec 2026 (backlog 40). The owner chose the subject; everything else here is a decision of the design and stands unless vetoed (section 9). A markdown course family of its own, the fourth course of the Supply Chain track, listed there as coming soon since 19 Nov 2026. No unit is written.

| File | What it is |
|---|---|
| `docs/warehouse-automation-syllabus.md` | This file: frame, goal, outcomes, units, order, sourcing part, decisions |
| `docs/warehouse-automation-prompts.md` | The run plan and the template of every writing row |
| `courses/warehouse-automation/course.toml` | Goal, order, search flags, and each unit's title, scope, deliverable, Aim, Takes, Gives |
| `courses/warehouse-automation/briefs.md` | The shared preamble and the 12 briefs |
| `courses/warehouse-automation/pages/` | The course's build pages |
| `courses/warehouse-automation/notes/` | `bibliography.md` (49 seed references, 12 common claims), `case-facts.md`, `syllabus-flags.md` |

## 1 · Frame

**Pick: follow the machine to the person: what it moves, who decides its next move, and what the person beside it sees when it stops.**

- The machines are few; what matters to software is who walks, who decides and who waits.
- The line between the warehouse system and the control software is drawn decision by decision, since no neutral source is known to draw it.
- The exception screen is where a software team meets the machine, so it gets a full unit.

**Override if:** you want to specify or buy equipment; then WA2 to WA4 need an engineer's course, and WA7 shrinks.

**What the course is for.** Being able to stand in an automated site, or in front of a supplier's offer, and say what the machine does, which orders it suits, which software decides, what the person sees, and what the site can no longer change.

**What the listing promised, and where it is kept.**

| The track's listing says you will be able to | Unit |
|---|---|
| tell the main kinds of warehouse automation apart | WA1, WA2, WA3 |
| say which order profile each one suits | WA4 |
| explain what each changes for the people on the floor | WA3, WA7, WA8 |
| draw the line between the warehouse system and the control software | WA5, WA6 |
| read an automation supplier's claim with the right questions | WA1, then one or two claims in each of WA2, WA3, WA6, WA8 and WA9 |
| say what a site gives up in flexibility when it automates | WA9 |

**Out of scope.** Control engineering and equipment design; how an algorithm works; factories, ports, drones, delivery robots; buying advice.

**Where the evidence pushes back.**
- Much of the research on these machines is made of queueing models and simulations. The setting tag is there for that.
- Field studies of people beside warehouse robots are few. The seed list holds one on injuries across sites and one laboratory-style experiment on pickers, as their listings describe them.
- The guidance on alarms and control screens was written for process plants, and the research on monitoring automation for other rooms. Its use in a warehouse is an inference, and the units say so.
- Standards are sold. A unit can often report only the edition and the scope.
- Rates, availability and payback come mostly from those who sell the machines. Expect "vendor-reported" and "no independent source found" often.

## 2 · Identity

| | |
|---|---|
| Title | Warehouse Automation and Robotics |
| Code | WA (units WA1 to WA10, DD-WA1, DD-WA2) |
| Course entry | `courses/warehouse-automation/course.toml`, family `markdown` |
| Vault and data | `courses/warehouse-automation/` |
| Fresh checks | `audits/warehouse-automation/` |
| Track | Supply Chain; the course left the track's `planned` list on 25 Dec 2026 |
| Reader | A design leader, product manager or designer in supply chain software who knows the ground of the first course; in the preamble |
| Kind | A public course: `docs/public-courses.md` applies, rule 4 (source units) apart |
| Rows | W-WA1 to W-WA10, W-DD-WA1, W-DD-WA2 |

## 3 · Goal and outcomes

**Goal.** By the end, the reader can take any automated site, offer or feature and say which kind of machine it is, which order profile it suits, which layer of software makes each decision, what the person beside it sees and does, how good the supplier's claims are, and what the site gives up in flexibility.

| # | Outcome, measurable | Delivered by |
|---|---|---|
| 1 | Given a site or an offer, names each kind of machine, says what it takes from the person and which order profile it needs, and says when no machine is the better answer | WA1 to WA4 |
| 2 | For one automated flow, writes which layer holds each decision, what passes between the layers, and the screens, exceptions and alarms for the people beside the machines, with the safety and work questions still open | WA5 to WA8 |
| 3 | Grades a supplier's claim on the claim sheet, sets out cost and flexibility given up, plans a pilot that could show the idea wrong, and writes a brief that rests on all three | WA1, WA9, WA10, DD-WA1, DD-WA2 |

## 4 · Units

Briefs are in `briefs.md`. Every unit ends with its deliverable built in full on the case, then as a template; before it, "On an automated site" and "Self-check".

| # | Code | Title | Scope | Ships | Search |
|---|---|---|---|---|---|
| | | **Opening** | | | |
| 1 | WA1 | The map, the words and the claim sheet | The kinds of warehouse automation on one map, the keys every later unit grades by, and the parts of a supplier's claim. | automation map + grade and setting key + claim sheet + working glossary | on |
| | | **Part 1 · The machines and the orders** | | | |
| 2 | WA2 | Machines that carry, sort and store | Conveyors, sorters, cranes, shuttles and cube storage: what each moves, what limits it, and how it stops. | machine sheets for five kinds | off |
| 3 | WA3 | Robots that bring, follow and pick | Shelf-carrying robots, mobile robots beside pickers and robotic arms, and what the person's work becomes. | machine sheets for four kinds + who-does-what table | off |
| 4 | WA4 | Which order profile suits which machine | The features of orders and items that favour or rule out each kind, the peak day, and when to automate nothing. | decision table worked on five flows + station arithmetic | off |
| | | **Part 2 · The software and the person** | | | |
| 5 | WA5 | The control layers, and who decides what | The software between the order and the motor, layer by layer, and which layer owns which decision. | decision ownership table for two systems + layer maps | off |
| 6 | WA6 | Interfaces and standards between machines and software | What passes between the layers, what the open standards cover and leave out, and what happens when no answer comes. | interface sheet for two flows + table of standards | on |
| 7 | WA7 | The person at the station and the exception screen | The work at a station, the other screens of an automated site, exceptions, and alarms that mean something. | screen inventory + exception catalogue + alarm rules | off |
| 8 | WA8 | Safety, pace and injury | The hazards and the standards for them, the injury evidence in both directions, and who sets the pace. | safety and work question sheet + job sheet for one station | on |
| | | **Part 3 · The decision** | | | |
| 9 | WA9 | Money, flexibility and going live | The cost lines, what a payback rests on, the flexibility given up, the pilot, the acceptance test and the first weeks. | cost and flexibility sheet + pilot plan + go-live readiness sheet | on |
| 10 | WA10 | Capstone: one automation brief, argued | One brief for a software team at the edge of an automated system, argued from the course's own evidence. | worked automation brief with eight graded claims + template + checklist | off |
| | | **Deep dives** | | | |
| 11 | DD-WA1 | Deep dive: automated sites as the record shows them | Four to six automated sites read in filings, authorities' reports and case studies: what was reported, and by whom. | table of sites + filing reading sheet | on |
| 12 | DD-WA2 | Deep dive: the hard numbers | The numbers that circulate about robots and warehouses, each traced to its origin, and the numbers nobody has. | evidence ledger + list of missing numbers | on |

**Shape.** Ten core units and two deep dives, the comparables (DD-WA1) and the hard numbers (DD-WA2), as the `new-course` skill asks. DD-WA1 and DD-WA2 come after the capstone, which rests on the core units alone.

## 5 · How it joins the other courses of the track

| Course | What this course takes from it | What this course leaves to it |
|---|---|---|
| Supply Chain Execution for Product Teams | The warehouse's work step by step, the picking methods, the order profile, the roles, the warehouse system as a product, the seams between systems, the money of software. Assumed, and recalled in two sentences where a unit needs it | All of that. That course names the machines and the control layers in two sections; this one starts there and goes into each |
| Supply Chain Planning for Product Teams | The words forecast, peak and stock level, as given inputs to a design day | How a forecast, a stock level or a network is set |
| AI in Supply Chain Execution | The setting tags; the habit of asking which decision is made and by whom | How optimisation, prediction and generative models work; people and automated advice in general; the law and practice of algorithmic management |

- The third course hands over the coordination of robots and their control software: WA3 (fleets and traffic), WA5 (who decides) and WA6 (interfaces) pick it up. The first course leaves open who owns release, task assignment and the robot queue, and which system owns an order when the machine stops: WA5 and WA6 take both questions.
- Store fulfilment sites and parcel networks belong to the track's coming course on the last mile. A small urban automated site is only an example here.
- A course is named by its title. No unit points to a unit of another course by code.

## 6 · Order, search and chats

- **Order:** WA1 to WA10, then DD-WA1 and DD-WA2. No interleaving: no two units build the same asset.
- **First of all:** the record check of the seed bibliography (`docs/method.md` section 9), the first step of the first writing row.
- **Three writing chats** of four units: WA1 to WA4; WA5 to WA8; WA9, WA10, DD-WA1, DD-WA2 and the closing corrections. The first boundary falls between the machines and the software, so an owner's read there costs nothing.
- **Search on** for WA1, WA6, WA8, WA9, DD-WA1 and DD-WA2, which state current facts. Each owes a staleness check six months after it is written. Off still means that every reference is opened before it is cited.
- **Models:** as `docs/method.md` section 4 sets them for writing, checking and the main chat.
- **No safety reader.** The course gives no safety instruction: each safety point is a question with whom to ask, and the checker's seventh pass reads for it. The owner may add a reader for WA8.

## 7 · Sourcing: the course's part

Added to `docs/sourcing-standard.md` as **Part 16**. Part 1 applies as well.

- [ ] Every claim that carries a number, a mechanism or a recommendation is sourced where it is made.
- [ ] Each source is one of: peer-reviewed research, including peer-reviewed proceedings named as such; a preprint, labelled; a standard textbook cited by edition and chapter; a standards body's own page; the text of a law or regulation at its issuing body's page, or a regulator's own release, manual or order; official statistics; a public authority's own report; an industry association's report, guideline or survey with its sample and year; a research report of a university centre or an independent research organisation, labelled as a report, with its method; an analyst report, release or signed article by firm, title and date; an audited company filing; a supplier's, a vendor's or a consultancy's own page, documentation or survey, dated.
- [ ] No video, podcast, social-media post, unsigned blog, comparison or lead-generation site, summary of a law or a standard by a law firm, a supplier or a consultancy, or press report of a study or a release is cited as a source; one may be named only as the claim under examination.
- [ ] Every claim carries one of the four grades (independent, analyst, vendor-reported, practice), and the grade follows WA1's key. A study by a supplier's own staff is vendor-reported for its results.
- [ ] Every claim about performance carries one setting tag (field trial, field observation, simulation, benchmark, demonstration, none), and the tag follows WA1's key. No queueing model, simulation, emulation, contest or laboratory result is written as if it had been measured in an operation.
- [ ] A study's finding states its setting, sample, design, what was compared with what, the period and who measured; the effect is in the source's own terms; an association is called an association.
- [ ] A finding from another kind of work (a control room, a cockpit, a factory, a process plant) applied to a warehouse is labelled as the unit's inference.
- [ ] A rate says its unit, its conditions and its period; an availability says its definition; a density says what it is compared with; a payback says its inputs. Where the source does not say, the unit says so.
- [ ] Every machine is named by WA1's map and every layer of software by WA5's names; a decision is given to a layer only on a source, on the case register, or as the unit's inference.
- [ ] A standard is cited with its edition, date and scope as its issuing body's page shows them, and the unit says whether the text was read. No copy on a third-party site is opened, and no text whose owner bars its use in AI tools.
- [ ] A safety point names its jurisdiction and is put as a question with the competent person or body to consult; nothing tells a site that it is safe; nothing shows how to bypass, shorten or defeat a safety function; the unit says it is information, not safety or legal advice.
- [ ] A claim about jobs, pace, injury or monitoring rests on peer-reviewed work, a regulator, official statistics or a named report with its method. A study with results in both directions is reported in both. Nothing teaches covert monitoring of an identified worker or the avoidance of a duty to inform or consult.
- [ ] No real supplier, robot maker or vendor is assessed, ranked, compared or recommended, and no real product line is mapped. A machine is called by its generic name.
- [ ] A real company is named only to attribute a dated public statement to it, graded vendor-reported; as an entry in a dated list from a named analyst report or an audited filing, every entry alike; as the setting a study names; or, in DD-WA1, as the operator of a site in its own filing or in a public authority's report, with nothing said beyond that document.
- [ ] Worked examples use only the fictional companies and claims of `case-facts.md`, labelled "(fictional)"; none is said or hinted to stand for a real one; no fictional claim is repeated as a finding; every fictional figure in a sum is marked.
- [ ] A number says whose figure it is, the sample and the year. No price, revenue or win rate of a private company appears unless that company published it.
- [ ] A common claim on the course's list is named as a claim and set against its evidence, or against "no independent source found"; a circulating number is traced to the work that first reported it.
- [ ] Every reference in Sources is in the unit's source log with the address opened, what was read and the date; a claim that rests on an abstract alone says so.
- [ ] Every Sources entry matches its publisher's or Crossref's record: authors, title, journal, year, volume, pages, DOI.
- [ ] Every fact about Corvane, Ostrel Foods, Tandric Logistics, Halvern Systems, Varnby Software, Kestrow, Tessholm and Quernby is labelled "(fictional)" on first use, agrees with `case-facts.md`, and is never used as evidence.
- [ ] Nothing about the Project's owner, his employer, its products, his role or his work appears (`python3 kit/private_terms.py` prints OK).
- [ ] No unit points to a unit of another course by code or teaches again what the track's other courses teach; no unit is framed as interview preparation; no control engineering, algorithm, design or sales method is taught; no mathematics beyond arithmetic and no code.
- [ ] Where the search flag is on, every law, standard, statistic, filing, analyst figure and supplier's statement carries the date it was read.
- [ ] The deliverable is built in full on the case the brief names and then given as a template whose blanks say what goes in them.
- [ ] "On an automated site" and "Self-check" are present, and every Self-check answer agrees with the body.
- [ ] The unit does not read as advice without evidence. (If it does, the unit fails.)
- [ ] Links are given as links, the DOI address for a paper.

## 8 · Registered

On 25 Dec 2026 (row LEARN-4): `catalog.toml` (in `course_order`, its row out of `planned`), `docs/courses-index.md`, `docs/public-courses.md`, `docs/sourcing-standard.md` (Part 16), `QUEUE` in `kit/next_prompt.py`, and the backlog's Queue (section 4n).

## 9 · Decisions

The subject is the owner's choice. Each decision below is the design's and stands unless vetoed.

| # | Decision | Override |
|---|---|---|
| D1 | A public course in the Supply Chain track, its fourth, keeping the title and the promise of the track's listing | A private course |
| D2 | Ten core units and two deep dives, the shape of the `new-course` skill | Twelve and two: split WA8 into safety and work, and give the pilot and the start-up a unit of their own |
| D3 | The claim sheet is set in WA1 and each fictional claim is worked in the unit that has its evidence; there is no separate unit on claims | A unit on claims before the capstone, and the sheet left out of WA1 |
| D4 | Layers and interfaces are two units; machines are two units (fixed, robots) | One unit each, with room for two more on people |
| D5 | Safety of the machine and injury from the work are one unit, so that a reader sees that they are two questions | Two units (see D2) |
| D6 | No real supplier is assessed. Real sites appear only in DD-WA1, from the filings of the companies that run them, authorities' reports and case studies; no document of a supplier of machines or software is a site's record | No real company at all; then DD-WA1 reads peer-reviewed cases only |
| D7 | The track's fictional case, reused, with one fictional automation supplier, one fictional robot supplier and eight fictional claims | A new case |
| D8 | The track's four grades and the third course's setting tags, set again in WA1 | A grade of its own for models |
| D9 | A flag that would change a brief is settled at the start of the next writing chat by a fresh agent, and listed for veto; a read sits on a bundle boundary; no gate row | Brief changes wait for the owner's confirmation |
| D10 | Search on for six units: WA1, WA6, WA8, WA9, DD-WA1, DD-WA2 | All twelve on, at six more staleness checks |
| D11 | Outlines wait for a later row. Candidates: a tote, a conveyor, a sorter, a mobile robot, a robotic arm, a pallet, a stacker crane, a light signal, an emergency stop, a station | Ten outlines before the first unit |
| D12 | The reader is a design leader, a product manager or a designer in supply chain software, with no engineering background. The course gives domain knowledge and tools, and teaches no design method | The first course's wider reader |

## 10 · What was checked and what was not

- **Checked by search listing, 25 Dec 2026:** 39 of the 49 seed references. The bibliography says for each where the listing was seen and what it did not show.
- **Carried:** 10 references from the track's first and third courses, in the state those courses give. Not read again.
- **Not checked:** the Crossref record of any entry. Crossref, doi.org and ISO's site were refused by the session's network, and every other page that was tried did not open. This is the first step of row W-WA1.
- **Not checked:** what any source says. The briefs name topics and kinds of study, never findings.
- **Coined names:** "Tessholm" and "Quernby" were searched once each, with automation, robotics, logistics and software words. No company of either name came back. The first names of people were not searched.
- **Read in the repo:** the third course's syllabus, briefs, prompts document, pack and notes; the first course's case register, seed bibliography and the frame and unit list of its syllabus; in its units, the sections on machines and control software and on conveyors, sorters and goods to the picker, and otherwise the headings and every line that names a robot or automation; the first part of the planning course's syllabus and the opening of each of its briefs.
