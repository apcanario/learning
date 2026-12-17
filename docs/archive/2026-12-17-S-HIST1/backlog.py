import pathlib,re,json,sys
sys.path.insert(0,'/home/claude/work')
T=json.load(open('/home/claude/work/tables.json'))['tot']
p=pathlib.Path('docs/BACKLOG.md'); s=p.read_text(encoding='utf-8')
INFO={'egypt':('EG','Egyptian history and mythology','EG1, EG2, EG3 and EG4','W-EG5','F30 and F57','the evidence key (copied from EG1), the date convention and the anchor-date table with its timeline (EG3), the gazetteer (EG2)','Reference: evidence key, dates, places','4j'),
 'persia':('PE','Persian history and mythology','PE1, PE2, PE3, PE4 and PE5','W-PE6','F53, F74 and F91','the evidence key and the table of outside observers (PE1), the rules for names, the table of name forms and the gazetteer (PE2), the date convention, the four king lists and the anchor-date table with its timeline (PE3)','Reference: evidence key, names, places, kings, dates','4k'),
 'norse':('NS','Viking and Norse history and mythology','NS1, NS2, NS3 and NS4','W-NS5','none (the course has no length flag; this row adds none)','the evidence key (NS1), the rules for names, the table of name forms and the gazetteer with its timeline (NS2), the date convention, the king lists and the anchor-date table with its timeline (NS3)','Reference: evidence key, names, places, kings, dates','4l'),
 'celts':('CE','Celtic history and mythology','CE1, CE2, CE3 and CE4','W-CE5','F42 and F71','the evidence key (CE1), the gazetteer, the table of the languages and the table of name forms (CE2), the date convention and the anchor-date table with its timeline (CE3)','Reference: evidence key, places, languages, names, dates','4m')}
