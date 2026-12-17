import json,re
T=json.load(open('/home/claude/work/tables.json'))
T5=T['T5'].replace('.0 |',' |')
M32='''| Module | Over the brief | Repeated from another module of its course | A record, not reading | Necessary |
|---|---|---|---|---|
| EG1 | The making of the field at length (collecting, the occupation); a dispute box on the years of the Description | The radiocarbon programme and the Huni to Radjedef dispute with its figure (both in EG3); why the towns are lost (EG2) | "Where the open, reliable material is"; the complaint about an edition; the opening note on the tags | The kinds of evidence, Manetho, the observers, the traps, the grade key |
| EG2 | "The floodplain and the lost towns" (812 words; the brief does not name it); Strabo's Fayum details; the stone table | The nilometer and the Palermo Stone (EG1); Nubia and Kush ahead of EG14 and EG28 | The gazetteer (49 rows, 1,583 words); the phase table beside its own figure; the note on how a column was inferred | River, flood, seasons, names of the land, deserts, neighbours; the 12 sites to place |
| EG3 | How Philae ended (EG35's subject); why the UEE (197 words) | Manetho's scheme and the king lists (EG1); eleven dispute boxes, seven over 90 words | The anchor-date table (31 rows, 1,083 words) and its 524-word timeline; the note on EG1 and EG2 | The spine, the four ways dates are made, the gaps table, 664 BC, the convention |
| EG4 | Nothing by topic: every section is a brief item. The depth of Hierakonpolis (1,589 words) is over what one item of nine can have | The drying of the Sahara (EG2); the UEE table again in the opening note | Excavation seasons that two reports give differently; eight dispute boxes over 90 words | The sequence, the sites, tomb U-j, contact, Dynasty 0 |
| PE1 | The Fortification tablets at archive depth (PE14's subject); the Avesta's transmission (PE36); the date of Justin | The seven grades as a list and then as a table (498 words twice); the Median empire dispute (PE5) | The table of outside observers (PE18's deliverable); the custody of the tablets and a court case; "Where the open material is" | The Iranian record by kind, the late tradition, the traps, the grade key |
| PE2 | The luminescence method in detail | Nothing large | The gazetteer (20 rows), the table of name forms, the rules for names | Plateau, water, roads, neighbours, languages, the names Persia and Iran |
| PE3 | The Xerxes 475 claim at length | Elam's and the Medes' dates are stated here and again in PE4 and PE5 | Four king lists (63 rows, 1,365 words) and the anchor table (32 rows, 942 words): a third of the module | The spine, how a tablet becomes a date, eras, the problem years, the convention |
| PE4 | The World Heritage listing | Nothing large | The reception of the decipherment as searched on one day; a paragraph that lists a table's sources | All sections. It is 48 words over |
| PE5 | Nothing by topic (nine items); each item has its evidence, its dispute and its claim under examination | Parsua and the Persians (PE2); the kings' dates (PE3); the Median empire dispute (PE1) | A paragraph on a volume that was not opened; ten dispute boxes, nine over 90 words | The Assyrian record, Nineveh, Herodotus against the record, the sites |
| NS1 | Nothing large | The seven grades as a list and then as a table (357 words twice); the horned helmet (NS4, NS53) | "Where the open material is"; a second timeline; grade tags of 5.9 words on average | The contemporary record, the outside witnesses, the later texts, the key |
| NS2 | Nothing large | Nothing large | The gazetteer (28 rows), the table of name forms (25 rows), eight rules for names | The three countries, the sea, resources, neighbours, languages, the words |
| NS3 | Nothing large | Tree rings and radiocarbon (NS1's methods section) | The anchor table (38 rows, 924 words); three king lists (20 rows) | Period names, wood, radiocarbon, coins, tephra, annals, Ari, the convention |
| NS4 | Tacitus at 1,312 words (NS35's subject is the outside witnesses) | The horned helmets (NS1) | Grade tags of 7.6 words on average; five dispute boxes over 90 words | The finds by kind and the caution about reading later myth into them |
| CE1 | Thirteen classical writers at 1,242 words (CE10's deliverable is the table of the writers); the inscriptions at 704 words | The seven grades as a list and then as a table (636 words twice); the disputes on the word Celt and on origins (CE2, CE4) | "Where the open material is"; guides to saying that rest on no source; what CE23 and CE27 will source | The three kinds of evidence, the gap between text and past, the traps, the key |
| CE2 | Nothing large | The three senses of Celtic (CE1) | Three tables (75 rows, 2,020 words): gazetteer, languages, name forms | The ancient words, Caesar's sentence, the language family, the usage |
| CE3 | The British and Irish schemes at length | Radiocarbon and the Hallstatt plateau (CE1); the two dates of a text (CE1) | The anchor table (33 rows, 1,191 words); twelve rules of the convention | Phases, classical anchors, the medieval spine, how a text and a find are dated |
| CE4 | Nothing by topic. The DNA section (1,739 words) is a third of the module | The inscriptions' dates (CE1, CE2) | A list of peer reviewers; a note that no reply was found on one day | The three models, their problems, what DNA adds, the matrix |'''
DOC=f'''# Syllabus review HIST-1: the length of Egypt, Persia, Norse and Celts

Row S-HIST1, 17 Dec 2026. Model: Fable 5.2 (claude-fable-5-2), this chat only, no agents. Asked by the owner in a Learning Project chat on 17 Dec 2026; the row was not in the Queue and this chat added it. It reviews the 17 filed modules (EG1 to EG4, PE1 to PE5, NS1 to NS4, CE1 to CE4) and the 254 unwritten briefs. It edits no filed module. The form follows `docs/syllabus-review-BW-1.md`. Every decision is numbered D1 to D12 in section 2; section 7 lists what the owner may veto.

**How the reading was done, and its limits.** Section 8 says in full what was read word for word and what was not. In short: every module was counted by script and read at the level of the paragraph (each paragraph's opening words and its word count, every heading, table, figure and dispute box), with sample paragraphs read in full; not every sentence of the 167,000 words was read. All 254 unwritten briefs were measured by script; 61 were read in full. The cut lists name passages, not sentences; rows C-EG-LEN, C-PE-LEN, C-NS-LEN and C-CE-LEN apply them with a fresh corrections check of each module.

## 1 · What was found

**The count.** The 17 modules have a mean of 9,868 words a file. Greece has 4,170 and Rome 4,482 (78 and 79 files, counted the same way on 17 Dec 2026). The part a reader scrolls through before the Self-test, counted without the figure blocks, has a mean of 6,671 words in the 17 modules. The same part of a Greek module has 3,587 words and of a Roman module 3,722.

**The three causes in the owner's prompt, tested.**

1. *Length is a guide and not a limit: true.* `kit/AGENT-SPEC.md`, `kit/WRITER-BRIEF.md`, `docs/method.md` §4 and the four preambles all said "do not cut to a target". `kit/check.py` cannot run on these courses at all (it fails their front matter and their Sources section), so nothing counted. Each length flag ends "no cut unless the owner asks".
2. *The floor adds words: true, and it is the largest cause.* Three measured parts:
   - Citations and grade tags inside the text are 11 to 17 per cent of the body (7 per cent in PE3, which is one third tables). In four Greek modules they are 4 to 5 per cent. The table is in section 3.1.
   - The text reports how its sources were checked: what was searched and on which day, what was not opened, where two records differ on a season of excavation or a year of publication. A script found 3 to 17 such sentences a module. They are records for the next checker, not reading.
   - The floor's required forms grew: 4 to 12 dispute boxes a module, 380 to 1,361 words, and 79 of the 122 are over 90 words (the spec asks for two to four sentences); grade tags have 2 to 8 words on average where one word names the grade; a paragraph at the top of most modules explains the tags again.
3. *The briefs are wide: false as a general cause.* The 254 unwritten briefs have 124 to 161 words and 7.8 to 9.3 items on average. The Greek prompts have 173 words and 8.1 items; the Roman prompts 191 and 8.4. No unwritten brief is longer than 230 words; the longest Greek and Roman prompts have 253 and 369. Briefs of the same width gave Greek modules of 3,587 words. Width is a cause in ten briefs only (section 4.3), and in the opening modules, whose briefs ask for a gazetteer, king lists and an anchor table inside the module.

**A fourth cause, not in the prompt.** The opening modules of each course hold reference tables that later modules look up: gazetteers, tables of name forms, king lists, anchor-date tables. In EG2, PE3 and CE2 they are 1,583, 2,307 and 2,020 words. They are not read in order; they are looked up.

## 2 · The decisions

| # | Decision | Changes |
|---|---|---|
| D1 | **The length rule: at most 5,000 reading words a module, a limit and not a guide.** It replaces the proposal of 6,000 words of body (reasons in 4.1). Plan: 3,000 to 4,500 | The owner's rule of 27 Oct 2026, for these four courses only |
| D2 | **What counts:** every word from the first `## ` heading to `## Self-test`: prose, lists, dispute boxes, tables, headings, citations, grade tags. **What does not:** front matter, figure blocks, Self-test, Carry forward, Sources, the unsure list, the reference page, the records file | The preamble of each course |
| D3 | **Who enforces it.** The writer plans a budget and runs the script before hand-in. `kit/length_check.py` (new) fails a module over the limit; the thin chat runs it after the writer and after the applier; a module that fails is not filed. The fresh checker gets an eighth pass: it does not count, it names what is over the brief, repeated or a record | The prompts documents; the writer's packet |
| D4 | **If a brief does not fit, the module does not go over.** In full: the items the title and the deliverable need, or those a `Weight:` line names. One paragraph each for the others. An item that cannot have its paragraph is a Need for a syllabus review | The preamble |
| D5 | **Where the floor's records go** (4.2). In the module: the citation, a grade tag of at most four words, dispute boxes of at most 90 words, Sources, the unsure list. To `notes/records-<code>.md`: how a source was checked. To `notes/reference.md`, one reference page a course: every table over 600 words, and a copy of each convention | No kit change: `[[pack.readings]]` already holds such a page |
| D6 | **The floor stays as it is.** Every claim keeps its source and its grade. A claim is cut with its citation; a citation is never cut alone | Nothing |
| D7 | **The 17 filed modules are cut to the limit** by the lists of 3.4, in four correction rows, one a course, each with a fresh corrections check before filing | Rows C-EG-LEN, C-PE-LEN, C-NS-LEN, C-CE-LEN |
| D8 | **The briefs.** 231 fit. 13 fit with their deliverable table on the reference page. 10 are too wide and get a `Weight:` line. None is split. No module is added | Ten briefs; the four preambles |
| D9 | **Module counts stay:** Egypt 78, Persia 65, Norse 67, Celts 61. No course gets smaller. The deep dives stay (4.4) | Nothing |
| D10 | **The quality-review rule changes for these four courses.** The count of flags starts no review. A module gets one review, in the row that writes it, only if its fresh check reports 3 or more errors. A filed module is not reviewed again (4.5) | The owner's rule of 17 Nov 2026, for these four courses only; `kit/next_prompt.py` |
| D11 | **No shared page across the four courses now.** The four grade keys use the same seven names in four different orders and with thresholds for "later tradition" that run from a generation to a century (3.3). One shared key would change grades in filed modules. Proposed row P-HIST-KEY | A proposed row |
| D12 | **No writing row runs before its course's correction row.** `HOLDS` in `kit/next_prompt.py` refuses W-EG5, W-PE6, W-NS5 and W-CE5 until C-EG-LEN, C-PE-LEN, C-NS-LEN and C-CE-LEN leave the queue | `kit/next_prompt.py` |

## 3 · Part 1: the 17 filed modules

### 3.1 · The count

Words by part, `wc -w` logic, 17 Dec 2026, files at commit 66c1eee8f. "Body prose" has the headings. The number in brackets is how many figures or dispute boxes. "Reading words" is the new count of D2: body prose, tables and dispute boxes together.

{T['T1']}

The whole-file totals are up to 32 words a file above the owner's (the script splits on a few characters that `wc` does not treat as spaces); the means agree to within 20 words.

Citations and grade tags inside the body (a script's count; the patterns are in `kit/length_check.py`'s `TAG` and in this review's working files):

{T['T2']}

### 3.2 · What each module is made of

{M32}

### 3.3 · The opening modules compared

**Module 1 of each course (the evidence key).** Common to all four: the seven grade names (attested, later tradition, consensus, contested, scientific, announced, conjecture); the rules "grade the claim, not the source" and "state the gap"; the trap "a press announcement as a result"; a section on the scientific methods and their limits (radiocarbon, tree rings, isotopes, ancient DNA measures ancestry and not language); a list of where the open material is; the making of the field. PE1, NS1 and CE1 state the grades twice, as a list and as the key table.

What one shared page could hold: the seven names with one definition each, one order of testing, the three rules, the methods and their limits, the announcement trap. That is about 1,200 words now written four times.

What it cannot hold today: the four keys do not agree. Order of testing: Egypt tests scientific first, then announced; Persia and Celts test announced first; Norse lists attested first. "Later tradition": Egypt sets more than fifty years; Persia more than 100 years; Celts at least a century; Norse more than about a generation. Persia tests conjecture before contested; the other three test contested first. Each key was fresh-checked inside its own course and 17 modules carry grades given under it. So D11: no shared page in this row.

What belongs to each course: the kinds of evidence, the outside observers, the worked examples, the traps of that culture.

**Module 2 of each course (land and names).** Common: the form, not the content. Each has a gazetteer (49, 20, 28 and 22 rows), three of the four have a table of name forms (15, 25 and 40 rows) and rules for writing names, and each has flag F1 (no script until a font is checked). The gazetteers, the tables and the rules go to each course's reference page. Nothing here is common method beyond one line: a name keeps the form its first module gave it.

**Module 3 of each course (the timeline).** Common: an anchor-date table (31, 32, 38 and 33 rows) with its timeline; a convention; the rule that a date names what it rests on and its margin; event and source dated apart; how radiocarbon is calibrated. What one shared page could hold: the forms of a date. Today they differ without a reason of evidence: Norse writes a range with "to", Celts with an en dash, Persia with "or"; Egypt uses "c.", Celts "about" in prose and "c." in tables. What belongs to each course: the dating systems (Sothic and lunar dates; Babylonian tablets and eras; tree rings, tephra and Ari; classical years and annals), the king lists, the anchors.

### 3.4 · The cut lists

Line numbers are those of the files at commit 66c1eee8f. Destinations: **reference page** = `courses/<id>/notes/reference.md`; **records file** = `courses/<id>/notes/records-<code>.md`; **kept, shortened** = the passage stays, cut to the words given, and its old text goes word for word to the records file. Nothing leaves the repo. "Words saved" is counted by script from the filed text. The rows "all other" apply to every line the list does not name. A cut must not make a remaining claim false or unsourced: the applier may cut less in one line and the same number of words elsewhere, and the corrections checker confirms each change.

Summary:

{T['T4']}

"Whole file after" is an estimate: the whole file now, less the reading words saved, less the front-matter intro above 150 words. Sources and the unsure list are not cut by these lists.
{T['T3']}

## 4 · Part 2: the courses as a whole

### 4.1 · The length rule (D1 to D4)

**The rule.** A module of Egypt, Persia, Norse or Celts has at most 5,000 reading words. Reading words are every word from the first `## ` heading to `## Self-test`. The writer plans 3,000 to 4,500.

**Why not 6,000 words of body with the reference tables outside the count.**

1. It would cut almost nothing. With the reference tables taken out, the 17 modules have a mean of 5,914 reading words. A limit of 6,000 cuts nothing from the mean module, keeps it at 1.6 times a Greek one and leaves Egypt near 706,000 words (section 6).
2. 5,000 is a number the briefs already hold. The guide in every preamble was "2,500 to 5,000". The top of the guide becomes the limit; no new number enters the contract.
3. Greece and Rome are the reference. Their bodies have a mean of 3,587 and 3,722 words; nine in ten are under 4,050 and 5,000. The floor's citations and tags add 11 to 17 per cent. A Greek module with the floor's apparatus is about 4,200 words. The limit leaves 800 words above that.
4. The lists of 3.4 show that every filed module reaches 5,000 without losing a brief item. At 4,500 EG1, EG3 and PE5 do not, unless brief items are cut.

**Why citations and tags are counted.** A count that leaves them out needs a pattern for what a citation is, and the four courses write them four ways. A plain count is one that the owner can repeat with `wc`. The floor is not at risk from it: D6 forbids cutting a citation alone, and the corrections checker and the fresh checker both test it.

**Why tables are counted.** If tables were outside the count, prose would move into tables. The tables that are looked up and not read leave the module for the reference page (D5); what stays is reading.

**What replaces "never cut substance to meet a number".** For these four courses, the limit decides. Substance that does not fit is a Need in the writer's notes and a matter for a syllabus review. It is never a longer module.

**Enforcement (D3).** `kit/length_check.py` is new, uses the standard library only and reads no other kit file. It prints one line a file and exits 1 over the limit. Its notes (a dispute box over 90 words, a tag over four words, a table over 600 words, an intro over 80 words) fail nothing. `kit/thin.py` now puts the script, and the course's reference page when it exists, in the writer's packet. `kit/check.py` is unchanged: it serves Greece and Rome only.

### 4.2 · Where the floor's records go (D5, D6)

| Record | Where | Why |
|---|---|---|
| The citation where the claim is made (author and year, or author, work and passage) | The module | The floor: sourced where it is made |
| The grade tag, the grade and at most three more words | The module | The floor: every claim graded |
| A longer explanation of a grade | Records file | It explains the check, not the claim |
| A dispute box, at most 90 words, a named side each | The module | The spec. One home module a dispute; others point to it |
| "Unsourced here", in a few words | The module | The floor: unsourced is said |
| The Sources list | The module, after Carry forward | The build already puts it in a closed section; the checker reads it there |
| The unsure list | The module, last | As above |
| The front-matter intro | The module, at most 80 words | Its lists of what was not opened go to the records file |
| What was searched and when; what was not opened or not found; a difference between two records on a detail that no argument uses; who peer-reviewed a paper; where the open material is | Records file, `notes/records-<code>.md` | For the next checker. Not reading |
| Books not opened | `notes/bibliography.md`, as now | Flag F2 of each course already rules it |
| Gazetteer, table of name forms, king lists, anchor-date table and its timeline, field guides, site guides, any table over 600 words | Reference page, `notes/reference.md` | Looked up, not read in order |
| The grade key, the date convention, the rules for names | The module that sets them, and a copy on the reference page | Later modules and the reader look them up |

The reference page is one file a course, with one `## ` section a table, registered as a `[[pack.readings]]` entry of the course's `course.toml` (the form `courses/brand-ai/course.toml` already uses, so Academy shows it without a kit change). The correction row of each course creates it. If a page passes 8,000 words, the row that sees it splits it by kind (places, dates, gods) and says so.

### 4.3 · The 254 unwritten briefs (D8)

**The test.** A brief fits if it is no wider than the Greek and Roman prompts that produced modules of 3,600 words: at most 230 words and at most 12 items, counted by script (items are the parts of the Cover line between semicolons). A brief over that was read in full and marked. A brief whose deliverable is a table the reader looks up fits, with that table on the reference page if it passes 600 words.

{T['T7']}

{T['T8']}

**Too wide: the ten briefs.** Each keeps every item. A `Weight:` line, added before `Deliverable:`, says which items are written in full and which get one paragraph. Nothing the course needs is lost, so no brief is split and no module is added. The old texts are in Appendix A.

**The preamble.** In all four `briefs.md` files the sentence "Length is whatever the topic needs (2,500 to 5,000 words is the guide); do not pad and do not cut to a target." is replaced by: "Length: at most 5,000 reading words, counted from the first `## ` heading to the Self-test with citations, grade tags, dispute boxes and tables (`python3 kit/length_check.py`); it is a limit, not a guide, and 3,000 to 4,500 words is the plan; do not pad. Where the brief's items do not all fit, treat in full the items the module's title and deliverable need (or the items a `Weight:` line names) and give each other item one paragraph with its source and its grade; a table of more than 600 words goes to the course's reference page, and what records how a source was checked goes to the module's records file (`kit/AGENT-SPEC.md`, "Length limit of the four History courses"; row S-HIST1, 17 Dec 2026)."

### 4.4 · Module counts and deep dives against Rome's scale (D9)

Decision D1 of `docs/egypt-syllabus.md` is the owner's: Rome's scale, 57 core modules and three deep dives of 7. Rome has 79 modules and 294,000 words of body. Under the limit, at the mean the cut lists reach for the 17 modules (4,650 reading words), Egypt's 78 modules have about 363,000 reading words, of which about 14 per cent is citation and tag: about 312,000 words of text. That is Rome's scale. Persia (65), Norse (67) and Celts (61) are below it.

The excess was in the words of a module, not in the number of modules. No course gets smaller. The deep dives stay as designed: 21 modules in Egypt, 12 in each other course. No deep-dive brief is over the test of 4.3 except DD-EG19, DD-CE7 and DD-CE11, which have a `Weight:` line.

### 4.5 · The quality-review rule (D10)

**The rule** (`docs/public-courses.md` §3 rule 13; the owner, 17 Nov 2026): a unit named by more than 5 flags raised before it is written, or more than 8 in all, gets a quality review; a resolved review restarts the count.

**What it did here.** The four flags files hold 65, 102, 65 and 84 flags after 4, 5, 4 and 4 modules: 13 to 21 flags a module. Most are the floor's own records ("Need (flag F2): a book not opened"), and each names the module that raised it and often module 1, 2 or 3. So the count passes 8 for almost every module, and it passes 8 again for the opening modules each time a later module is filed. On 13 Dec 2026 PE1 was reviewed twice (flags F34 and F58) and PE2 once (F59). On 14 Dec PE4 was reviewed in row W-PE5 and PE5 in row W-PE6 (F97). In W-PE6 the review of PE5 ran first, and the row then stopped because the turn's 200 web searches were used up (F102); PE6 was not filed.

**The cost.** A review is three Opus agents (reviewer, corrections checker, applier) and their searches, about half the work of writing a module. If the rule stays, it runs for nearly all 254 modules and more than once for the opening ones: at least 254 reviews, about 760 agent runs, beside the about 1,000 agent runs that writing 254 modules takes (writer, fresh checker, applier and filer for each).

**The decision: it changes, for these four courses.** The count of flags starts no review. A module gets one quality review, in the row that writes it, only if its fresh check reports 3 or more errors. A filed module is not reviewed again; an error found later is a correction in the next row, as the carry-forward rule already says. Of the filed modules whose counts the changelog gives, EG2 (3 errors) and PE5 (3 errors) meet the new trigger; CE1, CE3 (2 each), CE2 (0) and CE4 (1) do not. That is 2 of 6. At that rate, about one module in three: about 85 reviews in place of at least 254. The rule is unchanged for every other course.

`kit/next_prompt.py` prints the new rule for these four courses (`HIST_LEN`, `quality_text`); `--quality` still prints the counts.

## 5 · The exact changes this row made

- `docs/syllabus-review-HIST-1.md`: this file.
- `kit/length_check.py`: new (D3).
- `kit/AGENT-SPEC.md`: the section "Length limit of the four History courses"; a Length bullet in the Egypt, Persia, Norse and Celts sections; the general Length bullet names the exception.
- `kit/WRITER-BRIEF.md`: the Length line names the exception.
- `docs/method.md` §4, Length rule: one sentence on the exception.
- `docs/egypt-prompts.md`, `docs/persia-prompts.md`, `docs/norse-prompts.md`, `docs/celts-prompts.md`: writer rule 16 (in §1 and in the template), checker pass 8 (in §2 and in the template), step 3b "The length gate" in the template.
- `kit/next_prompt.py`: `HIST_LEN` and the quality rule of D10; four `HOLDS` entries (D12).
- `kit/thin.py`: the writer's packet of these four courses gets `length_check.py` and, when it exists, `reference.md`.
- `courses/egypt/briefs.md`, `courses/persia/briefs.md`, `courses/norse/briefs.md`, `courses/celts/briefs.md`: the preamble's length sentence; ten `Weight:` lines (none in Persia).
- The four `notes/syllabus-flags.md`: two new flags each (the review; the limit); the length flags set to carried (Egypt F30, F57; Persia F53, F74, F91; Celts F42, F71). Norse had no length flag.
- `docs/BACKLOG.md`: rows C-EG-LEN, C-PE-LEN, C-NS-LEN and C-CE-LEN, each before its course's next writing bundle, each with its prompt; proposed row P-HIST-KEY; one "Next up".
- `docs/CHANGELOG.md`, `kit/CHANGELOG.md`, `docs/archive/2026-12-17-S-HIST1-*`: the record.

Not changed: any filed module; Greece, Rome and every other course; `kit/check.py`; `docs/public-courses.md` (rule 13 stands there for the public courses); the syllabus documents (no count changed).

## 6 · Projected words

Before: the mean whole file of each course's filed modules, times its module count. After: the same modules after their cut lists. "Reading page" is the reading words with the Self-test and Carry forward.

{T5}

Greece has 325,000 words and Rome 354,000, whole files. What stays above them after the cut: the Sources list and the unsure list (about 1,400 words a module, which Greek modules keep in separate bibliography files), the figure blocks (about 500), and the limit of 5,000 against a Greek mean of 3,587. Without Sources and the unsure list, Egypt after the cut is about 516,000 words.

Under the proposal of 6,000 words of body the whole file would be about 9,050 words (6,000, and Egypt's present means for the figure blocks, the Self-test, Carry forward, Sources and the unsure list): Egypt about 706,000.

## 7 · For the owner's veto

He vetoes; he does not confirm. Each line changes a brief, a module count or a rule of his.

1. **D1, D4: the length rule of 27 Oct 2026 ("a guide, not a limit; never cut substance to meet a number") no longer holds for Egypt, Persia, Norse and Celts.** The limit is 5,000 reading words. A veto of the number alone: say the number; `LIMIT` in `kit/length_check.py` and the texts change in one row.
2. **D1: 5,000 in place of the proposed 6,000 of body.** To come nearer to Greece, 4,500 is possible only with brief items cut in most briefs.
3. **D8: the preamble of each of the four courses changed** (one sentence).
4. **D8: ten briefs changed** by a `Weight:` line: EG49, EG51, EG56, DD-EG19, NS43, NS53, CE43, CE47, DD-CE7, DD-CE11.
5. **D9: no module count changed.** 78, 65, 67, 61.
6. **D10: the quality-review rule of 17 Nov 2026 no longer counts flags in these four courses.** One review, only after a fresh check with 3 or more errors.
7. **D5: the gazetteers, king lists, anchor tables and name tables leave modules 1 to 3 for a reference page.** Their briefs name those tables as the module's deliverable; the deliverable is still built in full, on the reference page, with the 12 rows to know kept in the module.
8. **D7: the 17 filed modules are cut** by rows C-EG-LEN, C-PE-LEN, C-NS-LEN and C-CE-LEN. The lists are in 3.4.
9. **D11: proposed row P-HIST-KEY**, not queued: one order and one threshold for the seven grades across the four courses.

## 8 · What this review did and did not read

- **The 17 modules.** Counted in full by script (3.1). Read at the level of the paragraph: for every paragraph its first 20 words and its word count, every heading, every table's size and header, every figure's kind and caption, every dispute box's question. Eight paragraphs were read word for word as samples (EG4, CE1, PE1, PE5, NS1). Not every sentence was read. The owner's prompt asked for each module read in full; that was not done, because 167,000 words do not fit in one chat beside the briefs and the rules. The cut lists are therefore at the level of the passage. The correction rows read every sentence, and their corrections checkers confirm every change.
- **Repeats** were found from headings, paragraph openings and the modules' own pointers. A repeat inside two paragraphs that open differently may be missed; the checker's new pass 8 looks for them.
- **The briefs.** All 254 measured by script (words, items, deliverable). Read in full: EG5 to EG43, the ten widest briefs of the four courses, and the deliverable line of every brief with one: 61 briefs. The other 193 were marked by measure against the Greek and Roman prompts.
- **Read in full:** `kit/AGENT-SPEC.md` (the common part and the Egypt section), `kit/WRITER-BRIEF.md`, `docs/method.md` §4, §5 and §9, `docs/egypt-prompts.md` §1 and §2, `docs/public-courses.md` rule 13, the length and quality-review flags of the four flags files. **Read in part:** the four syllabus documents (the decisions table of Egypt's; the others by search), the other three prompts documents (they share Egypt's template), `docs/sourcing-standard.md` (not read; this review changes nothing in it and the floor stays as it is).
- **No fresh check of this review ran:** the row was set as this chat only, no agents. The numbers of sections 3 and 6 come from scripts over the filed files and can be run again.

## Appendix A · The old texts of the ten briefs

{T['T6']}
'''
open('/home/claude/learning/docs/syllabus-review-HIST-1.md','w').write(DOC)
print(len(DOC.split()),'words')
