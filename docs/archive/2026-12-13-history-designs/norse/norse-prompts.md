# Prompts: Viking and Norse history and mythology

Sections 0 to 7 are the design's prompts file of 13 Dec 2026 (Fable 5.2, row S-HIST0). The writing template that `kit/next_prompt.py` prints is added below them by row S-NS0.

## 0 · The run plan (the owner, 21 Nov 2026)

These rules govern every chat of this course. Where the copied template says otherwise, these win, and S-NS0 changes the template to match.

1. **Clone line.** Every prompt meant to be pasted into a session, the setup prompt, the starter and each row's prompt as `kit/next_prompt.py` prints and saves it, opens with exactly this line and says nothing else about cloning, attaching the repo, add_repo, registering it or approval:
   `Clone apcanario/learning (shallow, push access).`
2. **Setup runs alone.** Row S-NS0 files the design, builds, verifies and publishes, and writes no module. In `kit/next_prompt.py` it only adds the course to `QUEUE`, and it checks that another course's row prints byte-identical before and after. No `HOLDS` or `GATES` entry.
3. **Bundles of four.** After setup, the course is written in chats of four modules each, in writing order; the last chat takes what is left. Each is a thin Sonnet 5.5 main chat with fresh Opus 5.5 agents, run with `python3 kit/next_prompt.py --bundle 4`: each module is checked, filed, landed and published before the next begins, so a chat that stops strands nothing.
4. **One starter.** Every writing chat starts from the same two lines (section 6), which also resume a chat that stopped part-way.
5. **No gate rows.** A point where the owner reads before more is written sits on a bundle boundary; his starting the next chat is the go. Nothing for him to close by hand.
6. **Closing corrections.** The last chat works every correction and flag still open itself, and delivers a closing prompt only if something remains, saying why.
7. **Replies.** A chat's one reply ends with the starter in a code block, not a long prompt. A task is left for the owner only where no agent can do it. Proposals are worked in the next row unless he vetoes them.
8. **Record.** The chats are in the syllabus's order section (§5), the backlog's writing rows are grouped the same way, and these rules stand here. Every chat follows the record rule (`docs/method.md` §9).

**The chats.** Setup, then 17 bundles: 67 modules in writing order, which is the code order.

| Chat | Rows | Units |
|---|---|---|
| Setup | S-NS0 | none: files the design |
| Bundle 1 | W-NS1, W-NS2, W-NS3, W-NS4 | NS1, NS2, NS3, NS4 |
| Bundle 2 | W-NS5, W-NS6, W-NS7, W-NS8 | NS5, NS6, NS7, NS8 |
| Bundle 3 | W-NS9, W-NS10, W-NS11, W-NS12 | NS9, NS10, NS11, NS12 |
| Bundle 4 | W-NS13, W-NS14, W-NS15, W-NS16 | NS13, NS14, NS15, NS16 |
| Bundle 5 | W-NS17, W-NS18, W-NS19, W-NS20 | NS17, NS18, NS19, NS20 |
| Bundle 6 | W-NS21, W-NS22, W-NS23, W-NS24 | NS21, NS22, NS23, NS24 |
| Bundle 7 | W-NS25, W-NS26, W-NS27, W-NS28 | NS25, NS26, NS27, NS28 |
| Bundle 8 | W-NS29, W-NS30, W-NS31, W-NS32 | NS29, NS30, NS31, NS32 |
| Bundle 9 | W-NS33, W-NS34, W-NS35, W-NS36 | NS33, NS34, NS35, NS36 |
| Bundle 10 | W-NS37, W-NS38, W-NS39, W-NS40 | NS37, NS38, NS39, NS40 |
| Bundle 11 | W-NS41, W-NS42, W-NS43, W-NS44 | NS41, NS42, NS43, NS44 |
| Bundle 12 | W-NS45, W-NS46, W-NS47, W-NS48 | NS45, NS46, NS47, NS48 |
| Bundle 13 | W-NS49, W-NS50, W-NS51, W-NS52 | NS49, NS50, NS51, NS52 |
| Bundle 14 | W-NS53, W-NS54, W-NS55, W-DD-NS1 | NS53, NS54, NS55, DD-NS1 |
| Bundle 15 | W-DD-NS2, W-DD-NS3, W-DD-NS4, W-DD-NS5 | DD-NS2, DD-NS3, DD-NS4, DD-NS5 |
| Bundle 16 | W-DD-NS6, W-DD-NS7, W-DD-NS8, W-DD-NS9 | DD-NS6, DD-NS7, DD-NS8, DD-NS9 |
| Bundle 17 | W-DD-NS10, W-DD-NS11, W-DD-NS12 | DD-NS10, DD-NS11, DD-NS12 |

