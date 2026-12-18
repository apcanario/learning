# S-HIST2 · the units of Egypt, Persia, Norse and Celts in Academy

Report of row S-HIST2 of `docs/BACKLOG.md` (section 4n). 18 Dec 2026. Model: Fable 5.2 (claude-fable-5-2), this chat only, no agents. The row as it stood: `backlog-row.md`. The script that wrote the units into the four `course.toml` files: `gen_sunits.py`.

## 1 · The problem

The owner, 17 and 18 Dec 2026: "I want courses of the size and depth of Rome and Greece. Same format." Greece has 13 units and 78 modules; Rome has 14 and 79. Egypt has 15 units and 78 modules, Persia 12 and 65, Norse 13 and 67, Celts 12 and 61. The size was the same. The display was not: the four courses are markdown courses with flat codes (EG1 to EG57, DD-EG1 to DD-EG21; Egypt syllabus decision D7), and Academy listed each module as a "unit". The History area page showed Egypt as "4 units written, 78 in all" beside Greece's "13 units written, 13 in all".

## 2 · What was done

1. **Course data.** Each of the four `courses/<id>/course.toml` files has its syllabus units as `[[pack.courses.syllabus_units]]`: `n`, `name`, `section` (Core or Deep dives, the syllabus's own headings) and `modules`. They are copied by `gen_sunits.py` from section 4 of `docs/<id>-syllabus.md`, word for word. Each deep dive is one unit. The script stops unless the units hold every module once, in the course's order.
2. **Loader.** `kit/pack.py` reads the table into the course's `sunits` and stops the build on a module that is missing, given twice or out of order.
3. **Pages.** For a course with `sunits`, `kit/mdcourse.py`, `kit/build.py` and `kit/howbuilt.py` build the form a history course has. Section 4 lists each page.
4. **Checks.** `kit/verify.py` holds such a course to a history course's tile and topography checks, counts its units on Coming next, and runs its navigation block on the first course of each form. `kit/index_check.py` checks a Module and a Unit column in `docs/courses-index.md`.
5. **Records.** `docs/courses-index.md` (the Unit column of the four tables), a decision row in section 8 of each syllabus, a note in each `course.toml` and in `courses/_template/course.toml`, `kit/README.md`, `kit/CHANGELOG.md`, `docs/CHANGELOG.md`, `docs/site-log.md`.

Not changed: no filed module; no file name; no brief heading; no flag; no module count; no unit count. Greece, Rome and the nine other markdown courses: every fetched file of the built site is byte for byte the file of the build before this row (compared with `diff -rq`). The shell (`index.html`) and What's new changed for the four courses only (their drawers, their cards' counts, the word "module").

## 3 · The unit tables

### Egyptian history and mythology · 15 units, 78 modules

| Unit | Name | Section | Modules | Count | Written |
|---|---|---|---|---|---|
| 0 | Foundations | Core | EG1 to EG3 | 3 | 3 |
| 1 | Before the pyramids | Core | EG4 to EG7 | 4 | 1 |
| 2 | The Old Kingdom | Core | EG8 to EG12 | 5 | 0 |
| 3 | The Middle Kingdom | Core | EG13 to EG16 | 4 | 0 |
| 4 | The New Kingdom: empire | Core | EG17 to EG21 | 5 | 0 |
| 5 | The New Kingdom: Ramessides | Core | EG22 to EG26 | 5 | 0 |
| 6 | The first millennium | Core | EG27 to EG31 | 5 | 0 |
| 7 | Greek and Roman Egypt | Core | EG32 to EG35 | 4 | 0 |
| 8 | The gods | Core | EG36 to EG41 | 6 | 0 |
| 9 | Death and the afterlife | Core | EG42 to EG46 | 5 | 0 |
| 10 | Temple and society | Core | EG47 to EG52 | 6 | 0 |
| 11 | Writing, art, legacy | Core | EG53 to EG57 | 5 | 0 |
| 12 | Deep dive I: the pyramids | Deep dives | DD-EG1 to DD-EG7 | 7 | 0 |
| 13 | Deep dive II: Amarna | Deep dives | DD-EG8 to DD-EG14 | 7 | 0 |
| 14 | Deep dive III: the afterlife books | Deep dives | DD-EG15 to DD-EG21 | 7 | 0 |

### Persian history and mythology · 12 units, 65 modules

