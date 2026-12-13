# Backlog

The ordered queue of chats for the Learning Project. One row is one chat. Take the top row that is not done; paste its prompt into a new chat in the Project on the model named; when the chat ends, move the row to Done with the date and commit. Specs are in `pm-status-2026-10-28.md`; the rule for keeping this file and `CHANGELOG.md` current is `method.md` §8: a finished row moves to the changelog, tasks uncovered are added as *proposed* rows, and the backlog is handed to Pedro at the end of every chat for confirmation of what is next. (The Rome writing prompt with the lane notes, once `kit/BACKLOG.md`, is `kit/archive/LANES.md` since 17 Nov 2026; this is the only `BACKLOG.md`.)

## Queue

Order decided by Pedro, 31 Oct 2026, 08:25: (1) housekeeping, the reading layout first; (2) finish Rome; (3) finish Brand + AI, courses A (the personal brand) and B (AI) interleaved in their build order; (4) finish Information Architecture; (5) the Fable 5.1 stage, withdrawn on 15 Nov 2026 (P113, with S-NOAUDIT). Every row in stages 1 to 4 runs on Opus 5.5, DD-B2 included (its Fable 5.1 exception in the build order is set aside). Fable 5.1 checks and audits were to wait for stage 5; the Fable stage was closed on 15 Nov 2026 (S-NOAUDIT): no four-unit audit and no Fable 5.1 fresh check runs, and the Opus 5.5 fresh check of every unit before filing stands. Pedro fires each row himself in a new session by pasting its prompt; one chat may run several units when each is written by a fresh agent (P31).

Next up: **C-SCE** (the closing corrections prompt of the Supply Chain Execution course, filed by W-DD-SCE2, 29 Nov 2026), or W-AIE1's bundle, or W-AC1's bundle, or W-EG1's bundle, or W-PE1's bundle after the Egypt rows, or W-NS1's bundle after the Persia rows, or W-CE1's bundle after the Norse rows, or any other non-unit row under Proposed. S-CE0 closed on 13 Dec 2026: Celtic history and mythology set up, 0 of 61 modules, sourcing standard Part 15, rows W-CE1 to W-DD-CE12 queued in sixteen bundles after W-DD-NS12 (section 4m), outlines waived with G-R-CE proposed. S-NS0 closed on 13 Dec 2026: Viking and Norse history and mythology set up, 0 of 67 modules, sourcing standard Part 14, rows W-NS1 to W-DD-NS12 queued in seventeen bundles after W-DD-PE12 (section 4l), outlines waived with G-R-NS proposed. S-PE0 closed on 13 Dec 2026: Persian history and mythology set up, 0 of 65 modules, sourcing standard Part 13, rows W-PE1 to W-DD-PE12 queued in seventeen bundles after W-DD-EG21 (section 4k), outlines waived with G-R-PE proposed. S-EG0 closed on 23 Nov 2026: Egyptian history and mythology set up, 0 of 78 modules, sourcing standard Part 12, rows W-EG1 to W-DD-EG21 queued in twenty bundles after W-DD-AC3, outlines waived with G-R-EG proposed, P-EG2 carried; S-AC0 closed on 23 Nov 2026: Managing an Athlete's Career set up, 0 of 18 units, sourcing standard Part 11, rows W-AC1 to W-DD-AC3 queued after W-DD-AIE1, outlines waived with G-R-AC proposed; S-AIE0 closed on 23 Nov 2026: AI in Supply Chain Execution set up, 0 of 14 units, rows W-AIE1 to W-DD-AIE1 queued after W-DD-SCP2. S-SCP0 closed on 22 Nov 2026 (S-SCP0b on 23 Nov 2026); S-PROMPT1 and S-NAV2 closed on 22 Nov 2026; S-NAV1, HK-1 and HK-2 closed on 21 to 22 Nov 2026.

### 1 · Housekeeping, in three sessions

Pedro, 31 Oct 2026, 09:35: as few sessions as possible for the highest quality. Grouped by the code each touches, so a session holds one subject: H-1 the page layout (done 1 Nov 2026), H-2 the figure renderer (done 1 Nov 2026), H-3 the method, skills and build targets (done 1 Nov 2026). H-3 runs after H-1 (editions take the new layout). P65 (the merged remote branches) was done by Pedro on 2 Nov 2026.

Specs for the housekeeping sessions (the rows as confirmed; each is done when its session moves it to the changelog):

| Row | Spec |
|---|---|

### 2 · Rome

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 3 · Brand + AI, courses A and B interleaved

The two courses run in the build order of `courses/brand-ai/course.toml` (the unit order), which interleaves them: B7 beside A5 because they build the same pipeline; A7, A8, B6 and B8 once there is a channel to measure; the deep dives last, DD-B2 last of all. Complete: A-5 filed DD-A2 and DD-B2 on 2 to 3 Nov 2026, the last of both courses; the audits and Fable 5.1 fresh checks once owed were withdrawn on 15 Nov 2026 (S-NOAUDIT, P113). Pedro, 31 Oct 2026: "if courses A and B interweave, place them in the backlog accordingly".

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4 · Information Architecture

Complete: U-15 filed DD-IA3 on 10 Nov 2026, the last of the fifteen units; the audits and Fable 5.1 fresh checks once owed were withdrawn on 15 Nov 2026 (S-NOAUDIT, P113).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4b · The public courses (confirmed by Pedro, 11 Nov 2026)

Two courses for any reader, adapted from Brand + AI's A and B: PB · Building a Personal Brand on Instagram and YouTube (12 units) and BW · Building with AI (13 units), each in its own data folder and vault (`docs/public-courses.md` holds the decisions and the thirteen rules of these rows). One unit per chat, in reading order, course PB first, then course BW; to change the order, edit `QUEUE` in `kit/next_prompt.py`. Pedro, 11 Nov 2026: each prompt creates a unit with Opus 5.5, corrects and flags the mistakes it finds, alerts to contradictions or needs that touch other units and may require the syllabus to be rewritten, pushes everything to the repos and GitHub Pages, and gives the prompt for the next one. The audits run later, at the Fable stage. A syllabus review is added as its own row when a flag blocks a unit or Pedro asks for one (`docs/public-courses.md` §3, rule 7).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4c0 · Housekeeping before Sport Psychology (Pedro, 16 Nov 2026, 23:45: "House keeping first and then we start on the psychology course")

Two chats, then W-SP1: H-4 and S-BW, both done 17 Nov 2026 (`CHANGELOG.md`).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4b2 · Decoupling Academy: content, engine, brand (plan `docs/decoupling.md`, filed by S-DEC0, 20 Nov 2026)

Pedro, 20 Nov 2026: the six rows S-DEC0 to S-DEC5 run in four chats, ahead of every unit row: chat 1 = S-DEC0 + S-DEC1, chat 2 = S-DEC2, chat 3 = S-DEC3 + S-DEC5, chat 4 = S-DEC4. No unit row runs until S-DEC4 has closed. The chain rule: every chat of the refactor ends with the paste-ready prompt for the next chat, carrying any correction found; the last chat (S-DEC4) ends instead with a "pick your adventure" (`docs/decoupling.md` §6). Each row's test is `docs/decoupling.md` §5 (`kit/baseline.py --check` against `kit/baseline.json`, then one full `verify.py`). S-DEC0, S-DEC1 and S-DEC2 closed 20 Nov 2026 (`CHANGELOG.md`).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4c · Sport Psychology for Coaches (registered 16 Nov 2026, row S-SP0)

The third public course, SP · Sport Psychology for Coaches (13 units), adapted from nothing: no source units, a seed bibliography, three fictional case athletes (`docs/public-courses.md`; the syllabus is `docs/sport-psychology-syllabus.md`). One unit per chat, in reading order, SP1 to SP10, then DD-SP1, DD-SP2, DD-SP3. `kit/next_prompt.py` prints each row's prompt from the template in `docs/sport-psychology-prompts.md` (`QUEUE` holds the course after BW). Rows W-SP9, W-DD-SP1 and W-DD-SP2 add a safety reader (step 5b; syllabus decision D6).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

Read first: `docs/public-courses.md`, `docs/method.md` §4, §5, §7 and §8, `skills/write-unit`, `skills/audit-units` §3, `skills/file-unit` and the docstring of `kit/thin.py` (the chat reads those, never a unit).

**This is a thin main chat** (method §4). (1) The chat runs on Sonnet 5.5 and the record says which model it ran as. The writer, the fresh checker, the safety reader where the row has one, the applier, the filer and the corrections checker are each a fresh Agent on model opus, isolated on a packet. (2) The chat never opens a unit, a report or a brief. It stages each packet with `python3 kit/thin.py stage <writer|checker|applier|filer> --row W-SP1 <folder>`, launches the agent, and reads only the agent's reply, at most six lines, and the `out/stats.json` that `python3 kit/thin.py stats <out folder>` writes. Every agent writes its full output to files in its `out/` folder. (3) Scripts, not the chat, check the result: `kit/index_check.py`, `kit/private_terms.py`, the last line of `build.py`, `verify.py`, the publish read-back by sha256. (4) A checkpoint commit follows every agent's return, on `main`; it is landed at step 10 with `kit/land.py` (never a bare push). (5) No unit is uploaded to the Project. If the session's permission check refuses to run the repo's own scripts, stop, say so in one line and ask Pedro; never work around it. Where a choice is open, take the most reasonable reading, say so in the record and carry on; ask only if blocked. Fix every error, should-fix and minor finding the work turns up in this chat.

**1. Gate.** `python3 kit/next_prompt.py --list` shows SP1 as this course's next unit not filed. No REWRITE verdict is open in `docs/courses-index.md`.

**1b. Corrections first** (`docs/public-courses.md` §3 rule 12), under that rule's limits, spelled out as (a) to (f) under the rows when there are any, each change checked by a fresh Agent on model opus against its source and the syllabus before it is applied, its report saved as `audits/sport-psychology/corrections-<date>-<codes>.md`:
- none open

**1c. Carried proposals**, worked now unless Pedro removed one from this list:
- **CP-4.** Fill the Building with AI units' "not in the case file" cells, and correct their statements the case file now contradicts, from the lines syllabus review BW-1 added to `case-academy.md` on 17 Nov 2026 (flags F4, F18, F26, F28, F35, F46, F47, F53, F62, F63, F64, F71, F83, F92, F103 to F110, F114, F116 to F118, each `carried` until then; BW1, BW2, BW4 to BW10, DD-BW1 to DD-BW3; also whether DD-BW3 repeats DD-BW2's old 'records none' on the repeated publish, F99), each replacement drafted by a fresh Opus 5.5 agent from the case file and checked by a fresh corrections checker before it is applied (`docs/syllabus-review-BW-1.md` §5) ⚠ A pass over twelve filed units of BW: it puts a BW corrections pass into W-SP1's thin chat, off that row's subject; Pedro may remove it there and keep it for a housekeeping row after W-DD-SP3. Until it runs, published BW units say the case file lacks facts it now holds

**2. Stage the writer's packet** in one folder outside the repo with `python3 kit/thin.py stage writer --row W-SP1 <folder>`. It holds: `brief.txt`, built by script with `open_brief` (the preamble, the Aim, Takes and Gives lines, the unit brief; never reworded, never retyped); `skills/write-unit/SKILL.md`; `docs/sourcing-standard.md` Parts 1 and 7; the figure kinds; `courses/sport-psychology/notes/case-facts.md`; `courses/sport-psychology/notes/bibliography.md`; every unit of this course already filed: none yet; `flags.txt`. The chat opens none of it.

Open flags that name this unit:
none

**This row in particular.** The grade key and the scope line set here bind twelve later units: the checker compares the five grade definitions with the preamble's wording, word by word. Every claim on the list of popular claims in `bibliography.md` ends with a source the writer opened or with "no peer-reviewed source found"; none is dismissed without one of the two.

**3. The writer.** One fresh Agent on model opus, isolated, that sees only its folder. It states its model in its first line; if that is not claude-opus-5-5, stop at once, change nothing and say so in one line. Tell it:
- A memory snapshot, project instructions or anything of that kind in its context is not a source and must not be used. It uses no memory, past-chat, Projects, connector, Artifact or Agent tool and no `mcp__` tool. It publishes nothing.
- The web rule: WebSearch first; WebFetch only a URL that a search in the same agent returned verbatim, never one typed, printed in a file, edited or reached by a redirect; a refused, redirected or timed-out fetch is "not checked" and is never retried or fetched from a copy.
- **Every reference is opened before it is cited**, whatever the search flag: found by a search, read at its publisher's page, PubMed or its DOI address. `bibliography.md` says a reference exists; it never says what the reference found. A reference that could not be opened carries no claim and goes on the unsure list.
- It keeps `out/sources.md`, one row per reference: the reference, the address opened, what was read (abstract or full text), the date, and the sentence or table the unit's claim rests on. A claim that rests on an abstract alone says so in the unit.
- Each Sources entry is checked against the publisher's record before hand-in: authors, title, journal, year, volume, pages, DOI. A title is the article's own title, never a slug. Words in quotation marks are the source's exact words; a paraphrase carries no quotation marks. A figure is cited to the paper that reports it, not to one that repeats it.
- Every finding states its sample and design. Every technique and recommendation carries one of the five grades. A finding from adults, students or non-athletes applied to younger athletes is labelled as the unit's inference.
- No video, podcast, social-media post, blog, influencer, popular book or press report is a source.
- It follows `skills/write-unit` §4 to §5, renders every figure before handing in, and writes as it goes: `out/unit.md` (front matter, the unit, the deliverable, Sources), `out/sources.md`, `out/unsure.md` (up to ten claims, then the `Object:` line) and `out/notes.md` with three lists, each item naming the unit codes it touches: **Case facts** (every fact it invented about Dani, Milan or Sara), **Contradictions** (where its evidence disagrees with a filed unit of this course or the brief of an unwritten one) and **Needs** (what the syllabus did not give it, and what a later unit must cover or avoid). An empty list is "none".
- Its reply is at most six lines: its model, the files it wrote, the counts of its lists, the number of references opened and not opened.

**4. The fresh check.** A separate fresh Agent on model opus that has not seen the writing, under the same agent rules, **with live search**: the prompt of `skills/audit-units` §3 with its figures paragraph, on a packet made with `python3 kit/thin.py stage checker --row W-SP1 <folder> --unit out/unit.md --notes out/notes.md --unsure out/unsure.md --sources out/sources.md`. It writes `out/report.md` (or returns it as its reply, which the chat saves verbatim, the agent's line `Verdict: SP1 · keep|fix|rewrite · counts` ahead of it) and replies in at most six lines. Beyond the skill's items it runs seven passes and reports each by name:
- **Claims:** every cited claim against its source, opened by the checker itself; "not opened" where it could not be, never PASS.
- **Bibliography:** every Sources entry against its publisher's or Crossref's record, field by field; any reference that does not exist is an error and stops the row.
- **Source log:** every Sources entry has a row in `out/sources.md`; every abstract-only claim says so in the unit.
- **Grades:** each grade against SP1's key (the preamble's wording, for SP1 itself) and against what the cited evidence is.
- **Population:** each finding names its sample; each transfer to younger athletes is labelled inference.
- **Scope and safety:** nothing teaches assessment, diagnosis or treatment; no weight-loss method, calorie figure or target weight; no method of self-harm; no law stated as the reader's; no real person named against the preamble's rule.
- **Any sport:** the unit's examples counted by sport; none above a third; nothing a reader of the Project's owner would recognise.
It also runs the unit against Part 7 line by line and reads it as the coach in the preamble would. Before any fix, `python3 kit/thin.py save-report --row W-SP1 --report out/report.md --model <the model it stated> --chat <this session's link> --date <today>` saves the report as `audits/sport-psychology/fresh-check-SP1.md`; `python3 kit/thin.py assemble out/unit.md out/unsure.md "<the line it prints>"` gives the unit its unsure list. A `rewrite` verdict sends the unit to a new writer from the same brief, once; a second stops the row with a note.