**The template.** The writing template is not rewritten here. The repo holds a working one for a course of the same build, `docs/egypt-prompts.md` (the code block under "Rows W-EG1 to W-DD-EG21"). S-NS0 copies it into `docs/norse-prompts.md` as it stands on the day, replaces its course-specific parts (the course's name, id, codes, paths and sourcing Part; the carry-forward rule; the writer rules; the checker's passes; the row table) with sections 1 to 4 below, and keeps everything else (the thin chat's rules, the agent rules, the web rule, the scripts, the checkpoint commits, `kit/land.py`, the publish, the close, the Reply ending with the starter).

## 1 · Writer rules

The writer is one fresh Opus 5.5 agent with its packet and nothing else. One writer per module.

1. **Open before citing.** Every reference is found by a search and read at its publisher's page, its DOI address, an open-access repository or the holding institution's own page before it carries a claim. The seed bibliography says only that an entry is believed to exist.
2. **Source log.** `out/sources.md`: one row per reference with the address opened, what was read (full text, chapter, entry, abstract, database or catalogue record), the date, and the claims it carries. A reference that could not be opened is listed as not opened and carries nothing. A title is the work's own title; a figure is cited to the work that reports it, not to one that repeats it; each Sources entry is checked against the publisher's record before hand-in.
3. **Where to look first.** The Viking Society's web publications (Faulkes's editions of Snorri's Edda, the translation of Heimskringla, Saga-Book); the Skaldic Project for every skaldic stanza; the runic databases (Runor for the Scandinavian corpus, the Danish runic database) for every inscription; the journal article at its DOI (Antiquity, Medieval Archaeology, Viking and Medieval Scandinavia, Nature and its family for the scientific work); the museum's or the excavation's own page for a find. A book that will not open is not cited from memory: use an opened reporter, named as the reporter, or leave the name out and state the view unattributed with its grade.
4. **Norse texts.** Cite by standard designation and by the edition or translation opened; name the translator. Quote only what was read, under 15 words.
5. **Later and outside sources.** State the gap in centuries whenever Snorri, an eddic poem as written in the Codex Regius, a saga, Saxo or Adam of Bremen is used for the pagan period, and say that the writer was a Christian; say of an annal whose side it was written on.
6. **Dates and numbers.** Every date follows NS3's convention and says what it rests on; a disputed one gives the range. Every number names whose figure it is.
7. **Grade every claim** by NS1's key. From NS2 on, the key arrives in the packet inside NS1.
8. **Dispute boxes.** Wherever sources or scholars differ: a paragraph opening `**Where sources disagree.**`, a named source or scholar on each side, each from an opened text. Several per module.
9. **Claims under examination.** A popular or fringe claim is stated as it circulates, attributed to the kind of source that makes it, set against the evidence, graded, and not mocked. Its promoters' books, sites and films are not Sources.
10. **Faith and identity.** In NS19, NS36 to NS50 and NS53 (modern Heathen religions draw on these sources, the Viking past is used by nationalist and racist movements, the Sámi are a living people, and questions of gender are argued today): evidence and named positions; no confession, nation or camp argued for.
11. **Lane.** Every module before this one is filed and in the packet: point to it by code, do not retell it, and open it first. The modules after it are not written: the brief's "Not here" line names what is theirs; give it a sentence and hand off by code. Modules of other courses are pointed to by their own codes, after opening the copy in `other-courses/`; one that is not in the packet is not pointed to, and the missing module is listed under Needs. A name keeps the English form NS2 gave it.
12. **Anatomy and style.** `kit/AGENT-SPEC.md`: the forms allowed, 6 to 10 sections, the Self-test (10) and Carry forward (3) with their exact headings, the brief's own deliverable placed before the Self-test. British spelling, no em dashes, no emoji, no preamble. Old Norse names follow the English forms set by NS2 (Odin, Thor, Freyja, Harald), with the Old Norse form at first mention; runes are given in transliteration in the standard bold-style convention written as plain letters, and never printed as rune signs (flag F1).
13. **Figures.** After the draft, the figure pass of `skills/write-unit` §4b. A sequence of raids or reigns is a timeline; a royal house or a family of gods is a tree; ship dimensions compared are bars; the dating of the eddic poems by scholar is a range. Every label and number is already in the sourced text.
14. **Flags and corrections.** A contradiction with a filed module or a brief, a mistake noticed in a filed module (this course's or another's), a brief that names a source, number or passage the opened evidence does not bear out, or a need the syllabus does not meet, goes to `out/notes.md`: under **Contradictions** with the quoted passage, what is wrong, the source and the exact replacement; under **Needs** with every module it affects and a proposed change. The writer never rewords a brief; it writes what the evidence carries and flags the brief.
15. **Hand-in.** `out/unit.md` (front matter, the module, the deliverable, Self-test, Carry forward, Sources); `out/sources.md`; `out/notes.md` with **Case facts** written as "none" (the course has no case), **Contradictions** and **Needs**, an empty list written as "none"; the figures rendered; `out/unsure.md`, up to ten claims it is unsure of, closing with the `Object:` line; a reply of six lines at most (its model, the files it wrote, the counts of its lists, references opened and not opened, brief items it could not source).

## 2 · The fresh checker's seven passes

One fresh Opus 5.5 agent per module, with live search, that has not seen the module written. It writes findings (error, should-fix, minor) and edits nothing. A reference that does not exist stops the row.

1. **References exist and match.** Every Sources entry against its publisher's or Crossref's record.
2. **Claims against sources.** Every cited claim opened and read against its source; "unverifiable" where the source will not open, never a pass. Every designation of a Norse text (poem and stanza, chapter, skald and stanza, runic signum, annal year) against an opened edition, translation or database record.
3. **Grades.** Each grade against NS1's key. Snorri, the sagas, Saxo and the eddic poems as transmitted never grade as attested for pagan-period belief or for ninth-century events; a skaldic stanza grades as attested only where the module gives the case for its date; an announcement never grades above announced; a single scientific study is scientific, not consensus.
4. **Time and number.** Every date on NS3's convention and naming what it rests on; every gap between a text and the events it tells stated; every number (ships, men, silver) with its owner, and an annalist's fleet figure never left as fact.
5. **Names and positions.** Every view attached to a scholar found in that scholar's opened text or in the named reporter; every dispute box with someone on each side; no claim under examination left standing as fact.
6. **Lane, pointers, tone.** Nothing retold from a filed module, and no fact (a date, a number, a spelling of a name, a designation) stated differently from a filed module without a flag; nothing taken from a later module's lane beyond a sentence; every pointer opened and true; the preamble's tone and style rules; the faith-and-identity rule where it applies.
7. **Closing material and figures.** The brief's deliverable built in full; ten Self-test questions whose answers agree with the body; three Carry forward ideas; every figure's labels and numbers traced to the text.

It also runs the module against the course's part of `docs/sourcing-standard.md` (designed as Part 14) line by line.

## 3 · This row in particular

One paragraph per row, read by `kit/next_prompt.py` and printed in that row's prompt.

| Row | Paragraph |
|---|---|
| W-NS1 | Search off. First unit group of the course. NS1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Norse example each. NS2 fixes the English form of every name; NS3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-NS2 | Search off. First unit group of the course. NS1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Norse example each. NS2 fixes the English form of every name; NS3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-NS3 | Search off. First unit group of the course. NS1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Norse example each. NS2 fixes the English form of every name; NS3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-NS4 | Search off. Before the Viking Age almost everything is archaeology: state the site, the excavator and the publication. NS5 and NS6 are search on: the Vindelev reading and the Svingerud stone are recent, and their current publication state is a dated fact. Copy Rome module 0.1 into the packet for the method it set for Tacitus. |
| W-NS5 | Search on. Before the Viking Age almost everything is archaeology: state the site, the excavator and the publication. NS5 and NS6 are search on: the Vindelev reading and the Svingerud stone are recent, and their current publication state is a dated fact. Copy Rome module 0.1 into the packet for the method it set for Tacitus. |
| W-NS6 | Search on. Before the Viking Age almost everything is archaeology: state the site, the excavator and the publication. NS5 and NS6 are search on: the Vindelev reading and the Svingerud stone are recent, and their current publication state is a dated fact. Copy Rome module 0.1 into the packet for the method it set for Tacitus. |
| W-NS7 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS8 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS9 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS10 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS11 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS12 | Search off. The annals of the raided come first and are named as the victims' voice; the camps in the ground come second; saga names for the leaders are later tradition and are kept apart. A tribute total or a fleet size is the annalist's figure. |
| W-NS13 | Search off. The eastern and Atlantic stories rest on late texts (the Primary Chronicle, Landnamabok, the Vinland sagas) set against archaeology and science: say which carries each statement. NS16 is search on: the 1021 date and the state of the claimed sites are dated facts. |
| W-NS14 | Search off. The eastern and Atlantic stories rest on late texts (the Primary Chronicle, Landnamabok, the Vinland sagas) set against archaeology and science: say which carries each statement. NS16 is search on: the 1021 date and the state of the claimed sites are dated facts. |
| W-NS15 | Search off. The eastern and Atlantic stories rest on late texts (the Primary Chronicle, Landnamabok, the Vinland sagas) set against archaeology and science: say which carries each statement. NS16 is search on: the 1021 date and the state of the claimed sites are dated facts. |
| W-NS16 | Search on. The eastern and Atlantic stories rest on late texts (the Primary Chronicle, Landnamabok, the Vinland sagas) set against archaeology and science: say which carries each statement. NS16 is search on: the 1021 date and the state of the claimed sites are dated facts. |
| W-NS17 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS18 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS19 | Search on. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS20 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS21 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS22 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS23 | Search off. Society is written from archaeology and the laws, with the sagas as illustration and labelled so. NS19 is search on and follows the faith-and-identity rule: the Bj 581 studies are read at their publishers, with the criticism and the reply. |
| W-NS24 | Search on. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS25 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS26 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS27 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS28 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS29 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS30 | Search off. The kings' sagas are later tradition by two centuries: a saga statement stands only with a skaldic stanza, an annal, a rune stone or a tree-ring date beside it, and the module says which. NS24 is search on. Read each rune stone at its database record by signum. |
| W-NS31 | Search off. This unit is the course's source criticism in full: every later module leans on it. Read Snorri in Faulkes's edition or translation and the skalds at the Skaldic Project. Give the range of dates proposed for a poem, with names, and take no side without saying so. |
| W-NS32 | Search off. This unit is the course's source criticism in full: every later module leans on it. Read Snorri in Faulkes's edition or translation and the skalds at the Skaldic Project. Give the range of dates proposed for a poem, with names, and take no side without saying so. |
| W-NS33 | Search off. This unit is the course's source criticism in full: every later module leans on it. Read Snorri in Faulkes's edition or translation and the skalds at the Skaldic Project. Give the range of dates proposed for a poem, with names, and take no side without saying so. |
| W-NS34 | Search off. This unit is the course's source criticism in full: every later module leans on it. Read Snorri in Faulkes's edition or translation and the skalds at the Skaldic Project. Give the range of dates proposed for a poem, with names, and take no side without saying so. |
| W-NS35 | Search off. This unit is the course's source criticism in full: every later module leans on it. Read Snorri in Faulkes's edition or translation and the skalds at the Skaldic Project. Give the range of dates proposed for a poem, with names, and take no side without saying so. |
| W-NS36 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS37 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS38 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS39 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS40 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS41 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS42 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS43 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS44 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS45 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS46 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about a god says what carries it: a place name, a find, a skaldic stanza, an eddic poem, Snorri alone. "Snorri alone" is written in those words. Quote the Edda only from an opened, named translation, under 15 words, with that edition's stanza number. |
| W-NS47 | Search off. The faith-and-identity rule applies. Cult is written from excavated sites first and texts second. The Sámi are a living people with their own history; NS48 says so and argues for no camp in the shamanism debate. |
| W-NS48 | Search off. The faith-and-identity rule applies. Cult is written from excavated sites first and texts second. The Sámi are a living people with their own history; NS48 says so and argues for no camp in the shamanism debate. |
| W-NS49 | Search off. The faith-and-identity rule applies. Cult is written from excavated sites first and texts second. The Sámi are a living people with their own history; NS48 says so and argues for no camp in the shamanism debate. |
| W-NS50 | Search off. The faith-and-identity rule applies. Cult is written from excavated sites first and texts second. The Sámi are a living people with their own history; NS48 says so and argues for no camp in the shamanism debate. |
| W-NS51 | Search off. Legend is traced to its earliest witness (a carving, a skaldic allusion, an outside text) before the thirteenth-century prose. Every identification of a legendary person with a historical one is graded. |
| W-NS52 | Search off. Legend is traced to its earliest witness (a carving, a skaldic allusion, an outside text) before the thirteenth-century prose. Every identification of a legendary person with a historical one is graded. |
| W-NS53 | Search on. NS53 and NS54 are search on: modern uses, museum openings and access are dated facts. NS53 follows the faith-and-identity rule and cites the scholarship on misuse, never the misusers. NS55 is written from the filed modules only and adds no claim. |
| W-NS54 | Search on. NS53 and NS54 are search on: modern uses, museum openings and access are dated facts. NS53 follows the faith-and-identity rule and cites the scholarship on misuse, never the misusers. NS55 is written from the filed modules only and adds no claim. |
| W-NS55 | Search off. NS53 and NS54 are search on: modern uses, museum openings and access are dated facts. NS53 follows the faith-and-identity rule and cites the scholarship on misuse, never the misusers. NS55 is written from the filed modules only and adds no claim. |
| W-DD-NS1 | Search off. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS2 | Search off. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS3 | Search on. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS4 | Search on. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS5 | Search off. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS6 | Search off. Deep dive I. The Roskilde and Oslo publications and the reconstruction reports carry it: every speed, crew and timber figure names whose it is. DD-NS3 and DD-NS4 are search on (conservation, the new museum, Gjellestad). DD-NS6 is written last in the dive. |
| W-DD-NS7 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |
| W-DD-NS8 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |
| W-DD-NS9 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |
| W-DD-NS10 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |
| W-DD-NS11 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |
| W-DD-NS12 | Search off. Deep dive II. Each close reading follows one opened, named translation; quotations under 15 words. The sagas are read as literature first and tested as evidence second. DD-NS12 is written last in the course. |

## 4 · The carry-forward rule (the owner, standing), as this course runs it

Nothing found goes unrecorded or waits for a later audit. It applies to every row of this course, the last included.

1. **What counts.** Any error, mistake, contradiction, unverified claim, missing source or unmet need, found before, during or after a module is written: by the writer, the fresh checker, the applier, the filer, the corrections checker, a script, or the owner.
2. **About a module already filed** (this course's, or a module of another course that a writer opened). It goes into the next row's prompt as a correction, with the module, the passage, what is wrong and the source. The next row fixes it first, before it writes: each change is checked by a fresh agent against its source and the syllabus, applied as an exact replacement, and recorded.
3. **About a module not yet written.** It becomes a flag in `courses/norse/notes/syllabus-flags.md` naming every module it affects, and it is printed in each of those modules' prompts as a guideline. A flag that would change a brief is proposed, never applied by the chat that raised it.
4. **About the module being written.** It is fixed in the same row before filing. What cannot be fixed (a source that will not open) is cut or marked unverified in the module, and carried as in 2.
5. **The next row's prompt always exists.** Every row saves the next row's prompt into its row of `docs/BACKLOG.md` (`kit/next_prompt.py --save`), already holding every correction still open, every open flag that names that module, every carried proposal, and any guideline of the template that the row showed needs updating, with the update made in `docs/norse-prompts.md`. Inside a bundle the chat prints and works it itself. The chat's reply does not print it: the reply ends with the starter (rule 7 of the run plan), and the starter prints it.
6. **Nothing is dropped silently.** A correction or flag leaves the prompt only when it is resolved, with the row and the report that resolved it written beside it.
7. **The last chat** (bundle 17, after W-DD-NS12 is published) works every correction and flag still open itself, under the same limits as any corrections step. It delivers a closing prompt only if something remains, with the reason each item could not be closed; if nothing remains, the reply says the course is complete and ends without a starter.

## 5 · When a chat stops, and where the owner reads

A bundle runs its rows one after another, each to its publish. It stops before its last row is closed only when: the session's permission check refuses a repo script; an agent states a model that is not Opus 5.5; a module gets a second `rewrite` verdict; `verify.py` fails twice on the same check. It then says why in one line, and its reply still ends with the starter, which resumes at the first module not filed. It never stops to ask a question.

There is no gate row. Two bundle boundaries are worth a read, and starting the next chat is the go:

- **After bundle 1** (NS1, NS2, NS3, NS4). The reply states, per module, the references opened and not opened and the brief items that could not be sourced. This is the test of the access rule: if writers could not open enough, say so before starting bundle 2, and the next chat begins with the change.
- **After bundle 14** (NS55 filed). The core is complete.

**What the owner does by hand:** paste the setup prompt once. After that the chats schedule one another (section 5b); he pastes the starter only where a chat could not schedule the next, or to resume one that stopped. No file to attach, no gate to close, no proposal to confirm.

## 5b · Scheduling the next bundle (P-NS5)

1. **At its close**, after its last module is published and the row closed, the setup chat and every bundle but the last looks for a scheduling tool that starts a new chat in this Project. If it has one, it schedules one run, ten minutes later, whose prompt is the starter (section 6), word for word, and nothing else.
2. **The reply says** that the next bundle is scheduled and for when, and which approval setting the scheduled chat got. It still ends with the starter in a code block.
3. **Model guard.** A chat started by a schedule states its model first. If it is not Sonnet 5.5, it changes nothing, says so in one line and stops; nothing is rescheduled. The pasted starter then runs that bundle.
4. **No chain after a stop.** A chat that stopped for a reason in section 5 schedules nothing. Neither does a chat with no scheduling tool: its reply says so and ends with the starter.
5. **The two read points** (after bundle 1 and after bundle 14) are not held by the schedule: the next bundle starts on its own. To hold one, cancel the scheduled run named in that reply.
6. **The last chat** schedules nothing.

## 6 · The starter

Every writing chat starts from these two lines, in a new chat in the Learning Project. They also resume a chat that stopped part-way.

```
Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended.
```

## 7 · The setup prompt, row S-NS0

Pasted once into a new chat in the Learning Project, on Sonnet 5.5, alone: no other chat is writing to the repo while it runs.

```
Clone apcanario/learning (shallow, push access).
RULE: record everything (`docs/method.md` §9, the record rule): a `docs/CHANGELOG.md` entry in the same commit as every change, and every artifact the chat produces saved dated under `docs/archive/`.
Row S-NS0, setup of the course Viking and Norse history and mythology. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. File the design, build, verify, land and publish. Write no module. Unattended: ask nothing unless a repo script is refused or the design cannot be read.

Run `python3 kit/land.py start S-NS0`. Before changing anything, save the output of `python3 kit/next_prompt.py --row W-EG1` to a file outside the repo.

The design is four files in `inbox/norse/`: `norse-syllabus.md`, `briefs.md`, `norse-prompts.md` and `bibliography.md`. Check each against the sha256 in `inbox/norse/SHA256`. The model of a finished registration is `courses/egypt/` with row S-EG0 in `docs/CHANGELOG.md`: follow what that row did, with its overrides.

A registrar (a fresh Agent on model opus) does the repo work from those four files and `skills/new-course`; a second fresh Agent on model opus checks the registration and edits nothing. You never open a brief. No brief is reworded, by anyone.

The registrar:
1. Follows `skills/new-course` steps 4 to 6 for a markdown course, id `norse`, folder `courses/norse/`, from `courses/_template/`, as `courses/egypt/` was made: `briefs.md` as given, byte for byte; `course.toml` and `pages/` from the syllabus (identity §2, goal and outcomes §3, units and Takes lines §4, writing order and search flags §5, decisions §8), with the Aim and Gives lines made as the comment in `courses/egypt/course.toml` says they were made there; `notes/bibliography.md`, `notes/syllabus-flags.md` opened with the syllabus's flags (F2's "every module" written as the codes), and an empty `notes/names.md`; private, History track, family label Personal Mythology; proposal P-NS2 for `catalog.toml`.
2. Saves the syllabus as `docs/norse-syllabus.md`, and builds `docs/norse-prompts.md` as the prompts file's section 0 says: sections 0 to 7 as given, then the writing template copied from `docs/egypt-prompts.md` as it stands on the day (the code block under "Rows W-EG1 to W-DD-EG21", with its slots line), its course-specific parts replaced by sections 1 to 4 of this course's prompts file and its row table by section 3; `prompts_doc` set in the course's `course.toml`.
3. In `kit/next_prompt.py`, adds `norse` to `QUEUE` after `persia` (after `egypt` if `persia` is not there) and changes nothing else: no `HOLDS` entry, no `GATES` entry, no new option, no other kit `.py` file edited. Then `python3 kit/next_prompt.py --row W-EG1` prints byte for byte what was saved before; if it does not, the change is undone and redone until it does.
4. Works proposals P-NS1 to P-NS5 of the syllabus's §9, each under its warning. No outline is added and `reliefs` is not set (P-NS4): row G-R-NS goes under Proposed in `docs/BACKLOG.md`, in the form of G-R-EG.
5. Checks every entry of the seed bibliography for existence at Crossref's or the publisher's record, corrects the entry to the record, strikes any it cannot find, and writes how each was checked, in the form of `courses/egypt/notes/bibliography.md`. It checks no entry for what it says.
6. Adds the course's sourcing part (the syllabus's §6, its items word for word) to `docs/sourcing-standard.md` under the next free Part number, and writes that number wherever the design says Part 14; adds the Norse section to `kit/AGENT-SPEC.md`; adds the course's section to `docs/courses-index.md` (0 of 67 written; every module in writing order with model Opus 5.5, its search flag and its vault path) and takes Norse out of "Courses to come (Personal Mythology)".
7. Adds the writing rows W-NS1 to W-NS55 and W-DD-NS1 to W-DD-NS12 to the queue of `docs/BACKLOG.md` in a new section after the last course's rows, grouped under one heading per chat exactly as the prompts file's section 0 lists them (Bundle 1 to Bundle 17), the first row of each group holding the starter and the others "runs in the chat of <first row>", with W-NS1's prompt saved by `python3 kit/next_prompt.py --row W-NS1 --save`; removes the setup row's section; and adds an entry to `docs/site-log.md`.
8. Builds and verifies (ALL CHECKS PASSED, `index_check.py`, `private_terms.py`), runs `python3 kit/baseline.py --check` (no page of another course changed but the home, the History track's page and what a new sourcing Part is known to change), and looks at the course home at the three widths.

The checker reads the registration against the four files: every brief byte for byte; every module's title, order, search flag and Takes line; the goal and outcomes; the sourcing part against the syllabus's §6; the template's replaced sections, its clone line and its Reply against the prompts file; the backlog's 17 groups; the `next_prompt.py` diff (one added queue entry) and the byte-identical row. Its findings are fixed before landing.

Then land (`kit/land.py land`), publish Academy once from a fresh build of the landed HEAD (the artifact, read first, then `kit/deploy.sh`), close the row by `docs/method.md` §8 (the changelog row, the site log, `inbox/norse/` deleted once its files are filed, a dated copy of this prompt under `docs/archive/`) and refresh the Project mirrors, adding the course's three data mirrors.

One reply. It says what was registered, the bibliography entries struck, the proposals raised (worked in W-NS1's row unless I veto), and any task only I can do. It schedules bundle 1 as the prompts file's section 5b says, or says it has no scheduling tool. It ends with the starter in a code block: the two lines of the prompts file's section 6.
```
