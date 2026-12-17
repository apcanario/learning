# Syllabus review HIST-1: the length of Egypt, Persia, Norse and Celts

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

| Module | Whole file | Front matter | Body prose | Tables | Figure blocks | Dispute boxes | Self-test | Carry forward | Sources | Unsure list | Reading words (the new count) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EG1 | 9,749 | 211 | 4,657 | 876 | 741 (5) | 1,004 (12) | 692 | 112 | 967 | 489 | 6,526 |
| EG2 | 12,365 | 448 | 5,523 | 1,924 | 513 (3) | 1,188 (7) | 769 | 142 | 1,463 | 395 | 8,627 |
| EG3 | 11,135 | 608 | 4,803 | 1,625 | 806 (3) | 1,351 (11) | 740 | 124 | 688 | 390 | 7,769 |
| EG4 | 9,686 | 553 | 5,190 | 0 | 645 (4) | 1,361 (11) | 790 | 149 | 637 | 361 | 6,548 |
| PE1 | 11,070 | 641 | 5,844 | 986 | 414 (2) | 694 (8) | 559 | 88 | 1,378 | 466 | 7,513 |
| PE2 | 9,820 | 304 | 4,974 | 1,358 | 468 (3) | 471 (5) | 519 | 110 | 1,232 | 384 | 6,795 |
| PE3 | 11,201 | 300 | 3,984 | 2,515 | 810 (4) | 1,191 (11) | 713 | 150 | 1,162 | 376 | 7,680 |
| PE4 | 7,389 | 395 | 4,293 | 194 | 341 (2) | 563 (5) | 590 | 131 | 621 | 261 | 5,048 |
| PE5 | 10,355 | 517 | 5,546 | 284 | 396 (2) | 1,171 (10) | 727 | 166 | 1,176 | 372 | 6,993 |
| NS1 | 9,313 | 640 | 4,379 | 834 | 466 (2) | 677 (7) | 606 | 138 | 1,219 | 354 | 5,879 |
| NS2 | 8,911 | 433 | 3,913 | 1,264 | 675 (4) | 533 (5) | 625 | 124 | 1,015 | 329 | 5,700 |
| NS3 | 9,382 | 596 | 4,092 | 1,694 | 530 (2) | 380 (4) | 688 | 172 | 904 | 326 | 6,156 |
| NS4 | 8,937 | 513 | 4,981 | 86 | 357 (2) | 809 (6) | 747 | 153 | 984 | 307 | 5,868 |
| CE1 | 10,679 | 139 | 6,342 | 486 | 722 (3) | 589 (6) | 615 | 115 | 1,284 | 387 | 7,404 |
| CE2 | 9,271 | 344 | 3,678 | 2,020 | 354 (2) | 752 (4) | 576 | 126 | 1,078 | 343 | 6,439 |
| CE3 | 10,319 | 509 | 4,807 | 1,191 | 878 (3) | 681 (6) | 549 | 124 | 1,231 | 349 | 6,669 |
| CE4 | 8,176 | 548 | 4,776 | 447 | 224 (1) | 575 (4) | 655 | 152 | 495 | 304 | 5,791 |
| **Egypt, mean of 4** | 10,734 | 455 | 5,043 | 1,106 | 676 | 1,226 | 748 | 132 | 939 | 409 | 7,368 |
| **Persia, mean of 5** | 9,967 | 431 | 4,928 | 1,067 | 486 | 818 | 622 | 129 | 1,114 | 372 | 6,806 |
| **Norse, mean of 4** | 9,136 | 546 | 4,341 | 970 | 507 | 600 | 666 | 147 | 1,030 | 329 | 5,901 |
| **Celts, mean of 4** | 9,611 | 385 | 4,901 | 1,036 | 544 | 649 | 599 | 129 | 1,022 | 346 | 6,576 |

The whole-file totals are up to 32 words a file above the owner's (the script splits on a few characters that `wc` does not treat as spaces); the means agree to within 20 words.

