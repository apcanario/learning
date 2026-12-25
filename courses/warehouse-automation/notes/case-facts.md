# Case register: Warehouse Automation and Robotics

Three fictional operations and three fictional software vendors carry the course's worked examples. Everything here is invented. Nothing in this file is evidence for a claim about the world, and no figure here is a benchmark.

Rules for every unit:
- Label each operation "(fictional)" on first use in the unit.
- Take facts only from this file. A fact a unit invents is listed in its notes and appended to "Added by units" at filing.
- No case operation is ever said to use a real vendor's product. Their systems are "the warehouse system", "the transport system", "the order system", "the ERP"; where a unit needs a named product, it is one of the fictional vendors' below.
- No fictional vendor stands for a real one. A unit never says or hints which real company one resembles.
- Names of people are first names only. They are roles to hang a card on, not characters.
- The names Corvane, Ostrel, Tandric, Halvern, Varnby and Kestrow were coined for the track and searched when its first course was set up.

## Corvane (fictional): a fashion retailer

| Fact | Value |
|---|---|
| What it sells | Clothing and accessories, own label, mid-priced |
| Channels | 60 stores in four European countries, one website |
| Distribution | One distribution centre of 28,000 m², one shift pattern of two shifts, a third in peak |
| Range | About 18,000 items (size and colour counted separately), two main seasons a year |
| Flows | Store replenishment by carton and by single item; web orders of one to three items; returns from web and from stores |
| Peak | Mid-November to early January; web volume about four times a normal week |
| Staff in the centre | About 140 in a normal week, about 260 in peak, the difference from agencies |
| Systems | An ERP, a warehouse system about twelve years old on its own servers, an order system for the website, carriers booked through each carrier's own portal |
| Known trouble | Web orders promised from stock that the centre cannot find; store staff asked to ship web orders with no process for it; the warehouse system is near the end of its vendor's support |
| What it is deciding | Whether to replace the warehouse system, and whether to buy order and transport systems from the same vendor |

People:

| Name | Role |
|---|---|
| Mina | Operator, picks web orders, two years in the job |
| Tobias | Shift supervisor, outbound |
| Carla | Inventory controller |
| Jonas | Customer service agent |
| Freya | Store associate who ships web orders from a store |
| Edda | Vice-president, supply chain; sponsors the replacement |
| Ravi | IT director |
| Helene | Chief financial officer |
| Marek | Site manager of the distribution centre |

## Ostrel Foods (fictional): a food distributor

| Fact | Value |
|---|---|
| What it does | Buys from producers and delivers to restaurants, canteens and small shops |
| Range | About 4,500 items: chilled, frozen and ambient; most carry a date |
| Distribution | One warehouse with three temperature zones; picking by the case onto roll cages; work starts in the evening for delivery next morning |
| Delivery | Its own fleet of 40 vehicles, about 600 delivery points a day, fixed routes adjusted daily |
| Orders | By phone, by a web shop and from sales staff, with a cut-off in the late afternoon |
| Known trouble | Short-dated stock found too late; substitutions agreed by phone and not recorded; drivers returning with refused goods |
| Systems | An ERP with a warehouse module, a routing tool for the fleet, paper delivery notes on some routes |

People:

| Name | Role |
|---|---|
| Bram | Reach-truck driver, putaway and replenishment, nights |
| Ilse | Team lead, chilled picking |
| Sofia | Transport planner, builds the next day's routes |
| Nuno | Dispatcher, handles the day's calls from drivers and customers |
| Aart | Operations director |

## Tandric Logistics (fictional): a logistics provider

| Fact | Value |
|---|---|
| What it does | Runs warehousing and arranges freight for other companies |
| Site in the case | One multi-client warehouse with nine clients: seven store pallets and cases, two are online sellers needing single-item picking |
| Freight | A desk that arranges full and part loads with outside carriers for clients; no trucks of its own |
| How it is paid | Warehousing by activity (per pallet in, per pick, per pallet stored per week); freight at a margin over what the carrier is paid |
| Contracts | Two to three years; a new client is expected to be live within weeks of signature |
| Known trouble | Each client wants its own rules and reports; invoices disputed because activity was not recorded; a new client's go-live slipped |
| Systems | A warehouse system shared by all clients, a transport system for the freight desk, a client portal |

People:

| Name | Role |
|---|---|
| Anke | Site manager |
| Luis | Onboarding lead, configures the system for each new client |
| Priya | Freight desk: tenders loads to carriers and checks their invoices |
| Dario | System administrator |
| Karin | Commercial director, signs client contracts and sponsors software purchases |
| Olu | Client services, answers the clients' questions and sends their reports |

## The fictional vendors

Used wherever a unit maps a product line, builds a competitor sheet or prices a system. Every module name is generic on purpose.

### Halvern Systems (fictional): an execution specialist

| Fact | Value |
|---|---|
| Kind | Sells order, warehouse and transport software, and nothing else |
| Customers it names | Retailers, distributors and logistics providers, mid-sized to large |
| Warehouse line | Halvern Warehouse (core system), with modules: Labour, Voice, Yard, Slotting, Automation Connect, Client Billing |
| Transport line | Halvern Transport (core system), with modules: Rating and Tendering, Fleet Routing, Tracking, Freight Audit, Claims |
| Order line | Halvern Order (core system), with modules: Availability, Promising, Sourcing Rules, Store Fulfilment, Returns |
| Delivery | Cloud subscription; implementation by its own services team and by partners |
| What it says of itself | "One vendor for execution" |

### Varnby Software (fictional): an ERP vendor with execution modules

| Fact | Value |
|---|---|
| Kind | Sells an ERP; warehouse and transport are modules of it |
| Customers it names | Manufacturers and wholesalers already on its ERP |
| Lines | Varnby Warehouse and Varnby Transport, sold with the ERP; no separate order system |
| What it says of itself | "No integration to build" |

### Kestrow (fictional): a mid-market warehouse specialist

| Fact | Value |
|---|---|
| Kind | Sells one warehouse system and nothing else |
| Customers it names | Smaller distributors and online sellers, single-site |
| Line | Kestrow WMS, with modules: Mobile, Parcel Shipping, Returns |
| What it says of itself | "Live in weeks" |

## This course's additions: Warehouse Automation and Robotics

Everything above is the base part of `courses/supply-chain-execution/notes/case-facts.md` as it stood on 25 Dec 2026, copied with only its title line changed. That file's table "Added by units" is not copied: it is the first course's record. Where a unit of this course needs a fact from it, it takes the fact from "Carried from the first course" below or asks for it under Needs. The registers are separate files from here on: a fact a unit of this course invents goes to the last table of this file and nowhere else.

Rules for every unit (in addition to the copied ones):
- No case operation is ever said to use a real supplier's machine, robot or software. A machine is called by its generic kind.
- Tessholm and Quernby stand for no real company. A unit never says or hints which one either resembles.
- Every fictional figure is marked "(fictional)" where it is used in arithmetic. None is a benchmark.
- Every fictional claim is a specimen for WA1's claim sheet. It is never repeated as a finding.
- Names checked on 25 Dec 2026, one web search each: "Tessholm" and "Quernby", each with automation, robotics, logistics and software words. Neither search returned a company of that name.

## Carried from the first course

| Operation | Fact |
|---|---|
| Corvane | Mina uses a handheld scanner showing a sequence of locations; she is measured on picks per person-hour against a standard and on picking accuracy. |
| Corvane | Tobias answers for the release of orders to the shift and for pack and ship; Carla answers for the stock record and counts locations after short picks. |
| Corvane | Marek is measured on cost per unit handled, on-time and accurate shipments, injuries and staff turnover, and prepares the warehouse-system replacement. |
| Ostrel Foods | Picking is released by route after the late-afternoon order cut-off; the parts of an order from the three temperature zones are brought together by stop at staging. |
| Halvern Systems | Automation Connect is a module of Halvern Warehouse. The first course's register gives it a name and no functions. |

## Added for this course: people

| Name | Operation | Role |
|---|---|---|
| Nadia | Corvane | Maintenance technician: keeps the conveyor and the sorter running; would keep the cube store running |
| Hugo | Corvane | Sorter attendant today; the offered system would make him the control-room operator |
| Yusra | Corvane | Health and safety lead |
| Petra | Tandric Logistics | Picker for the two online sellers; walks beside a Quernby robot in the pilot |
| Rune | Tessholm | Project lead for the Corvane offer |
| Solveig | Quernby | Deployment lead for the Tandric pilot |
| Imre | Halvern Systems | Product manager of Automation Connect |

## Added for this course: automation at the three sites

The first course left open whether Corvane has a sorter; this register settles it for this course only.