| Unit | Name | Section | Modules | Count | Written |
|---|---|---|---|---|---|
| 0 | Foundations | Core | PE1 to PE3 | 3 | 3 |
| 1 | Before the empire | Core | PE4 to PE6 | 3 | 2 |
| 2 | The conquest | Core | PE7 to PE11 | 5 | 0 |
| 3 | How the empire worked | Core | PE12 to PE17 | 6 | 0 |
| 4 | Persia and the Greeks | Core | PE18 to PE22 | 5 | 0 |
| 5 | Seleucids and Parthians | Core | PE23 to PE26 | 4 | 0 |
| 6 | The Sasanians | Core | PE27 to PE34 | 8 | 0 |
| 7 | The religion | Core | PE35 to PE44 | 10 | 0 |
| 8 | Myth and epic | Core | PE45 to PE49 | 5 | 0 |
| 9 | Writing, art and legacy | Core | PE50 to PE53 | 4 | 0 |
| 10 | Deep dive I: Persepolis | Deep dives | DD-PE1 to DD-PE6 | 6 | 0 |
| 11 | Deep dive II: reading the Shahnameh | Deep dives | DD-PE7 to DD-PE12 | 6 | 0 |

### Viking and Norse history and mythology · 13 units, 67 modules

| Unit | Name | Section | Modules | Count | Written |
|---|---|---|---|---|---|
| 0 | Foundations | Core | NS1 to NS3 | 3 | 3 |
| 1 | Before the Vikings | Core | NS4 to NS6 | 3 | 1 |
| 2 | The Viking Age opens: the west | Core | NS7 to NS12 | 6 | 0 |
| 3 | East and far | Core | NS13 to NS16 | 4 | 0 |
| 4 | Society | Core | NS17 to NS23 | 7 | 0 |
| 5 | Kingdoms and conversion | Core | NS24 to NS30 | 7 | 0 |
| 6 | The texts | Core | NS31 to NS35 | 5 | 0 |
| 7 | Cosmos and gods | Core | NS36 to NS46 | 11 | 0 |
| 8 | Practice and belief | Core | NS47 to NS50 | 4 | 0 |
| 9 | Heroic legend | Core | NS51 to NS52 | 2 | 0 |
| 10 | Legacy | Core | NS53 to NS55 | 3 | 0 |
| 11 | Deep dive I: the ship | Deep dives | DD-NS1 to DD-NS6 | 6 | 0 |
| 12 | Deep dive II: reading the sagas | Deep dives | DD-NS7 to DD-NS12 | 6 | 0 |

### Celtic history and mythology · 12 units, 61 modules

| Unit | Name | Section | Modules | Count | Written |
|---|---|---|---|---|---|
| 0 | Foundations | Core | CE1 to CE3 | 3 | 3 |
| 1 | The Iron Age on the Continent | Core | CE4 to CE9 | 6 | 1 |
| 2 | Gaul, Rome and the old religion | Core | CE10 to CE15 | 6 | 0 |
| 3 | Britain and Ireland to the end of Rome | Core | CE16 to CE19 | 4 | 0 |
| 4 | The early medieval Celtic world | Core | CE20 to CE26 | 7 | 0 |
| 5 | How the texts were made | Core | CE27 to CE28 | 2 | 0 |
| 6 | The gods and the Otherworld in Ireland | Core | CE29 to CE34 | 6 | 0 |
| 7 | The heroic cycles of Ireland | Core | CE35 to CE39 | 5 | 0 |
| 8 | Wales and Britain | Core | CE40 to CE45 | 6 | 0 |
| 9 | Legacy | Core | CE46 to CE49 | 4 | 0 |
| 10 | Deep dive I: the Táin | Deep dives | DD-CE1 to DD-CE6 | 6 | 0 |
| 11 | Deep dive II: the druids | Deep dives | DD-CE7 to DD-CE12 | 6 | 0 |

## 4 · What a reader now sees