Citations and grade tags inside the body (a script's count; the patterns are in `kit/length_check.py`'s `TAG` and in this review's working files):

| Module | Grade tags | Words in them | Citations in brackets | Words in them | Share of the body |
|---|---|---|---|---|---|
| EG1 | 126 | 246 | 138 | 475 | 11% |
| EG2 | 137 | 632 | 226 | 778 | 16% |
| EG3 | 89 | 210 | 145 | 632 | 11% |
| EG4 | 118 | 575 | 141 | 430 | 15% |
| PE1 | 115 | 294 | 148 | 520 | 11% |
| PE2 | 104 | 444 | 158 | 540 | 14% |
| PE3 | 79 | 326 | 93 | 221 | 7% |
| PE4 | 85 | 422 | 106 | 292 | 14% |
| PE5 | 135 | 552 | 189 | 452 | 14% |
| NS1 | 66 | 391 | 109 | 496 | 15% |
| NS2 | 60 | 428 | 86 | 391 | 14% |
| NS3 | 55 | 322 | 84 | 488 | 13% |
| NS4 | 74 | 561 | 58 | 267 | 14% |
| CE1 | 91 | 445 | 95 | 591 | 14% |
| CE2 | 101 | 352 | 103 | 393 | 12% |
| CE3 | 98 | 592 | 79 | 387 | 15% |
| CE4 | 73 | 430 | 103 | 581 | 17% |

### 3.2 · What each module is made of

| Module | Over the brief | Repeated from another module of its course | A record, not reading | Necessary |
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
| CE4 | Nothing by topic. The DNA section (1,739 words) is a third of the module | The inscriptions' dates (CE1, CE2) | A list of peer reviewers; a note that no reply was found on one day | The three models, their problems, what DNA adds, the matrix |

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

| Module | Reading words now | To the reference page | To the records file | Shortened in place | After | Whole file now | Whole file after (estimate) |
|---|---|---|---|---|---|---|---|
| EG1 | 6,526 | 0 | 457 | 1,098 | 4,971 | 9,749 | 8,133 |
| EG2 | 8,627 | 1,531 | 376 | 1,859 | 4,861 | 12,365 | 8,301 |
| EG3 | 7,769 | 966 | 148 | 1,665 | 4,990 | 11,135 | 7,898 |
| EG4 | 6,548 | 0 | 87 | 1,668 | 4,793 | 9,686 | 7,528 |
| PE1 | 7,513 | 505 | 1,197 | 1,105 | 4,706 | 11,070 | 7,772 |
| PE2 | 6,795 | 1,426 | 195 | 479 | 4,695 | 9,820 | 7,566 |
| PE3 | 7,680 | 2,442 | 97 | 415 | 4,726 | 11,201 | 8,097 |
| PE4 | 5,048 | 0 | 269 | 374 | 4,405 | 7,389 | 6,501 |
| PE5 | 6,993 | 0 | 35 | 1,968 | 4,990 | 10,355 | 7,985 |
| NS1 | 5,879 | 0 | 696 | 368 | 4,815 | 9,313 | 7,759 |
| NS2 | 5,700 | 1,438 | 247 | 115 | 3,900 | 8,911 | 6,828 |
| NS3 | 6,156 | 1,407 | 169 | 23 | 4,557 | 9,382 | 7,337 |
| NS4 | 5,868 | 0 | 181 | 1,165 | 4,522 | 8,937 | 7,228 |
| CE1 | 7,404 | 0 | 960 | 1,782 | 4,662 | 10,679 | 7,937 |
| CE2 | 6,439 | 1,804 | 86 | 392 | 4,157 | 9,271 | 6,795 |
| CE3 | 6,669 | 1,354 | 254 | 519 | 4,542 | 10,319 | 7,833 |
| CE4 | 5,791 | 0 | 96 | 938 | 4,757 | 8,176 | 6,744 |

"Whole file after" is an estimate: the whole file now, less the reading words saved, less the front-matter intro above 150 words. Sources and the unsure list are not cut by these lists.

#### EG1 · 6,526 reading words now, 4,971 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 21 to 23 | The Palermo Stone | kept, shortened | 232 | 160 | 72 |
| 27 | The complaint about the modern edition of the annals (a note on a source) | records file | 44 | 0 | 44 |
| 40 | The cultic lists | kept, shortened | 140 | 90 | 50 |
| 44 | The Turin list | kept, shortened | 179 | 120 | 59 |
| 66 | Private self-presentations | kept, shortened | 205 | 140 | 65 |
| 74 | Why the towns are lost: EG2 lines 80 to 103 carry it; keep the pointer | kept, shortened | 125 | 30 | 95 |
| 96 | The gods and spirits before the kings | kept, shortened | 149 | 90 | 59 |
| 114 | Herodotus: EG31 treats book 2 in full | kept, shortened | 224 | 120 | 104 |
| 126 to 128 | Strabo and Plutarch | kept, shortened | 303 | 200 | 103 |
| 158 | The French expedition | kept, shortened | 140 | 100 | 40 |
| 160 | Dispute box on the publication years of the Description (two records differ; no argument rests on it) | records file | 61 | 0 | 61 |
| 162 to 164 | Collecting and the British occupation: the brief asks for an outline | kept, shortened | 198 | 100 | 98 |
| 174 | The radiocarbon programme: EG3 lines 120 to 124 carry it | kept, shortened | 158 | 50 | 108 |
| 181 | Dispute box Huni to Radjedef and its figure (lines 183 to 188): repeated in EG3 line 134 | records file | 82 | 0 | 82 |
| 190 to 196 | "Where the open, reliable material is": a record of where sources were read | records file | 224 | 0 | 224 |
| 211 to 212 | The Budge and press-announcement traps | kept, shortened | 181 | 100 | 81 |
| 216 | How to use the key | kept, shortened | 144 | 60 | 84 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 80 |
| all other | 4 grade tags over four words, each cut to four | records file | | | 11 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 35 |
| | **Total saved** | | | | **1,555** |

#### EG2 · 8,627 reading words now, 4,861 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 55 | The note on how the months column was inferred | records file | 30 | 0 | 30 |
| 63 to 65 | The nilometers | kept, shortened | 241 | 150 | 91 |
| 82 to 103 | The floodplain and the lost towns: not in the brief; EG1 points here, so the argument stays, shortened | kept, shortened | 812 | 350 | 462 |
| 109 to 117 | The phase table of the humid period: the timeline figure after it shows the same five phases | records file | 122 | 0 | 122 |
| 144 | The Fayum: the Ptolemaic reclamation and Strabo's details (the cut flag F30 lists) | kept, shortened | 284 | 150 | 134 |
| 150 | The oases | kept, shortened | 270 | 150 | 120 |
| 166 to 175 | The stone table (the cut flag F30 lists); the prose before it names the stones | records file | 169 | 0 | 169 |
| 181 to 183 | Gold, copper and gems | kept, shortened | 306 | 200 | 106 |
| 189 | Tin: what the one opened source does not say | kept, shortened | 142 | 50 | 92 |
| 193 | The roads | kept, shortened | 230 | 140 | 90 |
| 199 to 201 | Nubia and Kush: EG14 and EG28 treat them | kept, shortened | 313 | 200 | 113 |
| 209 | The Levant | kept, shortened | 193 | 130 | 63 |
| 217 to 271 | The gazetteer (49 rows): the module keeps a pointer and a table of the 12 sites to place | reference page | 1,841 | 310 | 1,531 |
| all other | 6 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 588 |
| all other | 18 grade tags over four words, each cut to four | records file | | | 55 |
| | **Total saved** | | | | **3,766** |

#### EG3 · 7,769 reading words now, 4,990 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 17 | The dynasties as Manetho's scheme: EG1 carries it | kept, shortened | 117 | 50 | 67 |
| 35 | The five points on the spine table | kept, shortened | 188 | 100 | 88 |
| 37 | Where the table ends | kept, shortened | 100 | 40 | 60 |
| 39 | Dispute box on how Philae ended: not in the brief; EG35 treats it | records file | 79 | 0 | 79 |
| 48 | The biennial count | kept, shortened | 112 | 60 | 52 |
| 51 | The king lists: EG1 carries them | kept, shortened | 133 | 80 | 53 |
| 59 | The civil year | kept, shortened | 155 | 100 | 55 |
| 63 to 65 | The Sothic cycle and Censorinus | kept, shortened | 382 | 240 | 142 |
| 90 | The Ebers calendar | kept, shortened | 150 | 100 | 50 |
| 100 | The two reigns that carry the New Kingdom | kept, shortened | 173 | 120 | 53 |
| 106 to 108 | The Babylonian and Hittite links | kept, shortened | 221 | 150 | 71 |
| 126 | The early state programme | kept, shortened | 231 | 150 | 81 |
| 132 | The Old and Middle Kingdom programme | kept, shortened | 191 | 130 | 61 |
| 136 | The claim under examination | kept, shortened | 132 | 80 | 52 |
| 140 | High and low | kept, shortened | 97 | 60 | 37 |
| 174 | What a co-regency is | kept, shortened | 131 | 80 | 51 |
| 178 to 180 | The three co-regencies | kept, shortened | 177 | 100 | 77 |
| 188 to 190 | The first fixed year | kept, shortened | 271 | 180 | 91 |
| 202 | Why the UEE | kept, shortened | 197 | 90 | 107 |
| 204 | The note on EG1 and EG2 written before the convention | records file | 36 | 0 | 36 |
| 206 to 244 | The anchor-date table (31 rows) and its timeline: the module keeps the ten dates to memorise | reference page | 1,166 | 200 | 966 |
| all other | 7 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 417 |
| all other | 4 grade tags over four words, each cut to four | records file | | | 18 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 15 |
| | **Total saved** | | | | **2,779** |

#### EG4 · 6,548 reading words now, 4,793 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note on grades and the UEE table | kept, shortened | 128 | 30 | 98 |
| 17 | The Fayum | kept, shortened | 239 | 160 | 79 |
| 21 | Merimde: the seasons two reports give differently go to the records | kept, shortened | 323 | 180 | 143 |
| 57 | Why her years do not match the UEE table | kept, shortened | 197 | 100 | 97 |
| 96 to 98 | HK6 | kept, shortened | 433 | 280 | 153 |
| 104 to 106 | Tomb 100 | kept, shortened | 274 | 180 | 94 |
| 112 to 114 | HK29A | kept, shortened | 319 | 200 | 119 |
| 118 to 120 | The breweries | kept, shortened | 286 | 180 | 106 |
| 152 | Tomb U-j | kept, shortened | 117 | 80 | 37 |
| 168 to 170 | The labels | kept, shortened | 241 | 170 | 71 |
| 186 | The claim under examination on Qustul | kept, shortened | 185 | 100 | 85 |
| 194 | Egyptians in the southern Levant | kept, shortened | 152 | 100 | 52 |
| 200 | The serekh names | kept, shortened | 163 | 110 | 53 |
| 204 | The claim under examination on a sudden civilisation | kept, shortened | 140 | 80 | 60 |
| all other | 8 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 421 |
| all other | 14 grade tags over four words, each cut to four | records file | | | 59 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 28 |
| | **Total saved** | | | | **1,755** |

#### PE1 · 7,513 reading words now, 4,706 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note | kept, shortened | 95 | 25 | 70 |
| 29 | The Fortification tablets: PE14 treats the archives | kept, shortened | 272 | 130 | 142 |
| 35 | Dispute box on when the tablets were found and lent (two records differ) | records file | 113 | 0 | 113 |
| 37 | The return of tablets, the court case and the press reports (a record of custody) | kept, shortened | 135 | 30 | 105 |
| 41 to 45 | Babylonian documents | kept, shortened | 267 | 180 | 87 |
| 49 | Aramaic documents | kept, shortened | 248 | 150 | 98 |
| 53 | Seals, reliefs and buildings | kept, shortened | 158 | 100 | 58 |
| 70 | Kerdir | kept, shortened | 131 | 80 | 51 |
| 74 | Seals, bullae and silver | kept, shortened | 127 | 80 | 47 |
| 80 to 82 | Neighbours who wrote | kept, shortened | 200 | 140 | 60 |
| 86 to 103 | The table of outside observers (12 rows): PE18's deliverable is this table; the module keeps five lines | reference page | 665 | 160 | 505 |
| 111 | Dispute box on the Median empire: PE5 line 133 is its home; keep a pointer | records file | 60 | 0 | 60 |
| 115 | Dispute box on the date of Justin's epitome | records file | 139 | 0 | 139 |
| 119 | The Bible | kept, shortened | 106 | 60 | 46 |
| 129 | The Avesta: PE36 treats it | kept, shortened | 279 | 160 | 119 |
| 167 | The Achaemenid History Workshops | kept, shortened | 130 | 70 | 60 |
| 173 to 179 | "Where the open, reliable material is": a record | records file | 350 | 0 | 350 |
| 185 to 191 | The seven grades as a list: the grade key table at lines 214 to 222 states each grade again with its test and example | records file | 498 | 0 | 498 |
| 193 | The three rules of the key | kept, shortened | 174 | 80 | 94 |
| 202 | The Cyrus Cylinder trap: PE8 treats it | kept, shortened | 138 | 70 | 68 |
| all other | 9 grade tags over four words, each cut to four | records file | | | 37 |
| | **Total saved** | | | | **2,807** |

#### PE2 · 6,795 reading words now, 4,695 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note | kept, shortened | 83 | 25 | 58 |
| 63 | The luminescence method | kept, shortened | 154 | 90 | 64 |
| 108 to 109 | Avestan and Median | kept, shortened | 247 | 160 | 87 |
| 132 | Iran and Eranshahr | kept, shortened | 246 | 160 | 86 |
| 154 | The claim under examination | kept, shortened | 195 | 110 | 85 |
| 157 to 167 | The rules for writing names: a convention; the module keeps a summary | reference page | 328 | 80 | 248 |
| 169 to 196 | The gazetteer (20 rows): the module keeps a table of the 12 places to place | reference page | 1,084 | 260 | 824 |
| 198 to 218 | The table of name forms (15 rows) | reference page | 384 | 30 | 354 |
| all other | 2 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 99 |
| all other | 23 grade tags over four words, each cut to four | records file | | | 195 |
| | **Total saved** | | | | **2,100** |

#### PE3 · 7,680 reading words now, 4,726 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note | kept, shortened | 61 | 25 | 36 |
| 52 to 72 | The Achaemenid king list (13 rows) and the two notes on it | reference page | 618 | 60 | 558 |
| 82 | The claim under examination on Xerxes | kept, shortened | 138 | 80 | 58 |
| 106 to 119 | The list of Alexander and the Seleucids (8 rows) and its note | reference page | 271 | 40 | 231 |
| 131 to 152 | The Arsacid king list (16 rows) and its note | reference page | 440 | 50 | 390 |
| 178 to 209 | The Sasanian king list (26 rows) and its note | reference page | 538 | 50 | 488 |
| 211 | Malalas on Kavad | kept, shortened | 120 | 60 | 60 |
| 247 to 286 | The anchor-date table (32 rows) and its timeline: the module keeps the ten dates to memorise | reference page | 975 | 200 | 775 |
| all other | 7 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 261 |
| all other | 20 grade tags over four words, each cut to four | records file | | | 97 |
| | **Total saved** | | | | **2,954** |

#### PE4 · 5,048 reading words now, 4,405 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note | kept, shortened | 85 | 25 | 60 |
| 56 | The reception of the decipherment as read on one day (a record of a search) | kept, shortened | 212 | 90 | 122 |
| 86 | The World Heritage listing | records file | 84 | 0 | 84 |
| 99 | The sources of the table, written as a paragraph | kept, shortened | 108 | 30 | 78 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 114 |
| all other | 34 grade tags over four words, each cut to four | records file | | | 185 |
| | **Total saved** | | | | **643** |

#### PE5 · 6,993 reading words now, 4,990 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 15 | The opening note | kept, shortened | 95 | 25 | 70 |
| 19 | What the linguists infer | kept, shortened | 147 | 100 | 47 |
| 25 to 27 | What archaeology can show | kept, shortened | 256 | 170 | 86 |
| 33 to 35 | Ancient DNA | kept, shortened | 316 | 200 | 116 |
| 37 | The claim under examination | kept, shortened | 111 | 70 | 41 |
| 43 to 45 | The first mentions of the Medes and of Parsua | kept, shortened | 265 | 200 | 65 |
| 47 | Parsua and the Persians: PE2 carries it | kept, shortened | 133 | 80 | 53 |
| 57 | Provinces and horses | kept, shortened | 193 | 120 | 73 |
| 61 to 63 | Esarhaddon and Kashtaritu | kept, shortened | 297 | 180 | 117 |
| 67 to 69 | The succession treaty | kept, shortened | 332 | 200 | 132 |
| 81 to 83 | The chronicle year by year | kept, shortened | 292 | 180 | 112 |
| 85 | Umman-manda | kept, shortened | 129 | 80 | 49 |
| 95 | Herodotus's story retold | kept, shortened | 270 | 150 | 120 |
| 111 | The names | kept, shortened | 107 | 70 | 37 |
| 119 | Where the story came from | kept, shortened | 201 | 120 | 81 |
| 125 | The dates of Cyaxares and Astyages: PE3 carries them | kept, shortened | 91 | 50 | 41 |
| 131 | The 2003 volume that was not opened (a record of what was read) | kept, shortened | 230 | 90 | 140 |
| 147 | Ecbatana | kept, shortened | 255 | 150 | 105 |
| 151 | Tepe Nush-i Jan | kept, shortened | 250 | 150 | 100 |
| 155 | Godin Tepe | kept, shortened | 202 | 130 | 72 |
| all other | 9 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 311 |
| all other | 9 grade tags over four words, each cut to four | records file | | | 35 |
| | **Total saved** | | | | **2,003** |

#### NS1 · 5,879 reading words now, 4,815 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 17 | The size of the gap | kept, shortened | 121 | 80 | 41 |
| 67 | The Frankish annals | kept, shortened | 229 | 150 | 79 |
| 121 | The archaeological turn that no opened source narrates | kept, shortened | 110 | 50 | 60 |
| 135 to 137 | "Where the open, reliable material is": a record | records file | 132 | 0 | 132 |
| 145 to 151 | The seven grades as a list: the grade key table at lines 173 to 181 states each again with its test and example | records file | 357 | 0 | 357 |
| 159 | The horned helmet: NS4 and NS53 treat it | kept, shortened | 148 | 90 | 58 |
| 189 | The lead-in to the second timeline | records file | 19 | 0 | 19 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 130 |
| all other | 26 grade tags over four words, each cut to four | records file | | | 188 |
| | **Total saved** | | | | **1,064** |

#### NS2 · 5,700 reading words now, 3,900 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 105 to 114 | The eight rules for names: a convention; the module keeps a summary | reference page | 345 | 80 | 265 |
| 120 to 161 | The gazetteer (28 rows) and its timeline: the module keeps a table of the 12 places to place | reference page | 1,048 | 250 | 798 |
| 163 to 193 | The table of name forms (25 rows) | reference page | 400 | 25 | 375 |
| all other | 2 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 115 |
| all other | 36 grade tags over four words, each cut to four | records file | | | 247 |
| | **Total saved** | | | | **1,800** |

#### NS3 · 6,156 reading words now, 4,557 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 105 to 148 | The king lists of Denmark, Norway and Sweden (20 rows) and their notes; the Stiklestad dispute box stays | reference page | 867 | 240 | 627 |
| 171 to 216 | The anchor-date table (38 rows) and its timeline: the module keeps the ten dates to memorise | reference page | 980 | 200 | 780 |
| all other | 2 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 23 |
| all other | 27 grade tags over four words, each cut to four | records file | | | 169 |
| | **Total saved** | | | | **1,599** |

#### NS4 · 5,868 reading words now, 4,522 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 17 | The periods | kept, shortened | 184 | 120 | 64 |
| 50 | No text names a Bronze Age god | kept, shortened | 161 | 100 | 61 |
| 54 | The claim under examination | kept, shortened | 189 | 100 | 89 |
| 82 | The Hjortspring weapons | kept, shortened | 177 | 110 | 67 |
| 86 to 88 | Illerup | kept, shortened | 285 | 190 | 95 |
| 94 to 96 | Nydam | kept, shortened | 373 | 230 | 143 |
| 108 | Hoby | kept, shortened | 201 | 130 | 71 |
| 110 to 112 | Gudme | kept, shortened | 316 | 200 | 116 |
| 122 | Tacitus as a witness | kept, shortened | 155 | 100 | 55 |
| 136 | Nerthus: three temptations | kept, shortened | 236 | 150 | 86 |
| 140 | The gods under Roman names | kept, shortened | 138 | 90 | 48 |
| all other | 5 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 270 |
| all other | 24 grade tags over four words, each cut to four | records file | | | 152 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 29 |
| | **Total saved** | | | | **1,346** |

#### CE1 · 7,404 reading words now, 4,662 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 38 | The Melsonby announcement | kept, shortened | 140 | 70 | 70 |
| 44 to 47 | The four bodies of inscriptions | kept, shortened | 704 | 420 | 284 |
| 59 to 61 | The laboratory | kept, shortened | 294 | 200 | 94 |
| 67 to 79 | The thirteen writers: CE10's deliverable is the table of the writers; here each keeps his date and his side | kept, shortened | 1,178 | 700 | 478 |
| 91 | The manuscripts and their scribes: CE27 treats them; the guides to saying with no source go to the records | kept, shortened | 342 | 170 | 172 |
| 93 | Welsh manuscripts | kept, shortened | 126 | 80 | 46 |
| 97 | The two dates of a text: CE3 carries it | kept, shortened | 166 | 100 | 66 |
| 101 to 103 | Annals, laws and saints' lives | kept, shortened | 250 | 170 | 80 |
| 150 to 154 | From the humanists to the philologists | kept, shortened | 267 | 180 | 87 |
| 162 to 164 | Two dispute boxes (the word Celt; where the languages arose): CE2 line 119 and CE4 are their homes | kept, shortened | 209 | 40 | 169 |
| 166 to 180 | "Where the open, reliable material is": a record | records file | 227 | 0 | 227 |
| 188 to 194 | The seven grades as a list: the grade key table at lines 285 to 293 states each again with its test and example | records file | 636 | 0 | 636 |
| 196 | The note on objects and practice | kept, shortened | 112 | 60 | 52 |
| 252 to 257 | The six traps | kept, shortened | 435 | 300 | 135 |
| 259 | The lead-in to the matrix | records file | 22 | 0 | 22 |
| all other | 3 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 49 |
| all other | 6 grade tags over four words, each cut to four | records file | | | 48 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 27 |
| | **Total saved** | | | | **2,742** |

#### CE2 · 6,439 reading words now, 4,157 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 175 to 204 | The gazetteer (22 rows): the module keeps a table of the 12 places to place | reference page | 886 | 250 | 636 |
| 206 to 222 | The table of the languages (13 rows): the timeline figure shows the same order | reference page | 429 | 20 | 409 |
| 224 to 269 | The table of name forms (40 rows) and its note | reference page | 789 | 30 | 759 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 392 |
| all other | 16 grade tags over four words, each cut to four | records file | | | 77 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 9 |
| | **Total saved** | | | | **2,282** |

#### CE3 · 6,669 reading words now, 4,542 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 23 to 26 | The phase dates as a list: the figure after them shows the same | kept, shortened | 286 | 150 | 136 |
| 32 | The British and Irish schemes | kept, shortened | 247 | 150 | 97 |
| 163 | Radiocarbon and the Hallstatt plateau: CE1 line 59 carries it | kept, shortened | 236 | 120 | 116 |
| 169 to 182 | The twelve rules of the convention: copied to the reference page; the module keeps them shortened | reference page | 609 | 300 | 309 |
| 184 to 224 | The anchor-date table (33 rows) and its timeline: the module keeps the ten dates to memorise | reference page | 1,245 | 200 | 1,045 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 170 |
| all other | 33 grade tags over four words, each cut to four | records file | | | 245 |
| all other | Sentences that only introduce a figure | cut (records file) | | | 9 |
| | **Total saved** | | | | **2,127** |

#### CE4 · 5,791 reading words now, 4,757 after the list

| Lines | Passage | Destination | Words now | Words kept | Words saved |
|---|---|---|---|---|---|
| 31 | What the old model rested on | kept, shortened | 205 | 130 | 75 |
| 41 | Iberia | kept, shortened | 181 | 120 | 61 |
| 53 | Cunliffe's move west | kept, shortened | 197 | 120 | 77 |
| 57 | Tartessian | kept, shortened | 176 | 110 | 66 |
| 61 | Koch in 2025 | kept, shortened | 156 | 100 | 56 |
| 96 to 98 | Bell Beaker ancestry and the warning from Iberia | kept, shortened | 283 | 190 | 93 |
| 102 to 106 | Patterson and others 2022: the list of peer reviewers goes to the records | kept, shortened | 374 | 250 | 124 |
| 112 to 118 | McColl and others 2026: the note on reception goes to the records | kept, shortened | 551 | 380 | 171 |
| all other | 4 dispute boxes over 90 words, each cut to 90 | kept, shortened | | | 215 |
| all other | 11 grade tags over four words, each cut to four | records file | | | 96 |
| | **Total saved** | | | | **1,034** |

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

| Course | Unwritten briefs | Mean words | Mean items | Largest (words) | Largest (items) | Fits | Fits, its table to the reference page | Too wide: Weight line added | Split | Modules after |
|---|---|---|---|---|---|---|---|---|---|---|
| Egypt | 74 | 161 | 9.3 | 225 | 15 | 65 | 5 | 4 | 0 | 78 |
| Persia | 60 | 124 | 7.8 | 169 | 12 | 58 | 2 | 0 | 0 | 65 |
| Norse | 63 | 135 | 8.1 | 180 | 18 | 60 | 1 | 2 | 0 | 67 |
| Celts | 57 | 140 | 8.3 | 216 | 18 | 48 | 5 | 4 | 0 | 61 |

- **Egypt.** Too wide, Weight line added: EG49, EG51, EG56, DD-EG19. Fits, with its deliverable table on the reference page if it passes 600 words: EG38, EG53, DD-EG1, DD-EG9, DD-EG18. Fits: the other 65 (EG5 to DD-EG21, less those named).
- **Persia.** Too wide, Weight line added: none. Fits, with its deliverable table on the reference page if it passes 600 words: PE38, PE51. Fits: the other 58 (PE6 to DD-PE12, less those named).
- **Norse.** Too wide, Weight line added: NS43, NS53. Fits, with its deliverable table on the reference page if it passes 600 words: NS54. Fits: the other 60 (NS5 to DD-NS12, less those named).
- **Celts.** Too wide, Weight line added: CE43, CE47, DD-CE7, DD-CE11. Fits, with its deliverable table on the reference page if it passes 600 words: CE14, CE15, CE31, CE45, CE48. Fits: the other 48 (CE5 to DD-CE12, less those named).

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

| Course | Modules | Whole-file words a module now (mean of the filed) | Course at that rate | Whole-file words a module after | Course after | Reading page a module now | after | Change |
|---|---|---|---|---|---|---|---|---|
| Egypt | 78 | 10,734 | 837,000 | 7,965 | 621,000 | 8,247 | 5,783 | -26% |
| Persia | 65 | 9,967 | 648,000 | 7,584 | 493,000 | 7,556 | 5,455 | -24% |
| Norse | 67 | 9,136 | 612,000 | 7,288 | 488,000 | 6,714 | 5,262 | -20% |
| Celts | 61 | 9,611 | 586,000 | 7,327 | 447,000 | 7,304 | 5,258 | -24% |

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

**EG49** (old text, as filed before this row):

> Module EG49, Personal religion and magic. Cover: heka as a force and a god, and why "magic" against "religion" is the wrong cut for Egypt, from the standard study, opened; who practised it: the lector priest, the "scorpion charmer", the wise woman; spells for birth, snakebite and fever; the Horus cippi and healing statues, with the water poured over them; amulets by type and use; Bes and Taweret in the house; execration and the breaking of red pots; letters to gods and oracle questions; the dream books; the votive stelae of Deir el-Medina with their confessions of guilt and the "personal piety" thesis, with the argument over whether the piety was new or newly visible; Meretseger and the Peak; ear stelae and "the god who hears"; the oracular amuletic decrees; curses on tombs as they actually read; medicine between prescription and spell (the Ebers and Edwin Smith papyri), as a pointer (EG52). Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, heka and why magic against religion is the wrong cut; healing in practice (the spells, the Horus cippi and healing statues, the amulets); the votive stelae and the personal-piety thesis with its dispute. One paragraph each: who practised it; Bes and Taweret; execration; letters to gods, oracle questions and the oracular amuletic decrees together; the dream books; Meretseger with the ear stelae; curses on tombs. Medicine is a pointer to EG52.

**EG51** (old text, as filed before this row):

> Module EG51, Grain, beer and the economy. Cover: basin irrigation and the farming year; the crops (emmer, barley, flax) and the animals; bread and beer as food and as wages, with the baking and brewing evidence from excavation and experiment; land: crown, temple and private holdings, and the Wilbour Papyrus as the one great survey; assessing and collecting the harvest tax; storage and the granary as the state's reserve; famine texts and how far to believe them; exchange without coin: the deben, the khar, and prices from the Deir el-Medina ostraca in the standard study; the argument between a redistributive economy run by the state and one with real markets, each from an opened source; riverbank markets in tomb scenes; trade abroad by expedition; the first coins under the Persians and the last native kings; what a workman, a scribe and a priest took home, only as far as a figure can be sourced. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, bread and beer as food and as wages; land, the Wilbour Papyrus and the harvest tax; exchange without coin, with the prices of Deir el-Medina; the argument between redistribution and markets. One paragraph each: basin irrigation and the farming year with the crops and animals; storage; famine texts; riverbank markets with trade abroad; the first coins; what a workman, a scribe and a priest took home.

**EG56** (old text, as filed before this row):

> Module EG56, Reception: how Egypt reached you. Search before writing. Cover: Egypt in Greek and Roman eyes (point back; Greek module 9.3 and Rome module 10.4) and the idea of Egyptian wisdom; Egypt in the Bible and in Jewish, Christian and Islamic tradition, in outline; medieval Arabic writers on the monuments; the Renaissance: the Hermetica, obelisks re-erected in Rome, Kircher; the French expedition and the Description de l'Égypte; decipherment and the first scientific expeditions; collecting, consuls and the antiquities trade, and the laws that ended partage; Egyptomania in waves (1800s, 1922, later) in building, film and design; Freud's Moses; the argument over Egypt, Africa and Greece: Diop, Bernal's Black Athena and the replies to it, and what the evidence of population history can and cannot say, each from an opened source and none caricatured; pseudo-archaeology as a genre and why it fastens on Egypt (pointer to DD-EG7); restitution: the Rosetta Stone, the Nefertiti bust, the Dendera zodiac, with the present state of each claim checked and dated; Egyptian Egyptology. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, the French expedition, decipherment and collecting, with the laws that ended partage; the argument over Egypt, Africa and Greece; restitution, with the present state of each claim dated. One paragraph each: Greek and Roman eyes (a pointer back); the Bible and the three traditions; medieval Arabic writers; the Renaissance; Egyptomania; Freud's Moses; pseudo-archaeology (a pointer to DD-EG7); Egyptian Egyptology.

**DD-EG19** (old text, as filed before this row):

> Module DD-EG19, The books of the netherworld. Cover: the royal compositions of the New Kingdom tombs, which are not the Book of the Dead: the Amduat ("what is in the netherworld"): the twelve hours, hour by hour, in the tombs of Thutmose III and Amenhotep II, with the short version; the Book of Gates, with its judgement hall and its "four races of mankind"; the Book of Caverns; the Book of the Earth; the Litany of Re and the seventy-five forms; the Books of the Sky: Nut, the Day and the Night; the Book of the Heavenly Cow (pointer to EG40); the enigmatic compositions on the shrines of Tutankhamun and in later tombs; where each stands in which tomb (KV34, KV35, KV17, KV9, KV62) and the Osireion; the theology: the sun as a ba that visits its corpse, Osiris, each night; punishment of the damned and its imagery; time and the hours; how the royal books passed to priests and private coffins after the New Kingdom. From the standard survey and the recent complete translation, each opened. Deliverable: an hour-by-hour table of the Amduat (hour, place, event, key figures); then the Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, the Amduat hour by hour; the Book of Gates; the theology (the sun as a ba that visits its corpse, the punishment of the damned). One paragraph each: the Book of Caverns; the Book of the Earth; the Litany of Re; the Books of the Sky; the enigmatic compositions; where each stands in which tomb; how the books passed to priests and private coffins. The Heavenly Cow is a pointer to EG40. The hour-by-hour table goes to the reference page; the module keeps the hours it discusses.

**NS43** (old text, as filed before this row):

> Module NS43, The other gods and goddesses: a field guide. Cover: each in the same form (name, what the sources say, which sources, evidence of cult, what is uncertain): Tyr and the wolf's bond, with the place names and the weekday; Heimdall, his nine mothers, the horn, Rígsþula, and how little is understood; Baldr in brief (pointer to NS45); Frigg and Fulla; Idun; Sif; Bragi; Ull, with many place names and almost no myth; Forseti; Vidar and Vali; Hoenir and Lodur; Mimir; Aegir and Ran; Skadi; Gefjon and the plough (Bragi's stanza); Sol and Mani; the goddesses Snorri lists who are only names; what the imbalance between names in the ground and stories on the page tells us. Deliverable: the field guide as a table; then the Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: the field guide table carries every god and goddess in the same five fields, at most 60 words a row, and goes to the reference page if it passes 600 words. In prose and in full: Tyr; Heimdall; Ull, as the case of many place names and almost no myth; what the imbalance between names in the ground and stories on the page shows. No other god gets prose beyond its row. Baldr is a pointer to NS45.