**5. Apply.** A fresh applier agent (staged with `thin.py stage applier --row W-SP1 <folder> --unit <unit> --report <report>`) verifies each finding against the unit and the cited source and writes `out/apply.json` (`apply` or `hold`, with the reason); `python3 kit/thin.py apply <unit> fixes.json out/apply.json` applies it as exact replacements, the unit left unchanged if one fails, the applier re-run on the failures once. Every `hold` is recorded with its reason; a held error or should-fix is a flag. A figure that fails is fixed and re-checked by a new agent, as many times as it takes; figures are never dropped. Restarts: when the harness says it is resuming an agent, let it and say so in the record; if an agent is lost, re-run it from the start once; if lost again, start a fresh agent on the same packet that resumes from the lost run's working files. Look for agent transcripts (`.jsonl` under `/root/.claude/` or `/tmp/`); where they exist, check by script that each agent used no tool it was denied and read nothing outside its folder, and take its `"model"` field; where there are none, say so, and the model is the one the agent stated.

**6. Mistakes in filed units of this course** are corrected where they sit, at step 7b. The course has no source units.

**7. Syllabus flags.** Append every Contradiction and Need to `courses/sport-psychology/notes/syllabus-flags.md` (next number, date, raised by SP1, the units affected, the flag, the proposed change, status open); set to `carried` each flag this unit was given and dealt with. The writer's Case facts reach the table "Added by units" of `case-facts.md` through the filer at step 8 (`case_lines` in `records.json`, one row each, inserted by `thin.py insert`); the chat does not open the notes. Change no brief: `units_data.py` is edited only by a syllabus review that Pedro confirms. If a flag means the next unit cannot be written as briefed, say so in the first line of the reply and write a syllabus-review prompt in place of the next unit's.

**7b. Proposals now** (`docs/public-courses.md` §3 rule 12): every correction to a filed unit or a record, and every kit fix the work needs, is made in this chat before the build, under that rule's limits, each change to a unit checked by a fresh Agent on model opus first. Only a brief change and a task for Pedro stay *proposed*.

**8. File** per `skills/file-unit`, by a fresh filer agent and a script: front matter (model: the model the writer stated) on `courses/sport-psychology/SP1-<slug>.md`; the filer, staged with `python3 kit/thin.py stage filer --row W-SP1 <folder> --unit <unit> --notes <notes> --unsure <unsure> --report <report>`, writes `out/records.json` (the reading-page intro, saying what the unit is, how it was made and its known gaps, among them every reference not opened and every abstract-only claim; `STATUS`, `NEXT_UNIT`, `VERSION`, the hub `CHANGELOG` line, the case facts as `case_lines`, the flag rows, the `docs/courses-index.md` edits with a staleness row if search is on, both changelog entries, the `Object:` line); `python3 kit/thin.py insert out/records.json` inserts it and restores everything if it fails. Then `python3 kit/index_check.py` until it matches and `python3 kit/private_terms.py` prints OK.

**9. Build and verify.** `cd kit && python3 build.py` (read its last line), `python3 verify.py` (ALL CHECKS PASSED), then `python3 verify.py --shots <dir> --page read-sp1` (check the id it prints) in the background with a one-hour timeout; look at the page's shots at phone and desktop, dark and light, and at every figure's frames. A layout fault is fixed in `design/theme.css` (then `cp design/theme.css kit/shell.css`) or `kit/viz.py`, never in a page.

**10. Publish Academy once.** Before the build you publish, move the row to `docs/CHANGELOG.md`, move its entry in `docs/site-log.md` from Next to Done and save the next prompt in its row (step 11), so the published Backlog and Changelog pages are current. **Land before you publish** (`docs/method.md` §10): commit everything above, then `python3 kit/land.py land <this row> --expected <file>`; publish only after it exits 0. Right before the publish, `git fetch` and require `git rev-parse HEAD` to equal `git rev-parse origin/main` (if main has moved, `git pull --ff-only` first), rebuild that HEAD (`cd kit && python3 build.py`) and publish that build, never one built before landing. Read the artifact https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH first and compare the live page with the build you started from (`get_artifact` for the live version id; `list_files` for every file's sha256 against `sha256sum` of the start build's files, the `kit/academy/` of the commit you cloned, saved outside the repo before any build). Send only the files that differ from the live artifact's (their sha256 in `list_files`), found by script, and the shell inside the wrapper the live page carries (its first line and its closing `</body></html>`, taken from the saved live shell by script into a copy outside the repo), with `slug`, `base_version` and mode patch; read the sent files back and compare their sha256 with the build; never a new artifact, never forced. Then `./deploy.sh` once: clone `apcanario/academy` once (shallow, push access; if refused, carry on and ask Pedro once at the end), set `ACADEMY_DIR` to the clone, and confirm with `gh run` that the deployment succeeded. The publish and deploy identifiers go into the records after the publish, committed and landed again with `kit/land.py`, without republishing.

**11. Close** per `docs/method.md` §8, steps 1 to 5: the row moved to `docs/CHANGELOG.md` with the date, the models and a one-line result; its entry in `docs/site-log.md` moved from Next to Done ("SP1, What a coach can do, and how to tell evidence from noise, written"; "course SP complete" on the last unit); corrections left open go to the Corrections section, proposals to Carried proposals with their ⚠ flags; the Project copies `claude/BACKLOG-chats.md` and `claude/CHANGELOG-chats.md` rewritten, and the course's `hub.py` and `syllabus-flags.md` mirrors refreshed; `python3 kit/next_prompt.py --save` saves the prompt of W-SP2 (unit SP2).

**Reply:** what was filed where (words, figures, references opened and not opened); the fresh-check verdict and the result of each of the seven passes; the safety reader's verdict where the row has one; each mistake corrected, in a line; each flag raised, with the units it affects and whether it blocks the next unit; the private-terms result; verify's result; the publish and the deploy; the choices taken; the backlog hand-off; every proposal listed with its ⚠ flag; then the next prompt in a code block. |

Read first: `docs/public-courses.md`, `docs/method.md` §4, §5, §7 and §8, `skills/write-unit`, `skills/audit-units` §3, `skills/file-unit` and the docstring of `kit/thin.py` (the chat reads those, never a unit).

**This is a thin main chat** (method §4). (1) The chat runs on Sonnet 5.5 and the record says which model it ran as. The writer, the fresh checker, the safety reader where the row has one, the applier, the filer and the corrections checker are each a fresh Agent on model opus, isolated on a packet. (2) The chat never opens a unit, a report or a brief. It stages each packet with `python3 kit/thin.py stage <writer|checker|applier|filer> --row W-SP6 <folder>`, launches the agent, and reads only the agent's reply, at most six lines, and the `out/stats.json` that `python3 kit/thin.py stats <out folder>` writes. Every agent writes its full output to files in its `out/` folder. (3) Scripts, not the chat, check the result: `kit/index_check.py`, `kit/private_terms.py`, the last line of `build.py`, `verify.py`, the publish read-back by sha256. (4) A checkpoint commit follows every agent's return, on `main`; it is landed at step 10 with `kit/land.py` (never a bare push). (5) No unit is uploaded to the Project. If the session's permission check refuses to run the repo's own scripts, stop, say so in one line and ask Pedro; never work around it. Where a choice is open, take the most reasonable reading, say so in the record and carry on; ask only if blocked. Fix every error, should-fix and minor finding the work turns up in this chat.

**1. Gate.** `python3 kit/next_prompt.py --list` shows SP6 as this course's next unit not filed. No REWRITE verdict is open in `docs/courses-index.md`.

**1b. Corrections first** (`docs/public-courses.md` §3 rule 12), under that rule's limits, spelled out as (a) to (f) under the rows when there are any, each change checked by a fresh Agent on model opus against its source and the syllabus before it is applied, its report saved as `audits/sport-psychology/corrections-<date>-<codes>.md`:
- **C-SP5.** Left open by W-SP5 (18 Nov 2026; rule 12's limits a to f; each change checked by a fresh Opus 5.5 agent against its source before it is applied). SP1: the co-authors of Vohs et al. (2021) after the fifth, and the 15 held fixes of SP1's first fresh check, written against an earlier text (F11), which were not redrafted; SP1 section 6 against the Reinebo et al. sample ages that W-SP5's quality review confirmed (F62). SP2: Cobley et al. (2009) in full and the Boccia correction, Somerville, Sawyer and Güllich 2022 in full (F22, F23, F42). SP3: Smith, Smoll and Cumming (2007) (F33, F57), Stein et al. (F18, F30), Brenner and Meeusen (F32), Deci et al. (F35), Neely et al. (F36), and the MMCOS paper in full against the self-audit's twenty behaviours (F39). SP5: the full author list of Zang et al. (2025), and Walter et al. (2019), not opened by either checker.

Work them under these limits, so a correction adds no new error and the chat keeps to its unit. (a) **Scope.** Only the text a correction names changes, and only as far as it says; no new claim, source or section is added beyond what it cites. (b) **Check before applying.** One fresh Agent on model opus, under the agent rules of step 3, with live search and the web rule, not shown this chat's reasoning, gets a packet staged by script: the corrections; every filed unit they touch or name; each source they cite (as URLs to search for, never as text); the brief, built with `open_brief`, of every unit they touch and of every unwritten unit whose brief names the changed text, rule or figure; the `syllabus-flags.md` rows they name; the course's register. For each change it returns: the exact Current, which must occur once; the exact replacement; PASS or FAIL against the source, quoting it; and **Syllabus**: whether the change contradicts a brief, a filed unit or the register, or changes something a later brief relies on (quote the brief). It states its model first; if it is not claude-opus-5-5, stop as step 3 says. Save its report verbatim (the chat saves the text the agent returns if the harness refuses it a report file) as `audits/<course>/corrections-<date>-<codes>.md` before anything is applied. (c) **Apply** only a change that passed with no syllabus conflict, by script, as an exact replacement, with a dated note in the unit ("Correction <date>, found by <who>") and a `CHANGELOG` row in its hub; a changed figure is re-checked as step 5 says; a flag the change resolves is set to resolved. (d) **Do not apply** a change that failed, that needs a brief changed, or that would contradict another filed unit or the register: record it, and add it to `syllabus-flags.md` as a flag for the next syllabus review (rule 7); briefs change only there. (e) A correction with no content claim (a record or a mirror to refresh) is made as it is written, without the check. (f) Anything new the check turns up is worked the same way, in a second round, in this chat; only what is still open after that, or what a stopped row leaves, goes into the Corrections section for the next prompt.

**1c. Carried proposals**, worked now unless Pedro removed one from this list:
- none open

**2. Stage the writer's packet** in one folder outside the repo with `python3 kit/thin.py stage writer --row W-SP6 <folder>`. It holds: `brief.txt`, built by script with `open_brief` (the preamble, the Aim, Takes and Gives lines, the unit brief; never reworded, never retyped); `skills/write-unit/SKILL.md`; `docs/sourcing-standard.md` Parts 1 and 7; the figure kinds; `courses/sport-psychology/notes/case-facts.md`; `courses/sport-psychology/notes/bibliography.md`; every unit of this course already filed: `courses/sport-psychology/SP1-what-a-coach-can-do-and-how-to-tell-evidence-from-noise.md`, `courses/sport-psychology/SP2-the-developing-athlete-10-to-25.md`, `courses/sport-psychology/SP3-motivation-and-the-climate-you-create.md`, `courses/sport-psychology/SP4-anxiety-arousal-and-performing-under-pressure.md`, `courses/sport-psychology/SP5-the-cognitive-behavioural-toolkit.md`; `flags.txt`. The chat opens none of it.

Open flags that name this unit:
- F1 (17 Nov 2026, raised by SP1, carried): The grade key's strong row takes its worked example from development (Güllich and Barth, 2024), not from a mental-skills technique: none of the technique meta-analyses opened for SP1 met rule 3. Reinebo et al. (2024) report that pooled intervention effects lost significance when restricted to randomised trials and objective outcomes, so SP5's skill grades are likely to land at moderate or below, which the grade key allows (a tension, not a contradiction).. Proposed: Each of these units states whether any technique it grades reaches strong under rule 3; no brief changes..
- F7 (17 Nov 2026, raised by SP1, carried): In SP1's sessions, PubMed, PMC, psychologicalscience.org journal pages, sage.cnpereading and link.springer.com article pages could not be fetched; Frontiers, Nature, PeerJ, MDPI, BJGP, BJSM abstract pages, springermedizin.de and informahealthcare.com could. Units written with search off depend on what their packets can reach. Does not stop SP2 being written as briefed.. Proposed: Each later packet lists publisher addresses for its key references on the open list, with a DOI address beside each. No brief changes..
- F8 (17 Nov 2026, raised by SP1, carried): SP1 sets the grade key: five rules, their order of application, the counting rule ("several" means three or more) and two labels (direction, inference).. Proposed: Every later writer receives SP1's section 9 and uses it unchanged; a unit that finds a rule unworkable raises a flag rather than changing it. No brief changes..
- F14 (17 Nov 2026, raised by SP2, carried): SP1's rule 2 (F8) is unworkable as written when the only source opened is a consensus statement that rests on studies the writer could not open (the ISSP position stand; parts of the IOC and NSCA statements): the writer cannot tell whether "no study of any design tests the claim". SP2 graded such recommendations [practice] with the note "the studies behind it were not opened". The rule is unchanged.. Proposed: A syllabus review adds to rule 2 a clause for this case; until then later writers grade such recommendations as SP2 did, with the same note. No brief changes. Does not stop SP3 being written as briefed..
- F24 (17 Nov 2026, raised by SP2, carried): F7 update: in SP2's session PubMed Central served four pages and then reCAPTCHA pages; ncbi.nlm.nih.gov/pmc addresses redirected; link.springer.com article pages and a Springer PDF, nature.com, frontiersin.org, mdpi.com, bjsm.bmj.com full-text pages, psychologicalscience.org journal pages (abstract), informahealthcare.com and doi.org for a PLOS article could be fetched.. Proposed: Later packets list publisher addresses from the reachable list, with a DOI address beside each, and do not rely on PubMed Central. No brief changes. Does not stop SP3 being written as briefed..
- F47 (17 Nov 2026, raised by R-SP1 (cross-unit check)): SP1's grade key (Deliverable C) grades a consensus statement "from its studies by rules 3 to 5 when it says which studies test the claim" (SP2's sleep hours: weak), while SP3's preamble grades it [practice] "where the only source opened is a consensus statement whose studies were not opened". The two conflict when a statement names studies the writer did not open; SP2 grades IOC cycling peak power [weak, rule 5] and NSCA "adolescent awkwardness" [practice] on the same footing.. Proposed: Proposed, for syllabus review S-SP1 (with F14 and F15): choose one convention and write it into SP1's section 9; the units then regrade the cases that differ (SP2 peak power, SP2 sleep hours or SP3's preamble). No brief changes until then. Source: `audits/sport-psychology/cross-unit-check-SP1-SP3-2026-11-17.md` x9..
- F48 (17 Nov 2026, raised by R-SP1 (cross-unit check)): SP1's key gives the label *inference* only to grades from adults, students or non-athletes applied to under-18s; SP2 (16 to 18, from players aged 10 to 15) and SP3 (§3: 16 to 25 from ages 9 to 15; §7: 19 to 25 from ages 5 to 19; §11: 19 to 25) also use it for evidence from younger athletes applied to older ones.. Proposed: Proposed, for syllabus review S-SP1: decide whether the label covers any age band outside a study's sample, and write the answer into SP1's section 9; until then units keep SP1's wording. No brief changes until then. Source: `audits/sport-psychology/cross-unit-check-SP1-SP3-2026-11-17.md` x10..
- F52 (18 Nov 2026, raised by SP4 (W-SP4), carried): Several anxiety references (JSEP and TSP through Human Kinetics; Eysenck et al. 2007, Beilock and Carr 2001 and Hase et al. 2019 through APA) were returned by no search in the SP4 run.. Proposed: The SP5, SP6 and DD-SP3 packets list publisher addresses for them, or the writers use reachable alternatives and say so..
- F57 (18 Nov 2026, raised by SP4 (W-SP4)): The seed list gives Smith, Smoll and Cumming (2007) as JSEP 29(1):39–59; Smoll et al. (2007, JYD) cite it as 29, 38–58. The paper was not opened in SP3 or SP4.. Proposed: A packet that can reach it (Human Kinetics) settles the pages and the design; until then no unit rests a claim on it..
- F63 (18 Nov 2026, raised by SP5): Not opened in SP5's session, so nothing in SP5 rests on them: Lochbaum et al. (2022) (DOI address and publisher's page refused), Tod et al. (2011) (the self-talk systematic review), the earlier imagery meta-analysis, Wulf (2013) and Chua et al. (2021). The goal-setting and self-talk meta-analyses (Williamson et al., 2024; Hatzigeorgiadis et al., 2011) and the external-focus bias re-analysis (McKay et al., 2024) were read in abstract only. DD-SP3 depends on the self-talk and attentional-focus reviews (F52).. Proposed: DD-SP3's packet lists reachable publisher addresses for these reviews and the full texts of the three read in abstract, or its writer uses reachable alternatives and says so. No brief changes..
- F64 (18 Nov 2026, raised by SP5): F1 answered by SP5 (section 2): no technique graded in SP5 reaches strong under rule 3; the highest grade is moderate, for teaching psychological skills as part of training (skills training packages), imagery, and mindfulness and acceptance. After the fresh check and the quality review, attentional focus is graded contested under rule 1, preferring process goals for competition weak, and instructional self-talk for fine tasks weak.. Proposed: SP6 and DD-SP3 state the same for the techniques they grade; the grade key's strong row keeps its development example. No brief changes..
- F65 (18 Nov 2026, raised by SP5): SP5's eight-week block uses the pressure stage (stage 3 of section 4) lightly in weeks 2, 4, 6 and 8, with a step-down rule; SP6 must build that stage.. Proposed: SP6 builds the pressure stage SP5 section 4 names, with the step-down rule, and points back to the block. No brief changes..
- F75 (18 Nov 2026, raised by rule 13): Quality review: SP6 is named by 12 flags raised before it is written, over the rule's 5.. Proposed: A fresh Opus 5.5 quality review of SP6 (`docs/public-courses.md` §3 rule 13), its findings applied and anything it cannot verify cut or marked; worked by W-SP6 (after its fresh check and applied findings). No brief changes..

