# Registration check · S-PE0, S-NS0, S-CE0 (13 Dec 2026)

Model: Opus 5.5 (claude-opus-5-5), a fresh agent that did not do the registrations. Worked in `/home/claude/learning` at HEAD `bd106de` (base `9b41dd1`). Edited nothing in the repo but this file. No commit, push, land, publish, agent, web, Artifact, Projects, memory or `mcp__` tool. `build.py` and `verify.py` not run. Scripts used are outside the repo (`/home/claude/chk/`).

## Result

| Course | Errors | Should-fix | Minor |
|---|---|---|---|
| Persia (S-PE0) | 0 | 0 | 0 |
| Norse (S-NS0) | 0 | 0 | 1 |
| Celts (S-CE0) | 0 | 1 | 0 |
| Shared (files all three rows edited) | 0 | 1 | 4 |

No error. Checks 1 to 8 pass for all three courses, apart from the findings below.

## Checks, by script

1. **Design files.** `sha256sum -c inbox/<id>/SHA256`: 4 of 4 OK for persia, norse and celts. `cmp courses/<id>/briefs.md inbox/<id>/briefs.md`: identical for all three. PASS.
2. **course.toml.** Parsed syllabus §4 against `[pack]`: Persia 65, Norse 67, Celts 61 modules. Each module is there once, in code order (`order` = `units` = §4). Titles and Takes are exact. Scope = §4 scope + ".", Aim = scope, Gives = Deliverable = the brief's "Deliverable:" text (checked against `briefs.md`). Every model is Opus 5.5. The search-on set is the same as the §5 "On:" list (PE14, PE51, PE52, DD-PE4, DD-PE6, DD-PE12 / NS5, NS6, NS16, NS19, NS24, NS53, NS54, DD-NS3, DD-NS4 / CE4, CE16, CE34, CE47, CE48, DD-CE11). Goal = §3 word for word. Outcomes 1 to 3 and the fourth outcome are §3 word for word, in Egypt's form ("; " to ", and "). Identity agrees with §2: `private = true`, `family_label = "Personal Mythology"`, `tracks.<KEY> = ["history", <short>]`, colours blue, teal and purple (each the same in `color`, `[[pack.courses]].color` and `learn_c`). PASS.
3. **Sourcing Parts.** Diffed §6 against Parts 13, 14 and 15 of `docs/sourcing-standard.md`: 22, 22 and 23 items, word for word. The Part headings are in Part 12's form. The intro line reads "Parts 2 to 15 ... (Parts 8 to 10 and 12 to 15 ...)". Every "Part" number in each course's syllabus, prompts, course.toml, syllabus-flags, bibliography, AGENT-SPEC section, BACKLOG and courses-index paragraph is that course's number. PASS.
4. **Syllabus and prompts.** `diff` of each `docs/<id>-syllabus.md` against the design shows only the stated additions (one sentence at the end of paragraph 1, and the "Done by row" paragraph at the end of §9). The first 221, 223 and 216 lines of each `docs/<id>-prompts.md` are byte-identical to the design. In each template: the clone line is first; §4's opening and points 1 to 7, §1's opening and rules 1 to 15, and §2's opening and passes 1 to 7 are present word for word and contiguous. The last line of §2 is adapted to "(Part N)" as the intro states. The row table has 65, 67 and 61 rows, in §3's order, with each paragraph word for word. Each search column agrees with the paragraph's "Search on/off." and with `order`. Diff against Egypt's template: only course-specific parts changed (name, id, paths, Part, the rules of §1, §2 and §4, step 2's other-course sentence, front matter, mirrors, starter). No Egypt wording is left in Norse or Celts. "Egyptian" in Persia and "Norse" in Celts are each course's own step-2 rule. PASS.
5. **next_prompt.py.** `--row W-EG1`, `--row W-PE1` and `--row W-NS1` are byte-identical (`cmp`) to `/home/claude/keep/*-before.txt`. These rows print complete prompts (exit 0, no `{SLOT}` left, the right Part, the right `courses/<id>/` and `audits/<id>/` paths, the right `--starter <id>`): `W-PE1`, `W-PE14` (search on), `W-DD-PE12`, `W-NS1`, `W-NS5` (search on), `W-DD-NS12`, `W-CE1`, `W-CE4` (search on) and `W-DD-CE12`. The last rows carry the closing-corrections clause with C-PE, C-NS, C-CE and G-R-PE, G-R-NS, G-R-CE. `--starter persia|norse|celts` prints §6's two lines exactly. `--course <id> --bundle 4` exits 0 for all three. `--list`: W-DD-EG21 at line 186, then Persia (lines 187 to 251), Norse (252 to 318) and Celts (319 to 379). `git diff 9b41dd1 -- kit/`: one changed line in `kit/next_prompt.py` (`'persia', 'norse', 'celts'` appended to `QUEUE`), three new AGENT-SPEC sections, and build output (`kit/README.md` size table, `kit/academy/*`). PASS.
6. **BACKLOG.** Sections 4k, 4l and 4m have 17, 17 and 16 bundles. Each bundle's rows equal the prompts §0 table, in order. Each row is in the file once. Each Spec cell matches the course.toml title and search flag. The first row of each bundle holds the starter (§6 text, exact). The other rows say "runs in the chat of <first row>". G-R-PE, G-R-NS and G-R-CE are under Proposed, after G-R-EG. No S-PE0, S-NS0 or S-CE0 row is left. PASS, except finding S1.
7. **courses-index, catalog, site-log.** The sections say "0 of 65 written", "0 of 67 written" and "0 of 61 written". Every module row (#, code, key, title, "not written", Opus 5.5, search flag, `courses/<id>/<code>-` path) matches course.toml. The bibliography counts agree with each `notes/bibliography.md` (Persia 49: 17 full, 32 part; Norse 55: 30, 23, 2 not opened; Celts 48: 11, 35, 2 not opened). The module and code columns are the same as the design's. "Courses to come (Personal Mythology)" lists English, Scottish, Chinese and Japanese, the same as `planned`. `catalog.toml`: `course_order` has egypt, persia, norse, celts. `planned` is England, Scotland, China, Japan. `planned_note` ("England and Scotland first, then East Asia") is true. `docs/site-log.md`: Next is numbered 1 to 321 with no gaps or duplicates. 129 to 321 are one per module, the code and title the same as course.toml. Done has one row each for S-PE0, S-NS0 and S-CE0, with no duplicates. PASS.
8. **Scripts.** `cd kit && python3 index_check.py`: `courses-index.md matches the sources`. `python3 private_terms.py`: `206 files, 0 private terms, 313 warnings: OK` (private courses are not scanned by design).
9. **Other.** The flags files hold F1 to F7 with the syllabus's Affects and Flag text, except the stated changes (F2's Affects as codes, F5's "Part N"). All are open. The units in `pages/order-notes.md` equal §4's unit groups. The pointers named in AGENT-SPEC (Greek 6.1 and 7.1, Rome 0.1, 5.5, 8.1 and 11.6) are filed modules. See the findings below.

## Findings

### Shared (files that all three rows edited)

**S1 · should-fix · `docs/BACKLOG.md` line 9 ("Next up").** The paragraph says "or W-EG1's bundle (carried proposal P-EG2 worked first),". P-EG2 is not in Carried proposals. W-SCE9 worked it on 27 Nov 2026 (`kit/CHANGELOG.md` line 12). Each of the three registrars noted this and left it, so the paragraph is not true (check 6).
Replace `or W-EG1's bundle (carried proposal P-EG2 worked first), or W-PE1's bundle` with `or W-EG1's bundle, or W-PE1's bundle`.

**S2 · minor · `kit/AGENT-SPEC.md` line 3.** "Courses so far: Greece (...), Rome (...) and Egypt (course 3, ...)" leaves out the three new courses. Every writer of Persia, Norse and Celts reads this line.
Replace `and Egypt (course 3, registered 23 Nov 2026 by row S-EG0; a markdown course written under the source-credibility floor, whose own section below overrides this spec where they differ).` with `Egypt (course 3, registered 23 Nov 2026 by row S-EG0), Persia (course 4), Norse (course 5) and Celts (course 6, the three registered 13 Dec 2026 by rows S-PE0, S-NS0 and S-CE0); each is a markdown course written under the source-credibility floor, whose own section below overrides this spec where they differ.`
This change is outside the kit diff that check 5 allows. Make it as a recorded deviation at the close, or as a Proposed row.

**S3 · minor (pre-existing; contradiction now made visible) · `kit/AGENT-SPEC.md` line 76 (Egypt section, Forms).** "Until proposal P-EG2 is worked, the pack's reading page (`kit/mdcourse.py` `render_md`) shows a dispute box as an ordinary paragraph ...; the forms are written all the same." This contradicts lines 89, 102 and 115 of the new sections, which say that P-EG2 is worked.
Replace that sentence with `The pack's reading page renders the dispute box, the closed Self-test answers and Carry forward's class for a course whose `family_label` is Personal Mythology (P-EG2, worked 27 Nov 2026 by W-SCE9; `kit/mdcourse.py` `pack_history_forms`).`
This change has the same kit-diff note as S2.

**S4 · minor (pre-existing) · `skills/new-course/SKILL.md` line 12.** "(Egypt, registered 23 Nov 2026 by row S-EG0, then Persia, Norse and the others in the History track's `planned` ...)" and "until the carried proposal P-EG2 is worked, the pack's reading page shows the dispute box and the Self-test answers as plain paragraphs" are both stale.
Replace the first with `(Egypt, registered 23 Nov 2026 by row S-EG0; Persia, Norse and Celts, registered 13 Dec 2026 by rows S-PE0, S-NS0 and S-CE0; then the others in the History track's `planned` in `catalog.toml`)`.
Replace the second with `the pack's reading page renders the dispute box, the closed Self-test answers and Carry forward's class for it (P-EG2, worked 27 Nov 2026 by W-SCE9)`.

**S5 · minor (pre-existing, as for Egypt) · `catalog.toml` line 46.** `log_areas` still reads `["Mythology", "Greece and Rome", "history"]`. The site-log Area rule that the registrars edited now names "Greece, Rome, Egypt, Persia, Norse, Celts".
Replace it with `["Mythology", "Greece, Rome, Egypt, Persia, Norse and Celts", "history"],`. A rebuild and a baseline check are necessary, because the change can alter the site-log pages.

### Persia (S-PE0)

No finding of its own. (S1 to S5 were first left by this row.)

### Norse (S-NS0)

**N1 · minor · `courses/norse/pages/frame.md` line 4.** The published Frame page says "Second in the History track's planned order; the catalog's scope for it stands as written." The catalog's Norse row was removed by this row (P-NS2), so this text points to a row that is gone. The registrar noted this and left it. The page is the registrar's own text. The syllabus line (design text) stays as designed.
Replace `<li>Second in the History track's planned order; the catalog's scope for it stands as written.</li>` with `<li>Second in the History track's planned order, after Persia.</li>`.

### Celts (S-CE0)

**C1 · should-fix · the record of the row and the design (for the main chat's close).** S-CE0 was never a row in `docs/BACKLOG.md` (it is not in `9b41dd1` and not in `3f5c583`). The Celtic design came into the clone untracked while S-PE0 ran, and was committed in `3f5c583`. These files say that the design was made by "row S-HIST0": `docs/celts-syllabus.md` line 3, the 4m heading at `docs/BACKLOG.md` line 890, the Celts paragraph of `docs/courses-index.md`, and the `courses/celts/course.toml` header. But `docs/CHANGELOG.md` line 7 records S-HIST0 as "design of two History courses, Persia and Norse". The Project rule says that nothing is done that is not a backlog row.
Fix at the close: add the row S-CE0 to `docs/CHANGELOG.md` as an out-of-queue row, in the form of S-HIST0's. Record which chat designed Celts. If that chat was S-HIST0, amend line 7 from `design of two History courses, Persia and Norse` to `design of three History courses, Persia, Norse and Celts (Celts filed under inbox/celts/ after the land)`. If it was another chat, write that row's id in place of "row S-HIST0" in the four places above.

## Notes (no change asked)

- All three syllabuses keep the design's §2 "Reading spine | as `catalog.toml` lists it" (also in Egypt's). That catalog row is now gone. These lines are design text that the registrars could not change. The spines' main books are in each seed bibliography.
- The Done rows in site-log say "Norse is still to come" (S-PE0) and "Celtic is next" (S-NS0). These are true as of each row, as S-EG0's "Persia is still to come" is.
- "S-CE0 closed on 13 Dec 2026" in Next up becomes true only when the main chat lands the row.