def prompt(cid):
    pre,name,mods,nextrow,flags,order,title,sec=INFO[cid]
    ks=[k for k in T if k.startswith(pre)]
    now=', '.join(f"{k} {T[k][0]:,}" for k in ks); aft=', '.join(f"{k} {T[k][1]:,}" for k in ks)
    row=f'C-{pre}-LEN'
    return f"""Clone apcanario/learning (shallow, push access).
RULE: record everything in the repo. This chat's changelog row goes in the same commit as its work; every report it makes is saved dated under docs/archive/; nothing stays only in the chat.

Row {row} of `docs/BACKLOG.md` · apply the cut lists of `docs/syllabus-review-HIST-1.md` §3.4 to {mods} of {name}, so that each has at most 5,000 reading words. Thin main chat on Sonnet 5.5; the appliers and the corrections checkers are each a fresh Opus 5.5 agent; record the models that ran. First run `python3 kit/land.py start {row}`. Read first: `docs/syllabus-review-HIST-1.md` §2, §3.4 and §4.2; `kit/AGENT-SPEC.md`, "Length limit of the four History courses"; `docs/method.md` §4, §7, §8 and §10; the docstring of `kit/thin.py`. The chat opens no module, no report and no brief; it reads each agent's reply (six lines at most) and the output of the scripts.

**1. Gate.** `python3 kit/length_check.py --course {cid}` prints FAIL for each module (reading words now: {now}). The review's lists bring them to: {aft}. {nextrow} does not run before this row lands (`HOLDS` in `kit/next_prompt.py`).

**2. One applier for each module**, a fresh Agent on model opus on a packet that a script makes: the module; its cut list (the module's table of §3.4, copied by script, never retyped); its brief; the section "Length limit of the four History courses" of `kit/AGENT-SPEC.md`; the other filed modules of the course. It writes `out/unit.md` (the module after the cuts), `out/records.md` (every passage that left the module, word for word, with its old line numbers, under "Records" or "Cut text"), `out/reference.md` (each table that goes to the reference page, under `## <code> · <name of the table>`) and `out/changes.json` (each change as an exact Current and Replacement). Its rules: the list's line numbers are those of the file at commit 66c1eee8f, and the applier finds each passage by its words; a passage marked "kept, shortened" keeps every claim that another passage, a figure or the Self-test uses, each with its citation and grade; a claim is cut together with its citation, never the citation alone; a figure whose table moves to the reference page moves with it, and a figure that stays keeps every label in the text; each pointer to a moved table names the reference page; a dispute box is cut to 90 words with both named sides kept; a grade tag is cut to four words and the rest of it goes to the records; the Self-test, Carry forward, Sources and the unsure list change only where a cut passage was their only support (the question or entry is then replaced or removed, and the change is listed); a Sources entry that no remaining claim cites moves to the records file; the front-matter `intro` is cut to 80 words and its list of known gaps goes to the records file. It may cut less than a line of the list says if a claim would lose its support, and it then cuts the same number of words elsewhere and says where. It adds no claim and no source.

**3. One fresh corrections checker for each module**, a fresh Agent on model opus with live search, not shown the applier's reasoning. It confirms, change by change: every remaining claim still has its source and its grade and is not made false by a cut; every pointer and every figure label is true; every Self-test answer agrees with the body; nothing left the repo (each removed passage is in `out/records.md` or `out/reference.md`, word for word). Its report is saved as `audits/{cid}/corrections-<date>-LEN-<code>.md` before anything is filed. A change it fails is corrected once by a fresh applier and checked again; a change that fails twice is held and becomes a flag.

**4. The length gate.** `python3 kit/length_check.py` prints OK for each module. A module still over the limit gets one more applier pass from the checker's list of what else is a record or a repeat; if it still fails, stop the row and say so in the first line of the reply.

**5. File.** Replace the modules with `kit/thin.py` (exact replacements, never by hand). File each `out/records.md` as `courses/{cid}/notes/records-<code>.md`. Build `courses/{cid}/notes/reference.md` from the `out/reference.md` files, in this order: {order}. Register it in `courses/{cid}/course.toml` as one `[[pack.readings]]` entry in the form of the entry in `courses/brand-ai/course.toml`: id `read-reference`, md `reference.md`, course `{pre}`, title `{title}`, covers = [], name `Reference`, and an intro of one sentence. If `kit/pack.py` or `kit/verify.py` refuses the entry, fix the kit in this row, say what changed and record it in `kit/CHANGELOG.md`.

**6. Flags and close.** Length flags of this course to set to resolved with this row and its reports: {flags}. Add a flag for every held change and every need the work finds. Then `cd kit && python3 build.py` (read its last line), `python3 verify.py` (ALL CHECKS PASSED), `python3 kit/land.py land {row}` (never a bare push), publish Academy once by the Project instructions (the artifact, then `kit/deploy.sh`), move the row to `docs/CHANGELOG.md`, remove `{nextrow}`'s entry from `HOLDS` in `kit/next_prompt.py`, and close by `docs/method.md` §8.

**Reply:** for each module the reading words before and after, the words that went to the reference page and to the records file, the corrections checker's verdict, each change held and why; the models that ran; then the course's starter line (`python3 kit/next_prompt.py --starter {cid}`) in a code block."""
rows={}
for cid,(pre,name,mods,nextrow,flags,order,title,sec) in INFO.items():
    row=f'C-{pre}-LEN'
    spec=(f"Apply the cut lists of `docs/syllabus-review-HIST-1.md` §3.4 to {mods}: each module to at most 5,000 reading words; the reference tables to `courses/{cid}/notes/reference.md`; the records to `courses/{cid}/notes/records-<code>.md`; a fresh corrections check of every module before filing. Queued by S-HIST1, 17 Dec 2026. {nextrow} waits for this row (`HOLDS`).")
    cell=prompt(cid).replace('|','\\|')
    block=(f"#### Length correction · {row} (before {nextrow}; queued by S-HIST1, 17 Dec 2026)\n\n| # | Spec | Model | Prompt to paste |\n|---|---|---|---|\n"
           f"| {row} | {spec} | Sonnet 5.5 (thin main chat; appliers and corrections checkers each a fresh Opus 5.5 agent) | {cell} |\n\n")
    m=re.search(r'^### '+sec+r' · .*?\n(?=#### Bundle)',s,re.S|re.M)
    assert m,cid
    s=s[:m.end()]+block+s[m.end():]
    rows[row]=prompt(cid)
# remove the S-HIST1 section (the row is done: it moves to the changelog)
a=s.index('### 4n · Length review of the History courses'); b=s.index('## Corrections (worked first')
s=s[:a]+s[b:]
old_next=re.search(r'^Next up: \*\*S-HIST1\*\* \(.*?\), then \*\*C-SCE\*\*',s,re.M)
assert old_next
s=s.replace(old_next.group(0),"Next up: **C-EG-LEN** (the length correction of EG1 to EG4, section 4j; S-HIST1 closed on 17 Dec 2026 with `docs/syllabus-review-HIST-1.md`: a limit of 5,000 reading words a module for Egypt, Persia, Norse and Celts, and no W-EG, W-PE, W-NS or W-CE row runs before its course's C-EG-LEN, C-PE-LEN, C-NS-LEN or C-CE-LEN row has landed). After it, in any order: C-PE-LEN (4k), C-NS-LEN (4l), C-CE-LEN (4m). The rows of the other courses stand as before: **C-SCE**",1)
p.write_text(s,encoding='utf-8')
json.dump(rows,open('/home/claude/work/prompts.json','w'),ensure_ascii=False)
print('rows added:',list(rows))