| Page | Before | Now |
|---|---|---|
| History area page, the course's card | "4 units written · 78 in all" | "1 units written · 15 in all" (units complete of units, as Greece: "13 · 13"); the patch has one rise a unit |
| Area drawer | "4 of 78 units" | "15 units · 4 of 78 modules" (Greece: "13 units · 78 reports") |
| Coming next | "4 of 78" | "1 of 15" |
| Course home, the numbers | 4 of 78 units written · 5% · next unit | 4 of 78 modules written · 1 of 15 units complete · words so far · hours of reading (Greece's four) |
| Course home, the list | 78 tiles, "Units, in writing order" | Two parts, Core and Deep dives, each with its unit and module count; one tile a unit ("Egypt · Unit 0", "Foundations", "Modules EG1 to EG3", modules written, in all, hours); a tile opens to its modules; a written module opens its page, another opens its brief |
| Drawer | one group "Units 4/78" with 78 rows | CORE and DEEP DIVES headings; one group a unit ("UNIT 0 Foundations 3", "UNIT 1 Before the pyramids 1/4"); one group open at a time, as Greece |
| Reading page | Academy › Course EG · Egypt › EG1; eyebrow "EGYPT · EG1" | Academy › Course EG · Egypt › Unit 0 › EG1; eyebrow "EGYPT · UNIT 0 · Foundations · EG1"; the top bar reads "EGYPT · UNIT 0" |
| Briefs | 78 cards in one list | Jump links ("0 · Foundations" …), then a head a unit ("UNIT 0 Foundations") over its modules' cards; the anchors of the cards are unchanged |
| Build order | # · Unit (the code) · Title | # · Unit ("0 · Foundations") · Module (the code) · Title |
| How it was built | Unit (the code) | Unit · Module; "modules" in the text |
| What's new | pill "unit" | pill "module"; the eyebrow counts "history modules" |
| `docs/courses-index.md` | Unit (the code) | Module (the code) · Unit ("0 · Foundations") |

## 5 · Decisions

1. **The label: the file code stays, the unit is shown beside it.** A reader sees "EG12" under "Unit 2 · The Old Kingdom". No dotted label (2.5) was added. Reasons: the 17 filed modules, the 271 briefs, the flags, the prompts and the Takes lines all name modules by code, and no filed module is edited; a second label for the same file would give each module two names. The review did not find a page that cannot be right without a rename. No file, brief heading or flag was renamed, so there is no map old to new and no correction row.
2. **The word.** In the four courses a unit is a syllabus unit and a module is what one chat writes. The pages of those courses say "module" where the other markdown courses say "unit".
3. **Counting.** The four courses are counted as Greece and Rome are: units complete of units on the card, the area page and Coming next; modules written of modules on the course home. A unit is complete when every module of it is filed.
4. **Sections.** The home and the drawer use the syllabus's two headings, Core and Deep dives. Greece's home has parts I to IV with dates and a sentence each; the four syllabuses have none, and none was invented.
5. **The unit's line.** Greece's unit tile shows the unit's "why" sentence. The four syllabuses have no sentence a unit; the tile shows the unit's module codes ("Modules EG1 to EG3"). Proposal P-HIST2-A asks for the sentences, the parts and the era ribbon.
6. **Unit counts: no change.** Greece 13 and Rome 14; Egypt 15, Persia 12, Norse 13, Celts 12. Modules a unit: Greece 6.0, Rome 5.6; Egypt 5.2, Persia 5.4, Norse 5.2, Celts 5.1. The four courses are inside the range of the two. A change would move modules between units for the number only. Two units are small (Norse 9, Heroic legend, 2 modules; Celts 5, How the texts were made, 2 modules) and two are large (Norse 7, 11 modules; Persia 7, 10 modules); Greece has units of 3 and of 12. No change is recommended.
7. **`kit/verify.py`.** `MDNAV`, the course its markdown navigation block runs on, was the first markdown course with a unit filed (Egypt since 13 Dec 2026). It is now the first without syllabus units (Brand + AI), and the block also runs on the first with them (`MDSU`, Egypt).

## 6 · For the owner's veto

- The label a reader sees: code with the unit beside it (decision 1).
- The word "module" on the four courses' pages (decision 2).
- The card and Coming next count units complete, not modules written: Egypt reads 1 of 15 (decision 3).
- `docs/courses-index.md`: in the four courses' tables the column Unit is now Module, and a new column Unit holds the syllabus unit.
- No unit count changed (decision 6).
- No code, file, brief heading, flag or rule of the owner was changed.

## 7 · Checks

`python3 kit/build.py`; `diff -rq` of the built site against the build before the row (only the four courses' files, the shell, What's new and the two site-log pages differ); `python3 kit/index_check.py`; `python3 kit/private_terms.py`; `python3 kit/verify.py --full`; screenshots of the Egypt home, drawer, Briefs, Build order and reading page at 390 and 1280 px, looked at once. The landing and the two publishes are recorded in `docs/CHANGELOG.md`.

## 8 · Landing and publishing

Landed with `python3 kit/land.py land S-HIST2` as 48f29d8 (main at 3192569 after the baseline and unlock commits); the landing report is `out/S-HIST2/landing-report.md`. Academy, from a fresh build of that HEAD: the artifact https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH read first, then updated once, version 1797568180-08c0 (version 247), 33 files patched (the shell, What's new, the two site-log pages and the 29 files of the four courses); the artifact's file list read back, 336 fetched files equal to the build by sha256 (the shell is served inside the artifact's own wrapper, so its hash is not the file's). Then `kit/deploy.sh`: apcanario/academy 5eea6b9, https://apcanario.github.io/academy/.