| Operation | Today | Offered or considered |
|---|---|---|
| Corvane | A carton conveyor from the picking floor to dispatch and one sorter with 40 lanes for store cartons, as old as the warehouse system, about twelve years. Web orders are picked on foot to carts. | Tessholm offers a cube store for web items with eight goods-to-person stations, and a robotic arm at one of them as an option. Halvern offers its warehouse system with Automation Connect. Nothing is signed. |
| Ostrel Foods | None. Reach trucks and picking on foot in all three zones. | Aart asks whether deep-lane pallet shuttles would suit the frozen zone. No supplier is named. Chilled case picking stays with Ilse's team unless a unit's table says otherwise. |
| Tandric Logistics | None. | A pilot of twelve Quernby cart robots for the two online sellers, paid by the month for each robot. Both clients' contracts end within two years. |

## Added for this course: fictional order profiles

| Flow | Orders | Lines per order | Items | Peak | Time |
|---|---|---|---|---|---|
| Corvane, web | 6,000 on a normal day | 1.8 on average | 18,000 in range; a tenth of them take about half the picks | 24,000 orders on a peak day | Orders until 22:00 leave the next day |
| Corvane, store cartons | 60 stores, three deliveries a week each | Many | Cartons of one size family, about 5% too large for the sorter | Twice a normal week before each season | Fixed departure times |
| Ostrel Foods, frozen pallets | 300 pallets out of the zone a day, most broken into cases after | Not used | 700 items, 2,400 pallet places | December | Between the cut-off and 04:00 |
| Ostrel Foods, chilled cases | About 600 stops a night | 14 | 1,900 items, dates counted in days, cartons, crates and buckets | Before holidays | Between the cut-off and 04:00 |
| Tandric Logistics, two online sellers | 1,500 and 900 on a normal day | 2.4 and 1.2 | 5,000 and 800 | Three times normal for the first; a flash sale for the second | Same day if ordered by 15:00 |

Corvane works two shifts of eight hours, three in peak.

## Added for this course: the fictional suppliers

### Tessholm (fictional): an automation supplier

| Fact | Value |
|---|---|
| Kind | Designs, builds and maintains automated systems: conveyors, sorters, cranes, shuttles, cube storage, stations |
| Software | Its own control software, and an execution module that "decides which bin goes where" |
| Sells | A project at a fixed price, with a yearly service contract |
| What it says of itself | "The machine and the mind behind it" |

### Quernby (fictional): a robot supplier

| Fact | Value |
|---|---|
| Kind | Mobile cart robots that meet or follow a picker |
| Software | Its own fleet manager, run from Quernby's cloud |
| Sells | A monthly fee for each robot, with a minimum of twelve months |
| What it says of itself | "Start small, move when you move" |

### Halvern Automation Connect (fictional)

| Fact | Value |
|---|---|
| What Halvern says it does | Passes tasks and confirmations between Halvern Warehouse and "any machine or robot", and shows their state on one screen |
| What the register does not say | Whether it holds any decision, which standards it uses, and what happens when a machine does not answer. Units treat these as questions. |

## Added for this course: eight fictional claims

Invented wording, written to show the kinds of claim. None is true of anything.

| # | Who | The claim as it appears | Kind it is meant to show | Worked in |
|---|---|---|---|---|
| T1 | Tessholm | "Up to 400 lines an hour at every station" | A peak rate with no conditions | WA2 |
| T2 | Tessholm | "99.9% availability, guaranteed" | An availability with no definition | WA9 |
| T3 | Tessholm | "Four times the stock on the same floor" | A density with no comparison named | WA2 |
| T4 | Quernby | "Pickers pick twice as fast from the first day" | A before-and-after with no baseline | WA3 |
| T5 | Quernby | "Works with any warehouse system in days" | A claim about an interface | WA6 |
| T6 | Halvern | "One screen for every robot, whatever the make" | A claim of openness that rests on others | WA6 |
| T7 | Quernby | "Our robots cut injuries by half" | A safety result with no count, period or comparison | WA8 |
| T8 | Tessholm | "Pays for itself in under three years" | A payback with no inputs | WA9 |

WA1 works two of them (T1 and T4) as first examples; the unit named in the last column completes the sheet with its own evidence, and WA10 collects all eight.

## Added by units

Empty until the first unit of this course is filed. One row per fact: unit, operation, fact.

| Unit | Operation | Fact |
|---|---|---|