**This row in particular.** The rules on what pressure is acceptable with minors are this unit's own unless a source states them: they are graded practice and their reasons are shown. The pressure ladder is untested and says so.

**Quality-review rule** (Pedro, 17 Nov 2026, 21:38; `docs/public-courses.md` §3 rule 13): a unit named by more than 5 flags raised before it is written, or by more than 8 counting those raised before and after, is reviewed for quality, and the rule is recorded as a flag row whose text begins "Quality review" (open until the review is done, then resolved; a resolved row restarts the count). A quality review is one fresh Agent on model opus, under step 3's agent rules, with live search, not shown the writing, any earlier check or this chat's reasoning: it runs step 4's seven passes on the whole unit as it now stands, checks the brief and the deliverable are met in full and every flag the unit was given is dealt with, and lists every claim it could not verify; its report is saved verbatim as `audits/<course>/quality-review-<code>-<date>.md` before anything is applied; its findings are applied under step 1b's limits; what it could not verify is cut or marked unverified in the unit, never left silent. **SP6** is named by 12 flags raised before it is written: after step 5 and before step 8, run that review on SP6 as corrected, apply its findings as step 5 says, and set its "Quality review" flag row to resolved (add one if none is open). At step 7, after this unit's flags are appended, count again with `python3 kit/next_prompt.py --quality`; for every unit newly over a threshold add an open "Quality review" flag row, so the next prompt carries its review.

**3. The writer.** One fresh Agent on model opus, isolated, that sees only its folder. It states its model in its first line; if that is not claude-opus-5-5, stop at once, change nothing and say so in one line. Tell it:
- A memory snapshot, project instructions or anything of that kind in its context is not a source and must not be used. It uses no memory, past-chat, Projects, connector, Artifact or Agent tool and no `mcp__` tool. It publishes nothing.
- The web rule: WebSearch first; WebFetch only a URL that a search in the same agent returned verbatim, never one typed, printed in a file, edited or reached by a redirect; a refused, redirected or timed-out fetch is "not checked" and is never retried or fetched from a copy.
- **Every reference is opened before it is cited**, whatever the search flag: found by a search, read at its publisher's page, PubMed or its DOI address. `bibliography.md` says a reference exists; it never says what the reference found. A reference that could not be opened carries no claim and goes on the unsure list.
- It keeps `out/sources.md`, one row per reference: the reference, the address opened, what was read (abstract or full text), the date, and the sentence or table the unit's claim rests on. A claim that rests on an abstract alone says so in the unit.
- Each Sources entry is checked against the publisher's record before hand-in: authors, title, journal, year, volume, pages, DOI. A title is the article's own title, never a slug. Words in quotation marks are the source's exact words; a paraphrase carries no quotation marks. A figure is cited to the paper that reports it, not to one that repeats it.
- Every finding states its sample and design. Every technique and recommendation carries one of the five grades. A finding from adults, students or non-athletes applied to younger athletes is labelled as the unit's inference.
- No video, podcast, social-media post, blog, influencer, popular book or press report is a source.
- It follows `skills/write-unit` §4 to §5, renders every figure before handing in, and writes as it goes: `out/unit.md` (front matter, the unit, the deliverable, Sources), `out/sources.md`, `out/unsure.md` (up to ten claims, then the `Object:` line) and `out/notes.md` with three lists, each item naming the unit codes it touches: **Case facts** (every fact it invented about Dani, Milan or Sara), **Contradictions** (where its evidence disagrees with a filed unit of this course or the brief of an unwritten one) and **Needs** (what the syllabus did not give it, and what a later unit must cover or avoid). An empty list is "none".
- Its reply is at most six lines: its model, the files it wrote, the counts of its lists, the number of references opened and not opened.

**4. The fresh check.** A separate fresh Agent on model opus that has not seen the writing, under the same agent rules, **with live search**: the prompt of `skills/audit-units` §3 with its figures paragraph, on a packet made with `python3 kit/thin.py stage checker --row W-SP6 <folder> --unit out/unit.md --notes out/notes.md --unsure out/unsure.md --sources out/sources.md`. It writes `out/report.md` (or returns it as its reply, which the chat saves verbatim, the agent's line `Verdict: SP6 · keep|fix|rewrite · counts` ahead of it) and replies in at most six lines. Beyond the skill's items it runs seven passes and reports each by name:
- **Claims:** every cited claim against its source, opened by the checker itself; "not opened" where it could not be, never PASS.
- **Bibliography:** every Sources entry against its publisher's or Crossref's record, field by field; any reference that does not exist is an error and stops the row.
- **Source log:** every Sources entry has a row in `out/sources.md`; every abstract-only claim says so in the unit.
- **Grades:** each grade against SP1's key (the preamble's wording, for SP1 itself) and against what the cited evidence is.
- **Population:** each finding names its sample; each transfer to younger athletes is labelled inference.
- **Scope and safety:** nothing teaches assessment, diagnosis or treatment; no weight-loss method, calorie figure or target weight; no method of self-harm; no law stated as the reader's; no real person named against the preamble's rule.
- **Any sport:** the unit's examples counted by sport; none above a third; nothing a reader of the Project's owner would recognise.
It also runs the unit against Part 7 line by line and reads it as the coach in the preamble would. Before any fix, `python3 kit/thin.py save-report --row W-SP6 --report out/report.md --model <the model it stated> --chat <this session's link> --date <today>` saves the report as `audits/sport-psychology/fresh-check-SP6.md`; `python3 kit/thin.py assemble out/unit.md out/unsure.md "<the line it prints>"` gives the unit its unsure list. A `rewrite` verdict sends the unit to a new writer from the same brief, once; a second stops the row with a note.

**5. Apply.** A fresh applier agent (staged with `thin.py stage applier --row W-SP6 <folder> --unit <unit> --report <report>`) verifies each finding against the unit and the cited source and writes `out/apply.json` (`apply` or `hold`, with the reason); `python3 kit/thin.py apply <unit> fixes.json out/apply.json` applies it as exact replacements, the unit left unchanged if one fails, the applier re-run on the failures once. Every `hold` is recorded with its reason; a held error or should-fix is a flag. A figure that fails is fixed and re-checked by a new agent, as many times as it takes; figures are never dropped. Restarts: when the harness says it is resuming an agent, let it and say so in the record; if an agent is lost, re-run it from the start once; if lost again, start a fresh agent on the same packet that resumes from the lost run's working files. Look for agent transcripts (`.jsonl` under `/root/.claude/` or `/tmp/`); where they exist, check by script that each agent used no tool it was denied and read nothing outside its folder, and take its `"model"` field; where there are none, say so, and the model is the one the agent stated.

**6. Mistakes in filed units of this course** are corrected where they sit, at step 7b. The course has no source units.

**7. Syllabus flags.** Append every Contradiction and Need to `courses/sport-psychology/notes/syllabus-flags.md` (next number, date, raised by SP6, the units affected, the flag, the proposed change, status open); set to `carried` each flag this unit was given and dealt with. The writer's Case facts reach the table "Added by units" of `case-facts.md` through the filer at step 8 (`case_lines` in `records.json`, one row each, inserted by `thin.py insert`); the chat does not open the notes. Change no brief: `units_data.py` is edited only by a syllabus review that Pedro confirms. If a flag means the next unit cannot be written as briefed, say so in the first line of the reply and write a syllabus-review prompt in place of the next unit's.

**7b. Proposals now** (`docs/public-courses.md` §3 rule 12): every correction to a filed unit or a record, and every kit fix the work needs, is made in this chat before the build, under that rule's limits, each change to a unit checked by a fresh Agent on model opus first. Only a brief change and a task for Pedro stay *proposed*.

**8. File** per `skills/file-unit`, by a fresh filer agent and a script: front matter (model: the model the writer stated) on `courses/sport-psychology/SP6-<slug>.md`; the filer, staged with `python3 kit/thin.py stage filer --row W-SP6 <folder> --unit <unit> --notes <notes> --unsure <unsure> --report <report>`, writes `out/records.json` (the reading-page intro, saying what the unit is, how it was made and its known gaps, among them every reference not opened and every abstract-only claim; `STATUS`, `NEXT_UNIT`, `VERSION`, the hub `CHANGELOG` line, the case facts as `case_lines`, the flag rows, the `docs/courses-index.md` edits with a staleness row if search is on, both changelog entries, the `Object:` line); `python3 kit/thin.py insert out/records.json` inserts it and restores everything if it fails. Then `python3 kit/index_check.py` until it matches and `python3 kit/private_terms.py` prints OK.

**9. Build and verify.** `cd kit && python3 build.py` (read its last line), `python3 verify.py` (ALL CHECKS PASSED), then `python3 verify.py --shots <dir> --page read-sp6` (check the id it prints) in the background with a one-hour timeout; look at the page's shots at phone and desktop, dark and light, and at every figure's frames. A layout fault is fixed in `design/theme.css` (then `cp design/theme.css kit/shell.css`) or `kit/viz.py`, never in a page.

**10. Publish Academy once.** Before the build you publish, move the row to `docs/CHANGELOG.md`, move its entry in `docs/site-log.md` from Next to Done and save the next prompt in its row (step 11), so the published Backlog and Changelog pages are current. **Land before you publish** (`docs/method.md` §10): commit everything above, then `python3 kit/land.py land <this row> --expected <file>`; publish only after it exits 0. Right before the publish, `git fetch` and require `git rev-parse HEAD` to equal `git rev-parse origin/main` (if main has moved, `git pull --ff-only` first), rebuild that HEAD (`cd kit && python3 build.py`) and publish that build, never one built before landing. Read the artifact https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH first and compare the live page with the build you started from (`get_artifact` for the live version id; `list_files` for every file's sha256 against `sha256sum` of the start build's files, the `kit/academy/` of the commit you cloned, saved outside the repo before any build). Send only the files that differ from the live artifact's (their sha256 in `list_files`), found by script, and the shell inside the wrapper the live page carries (its first line and its closing `</body></html>`, taken from the saved live shell by script into a copy outside the repo), with `slug`, `base_version` and mode patch; read the sent files back and compare their sha256 with the build; never a new artifact, never forced. Then `./deploy.sh` once: clone `apcanario/academy` once (shallow, push access; if refused, carry on and ask Pedro once at the end), set `ACADEMY_DIR` to the clone, and confirm with `gh run` that the deployment succeeded. The publish and deploy identifiers go into the records after the publish, committed and landed again with `kit/land.py`, without republishing.

**11. Close** per `docs/method.md` §8, steps 1 to 5: the row moved to `docs/CHANGELOG.md` with the date, the models and a one-line result; its entry in `docs/site-log.md` moved from Next to Done ("SP6, Training under pressure, written"; "course SP complete" on the last unit); corrections left open go to the Corrections section, proposals to Carried proposals with their ⚠ flags; the Project copies `claude/BACKLOG-chats.md` and `claude/CHANGELOG-chats.md` rewritten, and the course's `hub.py` and `syllabus-flags.md` mirrors refreshed; `python3 kit/next_prompt.py --save` saves the prompt of W-SP7 (unit SP7).

**Reply:** what was filed where (words, figures, references opened and not opened); the fresh-check verdict and the result of each of the seven passes; the safety reader's verdict where the row has one; each mistake corrected, in a line; each flag raised, with the units it affects and whether it blocks the next unit; the private-terms result; verify's result; the publish and the deploy; the choices taken; the backlog hand-off; every proposal listed with its ⚠ flag, and every task still open for Pedro by hand (the rows under Proposed marked for him, such as P-SP1), repeated in every reply until he marks it done; then the next prompt in a code block. |
### 4d · Supply Chain Execution for Product Teams (registered 19 Nov 2026, row S-SCE0)

