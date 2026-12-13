# Prompts: Celtic history and mythology

Sections 0 to 7 are the design's prompts file of 13 Dec 2026 (Fable 5.2, row S-HIST0). The writing template that `kit/next_prompt.py` prints is added below them by row S-CE0.

## 0 · The run plan (the owner, 21 Nov 2026)

These rules govern every chat of this course. Where the copied template says otherwise, these win, and S-CE0 changes the template to match.

1. **Clone line.** Every prompt meant to be pasted into a session, the setup prompt, the starter and each row's prompt as `kit/next_prompt.py` prints and saves it, opens with exactly this line and says nothing else about cloning, attaching the repo, add_repo, registering it or approval:
   `Clone apcanario/learning (shallow, push access).`
2. **Setup runs alone.** Row S-CE0 files the design, builds, verifies and publishes, and writes no module. In `kit/next_prompt.py` it only adds the course to `QUEUE`, and it checks that another course's row prints byte-identical before and after. No `HOLDS` or `GATES` entry.
3. **Bundles of four.** After setup, the course is written in chats of four modules each, in writing order; the last chat takes what is left. Each is a thin Sonnet 5.5 main chat with fresh Opus 5.5 agents, run with `python3 kit/next_prompt.py --bundle 4`: each module is checked, filed, landed and published before the next begins, so a chat that stops strands nothing.
4. **One starter.** Every writing chat starts from the same two lines (section 6), which also resume a chat that stopped part-way.
5. **No gate rows.** A point where the owner reads before more is written sits on a bundle boundary; his starting the next chat is the go. Nothing for him to close by hand.
6. **Closing corrections.** The last chat works every correction and flag still open itself, and delivers a closing prompt only if something remains, saying why.
7. **Replies.** A chat's one reply ends with the starter in a code block, not a long prompt. A task is left for the owner only where no agent can do it. Proposals are worked in the next row unless he vetoes them.
8. **Record.** The chats are in the syllabus's order section (§5), the backlog's writing rows are grouped the same way, and these rules stand here. Every chat follows the record rule (`docs/method.md` §9).

**The chats.** Setup, then 16 bundles: 61 modules in writing order, which is the code order.

| Chat | Rows | Units |
|---|---|---|
| Setup | S-CE0 | none: files the design |
| Bundle 1 | W-CE1, W-CE2, W-CE3, W-CE4 | CE1, CE2, CE3, CE4 |
| Bundle 2 | W-CE5, W-CE6, W-CE7, W-CE8 | CE5, CE6, CE7, CE8 |
| Bundle 3 | W-CE9, W-CE10, W-CE11, W-CE12 | CE9, CE10, CE11, CE12 |
| Bundle 4 | W-CE13, W-CE14, W-CE15, W-CE16 | CE13, CE14, CE15, CE16 |
| Bundle 5 | W-CE17, W-CE18, W-CE19, W-CE20 | CE17, CE18, CE19, CE20 |
| Bundle 6 | W-CE21, W-CE22, W-CE23, W-CE24 | CE21, CE22, CE23, CE24 |
| Bundle 7 | W-CE25, W-CE26, W-CE27, W-CE28 | CE25, CE26, CE27, CE28 |
| Bundle 8 | W-CE29, W-CE30, W-CE31, W-CE32 | CE29, CE30, CE31, CE32 |
| Bundle 9 | W-CE33, W-CE34, W-CE35, W-CE36 | CE33, CE34, CE35, CE36 |
| Bundle 10 | W-CE37, W-CE38, W-CE39, W-CE40 | CE37, CE38, CE39, CE40 |
| Bundle 11 | W-CE41, W-CE42, W-CE43, W-CE44 | CE41, CE42, CE43, CE44 |
| Bundle 12 | W-CE45, W-CE46, W-CE47, W-CE48 | CE45, CE46, CE47, CE48 |
| Bundle 13 | W-CE49, W-DD-CE1, W-DD-CE2, W-DD-CE3 | CE49, DD-CE1, DD-CE2, DD-CE3 |
| Bundle 14 | W-DD-CE4, W-DD-CE5, W-DD-CE6, W-DD-CE7 | DD-CE4, DD-CE5, DD-CE6, DD-CE7 |
| Bundle 15 | W-DD-CE8, W-DD-CE9, W-DD-CE10, W-DD-CE11 | DD-CE8, DD-CE9, DD-CE10, DD-CE11 |
| Bundle 16 | W-DD-CE12 | DD-CE12 |