**NS53** (old text, as filed before this row):

> Module NS53, Reception: how the Vikings reached you. Cover: the recovery of the texts in the seventeenth century and the word 'Edda'; the Gothicists; the eighteenth-century taste for the northern sublime (Mallet, Percy, Gray); national romanticism in Scandinavia and the Viking as ancestor; the English Victorians and the invention of the word 'Viking' as an ethnic label; Wagner's Ring: what it takes from the Norse and not the German sources, and the costume designs of 1876 as the source of the horned helmet; the German völkisch movement and the Nazi use of runes and Norse symbols, stated from the scholarship; scholarship after 1945; modern Heathen religions (Ásatrú recognised in Iceland in 1973), their variety, and the fight inside them against racist use; white-supremacist use of symbols today as the monitoring literature records it; Tolkien's debts; comics, film, television drama and games as a new mythology with its own rules; tourism and re-enactment; the reader's own picture tested against the course. Evidence and named positions only; current facts dated. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, the recovery of the texts and national romanticism; Wagner's Ring and the horned helmet; the völkisch movement and the Nazi use of runes and symbols; modern Heathen religions and the fight inside them against racist use, with current facts dated. One paragraph each: the Gothicists; the northern sublime; the English Victorians and the word 'Viking'; scholarship after 1945; white-supremacist use today; Tolkien; comics, film, television and games; tourism and re-enactment. The reader's own picture, tested against the course, closes the module in one paragraph.