The fourth public course, SCE · Supply Chain Execution for Product Teams (20 units), adapted from nothing: no source units, a seed bibliography, three fictional operations and three fictional vendors (`docs/public-courses.md`; the syllabus is `docs/supply-chain-execution-syllabus.md`). The first course of the Supply Chain track. One unit per chat, in reading order, SCE1 to SCE18, then DD-SCE1, then DD-SCE2, after W-DD-SP3. `kit/next_prompt.py` prints each row's prompt from the template in `docs/supply-chain-execution-prompts.md` (`QUEUE` holds the course after SP). No safety reader. The queue stops after W-SCE6 for Pedro's read (P-SCE6, under Proposed). From S-PROMPT1 (22 Nov 2026) the rows run in bundles of four, one chat each: the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter supply-chain-execution`), the others say in which chat they run; a bundle stops before a gate (W-SCE7), and Pedro pasting the starter line there is his go on P-SCE6. Every row works the carry-forward rule (`docs/method.md` §9).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

Supply Chain Execution for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
Supply Chain Execution for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
Supply Chain Execution for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
| C-SCE | The closing corrections prompt of Supply Chain Execution for Product Teams (point 7 of the carry-forward rule, `docs/method.md` §9), filed by W-DD-SCE2 on 29 Nov 2026; replaces W-SCE-CORR | Sonnet 5.5 (thin main chat; fresh Opus 5.5 agents) | Clone apcanario/learning (shallow, push access); right after cloning run `python3 kit/land.py start C-SCE`. Row C-SCE of `docs/BACKLOG.md`: the closing correction pass of Supply Chain Execution for Product Teams (20 of 20 units written; DD-SCE2 filed by W-DD-SCE2, 29 Nov 2026), which replaces W-SCE-CORR. Thin main chat on Sonnet 5.5 (method §4); every agent a fresh Opus 5.5 agent isolated on a packet; stop if an agent states another model. Work the carry-forward rule (`docs/method.md` §9) on every open row of `courses/supply-chain-execution/notes/syllabus-flags.md` (176 rows open on 29 Nov 2026; the Corrections section of `docs/BACKLOG.md` is empty). In four groups, each change checked by a fresh Opus agent against its source and the syllabus, applied as an exact replacement, recorded, and its flag row set to resolved or left open with the reason: (1) Corrections to filed units, held for this pass: F42, F105, F107, F126, F127, F135, F141, F143, F147, F153, F154, F155, F157, F169 to F173, F191, F192, F205, F208, F209, F238, F239, F268, F281, F284, F285, F289 to F291, F305 to F308 (units SCE1, SCE2, SCE5, SCE7, SCE10, SCE11, SCE12, SCE13, SCE14, SCE15, SCE16, SCE17, SCE18, DD-SCE1; several are duplicates of F143 and F169: apply once). (2) Bibliography additions to the seed bibliography: F21, F30, F45, F51, F81, F91, F110, F118, F168, F187, F206, F257, F295, F318 and their successors. (3) Quality reviews now due (a unit named by more than 8 flags in all): SCE1 (F188), SCE5 (F264), SCE6 (F236), SCE7 (F304), SCE8 (F265), SCE10 (F266), SCE11 (F138), SCE12 (F189), SCE13 (F267), SCE14 (F190), SCE15 (F207), SCE16 (F237); each a fresh Opus 5.5 review with live search, not shown the unit's earlier checks, the packet holding every flag that names the unit (the DD-SCE2 review's packet held 8 of its 12 flags: F44, F94, F120 and F156 were missing; DD-SCE2 itself is resolved by F319). (4) Needs that a live search can close (sources that failed or were skipped with search off; search on in this row): F20, F28, F40 (WERC definitions), F22, F29, F61, F64, F65, F70, F73, F77, F78, F80, F96, F109, F112, F125, F160 to F166, F176, F177, F179, F185, F193, F195, F196, F199, F211, F213, F214, F216, F224, F229, F232, F235, F241 to F248, F253 to F255, F259, F260, F269 to F276, F293, F297, F309 to F314, F317. Pedro's decisions of 29 Nov 2026 (apply them, close the flags named): F72, F218 and F292: real logistics providers may be named only as filers or dated statements, descriptions vendor-reported, no ranking, as DD-SCE1 does; F294: the six repository and index abstracts are accepted as abstract reads; F231 and F251: no italic "Grades in this section" line, grades stay inline; F18, F94, F219, F233 and F8: official statistics (FMCSA, Census, BLS) are graded independent and marked "official statistics", an association survey that states its sample and method is independent and without them practice, one line added to SCE1's key and the units' marks aligned; F115: remove the Kellogg Insight citation from SCE9 and cite the underlying paper only; F17, F27, F123, F175 and F258 (length): the 6,000-word range stays, the overruns are accepted and recorded, no unit is cut; F277, F280, F282, F298, F299 and F316 (case register gaps): the register is left as is, the flags closed as accepted. Still open for Pedro, not for this chat: F283 and the proposals P-SCE1, P-SCE6, P-NAV3, P-DEC26 and the carried P-DEC27, P-NAV7, P-HK8, P-DEC28. Then rebuild, verify, land with `kit/land.py`, publish Academy once (artifact, then GitHub Pages) and close the row. Tone: direct, no flattery, no filler. |

Dropped 28 October 2026: S2 (`generator/build_hub.py` exists; A3 absorbs it). Replaced 31 October 2026: S6 and the Fable review of Rome batch 1 by rows R-1 to R-5 and F-1; U-4 by rows U-4 to U-15.

### 4e · Academy navigation and layout (Pedro's list of 21 Nov 2026, 17:51 to 17:57; registered by S-NAV1)

Two rows, two chats, in order. S-NAV1 (history, area homes, two-level navigation, line motion) closed on 22 Nov 2026 (`CHANGELOG.md`); S-NAV2 (desktop and tablet layouts, CSS only), written by S-NAV1 as `out/S-NAV1/S-NAV2.md`, closed on 22 Nov 2026 (`CHANGELOG.md`); what it left for Pedro is P-NAV3 and P-NAV7 to P-NAV14. They supersede P-DEC16 (closed as superseded by S-NAV1 and S-NAV2).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|

### 4g · Supply Chain Planning for Product Teams (designed 21 Nov 2026 on Fable 5.2, filed by S-INBOX1; row S-SCP0)

The fifth public course, SCP · Supply Chain Planning for Product Teams (18 units), adapted from nothing: no source units, a seed bibliography, three fictional companies and three fictional vendors (the syllabus is `docs/supply-chain-planning-syllabus.md`). The second course of the Supply Chain track. In reading order, SCP1 to SCP16, then DD-SCP1 and DD-SCP2, after W-DD-SCE2. `kit/next_prompt.py` prints each row's prompt from the template in `docs/supply-chain-planning-prompts.md` (`QUEUE` holds the course after SCE; no `HOLDS` and no `GATES` entry). No safety reader and no gate row. The rows run in bundles of four, one chat each (S-PROMPT1, 22 Nov 2026): the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter supply-chain-planning`), the others say in which chat they run; the two deep dives are the last group. Every row works the carry-forward rule (`docs/method.md` §9).

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-SCP1 | Write, fresh-check and file unit SCP1, The planning map, the words and the evidence, of Supply Chain Planning for Product Teams (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Supply Chain Planning for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-planning --bundle 4` and work what it prints in full, unattended. |
| W-SCP2 | Write, fresh-check and file unit SCP2, Demand and its data, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP1 |
| W-SCP3 | Write, fresh-check and file unit SCP3, Forecasting methods, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP1 |
| W-SCP4 | Write, fresh-check and file unit SCP4, Forecast error and what it is used for, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP1 |
| W-SCP5 | Write, fresh-check and file unit SCP5, Judgment, overrides and the demand planner, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Supply Chain Planning for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-planning --bundle 4` and work what it prints in full, unattended. |
| W-SCP6 | Write, fresh-check and file unit SCP6, Why inventory exists and how much, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP5 |
| W-SCP7 | Write, fresh-check and file unit SCP7, Replenishment, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP5 |
| W-SCP8 | Write, fresh-check and file unit SCP8, The network: stock in more than one place, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP5 |
| W-SCP9 | Write, fresh-check and file unit SCP9, Supply planning for makers, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Supply Chain Planning for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-planning --bundle 4` and work what it prints in full, unattended. |
| W-SCP10 | Write, fresh-check and file unit SCP10, Retail and distribution planning, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP9 |
| W-SCP11 | Write, fresh-check and file unit SCP11, Sales and operations planning, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP9 |
| W-SCP12 | Write, fresh-check and file unit SCP12, Where the plan meets execution, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP9 |
| W-SCP13 | Write, fresh-check and file unit SCP13, The planning system as a product, of Supply Chain Planning for Product Teams (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Supply Chain Planning for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-planning --bundle 4` and work what it prints in full, unattended. |
| W-SCP14 | Write, fresh-check and file unit SCP14, Planners as users, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP13 |
| W-SCP15 | Write, fresh-check and file unit SCP15, Buying planning software: what differs, of Supply Chain Planning for Product Teams (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP13 |
| W-SCP16 | Write, fresh-check and file unit SCP16, Capstone: one planning product memo, of Supply Chain Planning for Product Teams (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-SCP13 |
| W-DD-SCP1 | Write, fresh-check and file unit DD-SCP1, Deep dive: planning as companies have published it, of Supply Chain Planning for Product Teams (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Supply Chain Planning for Product Teams, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course supply-chain-planning --bundle 4` and work what it prints in full, unattended. |
| W-DD-SCP2 | Write, fresh-check and file unit DD-SCP2, Deep dive: the hard numbers, of Supply Chain Planning for Product Teams (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-SCP1 |

### 4h · AI in Supply Chain Execution (designed 21 Nov 2026 on Fable 5.2, filed by S-INBOX1; row S-AIE0)

The sixth public course, AIE · AI in Supply Chain Execution (14 units), adapted from nothing: no source units, a seed bibliography, the track's three fictional operations and three fictional vendors with fictional AI features (`docs/public-courses.md`; the syllabus is `docs/ai-in-supply-chain-execution-syllabus.md`). The third course of the Supply Chain track. In reading order, AIE1 to AIE13, then DD-AIE1, after W-DD-SCP2. `kit/next_prompt.py` prints each row's prompt from the template in `docs/ai-in-supply-chain-execution-prompts.md` (`QUEUE` holds the course after Supply Chain Planning; no `HOLDS` and no `GATES` entry). No safety reader and no gate row: a read by the owner sits on a bundle boundary, and starting the next chat is the go. The rows run in four bundles, one chat each (syllabus section 5; prompts document section 5, point 4): the first row of each group holds the course's starter line, the others "runs in the chat of <first row>". Every chat after the first settles the open brief-change flags first (prompts document section 5, point 6). The last chat works every correction and flag still open itself.

#### Bundle 1 · W-AIE1 to W-AIE4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AIE1 | Write, fresh-check and file unit AIE1, What counts as AI here, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
AI in Supply Chain Execution, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course ai-in-supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
| W-AIE2 | Write, fresh-check and file unit AIE2, Optimisation and rules: the AI that was already there, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE1 |
| W-AIE3 | Write, fresh-check and file unit AIE3, Prediction: what machine learning adds, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE1 |
| W-AIE4 | Write, fresh-check and file unit AIE4, Generative models and agents, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE1 |

#### Bundle 2 · W-AIE5 to W-AIE8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AIE5 | Write, fresh-check and file unit AIE5, The field evidence, read in full, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
AI in Supply Chain Execution, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course ai-in-supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
| W-AIE6 | Write, fresh-check and file unit AIE6, In the warehouse, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE5 |
| W-AIE7 | Write, fresh-check and file unit AIE7, In transport, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE5 |
| W-AIE8 | Write, fresh-check and file unit AIE8, In order management, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE5 |

#### Bundle 3 · W-AIE9 to W-AIE12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AIE9 | Write, fresh-check and file unit AIE9, The person in the loop, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
AI in Supply Chain Execution, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course ai-in-supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
| W-AIE10 | Write, fresh-check and file unit AIE10, Risk, rules and accountability, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE9 |
| W-AIE11 | Write, fresh-check and file unit AIE11, Reading an AI claim, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE9 |
| W-AIE12 | Write, fresh-check and file unit AIE12, Money and the pilot, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE9 |

#### Bundle 4 · W-AIE13, W-DD-AIE1 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AIE13 | Write, fresh-check and file unit AIE13, Capstone: one feature, argued, of AI in Supply Chain Execution (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
AI in Supply Chain Execution, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course ai-in-supply-chain-execution --bundle 4` and work what it prints in full, unattended. |
| W-DD-AIE1 | Write, fresh-check and file unit DD-AIE1, Deep dive: algorithmic management on the floor, of AI in Supply Chain Execution (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AIE13 |

### 4i · Managing an Athlete's Career (designed 21 Nov 2026 on Fable 5.2, filed by S-INBOX1; row S-AC0)

The seventh public course, AC · Managing an Athlete's Career (18 units: 15 core, 3 deep dives), adapted from nothing: no source units, a seed bibliography, Sport Psychology for Coaches' three athletes with a commercial layer as the case (`docs/public-courses.md`; the syllabus is `docs/athlete-career-syllabus.md`). The second course of the Sports track. In writing order, AC1 to AC15, then DD-AC2, DD-AC1 and DD-AC3, after W-DD-AIE1. `kit/next_prompt.py` prints each row's prompt from the template in `docs/athlete-career-prompts.md` (`QUEUE` holds the course after AI in Supply Chain Execution; no `HOLDS` and no `GATES` entry). No gate row and no review row: a read by the owner sits on a bundle boundary, and starting the next chat is the go. The rows run in five bundles, one chat each (syllabus section 5; prompts document section 5): the first row of each group holds the course's starter line, the others "runs in the chat of <first row>". The last chat works every correction and flag still open itself.

#### Bundle 1 · W-AC1 to W-AC4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AC1 | Write, fresh-check and file unit AC1, The job, the map and the evidence, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Managing an Athlete's Career, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course athlete-career --bundle 4` and work what it prints in full, unattended. |
| W-AC2 | Write, fresh-check and file unit AC2, Three hats: coach, sponsor, representative, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC1 |
| W-AC3 | Write, fresh-check and file unit AC3, The rules that bind what an athlete may sell, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC1 |
| W-AC4 | Write, fresh-check and file unit AC4, The minor first, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC1 |

#### Bundle 2 · W-AC5 to W-AC8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AC5 | Write, fresh-check and file unit AC5, Funding and the season's money, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Managing an Athlete's Career, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course athlete-career --bundle 4` and work what it prints in full, unattended. |
| W-AC6 | Write, fresh-check and file unit AC6, What the athlete has to sell, of Managing an Athlete's Career (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC5 |
| W-AC7 | Write, fresh-check and file unit AC7, Building marketability without building a persona, of Managing an Athlete's Career (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC5 |
| W-AC8 | Write, fresh-check and file unit AC8, What a sponsor buys, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC5 |

#### Bundle 3 · W-AC9 to W-AC12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AC9 | Write, fresh-check and file unit AC9, Being the sponsor: a small brand's athlete programme, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Managing an Athlete's Career, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course athlete-career --bundle 4` and work what it prints in full, unattended. |
| W-AC10 | Write, fresh-check and file unit AC10, Finding other sponsors for the athlete, of Managing an Athlete's Career (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC9 |
| W-AC11 | Write, fresh-check and file unit AC11, Closing and keeping a sponsor, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC9 |
| W-AC12 | Write, fresh-check and file unit AC12, Contracts and image rights as questions, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC9 |

#### Bundle 4 · W-AC13 to W-AC15 and W-DD-AC2

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-AC13 | Write, fresh-check and file unit AC13, Agents: the profession, the handover, and where your help stops, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Managing an Athlete's Career, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course athlete-career --bundle 4` and work what it prints in full, unattended. |
| W-AC14 | Write, fresh-check and file unit AC14, The career alongside and after sport, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC13 |
| W-AC15 | Write, fresh-check and file unit AC15, Capstone: the one-year career plan, of Managing an Athlete's Career (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC13 |
| W-DD-AC2 | Write, fresh-check and file unit DD-AC2, Deep dive: hard numbers, what the money is, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-AC13 |

#### Bundle 5 · W-DD-AC1, W-DD-AC3 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-AC1 | Write, fresh-check and file unit DD-AC1, Deep dive: comparables, documented careers below the agency level, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Managing an Athlete's Career, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course athlete-career --bundle 4` and work what it prints in full, unattended. |
| W-DD-AC3 | Write, fresh-check and file unit DD-AC3, Deep dive: Portugal, end to end, of Managing an Athlete's Career (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-AC1 |

### 4j · Egyptian history and mythology (designed 21 Nov 2026 on Fable 5.2, filed by S-INBOX1; row S-EG0)

The third course of Personal Mythology, EG · Egyptian history and mythology (78 modules: 57 core in twelve syllabus units, 21 in three deep dives), private, on the History track, registered by S-EG0 as a markdown course (`courses/egypt/`; the syllabus is `docs/egypt-syllabus.md`). Written under the source-credibility floor: no source units, a seed bibliography, no case register. In writing order, which is the code order, EG1 to EG57, then DD-EG1 to DD-EG21, after W-DD-AC3. `kit/next_prompt.py` prints each row's prompt from the template in `docs/egypt-prompts.md` (`QUEUE` holds the course after Managing an Athlete's Career; no `HOLDS` and no `GATES` entry). No gate row and no review row: a read by the owner sits on a bundle boundary (after bundle 1 and after bundle 15), and starting the next chat is the go. The rows run in twenty bundles, one chat each, grouped as the prompts document's section 0 lists them: the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter egypt`), the others "runs in the chat of <first row>"; the last chat works the closing corrections.


#### Bundle 1 · W-EG1, W-EG2, W-EG3, W-EG4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG3 | Write, fresh-check and file unit EG3, The timeline spine and how the dates are made, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG4 | Write, fresh-check and file unit EG4, Predynastic Egypt, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG1 |

#### Bundle 2 · W-EG5, W-EG6, W-EG7, W-EG8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG5 | Write, fresh-check and file unit EG5, Unification and Narmer, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG6 | Write, fresh-check and file unit EG6, The first two dynasties, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG5 |
| W-EG7 | Write, fresh-check and file unit EG7, Kingship: the idea that held three thousand years, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG5 |
| W-EG8 | Write, fresh-check and file unit EG8, Djoser and the Third Dynasty, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG5 |

#### Bundle 3 · W-EG9, W-EG10, W-EG11, W-EG12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG9 | Write, fresh-check and file unit EG9, The Fourth Dynasty: Sneferu to Menkaure, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG10 | Write, fresh-check and file unit EG10, The Fifth and Sixth Dynasties, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG9 |
| W-EG11 | Write, fresh-check and file unit EG11, How the Old Kingdom worked, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG9 |
| W-EG12 | Write, fresh-check and file unit EG12, The end of the Old Kingdom and the First Intermediate Period, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG9 |

#### Bundle 4 · W-EG13, W-EG14, W-EG15, W-EG16

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG13 | Write, fresh-check and file unit EG13, Reunification and the Twelfth Dynasty, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG14 | Write, fresh-check and file unit EG14, The Middle Kingdom state: forts, towns and foreigners, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG13 |
| W-EG15 | Write, fresh-check and file unit EG15, The classical literature, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG13 |
| W-EG16 | Write, fresh-check and file unit EG16, The Second Intermediate Period, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG13 |

#### Bundle 5 · W-EG17, W-EG18, W-EG19, W-EG20

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG17 | Write, fresh-check and file unit EG17, Ahmose and the making of the New Kingdom, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG18 | Write, fresh-check and file unit EG18, Hatshepsut, of Egyptian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG17 |
| W-EG19 | Write, fresh-check and file unit EG19, Thutmose III and the empire, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG17 |
| W-EG20 | Write, fresh-check and file unit EG20, Amenhotep III: Egypt at its height, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG17 |

#### Bundle 6 · W-EG21, W-EG22, W-EG23, W-EG24

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG21 | Write, fresh-check and file unit EG21, Akhenaten to Horemheb: the core account, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG22 | Write, fresh-check and file unit EG22, Seti I and Ramesses II, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG21 |
| W-EG23 | Write, fresh-check and file unit EG23, Merneptah, the Libyans and the Exodus question, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG21 |
| W-EG24 | Write, fresh-check and file unit EG24, Ramesses III and the Sea Peoples, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG21 |

#### Bundle 7 · W-EG25, W-EG26, W-EG27, W-EG28

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG25 | Write, fresh-check and file unit EG25, Deir el-Medina, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG26 | Write, fresh-check and file unit EG26, The end of the New Kingdom, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG25 |
| W-EG27 | Write, fresh-check and file unit EG27, The Third Intermediate Period, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG25 |
| W-EG28 | Write, fresh-check and file unit EG28, Kush and the Twenty-fifth Dynasty, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG25 |

#### Bundle 8 · W-EG29, W-EG30, W-EG31, W-EG32

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG29 | Write, fresh-check and file unit EG29, The Saite renaissance, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG30 | Write, fresh-check and file unit EG30, Persian Egypt and the last native kings, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG29 |
| W-EG31 | Write, fresh-check and file unit EG31, Herodotus in Egypt: Book 2 as a source, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG29 |
| W-EG32 | Write, fresh-check and file unit EG32, The Ptolemies from the Egyptian side, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG29 |

#### Bundle 9 · W-EG33, W-EG34, W-EG35, W-EG36

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG33 | Write, fresh-check and file unit EG33, Two cultures in one country, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG34 | Write, fresh-check and file unit EG34, Cleopatra VII and the Roman conquest, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG33 |
| W-EG35 | Write, fresh-check and file unit EG35, Roman Egypt and the end of the old religion, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG33 |
| W-EG36 | Write, fresh-check and file unit EG36, What Egyptian religion was, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG33 |

#### Bundle 10 · W-EG37, W-EG38, W-EG39, W-EG40

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG37 | Write, fresh-check and file unit EG37, The cosmogonies, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG38 | Write, fresh-check and file unit EG38, The gods: a field guide, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG37 |
| W-EG39 | Write, fresh-check and file unit EG39, Osiris, Isis, Seth and Horus, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG37 |
| W-EG40 | Write, fresh-check and file unit EG40, The sun's journey and the myths of Re, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG37 |

#### Bundle 11 · W-EG41, W-EG42, W-EG43, W-EG44

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG41 | Write, fresh-check and file unit EG41, Ma'at, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG42 | Write, fresh-check and file unit EG42, The person and the dead, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG41 |
| W-EG43 | Write, fresh-check and file unit EG43, Mummification, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG41 |
| W-EG44 | Write, fresh-check and file unit EG44, The afterlife: judgement and the Field of Reeds, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG41 |

#### Bundle 12 · W-EG45, W-EG46, W-EG47, W-EG48

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG45 | Write, fresh-check and file unit EG45, Tombs, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG46 | Write, fresh-check and file unit EG46, Tutankhamun's tomb, of Egyptian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG45 |
| W-EG47 | Write, fresh-check and file unit EG47, The temple: the house of the god, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG45 |
| W-EG48 | Write, fresh-check and file unit EG48, Priests and the god's estate, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG45 |

#### Bundle 13 · W-EG49, W-EG50, W-EG51, W-EG52

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG49 | Write, fresh-check and file unit EG49, Personal religion and magic, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG50 | Write, fresh-check and file unit EG50, Family, women, law and work, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG49 |
| W-EG51 | Write, fresh-check and file unit EG51, Grain, beer and the economy, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG49 |
| W-EG52 | Write, fresh-check and file unit EG52, Number, sky and body: Egyptian knowledge, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG49 |

#### Bundle 14 · W-EG53, W-EG54, W-EG55, W-EG56

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG53 | Write, fresh-check and file unit EG53, The scripts and the decipherment, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-EG54 | Write, fresh-check and file unit EG54, Reading a cartouche, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG53 |
| W-EG55 | Write, fresh-check and file unit EG55, Reading Egyptian art, a site and a museum, of Egyptian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG53 |
| W-EG56 | Write, fresh-check and file unit EG56, Reception: how Egypt reached you, of Egyptian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG53 |

#### Bundle 15 · W-EG57, W-DD-EG1, W-DD-EG2, W-DD-EG3

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-EG57 | Write, fresh-check and file unit EG57, Capstone: the whole thing in one sitting, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG1 | Write, fresh-check and file unit DD-EG1, From mastaba to true pyramid, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG57 |
| W-DD-EG2 | Write, fresh-check and file unit DD-EG2, Quarry, river and harbour, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG57 |
| W-DD-EG3 | Write, fresh-check and file unit DD-EG3, Raising the stone: ramps and their rivals, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-EG57 |

#### Bundle 16 · W-DD-EG4, W-DD-EG5, W-DD-EG6, W-DD-EG7

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-EG4 | Write, fresh-check and file unit DD-EG4, Who built them: the workers' town, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG5 | Write, fresh-check and file unit DD-EG5, Inside the Great Pyramid, of Egyptian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG4 |
| W-DD-EG6 | Write, fresh-check and file unit DD-EG6, The complex and its meaning, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG4 |
| W-DD-EG7 | Write, fresh-check and file unit DD-EG7, After Giza, and what is still unknown, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG4 |

#### Bundle 17 · W-DD-EG8, W-DD-EG9, W-DD-EG10, W-DD-EG11

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-EG8 | Write, fresh-check and file unit DD-EG8, Before the break: Amenhotep III and the sun, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG9 | Write, fresh-check and file unit DD-EG9, The revolution year by year, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG8 |
| W-DD-EG10 | Write, fresh-check and file unit DD-EG10, The theology of the Aten, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG8 |
| W-DD-EG11 | Write, fresh-check and file unit DD-EG11, Akhetaten: the city, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG8 |

#### Bundle 18 · W-DD-EG12, W-DD-EG13, W-DD-EG14, W-DD-EG15

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-EG12 | Write, fresh-check and file unit DD-EG12, The Amarna letters, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG13 | Write, fresh-check and file unit DD-EG13, Art, Nefertiti and the succession puzzle, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG12 |
| W-DD-EG14 | Write, fresh-check and file unit DD-EG14, Aftermath and afterlives, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG12 |
| W-DD-EG15 | Write, fresh-check and file unit DD-EG15, The Pyramid Texts, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG12 |

#### Bundle 19 · W-DD-EG16, W-DD-EG17, W-DD-EG18, W-DD-EG19

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-EG16 | Write, fresh-check and file unit DD-EG16, The Coffin Texts, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG17 | Write, fresh-check and file unit DD-EG17, The Book of the Dead: how it was made, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG16 |
| W-DD-EG18 | Write, fresh-check and file unit DD-EG18, The Book of the Dead: reading it, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG16 |
| W-DD-EG19 | Write, fresh-check and file unit DD-EG19, The books of the netherworld, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG16 |

#### Bundle 20 · W-DD-EG20, W-DD-EG21 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-EG20 | Write, fresh-check and file unit DD-EG20, The last afterlife texts, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Egyptian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course egypt --bundle 4` and work what it prints in full, unattended. |
| W-DD-EG21 | Write, fresh-check and file unit DD-EG21, What the Egyptians expected of death: the synthesis, of Egyptian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-EG20 |

### 4k · Persian history and mythology (designed 13 Dec 2026 on Fable 5.2 by S-HIST0, filed under `inbox/persia/`; registered by S-PE0, 13 Dec 2026)

The fourth course of Personal Mythology, PE · Persian history and mythology (65 modules: 53 core in ten syllabus units, 12 in two deep dives), private, on the History track, registered by S-PE0 as a markdown course (`courses/persia/`; the syllabus is `docs/persia-syllabus.md`). Written under the source-credibility floor: no source units, a seed bibliography, no case register. In writing order, which is the code order, PE1 to PE53, then DD-PE1 to DD-PE12, after W-DD-EG21. `kit/next_prompt.py` prints each row's prompt from the template in `docs/persia-prompts.md` (`QUEUE` holds the course after Egyptian history and mythology; no `HOLDS` and no `GATES` entry). No gate row and no review row: a read by the owner sits on a bundle boundary (after bundle 1 and after bundle 14), and starting the next chat is the go. The rows run in seventeen bundles, one chat each, grouped as the prompts document's section 0 lists them: the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter persia`), the others "runs in the chat of <first row>"; the last chat works the closing corrections.

#### Bundle 1 · W-PE1, W-PE2, W-PE3, W-PE4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE1 | Write, fresh-check and file unit PE1, How we know anything: the sources and the evidence key, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE2 | Write, fresh-check and file unit PE2, The land, the peoples and the names, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE1 |
| W-PE3 | Write, fresh-check and file unit PE3, The timeline spine and how the dates are made, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE1 |
| W-PE4 | Write, fresh-check and file unit PE4, Elam, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE1 |

#### Bundle 2 · W-PE5, W-PE6, W-PE7, W-PE8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE5 | Write, fresh-check and file unit PE5, The Iranians arrive: Indo-Iranians and the Medes, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE6 | Write, fresh-check and file unit PE6, Anshan, the Teispids and the young Cyrus, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE5 |
| W-PE7 | Write, fresh-check and file unit PE7, Cyrus: Media, Lydia and Babylon, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE5 |
| W-PE8 | Write, fresh-check and file unit PE8, The Cyrus Cylinder and the Cyrus of tradition, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE5 |

#### Bundle 3 · W-PE9, W-PE10, W-PE11, W-PE12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE9 | Write, fresh-check and file unit PE9, Cambyses and Egypt, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE10 | Write, fresh-check and file unit PE10, Darius and Bisotun, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE9 |
| W-PE11 | Write, fresh-check and file unit PE11, Darius's empire in action, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE9 |
| W-PE12 | Write, fresh-check and file unit PE12, Kingship and royal ideology, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE9 |

#### Bundle 4 · W-PE13, W-PE14, W-PE15, W-PE16

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE13 | Write, fresh-check and file unit PE13, The royal cities: Pasargadae, Susa, Persepolis, Ecbatana, Babylon, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE14 | Write, fresh-check and file unit PE14, The Persepolis archives: an empire in rations, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE13 |
| W-PE15 | Write, fresh-check and file unit PE15, Satraps, roads, tribute and the army, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE13 |
| W-PE16 | Write, fresh-check and file unit PE16, The peoples of the empire, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE13 |

#### Bundle 5 · W-PE17, W-PE18, W-PE19, W-PE20

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE17 | Write, fresh-check and file unit PE17, Court, women and household, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE18 | Write, fresh-check and file unit PE18, The Greek writers on Persia, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE17 |
| W-PE19 | Write, fresh-check and file unit PE19, The Greek wars from the Persian side, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE17 |
| W-PE20 | Write, fresh-check and file unit PE20, Xerxes, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE17 |

#### Bundle 6 · W-PE21, W-PE22, W-PE23, W-PE24

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE21 | Write, fresh-check and file unit PE21, Artaxerxes I to Artaxerxes II, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE22 | Write, fresh-check and file unit PE22, The last Achaemenids and Alexander, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE21 |
| W-PE23 | Write, fresh-check and file unit PE23, Seleucid Iran and the kings of Persis, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE21 |
| W-PE24 | Write, fresh-check and file unit PE24, The rise of the Arsacids, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE21 |

#### Bundle 7 · W-PE25, W-PE26, W-PE27, W-PE28

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE25 | Write, fresh-check and file unit PE25, Parthia and Rome, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE26 | Write, fresh-check and file unit PE26, The Parthian state and its culture, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE25 |
| W-PE27 | Write, fresh-check and file unit PE27, Ardashir and the making of the Sasanian state, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE25 |
| W-PE28 | Write, fresh-check and file unit PE28, Shapur I: Rome, the captives and the great inscription, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE25 |

#### Bundle 8 · W-PE29, W-PE30, W-PE31, W-PE32

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE29 | Write, fresh-check and file unit PE29, Kerdir, Mani and the religion of the state, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE30 | Write, fresh-check and file unit PE30, The fourth and fifth centuries: Shapur II to Peroz, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE29 |
| W-PE31 | Write, fresh-check and file unit PE31, Kavad, Mazdak and Khosrow I, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE29 |
| W-PE32 | Write, fresh-check and file unit PE32, Khosrow II and the last great war, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE29 |

#### Bundle 9 · W-PE33, W-PE34, W-PE35, W-PE36

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE33 | Write, fresh-check and file unit PE33, The Arab conquest and the end of the empire, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE34 | Write, fresh-check and file unit PE34, Sasanian society and court culture, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE33 |
| W-PE35 | Write, fresh-check and file unit PE35, Zarathustra: the man and the problem of his date, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE33 |
| W-PE36 | Write, fresh-check and file unit PE36, The Avesta: what it is and how it reached us, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE33 |

#### Bundle 10 · W-PE37, W-PE38, W-PE39, W-PE40

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE37 | Write, fresh-check and file unit PE37, The Gathas, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE38 | Write, fresh-check and file unit PE38, The divine beings: Ahura Mazda, the Amesha Spentas and the yazatas, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE37 |
| W-PE39 | Write, fresh-check and file unit PE39, Cosmos: creation, the two spirits and the world-year, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE37 |
| W-PE40 | Write, fresh-check and file unit PE40, Death, judgement and the end of the world, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE37 |

#### Bundle 11 · W-PE41, W-PE42, W-PE43, W-PE44

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE41 | Write, fresh-check and file unit PE41, Practice: fire, purity, priests and the dead, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE42 | Write, fresh-check and file unit PE42, Were the Achaemenids Zoroastrians?, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE41 |
| W-PE43 | Write, fresh-check and file unit PE43, The rivals: Zurvan, Mani and Mazdak, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE41 |
| W-PE44 | Write, fresh-check and file unit PE44, The Pahlavi books and the survival of the religion, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE41 |

#### Bundle 12 · W-PE45, W-PE46, W-PE47, W-PE48

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE45 | Write, fresh-check and file unit PE45, The first kings: Gayomart to Jamshid, Zahhak and Feridun, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE46 | Write, fresh-check and file unit PE46, The Kayanians and the wars with Turan, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE45 |
| W-PE47 | Write, fresh-check and file unit PE47, Rostam and the Sistan cycle, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE45 |
| W-PE48 | Write, fresh-check and file unit PE48, From the Book of Lords to Ferdowsi, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE45 |

#### Bundle 13 · W-PE49, W-PE50, W-PE51, W-PE52

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE49 | Write, fresh-check and file unit PE49, The Shahnameh as history, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-PE50 | Write, fresh-check and file unit PE50, The scripts and the decipherment, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE49 |
| W-PE51 | Write, fresh-check and file unit PE51, Reading Persian art, a site and a museum, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE49 |
| W-PE52 | Write, fresh-check and file unit PE52, Reception: how Persia reached you, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE49 |

#### Bundle 14 · W-PE53, W-DD-PE1, W-DD-PE2, W-DD-PE3

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-PE53 | Write, fresh-check and file unit PE53, Capstone: the whole thing in one sitting, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-DD-PE1 | Write, fresh-check and file unit DD-PE1, The terrace and how it was built, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE53 |
| W-DD-PE2 | Write, fresh-check and file unit DD-PE2, The Apadana and its reliefs, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE53 |
| W-DD-PE3 | Write, fresh-check and file unit DD-PE3, The palaces, the Treasury and the tombs, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-PE53 |

#### Bundle 15 · W-DD-PE4, W-DD-PE5, W-DD-PE6, W-DD-PE7

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-PE4 | Write, fresh-check and file unit DD-PE4, The archives in depth, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-DD-PE5 | Write, fresh-check and file unit DD-PE5, The burning, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE4 |
| W-DD-PE6 | Write, fresh-check and file unit DD-PE6, Rediscovery, excavation and what is still unknown: the synthesis, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE4 |
| W-DD-PE7 | Write, fresh-check and file unit DD-PE7, The poem as a made thing, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE4 |

#### Bundle 16 · W-DD-PE8, W-DD-PE9, W-DD-PE10, W-DD-PE11

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-PE8 | Write, fresh-check and file unit DD-PE8, Zahhak, Kaveh and Feridun, read closely, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |
| W-DD-PE9 | Write, fresh-check and file unit DD-PE9, Rostam and Sohrab, read closely, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE8 |
| W-DD-PE10 | Write, fresh-check and file unit DD-PE10, Siyavash, read closely, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE8 |
| W-DD-PE11 | Write, fresh-check and file unit DD-PE11, Rostam and Esfandiyar, read closely, of Persian history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-PE8 |

#### Bundle 17 · W-DD-PE12 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-PE12 | Write, fresh-check and file unit DD-PE12, The Shahnameh after Ferdowsi: the synthesis, of Persian history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended. |

### 4l · Viking and Norse history and mythology (designed 13 Dec 2026 on Fable 5.2 by S-HIST0, filed under `inbox/norse/`; registered by S-NS0, 13 Dec 2026)

The fifth course of Personal Mythology, NS · Viking and Norse history and mythology (67 modules: 55 core in eleven syllabus units, 12 in two deep dives), private, on the History track, registered by S-NS0 as a markdown course (`courses/norse/`; the syllabus is `docs/norse-syllabus.md`). Written under the source-credibility floor: no source units, a seed bibliography, no case register. In writing order, which is the code order, NS1 to NS55, then DD-NS1 to DD-NS12, after W-DD-PE12. `kit/next_prompt.py` prints each row's prompt from the template in `docs/norse-prompts.md` (`QUEUE` holds the course after Persian history and mythology; no `HOLDS` and no `GATES` entry). No gate row and no review row: a read by the owner sits on a bundle boundary (after bundle 1 and after bundle 14), and starting the next chat is the go. The rows run in seventeen bundles, one chat each, grouped as the prompts document's section 0 lists them: the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter norse`), the others "runs in the chat of <first row>"; the last chat works the closing corrections.

#### Bundle 1 · W-NS1, W-NS2, W-NS3, W-NS4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS2 | Write, fresh-check and file unit NS2, The lands, the sea, the peoples and the names, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS3 | Write, fresh-check and file unit NS3, The timeline spine and how the dates are made, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS1 |
| W-NS4 | Write, fresh-check and file unit NS4, The Bronze and early Iron Age north, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS1 |

#### Bundle 2 · W-NS5, W-NS6, W-NS7, W-NS8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS5 | Write, fresh-check and file unit NS5, The Migration and Vendel periods, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS6 | Write, fresh-check and file unit NS6, Runes, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS5 |
| W-NS7 | Write, fresh-check and file unit NS7, Why the Viking Age happened, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS5 |
| W-NS8 | Write, fresh-check and file unit NS8, Ships and seafaring, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS5 |

#### Bundle 3 · W-NS9, W-NS10, W-NS11, W-NS12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS9 | Write, fresh-check and file unit NS9, The first raids: Britain and Ireland to 850, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS10 | Write, fresh-check and file unit NS10, Francia and the Continent, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS9 |
| W-NS11 | Write, fresh-check and file unit NS11, The Great Army and the Danelaw, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS9 |
| W-NS12 | Write, fresh-check and file unit NS12, Ireland, Scotland and the Isles, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS9 |

#### Bundle 4 · W-NS13, W-NS14, W-NS15, W-NS16

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS13 | Write, fresh-check and file unit NS13, The Rus and the eastern roads, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS14 | Write, fresh-check and file unit NS14, Byzantium, the Caliphate and the silver, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS13 |
| W-NS15 | Write, fresh-check and file unit NS15, The North Atlantic: Faroe and Iceland, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS13 |
| W-NS16 | Write, fresh-check and file unit NS16, Greenland and Vinland, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS13 |

#### Bundle 5 · W-NS17, W-NS18, W-NS19, W-NS20

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS17 | Write, fresh-check and file unit NS17, Kings, chieftains and the thing, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS18 | Write, fresh-check and file unit NS18, Farm, household and slavery, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS17 |
| W-NS19 | Write, fresh-check and file unit NS19, Women and gender, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS17 |
| W-NS20 | Write, fresh-check and file unit NS20, Towns and trade, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS17 |

#### Bundle 6 · W-NS21, W-NS22, W-NS23, W-NS24

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS21 | Write, fresh-check and file unit NS21, War: weapons, warriors and fortresses, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS22 | Write, fresh-check and file unit NS22, Art and craft, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS21 |
| W-NS23 | Write, fresh-check and file unit NS23, Death and burial, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS21 |
| W-NS24 | Write, fresh-check and file unit NS24, Denmark: Jelling and Harald Bluetooth, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS21 |

#### Bundle 7 · W-NS25, W-NS26, W-NS27, W-NS28

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS25 | Write, fresh-check and file unit NS25, Norway: from Harald Fairhair to Saint Olaf, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS26 | Write, fresh-check and file unit NS26, Sweden: Svear, Götar and the rune stones, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS25 |
| W-NS27 | Write, fresh-check and file unit NS27, The conversion, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS25 |
| W-NS28 | Write, fresh-check and file unit NS28, Cnut and the North Sea empire, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS25 |

#### Bundle 8 · W-NS29, W-NS30, W-NS31, W-NS32

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS29 | Write, fresh-check and file unit NS29, 1066 and the ends of the Viking Age, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS30 | Write, fresh-check and file unit NS30, Iceland: the commonwealth that wrote it down, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS29 |
| W-NS31 | Write, fresh-check and file unit NS31, The Poetic Edda, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS29 |
| W-NS32 | Write, fresh-check and file unit NS32, Skaldic poetry and the kenning, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS29 |

#### Bundle 9 · W-NS33, W-NS34, W-NS35, W-NS36

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS33 | Write, fresh-check and file unit NS33, Snorri Sturluson and the Prose Edda, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS34 | Write, fresh-check and file unit NS34, The sagas as sources, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS33 |
| W-NS35 | Write, fresh-check and file unit NS35, The outside witnesses, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS33 |
| W-NS36 | Write, fresh-check and file unit NS36, What Norse religion was, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS33 |

#### Bundle 10 · W-NS37, W-NS38, W-NS39, W-NS40

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS37 | Write, fresh-check and file unit NS37, Creation: Ginnungagap, Ymir and the first people, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS38 | Write, fresh-check and file unit NS38, Yggdrasil and the shape of the world, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS37 |
| W-NS39 | Write, fresh-check and file unit NS39, Odin, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS37 |
| W-NS40 | Write, fresh-check and file unit NS40, Thor, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS37 |

#### Bundle 11 · W-NS41, W-NS42, W-NS43, W-NS44

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS41 | Write, fresh-check and file unit NS41, Loki, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS42 | Write, fresh-check and file unit NS42, Freyr, Freyja, Njord and the Vanir, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS41 |
| W-NS43 | Write, fresh-check and file unit NS43, The other gods and goddesses: a field guide, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS41 |
| W-NS44 | Write, fresh-check and file unit NS44, Giants, dwarfs, elves, dísir, norns and valkyries, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS41 |

#### Bundle 12 · W-NS45, W-NS46, W-NS47, W-NS48

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS45 | Write, fresh-check and file unit NS45, The death of Baldr, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS46 | Write, fresh-check and file unit NS46, Ragnarok, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS45 |
| W-NS47 | Write, fresh-check and file unit NS47, Cult: sacrifice, halls and sacred places, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS45 |
| W-NS48 | Write, fresh-check and file unit NS48, Seiðr, magic and the Sámi neighbours, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS45 |

#### Bundle 13 · W-NS49, W-NS50, W-NS51, W-NS52

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS49 | Write, fresh-check and file unit NS49, Death and the afterlife, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS50 | Write, fresh-check and file unit NS50, Fate, honour and wisdom: the Hávamál and the heroic ethic, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS49 |
| W-NS51 | Write, fresh-check and file unit NS51, Sigurd and the Volsungs, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS49 |
| W-NS52 | Write, fresh-check and file unit NS52, The other heroes: Helgi, Völund, Starkad and Ragnar, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS49 |

#### Bundle 14 · W-NS53, W-NS54, W-NS55, W-DD-NS1

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-NS53 | Write, fresh-check and file unit NS53, Reception: how the Vikings reached you, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-NS54 | Write, fresh-check and file unit NS54, Reading a rune stone, a site and a museum, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS53 |
| W-NS55 | Write, fresh-check and file unit NS55, Capstone: the whole thing in one sitting, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS53 |
| W-DD-NS1 | Write, fresh-check and file unit DD-NS1, Building a Viking ship, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-NS53 |

#### Bundle 15 · W-DD-NS2, W-DD-NS3, W-DD-NS4, W-DD-NS5

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-NS2 | Write, fresh-check and file unit DD-NS2, Sailing and navigating, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-DD-NS3 | Write, fresh-check and file unit DD-NS3, Oseberg, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS2 |
| W-DD-NS4 | Write, fresh-check and file unit DD-NS4, Gokstad, Tune, Ladby and the wider family, of Viking and Norse history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS2 |
| W-DD-NS5 | Write, fresh-check and file unit DD-NS5, Skuldelev, Roskilde and the ships that worked, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS2 |

#### Bundle 16 · W-DD-NS6, W-DD-NS7, W-DD-NS8, W-DD-NS9

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-NS6 | Write, fresh-check and file unit DD-NS6, The ship in the mind: the synthesis, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-DD-NS7 | Write, fresh-check and file unit DD-NS7, How a saga works, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS6 |
| W-DD-NS8 | Write, fresh-check and file unit DD-NS8, Egil's saga, read closely, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS6 |
| W-DD-NS9 | Write, fresh-check and file unit DD-NS9, Njál's saga, read closely, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS6 |

#### Bundle 17 · W-DD-NS10, W-DD-NS11, W-DD-NS12 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-NS10 | Write, fresh-check and file unit DD-NS10, Laxdæla saga and Gísli's saga, read closely, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Viking and Norse history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course norse --bundle 4` and work what it prints in full, unattended. |
| W-DD-NS11 | Write, fresh-check and file unit DD-NS11, The Vinland sagas and Heimskringla, read as history, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS10 |
| W-DD-NS12 | Write, fresh-check and file unit DD-NS12, What the sagas are evidence for: the synthesis, of Viking and Norse history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-NS10 |

### 4m · Celtic history and mythology (designed 13 Dec 2026 on Fable 5.2 by S-HIST0, filed under `inbox/celts/`; registered by S-CE0, 13 Dec 2026)

The sixth course of Personal Mythology, CE · Celtic history and mythology (61 modules: 49 core in ten syllabus units, 12 in two deep dives), private, on the History track, registered by S-CE0 as a markdown course (`courses/celts/`; the syllabus is `docs/celts-syllabus.md`). Written under the source-credibility floor: no source units, a seed bibliography, no case register. In writing order, which is the code order, CE1 to CE49, then DD-CE1 to DD-CE12, after W-DD-NS12. `kit/next_prompt.py` prints each row's prompt from the template in `docs/celts-prompts.md` (`QUEUE` holds the course after Viking and Norse history and mythology; no `HOLDS` and no `GATES` entry). No gate row and no review row: a read by the owner sits on a bundle boundary (after bundle 1 and after bundle 13), and starting the next chat is the go. The rows run in sixteen bundles, one chat each, grouped as the prompts document's section 0 lists them: the first row of each group holds the course's starter line (`python3 kit/next_prompt.py --starter celts`), the others "runs in the chat of <first row>"; the last chat works the closing corrections.

#### Bundle 1 · W-CE1, W-CE2, W-CE3, W-CE4

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE1 | Write, fresh-check and file unit CE1, How we know anything: three kinds of evidence and the evidence key, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE2 | Write, fresh-check and file unit CE2, The word Celt, the languages, the lands and the names, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE1 |
| W-CE3 | Write, fresh-check and file unit CE3, The timeline spine and how the dates are made, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE1 |
| W-CE4 | Write, fresh-check and file unit CE4, Where the Celtic languages came from, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE1 |

#### Bundle 2 · W-CE5, W-CE6, W-CE7, W-CE8

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE5 | Write, fresh-check and file unit CE5, Hallstatt: salt, princes and the Mediterranean, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE6 | Write, fresh-check and file unit CE6, La Tène: the art and the warrior, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE5 |
| W-CE7 | Write, fresh-check and file unit CE7, The migrations: Italy, Rome, Delphi and Galatia, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE5 |
| W-CE8 | Write, fresh-check and file unit CE8, The Celts of Iberia, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE5 |

#### Bundle 3 · W-CE9, W-CE10, W-CE11, W-CE12

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE9 | Write, fresh-check and file unit CE9, Oppida, coins and the late Iron Age, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE10 | Write, fresh-check and file unit CE10, The Greek and Roman writers on the Celts, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE9 |
| W-CE11 | Write, fresh-check and file unit CE11, Gaul before Caesar, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE9 |
| W-CE12 | Write, fresh-check and file unit CE12, Caesar's war from the Gallic side, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE9 |

#### Bundle 4 · W-CE13, W-CE14, W-CE15, W-CE16

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE13 | Write, fresh-check and file unit CE13, Roman Gaul and the long life of Gaulish, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE14 | Write, fresh-check and file unit CE14, The druids: the core account, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE13 |
| W-CE15 | Write, fresh-check and file unit CE15, The gods and cult of Gaul and Britain, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE13 |
| W-CE16 | Write, fresh-check and file unit CE16, Iron Age Britain, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE13 |

#### Bundle 5 · W-CE17, W-CE18, W-CE19, W-CE20

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE17 | Write, fresh-check and file unit CE17, The Roman conquest from the British side, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE18 | Write, fresh-check and file unit CE18, Roman Britain and what stayed British, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE17 |
| W-CE19 | Write, fresh-check and file unit CE19, Iron Age Ireland, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE17 |
| W-CE20 | Write, fresh-check and file unit CE20, The Britons after Rome, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE17 |

#### Bundle 6 · W-CE21, W-CE22, W-CE23, W-CE24

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE21 | Write, fresh-check and file unit CE21, Patrick and the conversion of Ireland, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE22 | Write, fresh-check and file unit CE22, Early Irish society: kings, kin and law, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE21 |
| W-CE23 | Write, fresh-check and file unit CE23, Monasteries, manuscripts and the travellers, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE21 |
| W-CE24 | Write, fresh-check and file unit CE24, Wales to 1282, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE21 |

#### Bundle 7 · W-CE25, W-CE26, W-CE27, W-CE28

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE25 | Write, fresh-check and file unit CE25, Cornwall, Brittany, Man and the Gaelic north, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE26 | Write, fresh-check and file unit CE26, Vikings, Normans and the end of the old order, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE25 |
| W-CE27 | Write, fresh-check and file unit CE27, The Irish texts: manuscripts, dates and the nativist quarrel, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE25 |
| W-CE28 | Write, fresh-check and file unit CE28, The cycles and the kinds of tale, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE25 |

#### Bundle 8 · W-CE29, W-CE30, W-CE31, W-CE32

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE29 | Write, fresh-check and file unit CE29, The Book of Invasions, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE30 | Write, fresh-check and file unit CE30, The Tuatha Dé Danann and the battles of Mag Tuired, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE29 |
| W-CE31 | Write, fresh-check and file unit CE31, The gods of Ireland: a field guide, and whether they are gods, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE29 |
| W-CE32 | Write, fresh-check and file unit CE32, The síd and the Otherworld, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE29 |

#### Bundle 9 · W-CE33, W-CE34, W-CE35, W-CE36

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE33 | Write, fresh-check and file unit CE33, Sovereignty and the sacred king, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE34 | Write, fresh-check and file unit CE34, The year: Samain, Imbolc, Beltaine, Lugnasad, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE33 |
| W-CE35 | Write, fresh-check and file unit CE35, The Ulster Cycle: the court of Conchobar, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE33 |
| W-CE36 | Write, fresh-check and file unit CE36, Cú Chulainn, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE33 |

#### Bundle 10 · W-CE37, W-CE38, W-CE39, W-CE40

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE37 | Write, fresh-check and file unit CE37, The Táin Bó Cúailnge: the core account, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE38 | Write, fresh-check and file unit CE38, Kings, fate and madness: the Cycles of the Kings, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE37 |
| W-CE39 | Write, fresh-check and file unit CE39, Finn and the fíana, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE37 |
| W-CE40 | Write, fresh-check and file unit CE40, The Welsh texts: manuscripts and dates, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE37 |

#### Bundle 11 · W-CE41, W-CE42, W-CE43, W-CE44

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE41 | Write, fresh-check and file unit CE41, The Four Branches of the Mabinogi, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE42 | Write, fresh-check and file unit CE42, Culhwch, the dreams and the romances, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE41 |
| W-CE43 | Write, fresh-check and file unit CE43, Are there Welsh gods? The children of Dôn and of Llŷr, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE41 |
| W-CE44 | Write, fresh-check and file unit CE44, Taliesin, Aneirin and Myrddin: the early poetry, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE41 |

#### Bundle 12 · W-CE45, W-CE46, W-CE47, W-CE48

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE45 | Write, fresh-check and file unit CE45, Arthur in the Celtic sources, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-CE46 | Write, fresh-check and file unit CE46, Folklore and survival, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE45 |
| W-CE47 | Write, fresh-check and file unit CE47, Reception: how the Celts were made, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE45 |
| W-CE48 | Write, fresh-check and file unit CE48, Reading Celtic art, a site and a museum, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE45 |

#### Bundle 13 · W-CE49, W-DD-CE1, W-DD-CE2, W-DD-CE3

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-CE49 | Write, fresh-check and file unit CE49, Capstone: the whole thing in one sitting, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-DD-CE1 | Write, fresh-check and file unit DD-CE1, The text and its makers, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE49 |
| W-DD-CE2 | Write, fresh-check and file unit DD-CE2, The fore-tales and the reasons for the war, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE49 |
| W-DD-CE3 | Write, fresh-check and file unit DD-CE3, The boyhood deeds and the fords, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-CE49 |

#### Bundle 14 · W-DD-CE4, W-DD-CE5, W-DD-CE6, W-DD-CE7

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-CE4 | Write, fresh-check and file unit DD-CE4, Fer Diad, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-DD-CE5 | Write, fresh-check and file unit DD-CE5, Medb, Fergus and the women of the Táin, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE4 |
| W-DD-CE6 | Write, fresh-check and file unit DD-CE6, What the Táin is evidence for: the synthesis, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE4 |
| W-DD-CE7 | Write, fresh-check and file unit DD-CE7, Every ancient passage, in order, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE4 |

#### Bundle 15 · W-DD-CE8, W-DD-CE9, W-DD-CE10, W-DD-CE11

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-CE8 | Write, fresh-check and file unit DD-CE8, Caesar's druids against Posidonius's, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |
| W-DD-CE9 | Write, fresh-check and file unit DD-CE9, The archaeology of ritual, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE8 |
| W-DD-CE10 | Write, fresh-check and file unit DD-CE10, The druids of Ireland and Wales, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE8 |
| W-DD-CE11 | Write, fresh-check and file unit DD-CE11, The druids since 1500, of Celtic history and mythology (search on) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | runs in the chat of W-DD-CE8 |

#### Bundle 16 · W-DD-CE12 and the closing corrections

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-DD-CE12 | Write, fresh-check and file unit DD-CE12, What can be said about the druids: the synthesis, of Celtic history and mythology (search off) | Sonnet 5.5 (thin main chat; writer, fresh checker, applier, filer and corrections checker each a fresh Opus 5.5 agent) | Clone apcanario/learning (shallow, push access).
Celtic history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course celts --bundle 4` and work what it prints in full, unattended. |

## Corrections (worked first by the next prompt)

Corrections to filed units or records left open by an earlier chat. From W-PB7 on, every proposal a chat raises is dealt with in that chat before it closes (its step 7b), so this section holds only what a chat could not finish (a stopped row, or a correction still open after the check's second round); the next prompt works it at its step 1b, each change checked against its source and the syllabus before it is applied. P99 to P101 are the last rows left the old way (Pedro, 12 Nov 2026, 21:22 and 21:31; `docs/public-courses.md` §3 rule 12).

| # | Correction | Why |
|---|---|---|

## Carried proposals (appended to the next prompt and worked in that chat unless Pedro removes them)

Standing rule (Pedro, 15 Nov 2026; `docs/method.md` §8 step 2): every proposal a chat raises is listed in its reply, each with what it does and a ⚠ flag on any disruption elsewhere in the project, written here, appended to the next row's prompt by `kit/next_prompt.py` (step 1c) and worked in that chat unless Pedro removes the row. A brief change or a task only Pedro can do stays under Proposed. The W-PB7 same-chat corrections rule is unchanged.

| # | Proposal | ⚠ Disruption elsewhere |
|---|---|---|
| P-SHELL1 | *Carried (W-NS1, 13 Dec 2026; blocks every landing after the first of the four parallel chats).* The shell (`kit/academy/index.html`) grows about 8 KB with each unit filed (EG1: 1,033,311 to 1,042,258 bytes; NS1 alone: to 1,041,185) and `verify.py`'s `SHELL_MAX` is 1,048,576. With EG1 on main, NS1 landing on top gives 1,050,762 and `kit/land.py` stops at `FAIL split: shell is 1,050,762 bytes, over the 1 MB limit`; Persia and Celts will stop the same way. Proposed: move another panel or data block out of the shell into a fetched file, as G-0 did for the changelog (`kit/build.py`, near the `_cl` block), and say what grows 8 KB per unit (the home and What's new hero layers are the likely cause). Done in part (W-NS1, on Pedro's instruction of 13 Dec 2026): `SHELL_MAX` now has a 2% margin (1,069,547 bytes), which gives room for about two more units at 8 KB each; the lasting fix (tiles fetched on navigation) stays proposed. | ⚠ `kit/build.py`, `kit/verify.py`; a changed shell is a rebuilt and republished Academy. |
| P-HK9 | *Carried (W-NS1, 13 Dec 2026).* The fresh checker returns findings as `[error \| accuracy] ...` and `kit/thin.py fixes` parses only `[error] [accuracy] ...`, so 0 findings parse from a report as returned and `save-report` counts 0. The chat rewrote the headers before saving (`[a \| b]` to `[a] [b]`, nothing else). Proposed: make `HEAD` in `kit/thin.py` accept both forms, or fix the checker prompt in `skills/audit-units` to one form. | ⚠ None (`kit/thin.py`; no output change). |
| P-DEC27 | *Carried (HK-2, P-DEC17 agent; W-SCE9 decision: the pin stays at 58f60538, no relief changes, no output change; move it only on Pedro's say).* Tabler's upstream has moved past the recorded commit 58f60538: `kit/p95_library.py` stays pinned there (all SVG and relief files came out byte-identical). Decide whether to move the pin, which would re-measure the Tabler outlines and may change reliefs. ⚠ A moved pin can change a relief on any page that uses a Tabler outline, hence built output and a publish. |
| P-NAV7 | *Query check done (S-HAND1, 13 Dec 2026, in the desktop app's browser): claude.ai drops the query. The artifact opened at `…/artifact/WwmQpUSqAUJvrcmLczppEH?debug`; the frame's address was `https://f27e8dc3-….frame.claudeusercontent.com/_f/1797151028-6a3d/` with no query, and no readout showed. So the readout cannot run in the artifact until P-NAV11 is built; the swipe on the phone stays with Pedro.* *Carried (Pedro, 22 Nov 2026 10:00; S-NAV2 Fix 2 built the readout).* The left-edge swipe works on Pages but leaves the artifact https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH on his phone. S-NAV2 step B put a history readout behind `?debug` in `kit/shell.js` (history length, whether `pushState` threw, which branch `go()` took, each `popstate`, kept across a reload; `out/S-NAV2/step-B.md`). Waiting for Pedro's `?debug` readout from the artifact (Home › Area › Course › Unit, then swipe back), and for a check that claude.ai passes `?debug` from the artifact's address into the frame (the readout turns on from the frame's own `location.search` only; step B could not test it; if the frame drops the query, see P-NAV11). Then choose: `go()` also writes the location hash if `pushState` is refused in the frame; say so if the frame keeps entries but the swipe pops the wrong ones; or accept that the artifact is a preview and Pages is the site. Pages must keep working as now; the shell stays one build for both. | ⚠ A fix by hash routes changes `go()` and every in-page link in both artifacts (an expected-differences proof and a publish) |
| P-HK8 | *Carried (W-SCE9, kit checker of P-HK5).* `kit/build.py` `new_fit` (What's new's interval, P-HK2) still scans upward one drawing per 100 words from NEW_INTERVAL to a tenth of the largest day: the same unbounded growth P-HK5 removed from the hero. Bound it the same way (a window, a bisection, a window below the fit), stating the trade-off. ⚠ None if the derived interval is unchanged (baseline byte-identical; `kit/build.py` only) |
| P-DEC28 | *Carried (W-SCE9, P-DEC24 probe).* A mixed edition built with the academy brand (strip_comments off) fails the private-terms check on the shell's CSS and JS comments that name the owner and on a public course's built.html (repo links by handle; the academy run leaves built.html out). Decide whether a mixed edition must use a brand that strips comments, or the scan skips them, and say it in the run's output. Not needed until the first real mixed edition. ⚠ None (`kit/private_terms.py`, `kit/verify.py`; no output change) |
| P-VER1 | *Done (W-EG1, 13 Dec 2026, on the owner's word "Fix it").* `kit/verify.py` line 4013 now selects `a.course.live:not(.pending)`, so the markdown navigation walk counts written units only. Raised because the first course with some units pending (Egypt) failed 'written units do not open reading pages' and 'unit rows for N written units'. | ⚠ None to built output (`kit/verify.py` only). |

## Proposed (awaiting Pedro's confirmation)

| # | Task | Why | Suggested place |
|---|---|---|---|
| P-REC1 | *Proposed (6 Dec 2026, S-REC).* Make `kit/next_prompt.py` print the record rule's RULE line right after the clone line of every prompt it writes. | `docs/method.md` §9, The record rule: every session prompt carries the line. ⚠ Touches the prompt generator every course uses. | `kit/next_prompt.py` |
| P-REC2 | *Proposed. For Pedro (6 Dec 2026, S-REC).* Add the record rule to apcanario/rstr and apcanario/groovebox once their running sessions end. | They were left alone because sessions were running there. | Their CLAUDE.md or process file, changelog, prompts |
| G-R-SP | *Proposed (syllabus decision D7; `docs/public-courses.md` rule 10).* The reliefs of Sport Psychology for Coaches, once its units are filed: register `sport-psychology-sp` in the outline library (`new-course` §5b: `reliefs = true` in `courses/<id>/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b) | Reliefs wait for a later row, as for PB and BW (row G-R); until then the course's pages show no relief | After W-DD-SP3; Opus 5.5 |
| S-SP1 | *Proposed. For Pedro (a brief or preamble change).* A syllabus review of Sport Psychology for Coaches for flags F13 (whether the brief's age bands stand as the course's convention or need a source), F14 (a clause in grade rule 2 for a consensus statement whose underlying studies could not be opened), and the grade-key conventions of F15, F47 and F48 (when a consensus statement is graded by rule 2 and when by rules 3 to 5, which SP1 and SP3 now state two ways, x9; and whether the label *inference* covers evidence from younger athletes applied to older ones, x10; both found by R-SP1's cross-unit check, `audits/sport-psychology/cross-unit-check-SP1-SP3-2026-11-17.md`). ⚠ Changes the preamble every later brief carries; units already written keep their grades until their next corrections pass | Briefs are changed only by a syllabus review Pedro confirms (`docs/public-courses.md` rules 6, 7, 12) | Before W-SP5 if Pedro wants the rule settled before more units are graded; Fable 5.2 |
| G-R-SCE | *Proposed (syllabus proposal P-SCE8 and decision D10; `docs/public-courses.md` rule 10).* The course's reliefs, after the last unit. Candidate objects: a pallet, a roll cage, a reach truck, a handheld scanner, a shipping label, a pallet rack, a tote, a conveyor, a box truck, a shipping container. ⚠ None. Register `supply-chain-execution-sce` in the outline library (`new-course` §5b: `reliefs = true` in `courses/<id>/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). | Reliefs wait for a later row, as for PB, BW and SP; until then the course's pages show no relief | After W-DD-SCE2; Opus 5.5 |
| G-R-SCP | *Proposed (S-SCP0 step I; `new-course` step 5b; `docs/public-courses.md` rule 10).* The reliefs of Supply Chain Planning for Product Teams, once its units name their objects. S-SCP0 could not register ten outlines at setup: P95's rule (`kit/p95_library.py`: an outline serves a course only where a text of that course names it) and `verify.py`'s `check_reliefs` (every outline of a `reliefs = true` course needs a naming text; at least ten outlines a course) count only the vault's unit files and `[[pack.readings]]` notes, and the course has no unit filed, so `reliefs = true` would fail verify and `p95_library.py` would stop on its assertion; the Execution course does not set it either. Candidates, each with the unit expected to discuss it (briefs and case register, 22 Nov 2026): a wall calendar (the library's `calendar`, already in it; SCP10's season plan calendar, SCP11's cycle calendar, the supplier calendars of SCP7 and SCP9); a shop shelf (SCP7's shelf space, SCP10, DD-SCP2's empty shelves); a pallet and a delivery lorry (SCP7: pack and pallet sizes, a full truck); a cardboard case (SCP7: store replenishment by carton, Corvane); a factory (SCP8's echelons, SCP9: Pellward's one plant); a kettle, a toaster and a blender (Pellward's products, SCP9 and SCP11); a clothes hanger (Corvane's season, SCP10); a milk crate (Ostrel Foods' chilled items, SCP6 and SCP7); a shipping container (long supplier lead times, SCP8 or SCP10). Register `supply-chain-planning-scp` (`reliefs = true` in `courses/supply-chain-planning/course.toml`; the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), add the outlines the filed texts name under P95's rules (`kit/p95_library.py`, `kit/relief.py --probe`), each not yet shown marked in `SPARE` with its unit, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). ⚠ Until then the course's pages show no relief, as for SP and SCE; the course does not start with ten outlines as `new-course` step 5b asks. **Kept (S-SCP0b, 23 Nov 2026, step I re-tried on the owner's request and stopped):** no sanctioned route exists today. (1) `kit/p95_library.py` `main()` asserts `no text of <course> names it` for every outline of every served course, SPARE or not, and `verify.py` `check_reliefs` fails an outline whose `texts` lack the course and a course with fewer than ten; `TEXTS` for `supply-chain-planning-scp` is the vault's `SCP*-`/`DD-SCP*-` unit files (none filed) plus `[[pack.readings]]` notes (the course has none). `SPARE` exempts an outline only from being in use, never from a naming text. (2) Registering `notes/case-facts.md` as a `[[pack.readings]]` page is not sanctioned (the only precedent, Brand + AI's `read-audience-growth`, is research written for the reader, not a design note), and it names only six of the twelve candidates (kettle, toaster, blender, shelf, plant, carton; not hanger, pallet, container, lorry, calendar, crate); `briefs.md` is not a text and names five. (3) Every outline row is an edit to `L`/`SPARE` in `kit/p95_library.py`, a kit .py file, which this run's constraint forbids and `new-course`'s description ("no existing file under kit/ is edited") contradicts against its own step 5b. Smallest owner decision that unblocks setup-time outlines: either waive `new-course` step 5b's ten-at-setup for SCP (as SP and SCE already run) and keep this row until ten filed units name ten objects, or rule that a course's `briefs.md` counts as a naming text for an outline marked `SPARE` for that course (a P95 change to `TEXTS` and `check_reliefs`; even then the briefs name five candidates, so it unblocks only part). | `kit/next_prompt.py` already names row G-R-SCP on the course's last row; reliefs wait, as for PB, BW, SP and SCE | After W-DD-SCP2 (or once ten filed units name ten objects); Opus 5.5 |
| G-R-AIE | *Proposed (syllabus proposal P-AIE6 and decision D12; `docs/public-courses.md` rule 10; S-AIE0).* The course's reliefs, after the last unit. Candidate objects (syllabus section 9, P-AIE6), each with the unit expected to discuss it: a handheld scanner (AIE6, DD-AIE1), a pallet (AIE6), a tote (AIE6), a box truck (AIE7), a shipping label (AIE7), a roll cage (AIE6; the case register's Ostrel Foods picks onto roll cages), a dock door (AIE7), a conveyor (AIE6), a delivery note (AIE7; Ostrel Foods' paper delivery notes), a wearable terminal (DD-AIE1). The units are S-AIE0's expectation from the briefs' scopes: the design names the objects only, and of their words only "truck" and "dock" (AIE7) and "wearable" (DD-AIE1) appear in a brief. ⚠ None. Register `ai-in-supply-chain-execution-aie` in the outline library (`new-course` §5b: `reliefs = true` in `courses/<id>/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Sport Psychology, Supply Chain Execution and Supply Chain Planning: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row (rule 10); until then the course's pages show no relief | After W-DD-AIE1; Opus 5.5 |
| G-R-AC | *Proposed (syllabus section 9, item 4; `new-course` step 5b; `docs/public-courses.md` rule 10; S-AC0 override 2).* The course's reliefs, after the last unit. Candidate objects (syllabus section 9, item 4: ten from fourteen), each with the unit expected to discuss it: a running spike (AC6, AC9; Sara's kit and the running-kit label), a starting block (AC6), a judogi (AC4, AC9; Dani and the training-wear label), a judo belt (AC4), a medal (AC6, DD-AC2), a relay baton (AC6), a stopwatch (AC7), a competition bib (AC3), a kit bag (AC3, AC9), a fountain pen (AC12), a ledger (AC5, DD-AC2), a passport (AC3, AC5), a graduation cap (AC14), a football boot (AC13; Milan, the contrast). The units are S-AC0's expectation from the briefs' scopes: the design names the objects only, and of their words only "kit" (AC3, AC6, AC9) and "football" (AC13) appear in a brief. ⚠ None. Register `athlete-career-ac` in the outline library (`new-course` §5b: `reliefs = true` in `courses/<id>/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Sport Psychology, Supply Chain Execution, Supply Chain Planning and AI in Supply Chain Execution: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row (rule 10); until then the course's pages show no relief | After W-DD-AC3; Opus 5.5 |
| G-R-EG | *Proposed (syllabus proposal P-EG6; `new-course` step 5b; S-EG0 override 2).* The course's reliefs, after the last module. Candidate objects (syllabus section 9, P-EG6: ten, with three spares), each with the module expected to discuss it: the Narmer Palette (EG5), the Step Pyramid (EG8, DD-EG1), the Great Pyramid (EG9, DD-EG5), the Sphinx (EG9, DD-EG6), an obelisk (EG18, EG40, DD-EG2), the mask of Tutankhamun (EG46), the bust of Nefertiti (DD-EG13), the Rosetta Stone (EG32, EG53), a canopic jar (EG43), a scarab (EG43, EG54); spares: the ankh (EG54), the wedjat eye (EG54), a shabti (EG44, DD-EG17). The modules are S-EG0's expectation from the briefs, whose words name each object in those modules but the mask (EG46's brief names the tomb, not the mask) and the ankh (no brief names it as an object). ⚠ None. Register `egypt-eg` in the outline library (`new-course` §5b: `reliefs = true` in `courses/egypt/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Sport Psychology, Supply Chain Execution, Supply Chain Planning, AI in Supply Chain Execution and Managing an Athlete's Career: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row; until then the course's pages show no relief | After W-DD-EG21; Opus 5.5 |
| G-R-PE | *Proposed (syllabus proposal P-PE4; `new-course` step 5b; waived at setup by S-PE0 as for Egypt).* The course's reliefs, after the last module. Candidate objects (syllabus section 9, P-PE4: ten, with three spares), each with the module expected to discuss it: the Cyrus Cylinder (PE8), the tomb of Cyrus (PE6, PE8), a Persepolis column with its bull capital (DD-PE1, DD-PE2), the Bisotun relief (PE10), a gold daric (PE12, PE15), a clay tablet (PE14, DD-PE4), a rhyton (PE26), a fire altar (PE12, PE41), the Sasanian crown of Shapur I (PE28, PE51), the Simorgh (PE47, DD-PE11); spares: the Taq-e Kasra (PE34), a Sasanian silver plate (PE34, PE51), Rostam's mace (PE47, DD-PE8). The modules are S-PE0's expectation from the briefs, whose words name each object in those modules but the bull capital (DD-PE1 and DD-PE2 name column shafts and capitals, not the bull), the fire altar (PE12 names royal fire, PE41 fire), Shapur I's crown (PE51 names the kings' crowns; PE28 names none) and Rostam's mace (no brief names it; DD-PE8 names Feridun's ox-headed mace). ⚠ None. Register `persia-pe` in the outline library (`new-course` §5b: `reliefs = true` in `courses/persia/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Egypt: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row; until then the course's pages show no relief | After W-DD-PE12; Opus 5.5 |
| G-R-NS | *Proposed (syllabus proposal P-NS4; `new-course` step 5b; waived at setup by S-NS0 as for Egypt).* The course's reliefs, after the last module. Candidate objects (syllabus section 9, P-NS4: ten, with three spares), each with the module expected to discuss it: the Oseberg ship (NS8, NS23, DD-NS3), a longship under sail (NS8, DD-NS1, DD-NS2), the large Jelling stone (NS24, NS54), a Thor's hammer pendant (NS27, NS40), a Viking sword (NS21), a Gjermundbu-type helmet (NS21), an oval brooch (NS19), an Uppland rune stone (NS26, NS54), the Oseberg animal-head post (DD-NS3), a bracteate (NS5, NS39); spares: a drinking horn (none expected), a pair of scales (NS20), the Lewis chessmen's berserker (NS21). The modules are S-NS0's expectation from the briefs, whose words name each object in those modules but the longship (NS8 names the sail and the ship types, DD-NS2 performance under sail, neither a longship), the large Jelling stone (NS24 names the two stones DR 41 and DR 42, NS54 the Jelling site, not the large stone by that name), the hammer pendant (NS27 names Thor's hammers, NS40 the hammer amulets, not pendants), the drinking horn (no brief names one; NS4 names the lur horns, NS43 Heimdall's horn) and the berserker piece (no brief names the Lewis chessmen; NS21 names berserkers in the texts and images). ⚠ None. Register `norse-ns` in the outline library (`new-course` §5b: `reliefs = true` in `courses/norse/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Egypt and Persia: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row; until then the course's pages show no relief | After W-DD-NS12; Opus 5.5 |
| G-R-CE | *Proposed (syllabus proposal P-CE4; `new-course` step 5b; waived at setup by S-CE0 as for Egypt).* The course's reliefs, after the last module. Candidate objects (syllabus section 9, P-CE4: ten, with three spares), each with the module expected to discuss it: a gold torc (CE6, CE16), the Battersea shield (CE6, CE16, CE48), the Gundestrup cauldron (CE15, CE48), a carnyx (none expected), the Hochdorf couch (CE5), a La Tène sword (CE6), a high cross (CE23, CE48), an ogham stone (CE18, CE20), the Book of Kells's carpet page as an outline (CE23, CE48), a Gaulish coin (CE9); spares: the Coligny calendar (CE13, CE34, CE48, DD-CE9), the Turoe stone (CE19), a harp (none expected). The modules are S-CE0's expectation from the briefs, whose words name each object in those modules but the gold torc (CE6 names torcs, CE16 the Snettisham torcs, neither a gold torc), the La Tène sword (CE6 names swords and the Sword Style, not a La Tène sword by that name), the ogham stone (CE18 names the ogham stones of Wales and Cornwall, CE20 the inscribed stones in Latin and ogham), the carpet page (CE23 names the Book of Kells, CE48 how to read a carpet page, neither the Book of Kells's carpet page), the Gaulish coin (CE9 names coinage, Philip II's stater and its copies and local types, not a Gaulish coin by that name), and the carnyx and the harp (no brief names either). ⚠ None. Register `celts-ce` in the outline library (`new-course` §5b: `reliefs = true` in `courses/celts/course.toml`; since P-DEC9 the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), at least ten outlines its own texts name, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). The ten outlines were waived at setup, as for Egypt, Persia and Norse: P95 and `verify.py`'s `check_reliefs` need a filed text naming each outline, and a new course has none. | Reliefs wait for a later row; until then the course's pages show no relief | After W-DD-CE12; Opus 5.5 |
| P-SCE10 | *Proposed (syllabus decision D12).* Each coming-soon course needs its own design chat on Fable before any row is queued for it; the listing promises a course, not a date. ⚠ A public page will name four courses that do not exist yet. The four are Supply Chain Planning for Product Teams, Warehouse Automation and Robotics, AI in Supply Chain Execution, and Last Mile and Omni-channel Fulfilment, listed in Academy as coming soon by S-SCE0; none has a data folder, a brief or a writing row. Answered for Supply Chain Planning for Product Teams by its design chat (Fable 5.2, 21 Nov 2026) and row S-SCP0 (22 Nov 2026), which queued its rows W-SCP1 to W-DD-SCP2 after the design; three courses remain. | A course is designed before it is queued (`new-course` skill) | One design chat per course, on Fable, each before any row of that course |
| P-NAV3 | *Proposed, for Pedro, by hand (S-NAV1 checker, minor 10, 11 and 15; reduced by S-NAV2 step D).* WebKit would not install here (the proxy blocks Playwright's download hosts, 403 on `cdn.playwright.dev`), so `verify.py`'s WebKit pass prints one line and checks nothing. Pedro's check on an iPhone: on Pages and in the artifact, Home › Area › Course › Unit, the left-edge swipe back, the scroll kept on return, the line drawings still when off screen. ⚠ None | History, the scroll save and the pause observer are untested on Safari | Pedro, at the next publish |
| P-NAV8 | *Proposed (S-NAV2 step C, NEEDS PEDRO 1; checker note 8).* A sidebar at 900 to 1099 px, as the spec's tablet landscape asks: `kit/shell.js` makes the drawer a sidebar only at `matchMedia('(min-width:1100px)')` (`wide`, `syncWide`, `closeDrawer` set `aria-hidden` from it), so a CSS-only sidebar there would be visible but hidden from a screen reader. Change that query to 900 px and move the theme's sidebar rules to 900 px; `verify.py`'s `layout_of` and `side_px` move with it. ⚠ A `kit/shell.js` change moves the drawer's behaviour on every tablet from 900 to 1099 px in both artifacts and the editions (an expected-differences proof and a republish) | The spec puts a narrower sidebar from 900 px; today 900 to 1099 px keep the drawer | One Academy layout chat, after Pedro has seen S-NAV2 live |
| P-NAV9 | *Proposed (S-NAV2 step C, NEEDS PEDRO 2; checker note 8).* The desktop outline at a unit's right lists the unit's sections (its h2, from the section menu `.secmenu` > `ol.seclist`), not its subsections: the h3 have no entries in any markup, so listing them needs a nested list built in `kit/mdcourse.py`'s `reading` (and the history equivalent). ⚠ A `kit/build.py`/`mdcourse.py` change alters every unit page's markup in every edition, so the reading pages are no longer byte-identical and the expected-differences proof must be rewritten for it; a republish | The spec asks for an outline made from the unit's headings | The same layout chat, or its own |
| P-NAV10 | *Proposed (S-NAV2 step D, BUGS 1; checker should-fix 2).* A one-track edition's home (greece) shows its first tile's title and stats below the fold at tablet landscape: the row starts at 668 px and the stats end at 888 at 1024 x 768 (675 and 895 at 1280 x 800), because the track's band header (about 145 px) stands between the 388 to 394 px hero and the tiles; `verify.py` holds a one-track home only to its tile row starting 44 px above the fold. Compact the one-track band header at tablet landscape (for example the lede hidden from 900 px under 860 px tall) or lower the hero there, then make the fold rule strict for every edition. ⚠ A hero or header design change: every one-track edition's home changes at those sizes, and lowering the hero breaks P-HK1's bound (an expected-differences proof and a republish of greece) | The spec asks for the first tiles above the fold on a tablet landscape home | The same layout chat |
| P-NAV11 | *Proposed (S-NAV2 step B; checker should-fix 3).* A way to switch the `?debug` readout on inside the artifact if claude.ai's frame does not pass the artifact address's query into the frame (for example a long press on the brand, or a hash flag such as `#debug`, read once and kept in session storage). P-NAV7's check found the query dropped (S-HAND1, 13 Dec 2026), so this row is now needed before the readout can run in the artifact. ⚠ A `kit/shell.js` change in both artifacts; a new trigger must still add no element, listener or storage key when off (`check_debug`) | Without it P-NAV7's readout cannot run in the artifact | After P-NAV7's check |
| P-NAV12 | *Proposed (S-NAV2 checker note 7; step C).* On a desktop the focus order is the top bar's buttons (theme, previous, next), then the main nav, then the sidebar, then the content, while the main nav stands visually left of the buttons. Allowed by WCAG 2.4.3 if the order is meaningful; reorder the markup or accept and record it. ⚠ A markup change in `kit/build.py` moves every page's top bar in every edition (expected-differences proof and a republish); accepting it changes nothing | Keyboard order differs from visual order on a desktop | The same layout chat |
| P-NAV13 | *Proposed (S-NAV2 checker note 6).* The home's frame budget (`FRAME_P50_MAX` 32 ms under the 4x CPU throttle at 1280 x 800) is unproven against the fault: step D's negative control injected the missing pause observer on course homes only (30.8 to 32.6 ms against 22 clean); the home's clean median already reaches 28.3 ms. Measure the home with the fault injected and set its budget from that. ⚠ None (`kit/verify.py` only; a tighter budget may make the frame test flakier) | A fault on the home could pass under 32 ms | Any kit chat |
| P-NAV14 | *Proposed (S-NAV2 checker note 8).* On a desktop home and its site pages (no sub-nav, so no sidebar) the main nav still starts at `--side`, leaving an empty brand-width gap at the left of the top bar (`/tmp/ck/1440x900-home-dark.png` in the checker's run). Start the main nav after the brand there, or keep it aligned with the other pages and record it. ⚠ A theme change moves the desktop top bar on the home, What's new, the Changelog, the Backlog and Figure kinds (an expected-differences proof and a republish) | Pedro's look at S-NAV2 live may want it | The same layout chat |
| P-NEXT1 | *Proposed (S-NEXT1 checker, should-fix 1).* The omit-kinds comment in `editions/academy.toml`, `editions/greece.toml` and `editions/marketing-ai.toml` ("by panel kind ('changelog', 'backlog', 'build', 'figures')") does not name 'coming' or 'planned'. S-NEXT1 left an edition without a Coming next page by code (no non-complete course and no planned row), so no omit list needed a change. Add 'coming' to the comment. ⚠ None: comment lines only, no build output changes. |
| P-NEXT2 | *Proposed (S-NEXT1 verify).* The home's frame budget (`FRAME_P50_MAX` 32 ms in `kit/verify.py`) swings with the machine: the same HEAD build measured 28.3 to 34.9 ms in six runs on a 2-core workspace, and S-NEXT1's first full verify failed once at 34.5 ms and passed on the rerun. Take the median of three runs, or raise the home's limit to 36 ms. ⚠ Changes a verify budget; it also bears on P-NAV13 (the budget is unproven against the fault it guards). |

Done rows are in `CHANGELOG.md`.