**The template.** The writing template is not rewritten here. The repo holds a working one for a course of the same build, `docs/egypt-prompts.md` (the code block under "Rows W-EG1 to W-DD-EG21"). S-CE0 copies it into `docs/celts-prompts.md` as it stands on the day, replaces its course-specific parts (the course's name, id, codes, paths and sourcing Part; the carry-forward rule; the writer rules; the checker's passes; the row table) with sections 1 to 4 below, and keeps everything else (the thin chat's rules, the agent rules, the web rule, the scripts, the checkpoint commits, `kit/land.py`, the publish, the close, the Reply ending with the starter).

## 1 · Writer rules

The writer is one fresh Opus 5.5 agent with its packet and nothing else. One writer per module.

1. **Open before citing.** Every reference is found by a search and read at its publisher's page, its DOI address, an open-access repository or the holding institution's own page before it carries a claim. The seed bibliography says only that an entry is believed to exist.
2. **Source log.** `out/sources.md`: one row per reference with the address opened, what was read (full text, chapter, entry, abstract, database or catalogue record), the date, and the claims it carries. A reference that could not be opened is listed as not opened and carries nothing. A title is the work's own title; a figure is cited to the work that reports it, not to one that repeats it; each Sources entry is checked against the publisher's record before hand-in.
3. **Where to look first.** The CELT corpus at University College Cork for Irish texts and annals in a named edition and translation; eDIL for an Irish word; the RIIG for a Gaulish inscription; the journal article at its DOI (Proceedings of the Prehistoric Society, Antiquity, Ériu, Studia Celtica, Cambrian Medieval Celtic Studies, Nature and its family for the genetic work); the open publications of the Dublin Institute for Advanced Studies and of university repositories; the museum's or the excavation's own page for a find. A book that will not open is not cited from memory: use an opened reporter, named as the reporter, or leave the name out and state the view unattributed with its grade.
4. **Celtic texts.** Cite by standard designation and by the edition or translation opened; name the translator. Quote only what was read, under 15 words.
5. **Later and outside sources.** State the gap in centuries whenever an Irish or Welsh text is used for pre-Christian belief or for the Iron Age, and say that its writers were Christian clerics or men trained by them; say of a Greek or Roman writer when he wrote, whom he copied (Posidonius above all) and that he wrote of enemies or subjects.
6. **Dates and numbers.** Every date follows CE3's convention and says what it rests on; a disputed one gives the range. Every number names whose figure it is.
7. **Grade every claim** by CE1's key. From CE2 on, the key arrives in the packet inside CE1.
8. **Dispute boxes.** Wherever sources or scholars differ: a paragraph opening `**Where sources disagree.**`, a named source or scholar on each side, each from an opened text. Several per module.
9. **Claims under examination.** A popular or fringe claim is stated as it circulates, attributed to the kind of source that makes it, set against the evidence, graded, and not mocked. Its promoters' books, sites and films are not Sources.
10. **Faith and identity.** In CE14, CE21, CE29 to CE34, CE46 and CE47, and DD-CE7 to DD-CE12 (modern Druid and pagan religions, Christian traditions of the 'Celtic church', and Irish, Welsh, Scottish, Breton and Galician national feeling all draw on this material): evidence and named positions; no confession, nation or camp argued for.
11. **Lane.** Every module before this one is filed and in the packet: point to it by code, do not retell it, and open it first. The modules after it are not written: the brief's "Not here" line names what is theirs; give it a sentence and hand off by code. Modules of other courses are pointed to by their own codes, after opening the copy in `other-courses/`; one that is not in the packet is not pointed to, and the missing module is listed under Needs. A name keeps the English form CE2 gave it.
12. **Anatomy and style.** `kit/AGENT-SPEC.md`: the forms allowed, 6 to 10 sections, the Self-test (10) and Carry forward (3) with their exact headings, the brief's own deliverable placed before the Self-test. British spelling, no em dashes, no emoji, no preamble. Irish and Welsh names follow the forms set by CE2 (Cú Chulainn, Medb, Lug, Finn; Pwyll, Rhiannon, Lleu), with a guide to saying each at first mention; ogham is given in transliteration and never printed as strokes (flag F1).
13. **Figures.** After the draft, the figure pass of `skills/write-unit` §4b. A sequence of migrations or reigns is a timeline; a family of gods or a royal house is a tree; what each of the three kinds of evidence says of one god is a matrix; the dates proposed for a text are a range. Every label and number is already in the sourced text.
14. **Flags and corrections.** A contradiction with a filed module or a brief, a mistake noticed in a filed module (this course's or another's), a brief that names a source, number or passage the opened evidence does not bear out, or a need the syllabus does not meet, goes to `out/notes.md`: under **Contradictions** with the quoted passage, what is wrong, the source and the exact replacement; under **Needs** with every module it affects and a proposed change. The writer never rewords a brief; it writes what the evidence carries and flags the brief.
15. **Hand-in.** `out/unit.md` (front matter, the module, the deliverable, Self-test, Carry forward, Sources); `out/sources.md`; `out/notes.md` with **Case facts** written as "none" (the course has no case), **Contradictions** and **Needs**, an empty list written as "none"; the figures rendered; `out/unsure.md`, up to ten claims it is unsure of, closing with the `Object:` line; a reply of six lines at most (its model, the files it wrote, the counts of its lists, references opened and not opened, brief items it could not source).

## 2 · The fresh checker's seven passes

One fresh Opus 5.5 agent per module, with live search, that has not seen the module written. It writes findings (error, should-fix, minor) and edits nothing. A reference that does not exist stops the row.

1. **References exist and match.** Every Sources entry against its publisher's or Crossref's record.
2. **Claims against sources.** Every cited claim opened and read against its source; "unverifiable" where the source will not open, never a pass. Every designation of a Celtic text (tale, recension and section, law tract, inscription number, annal year) against an opened edition, translation or database record.
3. **Grades.** Each grade against CE1's key. An Irish or Welsh text never grades as attested for pagan belief or for the Iron Age; a Greek or Roman writer never grades as attested for what he did not see; a medieval text agreeing with a classical one is not by that fact confirmation; an announcement never grades above announced; a single scientific study is scientific, not consensus.
4. **Time and number.** Every date on CE3's convention and naming what it rests on; every text with both its manuscript date and its proposed date of composition; every number (warriors, dead, gold) with its owner, and a classical writer's figure never left as fact.
5. **Names and positions.** Every view attached to a scholar found in that scholar's opened text or in the named reporter; every dispute box with someone on each side; no claim under examination left standing as fact.
6. **Lane, pointers, tone.** Nothing retold from a filed module, and no fact (a date, a number, a spelling of a name, a designation) stated differently from a filed module without a flag; nothing taken from a later module's lane beyond a sentence; every pointer opened and true; the preamble's tone and style rules; the faith-and-identity rule where it applies.
7. **Closing material and figures.** The brief's deliverable built in full; ten Self-test questions whose answers agree with the body; three Carry forward ideas; every figure's labels and numbers traced to the text.

It also runs the module against the course's part of `docs/sourcing-standard.md` (designed as Part 15) line by line.

## 3 · This row in particular

One paragraph per row, read by `kit/next_prompt.py` and printed in that row's prompt.

| Row | Paragraph |
|---|---|
| W-CE1 | Search off. First unit group of the course. CE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Celtic example each. CE2 fixes the usage of the word Celtic and the form of every name; CE3 fixes the dating convention and the rule of two dates for a text. Later writers take all three from the filed modules. |
| W-CE2 | Search off. First unit group of the course. CE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Celtic example each. CE2 fixes the usage of the word Celtic and the form of every name; CE3 fixes the dating convention and the rule of two dates for a text. Later writers take all three from the filed modules. |
| W-CE3 | Search off. First unit group of the course. CE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Celtic example each. CE2 fixes the usage of the word Celtic and the form of every name; CE3 fixes the dating convention and the rule of two dates for a text. Later writers take all three from the filed modules. |
| W-CE4 | Search on. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE5 | Search off. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE6 | Search off. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE7 | Search off. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE8 | Search off. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE9 | Search off. The continental Iron Age is archaeology first: state the site, the excavator and the publication. A classical writer is an outsider and is dated. CE4 is search on: the ancient-DNA work is recent, and genes are never written as language. Copy Rome module 3.3 and Greek module 7.1 into the packet for CE7. |
| W-CE10 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE11 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE12 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE13 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE14 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE15 | Search off. Caesar is the main narrator and an interested party: say so in each section and set the archaeology beside him. A god is named from an inscription by its corpus number. Copy Rome modules 5.4 and 11.6 into the packet. CE14 follows the faith-and-identity rule and leaves the depth to deep dive II. |
| W-CE16 | Search on. British and Irish Iron Age evidence is archaeology; the conquest is told by Tacitus and Dio, who are dated and named as Roman. CE16 is search on: the 2025 genetic study is read at its publisher with its sample and limits. Copy Rome modules 7.1 and 7.2 into the packet for CE17. |
| W-CE17 | Search off. British and Irish Iron Age evidence is archaeology; the conquest is told by Tacitus and Dio, who are dated and named as Roman. CE16 is search on: the 2025 genetic study is read at its publisher with its sample and limits. Copy Rome modules 7.1 and 7.2 into the packet for CE17. |
| W-CE18 | Search off. British and Irish Iron Age evidence is archaeology; the conquest is told by Tacitus and Dio, who are dated and named as Roman. CE16 is search on: the 2025 genetic study is read at its publisher with its sample and limits. Copy Rome modules 7.1 and 7.2 into the packet for CE17. |
| W-CE19 | Search off. British and Irish Iron Age evidence is archaeology; the conquest is told by Tacitus and Dio, who are dated and named as Roman. CE16 is search on: the 2025 genetic study is read at its publisher with its sample and limits. Copy Rome modules 7.1 and 7.2 into the packet for CE17. |
| W-CE20 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE21 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE22 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE23 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE24 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE25 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE26 | Search off. From here contemporary Insular writing exists (Patrick, Gildas, the annals from the later sixth century, the laws): use it first, and grade later Lives and sagas as later tradition. CE21 follows the faith-and-identity rule. Point to the Norse course only for modules that are filed. |
| W-CE27 | Search off. This unit is the course's source criticism for the Irish texts: every later module leans on it. Give each text its manuscript date and the range proposed for its composition, with names, and state both sides of the nativist quarrel from opened texts. |
| W-CE28 | Search off. This unit is the course's source criticism for the Irish texts: every later module leans on it. Give each text its manuscript date and the range proposed for its composition, with names, and state both sides of the nativist quarrel from opened texts. |
| W-CE29 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE30 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE31 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE32 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE33 | Search off. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE34 | Search on. The faith-and-identity rule applies to the whole unit. Every statement about an Irish 'god' says which text carries it, with its date, and whether any continental or British evidence stands beside it. Quote only from an opened, named translation, under 15 words. CE34 is search on. |
| W-CE35 | Search off. The tales are read as medieval literature first. Each is cited by title, recension and the edition opened. A match with a classical report is stated as a match, with the positions on what it means, never as proof. |
| W-CE36 | Search off. The tales are read as medieval literature first. Each is cited by title, recension and the edition opened. A match with a classical report is stated as a match, with the positions on what it means, never as proof. |
| W-CE37 | Search off. The tales are read as medieval literature first. Each is cited by title, recension and the edition opened. A match with a classical report is stated as a match, with the positions on what it means, never as proof. |
| W-CE38 | Search off. The tales are read as medieval literature first. Each is cited by title, recension and the edition opened. A match with a classical report is stated as a match, with the positions on what it means, never as proof. |
| W-CE39 | Search off. The tales are read as medieval literature first. Each is cited by title, recension and the edition opened. A match with a classical report is stated as a match, with the positions on what it means, never as proof. |
| W-CE40 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE41 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE42 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE43 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE44 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE45 | Search off. Welsh texts get the same two dates as Irish ones. A proposed equation with an Irish or Gaulish figure states its basis and strength (CE43 sets the form). Use Davies's or another modern translation, never Guest's. |
| W-CE46 | Search off. CE47 and CE48 are search on: modern uses, museum displays and access are dated facts. CE46 and CE47 follow the faith-and-identity rule and describe living religions from their own statements and the scholarship. CE49 is written from the filed modules only and adds no claim. |
| W-CE47 | Search on. CE47 and CE48 are search on: modern uses, museum displays and access are dated facts. CE46 and CE47 follow the faith-and-identity rule and describe living religions from their own statements and the scholarship. CE49 is written from the filed modules only and adds no claim. |
| W-CE48 | Search on. CE47 and CE48 are search on: modern uses, museum displays and access are dated facts. CE46 and CE47 follow the faith-and-identity rule and describe living religions from their own statements and the scholarship. CE49 is written from the filed modules only and adds no claim. |
| W-CE49 | Search off. CE47 and CE48 are search on: modern uses, museum displays and access are dated facts. CE46 and CE47 follow the faith-and-identity rule and describe living religions from their own statements and the scholarship. CE49 is written from the filed modules only and adds no claim. |
| W-DD-CE1 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE2 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE3 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE4 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE5 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE6 | Search off. Deep dive I. Each close reading follows one opened, named edition and translation of a named recension; quotations under 15 words. Do not retell CE35 to CE37: point to them. DD-CE6 is written last in the dive. |
| W-DD-CE7 | Search off. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |
| W-DD-CE8 | Search off. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |
| W-DD-CE9 | Search off. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |
| W-DD-CE10 | Search off. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |
| W-DD-CE11 | Search on. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |
| W-DD-CE12 | Search off. Deep dive II. The faith-and-identity rule applies throughout. Every ancient passage is read in an opened edition or translation and cited by book and chapter. DD-CE11 is search on and describes modern Druidry from its own published statements and from the historians. DD-CE12 is written last in the course. |

## 4 · The carry-forward rule (the owner, standing), as this course runs it

Nothing found goes unrecorded or waits for a later audit. It applies to every row of this course, the last included.

1. **What counts.** Any error, mistake, contradiction, unverified claim, missing source or unmet need, found before, during or after a module is written: by the writer, the fresh checker, the applier, the filer, the corrections checker, a script, or the owner.
2. **About a module already filed** (this course's, or a module of another course that a writer opened). It goes into the next row's prompt as a correction, with the module, the passage, what is wrong and the source. The next row fixes it first, before it writes: each change is checked by a fresh agent against its source and the syllabus, applied as an exact replacement, and recorded.
3. **About a module not yet written.** It becomes a flag in `courses/celts/notes/syllabus-flags.md` naming every module it affects, and it is printed in each of those modules' prompts as a guideline. A flag that would change a brief is proposed, never applied by the chat that raised it.
4. **About the module being written.** It is fixed in the same row before filing. What cannot be fixed (a source that will not open) is cut or marked unverified in the module, and carried as in 2.
5. **The next row's prompt always exists.** Every row saves the next row's prompt into its row of `docs/BACKLOG.md` (`kit/next_prompt.py --save`), already holding every correction still open, every open flag that names that module, every carried proposal, and any guideline of the template that the row showed needs updating, with the update made in `docs/celts-prompts.md`. Inside a bundle the chat prints and works it itself. The chat's reply does not print it: the reply ends with the starter (rule 7 of the run plan), and the starter prints it.
6. **Nothing is dropped silently.** A correction or flag leaves the prompt only when it is resolved, with the row and the report that resolved it written beside it.
7. **The last chat** (bundle 16, after W-DD-CE12 is published) works every correction and flag still open itself, under the same limits as any corrections step. It delivers a closing prompt only if something remains, with the reason each item could not be closed; if nothing remains, the reply says the course is complete and ends without a starter.

## 5 · When a chat stops, and where the owner reads

A bundle runs its rows one after another, each to its publish. It stops before its last row is closed only when: the session's permission check refuses a repo script; an agent states a model that is not Opus 5.5; a module gets a second `rewrite` verdict; `verify.py` fails twice on the same check. It then says why in one line, and its reply still ends with the starter, which resumes at the first module not filed. It never stops to ask a question.

There is no gate row. Two bundle boundaries are worth a read, and starting the next chat is the go:

- **After bundle 1** (CE1, CE2, CE3, CE4). The reply states, per module, the references opened and not opened and the brief items that could not be sourced. This is the test of the access rule: if writers could not open enough, say so before starting bundle 2, and the next chat begins with the change.
- **After bundle 13** (CE49 filed). The core is complete.

**What the owner does by hand:** paste the setup prompt once. After that the chats schedule one another (section 5b); he pastes the starter only where a chat could not schedule the next, or to resume one that stopped. No file to attach, no gate to close, no proposal to confirm.

## 5b · Scheduling the next bundle (P-CE5)

1. **At its close**, after its last module is published and the row closed, the setup chat and every bundle but the last looks for a scheduling tool that starts a new chat in this Project. If it has one, it schedules one run, ten minutes later, whose prompt is the starter (section 6), word for word, and nothing else.
2. **The reply says** that the next bundle is scheduled and for when, and which approval setting the scheduled chat got. It still ends with the starter in a code block.
3. **Model guard.** A chat started by a schedule states its model first. If it is not Sonnet 5.5, it changes nothing, says so in one line and stops; nothing is rescheduled. The pasted starter then runs that bundle.
4. **No chain after a stop.** A chat that stopped for a reason in section 5 schedules nothing. Neither does a chat with no scheduling tool: its reply says so and ends with the starter.
5. **The two read points** (after bundle 1 and after bundle 13) are not held by the schedule: the next bundle starts on its own. To hold one, cancel the scheduled run named in that reply.
6. **The last chat** schedules nothing.

## 6 · The starter

Every writing chat starts from these two lines, in a new chat in the Learning Project. They also resume a chat that stopped part-way.

```
Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended.
```

## 7 · The setup prompt, row S-CE0

Pasted once into a new chat in the Learning Project, on Sonnet 5.5, alone: no other chat is writing to the repo while it runs.

```
Clone apcanario/learning (shallow, push access).
RULE: record everything (`docs/method.md` §9, the record rule): a `docs/CHANGELOG.md` entry in the same commit as every change, and every artifact the chat produces saved dated under `docs/archive/`.
Row S-CE0, setup of the course Celtic history and mythology. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. File the design, build, verify, land and publish. Write no module. Unattended: ask nothing unless a repo script is refused or the design cannot be read.

Run `python3 kit/land.py start S-CE0`. Before changing anything, save the output of `python3 kit/next_prompt.py --row W-EG1` to a file outside the repo.

The design is four files in `inbox/celts/`: `celts-syllabus.md`, `briefs.md`, `celts-prompts.md` and `bibliography.md`. Check each against the sha256 in `inbox/celts/SHA256`. The model of a finished registration is `courses/egypt/` with row S-EG0 in `docs/CHANGELOG.md`: follow what that row did, with its overrides.

A registrar (a fresh Agent on model opus) does the repo work from those four files and `skills/new-course`; a second fresh Agent on model opus checks the registration and edits nothing. You never open a brief. No brief is reworded, by anyone.

The registrar:
1. Follows `skills/new-course` steps 4 to 6 for a markdown course, id `celts`, folder `courses/celts/`, from `courses/_template/`, as `courses/egypt/` was made: `briefs.md` as given, byte for byte; `course.toml` and `pages/` from the syllabus (identity §2, goal and outcomes §3, units and Takes lines §4, writing order and search flags §5, decisions §8), with the Aim and Gives lines made as the comment in `courses/egypt/course.toml` says they were made there; `notes/bibliography.md`, `notes/syllabus-flags.md` opened with the syllabus's flags (F2's "every module" written as the codes), and an empty `notes/names.md`; private, History track, family label Personal Mythology; proposal P-CE2 for `catalog.toml`.
2. Saves the syllabus as `docs/celts-syllabus.md`, and builds `docs/celts-prompts.md` as the prompts file's section 0 says: sections 0 to 7 as given, then the writing template copied from `docs/egypt-prompts.md` as it stands on the day (the code block under "Rows W-EG1 to W-DD-EG21", with its slots line), its course-specific parts replaced by sections 1 to 4 of this course's prompts file and its row table by section 3; `prompts_doc` set in the course's `course.toml`.
3. In `kit/next_prompt.py`, adds `celts` to `QUEUE` after `norse` (after `egypt` if `norse` is not there) and changes nothing else: no `HOLDS` entry, no `GATES` entry, no new option, no other kit `.py` file edited. Then `python3 kit/next_prompt.py --row W-EG1` prints byte for byte what was saved before; if it does not, the change is undone and redone until it does.
4. Works proposals P-CE1 to P-CE5 of the syllabus's §9, each under its warning. No outline is added and `reliefs` is not set (P-CE4): row G-R-CE goes under Proposed in `docs/BACKLOG.md`, in the form of G-R-EG.
5. Checks every entry of the seed bibliography for existence at Crossref's or the publisher's record, corrects the entry to the record, strikes any it cannot find, and writes how each was checked, in the form of `courses/egypt/notes/bibliography.md`. It checks no entry for what it says.
6. Adds the course's sourcing part (the syllabus's §6, its items word for word) to `docs/sourcing-standard.md` under the next free Part number, and writes that number wherever the design says Part 15; adds the Celts section to `kit/AGENT-SPEC.md`; adds the course's section to `docs/courses-index.md` (0 of 61 written; every module in writing order with model Opus 5.5, its search flag and its vault path) and takes Celts out of "Courses to come (Personal Mythology)".
7. Adds the writing rows W-CE1 to W-CE49 and W-DD-CE1 to W-DD-CE12 to the queue of `docs/BACKLOG.md` in a new section after the last course's rows, grouped under one heading per chat exactly as the prompts file's section 0 lists them (Bundle 1 to Bundle 16), the first row of each group holding the starter and the others "runs in the chat of <first row>", with W-CE1's prompt saved by `python3 kit/next_prompt.py --row W-CE1 --save`; removes the setup row's section; and adds an entry to `docs/site-log.md`.
8. Builds and verifies (ALL CHECKS PASSED, `index_check.py`, `private_terms.py`), runs `python3 kit/baseline.py --check` (no page of another course changed but the home, the History track's page and what a new sourcing Part is known to change), and looks at the course home at the three widths.

The checker reads the registration against the four files: every brief byte for byte; every module's title, order, search flag and Takes line; the goal and outcomes; the sourcing part against the syllabus's §6; the template's replaced sections, its clone line and its Reply against the prompts file; the backlog's 16 groups; the `next_prompt.py` diff (one added queue entry) and the byte-identical row. Its findings are fixed before landing.

Then land (`kit/land.py land`), publish Academy once from a fresh build of the landed HEAD (the artifact, read first, then `kit/deploy.sh`), close the row by `docs/method.md` §8 (the changelog row, the site log, `inbox/celts/` deleted once its files are filed, a dated copy of this prompt under `docs/archive/`) and refresh the Project mirrors, adding the course's three data mirrors.

One reply. It says what was registered, the bibliography entries struck, the proposals raised (worked in W-CE1's row unless I veto), and any task only I can do. It schedules bundle 1 as the prompts file's section 5b says, or says it has no scheduling tool. It ends with the starter in a code block: the two lines of the prompts file's section 6.
```