**CE43** (old text, as filed before this row):

> Module CE43, Are there Welsh gods? The children of Dôn and of Llŷr. Cover: the equations set out one by one with their strength: Lleu and Irish Lug and Gaulish Lugus; Nudd or Lludd and Nuadu and Nodens; Gofannon and Goibniu; Mabon son of Modron and Maponos son of Matrona, attested on Hadrian's Wall and at Chamalières; Manawydan son of Llŷr and Manannán mac Lir; Brân; Dôn and the Irish Danu (a name that may itself be a ghost); Rhiannon as *Rigantona, 'great queen', and the link to Epona through horses, proposed by Gruffydd and questioned since; Gwyn ap Nudd and Annwfn; the method: a shared name proves a shared inheritance of the name, not of the story; the reconstructions of W. J. Gruffydd and their fall from favour; Hutton's and others' case that the Four Branches hold little recoverable paganism; what remains reasonable to say, graded. Deliverable: a table of the proposed equations (Welsh figure, Irish, Gaulish or British, basis, how strong); then the Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: the table of the proposed equations carries every equation, one row each, with its basis and its strength. In prose and in full: Lleu, Lug and Lugus; Mabon and Maponos; Rhiannon and Epona; the method (a shared name proves a shared name, not a shared story); Gruffydd's reconstructions against Hutton's case. Dôn and Danu get one paragraph, on the ghost name. No other equation gets prose beyond its row.

**CE47** (old text, as filed before this row):

> Module CE47, Reception: how the Celts were made. Cover: the eighteenth-century birth of the modern Celt: Pezron and Lhuyd; the druid revival: Aubrey and Stukeley giving Stonehenge to the druids (it is some two thousand years older), the first druid orders; Iolo Morganwg: the Gorsedd of Bards (1792), his forged triads and rituals, and their place in the real Welsh Eisteddfod today; Macpherson's Ossian and the European craze; Renan's and Arnold's dreamy, feminine Celt as a mirror of the practical Saxon; Vercingetorix and 'our ancestors the Gauls' in France; the Celtic Revival: Yeats, Lady Gregory, the Gaelic League; Cú Chulainn in the General Post Office and on loyalist murals; pan-Celticism and the six or more 'Celtic nations', with Galicia's and Asturias's claim; 'Celtic Christianity' as a modern spiritual product (Meek's critique); modern Druidry and Celtic Reconstructionist paganism as living religions with their own history; knotwork, tattoos, music, the 'Celtic' label in commerce; ancestry tests and what 'Celtic DNA' cannot mean; the scholarly quarrel over the word itself. Evidence and named positions only; current facts dated. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, the druid revival and Iolo Morganwg; Macpherson's Ossian; Renan's and Arnold's Celt; the Celtic Revival, with Cú Chulainn in the General Post Office and on loyalist murals. One paragraph each: Pezron and Lhuyd (a pointer to CE2); Vercingetorix in France; pan-Celticism; 'Celtic Christianity'; modern Druidry and Reconstructionist paganism (a pointer to DD-CE11); the label in commerce; ancestry tests; the quarrel over the word (a pointer to CE2).

**DD-CE7** (old text, as filed before this row):

> Module DD-CE7, Every ancient passage, in order. Cover: this module goes past CE14: the complete list of Greek and Latin passages that name druids, some thirty, in order of date, each read in an opened edition or translation: the lost earliest references reported by Diogenes Laertius; Posidonius's material; Caesar; Cicero; Strabo; Diodorus; Pomponius Mela on teaching in caves and groves; Lucan and his commentators; Pliny (four passages); Tacitus (two); Suetonius; Dio Chrysostom; the Alexandrian writers who compare druids to Pythagoreans, Brahmins and Magi; Ammianus from Timagenes; Ausonius's professors of druid descent; the Historia Augusta; a family tree of who copied whom; what is left when the copies are taken away: very little, and what. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: the passages are a list, one entry each in the same form (author and date, reference, what it says, where the author got it), at most 80 words an entry; as a table of more than 600 words it goes to the reference page. In prose and in full: Posidonius's material and who preserves it; Caesar; Pliny; Tacitus; the family tree of who copied whom; what is left when the copies are taken away.

**DD-CE11** (old text, as filed before this row):

> Module DD-CE11, The druids since 1500. Cover: the recovery of the classical texts in the Renaissance and national uses of them in France, Germany, Scotland and England; Aubrey, Toland, Stukeley and the stone circles; the patriot druid and the bloodthirsty druid of the eighteenth century; the Ancient Order of Druids (1781) as a friendly society; Iolo Morganwg's Gorsedd and its doctrines; the Welsh Gorsedd today; William Price and cremation; the twentieth-century orders, Stonehenge and the solstice, the legal and access history there; Ross Nichols, the Order of Bards, Ovates and Druids and the eight festivals; Druidry's recognition as a religion for charity law in England in 2010; what modern Druids say they are doing, from their own published statements, and what historians say (Hutton's two histories); the difference between a revived religion and a survival, stated without judgement. Evidence and named positions only; current facts dated. Deliverable: Self-test and Carry forward.

Added, before `Deliverable:`:

> Weight: in full, Aubrey, Toland and Stukeley; Iolo Morganwg's Gorsedd and the Welsh Gorsedd today; the twentieth-century orders and Stonehenge; what modern Druids say they are doing against what historians say, with the difference between a revived religion and a survival. One paragraph each: the Renaissance recovery and its national uses; the patriot druid and the bloodthirsty druid; the Ancient Order of Druids; William Price; Ross Nichols and the eight festivals; the recognition of 2010, dated.

