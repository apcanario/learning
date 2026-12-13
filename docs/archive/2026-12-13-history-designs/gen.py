import sys, importlib, pathlib, hashlib, textwrap
OUT = pathlib.Path(sys.argv[1])
TODAY = '13 Dec 2026'
CELT_FRAME = ["- Third in the History track's planned order, after Persia and Norse.",
  "- The open scholarly base is good for the texts (the CELT corpus, the dictionary of Irish, the corpus of Gaulish inscriptions) and for the recent genetic work (seen in searches, 13 Dec 2026); it is thinner for the archaeology, which is mostly in books.",
  "- The size follows the subject: an Iron Age told by archaeology and by enemies, then two medieval literatures, with a unit of source criticism between them.", "",
  "Override if: bundle 1's reply shows writers could not open enough sources to cover a brief; then the access rule is changed before bundle 2 is started (prompts §5).", "",
  "**Where the evidence pushes back.**", "",
  "- 'Celtic' means three things that do not coincide: a language family, an art style and an ancient ethnic name. No ancient writer called the peoples of Britain or Ireland Celts. The course says which sense it means every time (CE2).",
  "- The three bodies of evidence do not overlap: Iron Age archaeology has no stories, the classical writers were outsiders and enemies, and the Irish and Welsh stories were written by Christians five to twelve centuries later. Joining them is the field's oldest habit and its oldest fault (CE1, CE27).",
  "- Almost nothing is known of the druids. The second deep dive exists to show how little, and how the gap was filled (CE14, DD-CE7 to DD-CE12).",
  "- More modern invention has gathered here than anywhere else in the series: druid orders, the eight-fold year, 'Celtic Christianity', forged Welsh triads, Ossian. Each is named as a claim or as a modern creation with its date, and living religions are described without judgement (CE34, CE47).",
  "- Much of the archaeology is in books that do not open. A writer uses an opened reporter or leaves the name out (flag F2)."]
CELT_OUT = ["| 1 | Place any find, people, writer or text within its region and century, and give a medieval text both its dates | LASTCORE's examination, sections 1 and 2; the anchor-date table of CE3 from memory | CE2 to CE26 |",
  "| 2 | Give the main figures and stories of the Irish and Welsh traditions as the texts state them, naming the text, its date and any Iron Age evidence that stands beside it | LASTCORE, section 3; the field guide of CE31 and the table of CE43 | CE27 to CE45, DD-CE1 to DD-CE6 |",
  "| 3 | Grade a claim about the Celts or the druids on the seven-grade key, say which of the three kinds of evidence it rests on, and name what would change the grade | LASTCORE, section 4; the dossier of DD-CE7 | CE1, CE10, CE14, CE34, CE47, DD-CE7 to DD-CE12 |", "",
  "A fourth, smaller outcome: recognise La Tène ornament and name its style, and read an ogham name in transliteration (CE6, CE19, CE48)."]
CLONE = 'Clone apcanario/learning (shallow, push access).'
RULE = 'RULE: record everything (`docs/method.md` §9, the record rule): a `docs/CHANGELOG.md` entry in the same commit as every change, and every artifact the chat produces saved dated under `docs/archive/`.'
GRADES = 'attested, later tradition, consensus, contested, scientific, announced, conjecture'

def build(modname):
    m = importlib.import_module(modname); C = m.C; K = C['key']; cid = C['id']; name = C['name']
    mods = []   # dict per module
    for ui, (label, ms) in enumerate(m.U):
        for j, t in enumerate(ms):
            t = tuple(t) + (None,) * (6 - len(t))
            mods.append(dict(unit=label, first=j == 0, ui=ui, title=t[0], scope=t[1], takes=t[2], search=t[3], cover=t[4], deliv=t[5], dd=False))
    ncore = len(mods)
    for di, (label, ms) in enumerate(m.D):
        for j, t in enumerate(ms):
            t = tuple(t) + (None,) * (6 - len(t))
            mods.append(dict(unit=label, first=j == 0, ui=len(m.U) + di, title=t[0], scope=t[1], takes=t[2], search=t[3], cover=t[4], deliv=t[5], dd=True))
    n = 0; d = 0
    for x in mods:
        if x['dd']: d += 1; x['code'] = f'DD-{K}{d}'
        else: n += 1; x['code'] = f'{K}{n}'
        x['row'] = 'W-' + x['code']
    ndd = d; total = len(mods)
    first, lastcore, last = mods[0]['code'], f'{K}{ncore}', mods[-1]['code']
    bundles = [mods[i:i + 4] for i in range(0, total, 4)]
    nb = len(bundles)
    core_b = next(i for i, b in enumerate(bundles, 1) if any(x['code'] == lastcore for x in b))
    on = [x['code'] for x in mods if x['search'] == 'on']
    part = C['part']
    capstone = lambda x: x['deliv'] == 'CAPSTONE'

    # ---------- briefs
    pre = (f"Write one module of a self-study course in the long-form report format of Personal Mythology: a long-form report in Markdown, in the forms of `kit/AGENT-SPEC.md` (6 to 10 `## ` sections, dispute boxes opening `**Where sources disagree.**`, `## Self-test` with 10 questions and answers, `## Carry forward` with exactly 3 ideas). Length is whatever the topic needs (2,500 to 5,000 words is the guide); do not pad and do not cut to a target. Quality over quantity: a shorter module whose every claim was opened and checked is better than a longer one. "
           f"Reader: an educated adult who wants genuine depth; self-directed study, built so that the gaps get filled in the right order and nothing is taken on trust; reads in order, each module assuming the ones before it, and this course assuming the Greek and Roman courses before it; one or two modules a sitting, on a phone; takes the Self-test before moving on; treats a module as a study text, not scripture: the citations are there so he can check them. "
           f"Frame: {C['frame']} Tone: plain, direct prose; British spelling; no em dashes; no preamble, no summary of what is about to be said, no closing pleasantries, no flattery, no motivational language. Course goal: {{GOAL}} "
           f"Sourcing standard: every claim that carries a date, a number, a name, an attribution or an interpretation is sourced where it is made. Every reference is opened before it is cited: found by a search, read at its publisher's page, its DOI address, an open-access repository or the holding institution's own page, and logged in the source log with the address opened, what was read (full text, chapter, entry, abstract or record) and the date; a reference that could not be opened carries no claim. {C['texts_rule']} A classical or other outside author is cited by book and chapter for what that author says, with the century he wrote in and the side he stood on. "
           f"Acceptable modern sources: {C['modern']}. Never sources: {C['never']}; one may be named only as the claim under examination. A discovery or a reading known only from an announcement is graded announced and dated. A modern scholar is named for a view only from that scholar's own opened text, or from a peer-reviewed review or reference entry that reports it, named as the reporter. "
           f"Every claim carries a grade from the key that module {first} sets ({GRADES}). {C['date_rule']} Every number names whose figure it is. A claim that cannot be sourced is said to be unsourced or left out. Nothing is quoted that was not read; a quotation is under 15 words and names its translator. Where the module depends on current facts ({C['current']}), search before writing and date the facts. "
           f"Pointers: {C['pointers']}; open the target before pointing and do not retell it. End with the module's deliverable, built out in full, not described.")
    b = [f"# {name} · briefs", "", "The shared preamble (`{GOAL}` is filled with the course goal) and one brief per module. `kit/pack.py` reads every `## ` section; nothing above the first is read. A brief is used as written and never reworded by a writing chat.", "", "## Preamble", "", pre, ""]
    for x in mods:
        if capstone(x):
            dl = f"Deliverable: the one-page course map and the forty-question examination in place of the ten-question Self-test; then Carry forward, as the three ideas to take into the deep dives."
            cover = x['cover']
        else:
            dl = f"Deliverable: {x['deliv']}; then the Self-test and Carry forward." if x['deliv'] else "Deliverable: Self-test and Carry forward."
            cover = x['cover']
        cover = cover.rstrip()
        if not cover.endswith('.'): cover += '.'
        b += [f"## {x['code']}", "", f"Module {x['code']}, {x['title']}. Cover: {cover} {dl}", ""]
    briefs = '\n'.join(b)

    # ---------- bundle table
    def btable(setup_note):
        t = ["| Chat | Rows | Units |", "|---|---|---|", f"| Setup | {C['setup']} | {setup_note} |"]
        for i, bb in enumerate(bundles, 1):
            t.append(f"| Bundle {i} | {', '.join(x['row'] for x in bb)} | {', '.join(x['code'] for x in bb)} |")
        return '\n'.join(t)
    lastb = bundles[-1]

    # ---------- syllabus
    s = [f"# {name} · syllabus", "",
         f"Designed {TODAY} in a design chat on Fable 5.2 in the Learning Project (row S-HIST0), from the repo at commit `373ecd7`. The chat filed the design under `inbox/{cid}/` and changed nothing else of the course: no course folder, no kit file, no build. Registration is row {C['setup']}.", "",
         "## 1 · Frame", "",
         f"**Pick: a Personal Mythology course of {ncore} core modules and {ndd} deep-dive modules, registered as a markdown course, written under the source-credibility floor, in {nb} chats of four modules after one setup chat.**", ""]
    if cid == 'celts':
        s += CELT_FRAME
    elif cid == 'persia':
        s += ["- First in the History track's planned order, and the other side of Greek units 6 and 11 and of Rome's eastern wars, which are written.",
              "- The open scholarly base is strong: the Encyclopaedia Iranica, the Achaemenid Royal Inscriptions online and ISAC's Persepolis volumes are free to read (seen in searches, 13 Dec 2026).",
              "- The size follows the subject: twelve centuries of three empires, one religion and one epic; smaller than Egypt (78), larger than a public course.", "",
              "Override if: bundle 1's reply shows writers could not open enough sources to cover a brief; then the access rule is changed before bundle 2 is started (prompts §5).", "",
              "**Where the evidence pushes back.**", "",
              "- The Persians left no narrative history. The story of the Achaemenids is Greek, the story of the Parthians is Roman, and the story of the Sasanians is in large part Arabic and four centuries late. The course puts the Iranian document first in every module and names the side of every outside writer (PE1, PE18).",
              "- The date and place of Zarathustra are not known, and the Avesta was written down a thousand years or more after its oldest parts were composed. Every statement of the religion unit says which layer it rests on (PE35, PE36).",
              "- The national tradition (the Shahnameh) forgot the Achaemenids. It is evidence for the tradition, never for the events (PE48, PE49).",
              "- Zoroastrianism is a living faith and the Achaemenids are a live political symbol. Evidence and named positions only (flag F5).",
              "- Much of the standard scholarship is in books that do not open. The floor forbids a claim on an unopened reference: a writer uses an opened reporter, most often a signed Encyclopaedia Iranica entry, or leaves the name out (flag F2)."]
    else:
        s += ["- Second in the History track's planned order; the catalog's scope for it stands as written.",
              "- The open scholarly base is strong: the Viking Society's editions and translations, the runic databases and much of the scientific work are free to read (seen in searches, 13 Dec 2026).",
              "- The size follows the subject: three centuries of history on four fronts, then a mythology whose sources need a unit of their own before the gods can be told.", "",
              "Override if: bundle 1's reply shows writers could not open enough sources to cover a brief; then the access rule is changed before bundle 2 is started (prompts §5).", "",
              "**Where the evidence pushes back.**", "",
              "- Almost everything told about the Norse gods was written by Christians in Iceland two to three centuries after the conversion. The course keeps the pagan-period witnesses (place names, finds, images, skaldic verse) apart from Snorri and the sagas in every module, and says \"Snorri alone\" where that is the case (NS1, unit 6).",
              "- There was no single Norse religion and no single Viking people. The handbooks' tidy system is in large part Snorri's (NS33, NS36).",
              "- The sagas are thirteenth-century literature about the ninth to eleventh centuries. A saga statement stands only with support (NS34, deep dive II).",
              "- The subject carries more modern invention than any other in the series: horned helmets, rune 'meanings', Viking 'codes', and political misuse. Each is named as a claim under examination, graded, and not mocked (NS53).",
              "- New finds and scientific results change the picture every year. Nine modules owe a staleness check (section 5)."]
    D1 = ("Third of the History track's planned order, designed after Persia and Norse on the owner's word (" + TODAY + ": \"also prep celtic history\") | the owner") if cid == 'celts' else ("Two history courses designed in one chat: Persia and Norse, the first two of the History track's planned order | design; the owner asked for two (" + TODAY + ") and vetoes")
    s += ["", "## 2 · Identity", "", "| | |", "|---|---|",
          f"| Name | {name} |", f"| Short name, label | {C['short']}, {C['label']} |", f"| Course id, folder | `{cid}`, `courses/{cid}/` |",
          "| Family | markdown (a pack: `course.toml` with `[pack]`, `briefs.md`, `pages/`, `notes/`), as `courses/egypt/` |",
          f"| Hub, track | Personal Mythology, History track; course {C['n_course']}, after {C['after_name']} |",
          "| Private | yes: the Project's own reader (`reader.md`), like Greece, Rome and Egypt |",
          f"| Colour | `{C['colour']}`, as `catalog.toml` already lists it |",
          f"| Codes | {first} to {lastcore} (core), DD-{K}1 to {last} (deep dives); the syllabus-unit number is shown beside each module |",
          "| Module anatomy | Personal Mythology's: 6 to 10 sections, dispute boxes, Self-test (10), Carry forward (3), British spelling, no em dashes; plus the floor's grades and source log |",
          "| Length guide | 2,500 to 5,000 words; the topic decides |",
          "| Reading spine | as `catalog.toml` lists it, plus the seed bibliography |", "",
          "## 3 · Goal and outcomes", "", f"**Goal.** {C['goal']}", "",
          "| # | Outcome | Measured by | Modules |", "|---|---|---|---|"]
    if cid == 'celts':
        s += [x.replace('LASTCORE', lastcore) for x in CELT_OUT]
    elif cid == 'persia':
        s += [f"| 1 | Place any king, monument or text within its dynasty and century, and say how firm the date is | {lastcore}'s examination, sections 1 and 2; the anchor-date table of PE3 from memory | PE2 to PE34 |",
              f"| 2 | Give the main beings, the creation, the afterlife and the end of the world of Zoroastrianism, and the main figures of the epic, naming the layer (Old Avesta, Young Avesta, Pahlavi books, Shahnameh) each element rests on | {lastcore}, section 3; the three-layer table of PE45 | PE35 to PE49, DD-PE7 to DD-PE12 |",
              f"| 3 | Grade a claim about ancient Persia on the seven-grade key, say whose side its source stood on, and name what would change the grade | {lastcore}, section 4; the evidence matrix of PE42 | PE1, PE8, PE18, PE42, PE52, DD-PE1 to DD-PE6 |", "",
              "A fourth, smaller outcome: recognise an Achaemenid audience relief and a Sasanian investiture relief on sight, and read one royal name in Old Persian transcription (PE50, PE51)."]
    else:
        s += [f"| 1 | Place any event, find or king of the Viking Age within its region and half-century, and say what the date rests on | {lastcore}'s examination, sections 1 and 2; the anchor-date table of NS3 from memory | NS2 to NS30 |",
              f"| 2 | Give the cosmos, the main gods and the main myths as the sources state them, naming for each element its earliest witness and whether Snorri stands alone | {lastcore}, section 3; the source tables of NS37 and NS45 | NS31 to NS52 |",
              f"| 3 | Grade a claim about the Vikings or the Norse gods on the seven-grade key, and name what would change the grade | {lastcore}, section 4; the saga table of NS34 | NS1, NS34, NS53, DD-NS1 to DD-NS12 |", "",
              "A fourth, smaller outcome: read a rune-stone memorial formula in transliteration and date an object by its art style (NS6, NS22, NS54)."]
    s += ["", "## 4 · Units and modules", "",
          f"{len(m.U) + len(m.D)} syllabus units: {len(m.U)} core, {len(m.D)} deep dives. \"Takes\" names the filed modules a writer's packet must hold beyond {first}.", "", "### Core", "",
          "| Unit | Code | Title | Scope in one line | Takes |", "|---|---|---|---|---|"]
    for x in mods:
        if x['dd'] and x['first'] and x['code'] == f'DD-{K}1':
            s += ["", "### Deep dives", "", "| Unit | Code | Title | Scope in one line | Takes |", "|---|---|---|---|---|"]
        s.append(f"| {x['unit'] if x['first'] else ''} | {x['code']} | {x['title']} | {x['scope']} | {x['takes']} |")
    s += ["", "## 5 · Order, chats and search", "",
          f"**Writing order** is the code order: {first} to {lastcore}, then DD-{K}1 to {last}. {first} comes first because it sets the grade key. Each module is written after every module before it is filed, so the modules written from others ({lastcore} and the last module of each deep dive) already stand last in their groups.", "",
          "**Chats.** Setup runs alone and writes no module. Then the course is written in chats of four modules each, in writing order; the last chat takes what is left and works the closing corrections. Each is a thin Sonnet 5.5 main chat with fresh Opus 5.5 agents, run with `python3 kit/next_prompt.py --bundle 4`: each module is checked, filed, landed and published before the next begins, so a chat that stops strands nothing.", "",
          btable('none: files the design, builds, verifies, publishes'), "",
          f"Every writing chat starts from the same two lines, the starter (prompts §6), which also resume a chat that stopped part-way. The backlog's writing rows are grouped under these {nb} headings.", "",
          f"**No gate rows.** A point where the owner reads before more is written sits on a bundle boundary, and his starting the next chat is the go: after bundle 1 (the access rule's test) and after bundle {core_b} (the core complete).", "",
          f"**Search flag.** Under the floor every writer searches in order to open its sources, so the flag here means one thing only: the module states facts that can change, and owes the six-month staleness check. On: {', '.join(on)}. Off: the rest.", "",
          f"## 6 · Sourcing: the course's part (designed as Part {part} of `sourcing-standard.md`; the setup row uses the next free Part number)", ""]
    s += [f"- [ ] {x}" for x in m.SOURCING]
    s += ["", "## 7 · Models and chats", "", "| Work | Model |", "|---|---|",
          "| This design chat | Fable 5.2 |", f"| {C['setup']}, registration: the chat | Sonnet 5.5, thin |", f"| {C['setup']}: the registrar and its checker | fresh Opus 5.5 agents |",
          f"| Bundles 1 to {nb}: the chat | Sonnet 5.5, thin |", "| Writer, fresh checker, applier, filer (one each per module), corrections checker | fresh Opus 5.5 agents |", "",
          "## 8 · Decisions taken in this chat", "", "| # | Decision | By |", "|---|---|---|",
          "| D1 | " + D1 + " |",
          f"| D2 | Size from the subject: {ncore} core modules and two deep dives of 6 | design |",
          f"| D3 | Deep dives: {m.D[0][0].split(': ')[1]}; {m.D[1][0].split(': ')[1]} | design |",
          "| D4 | Sources reputable and verifiable: the floor of `method.md` §9 applies in full | the owner, standing |",
          "| D5 | Registered as a markdown course with Personal Mythology's module anatomy, as Egypt (P71; `new-course` §1) | design |",
          f"| D6 | Codes {first} to {lastcore} and DD-{K}1 to {last}, so the kit's parsers need no change | design |",
          "| D7 | No audit unit (S-NOAUDIT) | design |",
          f"| D8 | Setup alone, then {nb} chats of four modules with `--bundle 4`; one two-line starter; no gate rows; the last chat works the closing corrections; a reply ends with the starter | the owner, run plan of 21 Nov 2026 |",
          f"| D9 | The search flag means \"owes a staleness check\"; on for {len(on)} modules | design |",
          f"| D10 | The same seven evidence grades as Egypt, defined again by {first} with examples of this culture, so the History track reads on one key | design |",
          "| D11 | Faith, people and identity questions are treated as evidence with named positions (flag F5) | design |",
          "| D12 | The seed bibliography's existence check is the setup row's work, before the first module is written; this chat saw only the entries marked \"seen\" | design, to save Fable |",
          "| D13 | The design is filed in the repo under `inbox/`, not kept in a chat artifact (the record rule, 6 Dec 2026) | design |", "",
          "## 9 · Proposals and flags", "",
          f"Worked by {C['setup']} unless the owner vetoes one. ⚠ marks disruption elsewhere.", "",
          "| # | Proposal | Disruption |", "|---|---|---|",
          f"| P-{K}1 | Add the course's sourcing part (section 6 above) to `docs/sourcing-standard.md` under the next free Part number, and a {C['short']} section to `kit/AGENT-SPEC.md` (the name forms and transcription the first three modules set; date style) | none |",
          f"| P-{K}2 | Remove {C['short']} from the History track's `planned` in `catalog.toml` and add `{cid}` to `course_order` after `{C['after']}` (after `egypt` if `{C['after']}` is not registered) | none |",
          f"| P-{K}3 | The pack's reading page still lacks the dispute box, the closed Self-test answers and Carry forward's class if P-EG2 is open on the day: this course needs the same forms. {C['setup']} does not work it; it records the dependency beside P-EG2 so one fix serves Egypt, Persia and Norse | ⚠ touches the shared renderer when P-EG2 is worked |",
          f"| P-{K}4 | The ten outlines the course starts with (`new-course` §5b): {m.OUTLINES}. Waived at setup as for Egypt (no filed text names them yet); row G-R-{K} proposed for after the last module | none |",
          f"| P-{K}5 | Each chat schedules the next bundle itself, as Egypt's prompts §5b, with the same model guard | ⚠ unattended publishing of Academy |", "",
          f"Flags that open `courses/{cid}/notes/syllabus-flags.md`:", "", "| # | Affects | Flag |", "|---|---|---|"]
    s += [f"| {f[0]} | {f[1]} | {f[2]} |" for f in m.FLAGS]
    s += ["", "## 10 · What was checked and what was not", "",
          "**Checked in this chat, by reading the repo at `373ecd7`:** `docs/method.md`, `docs/courses-index.md`, `docs/BACKLOG.md`, `docs/reader.md`, the `new-course` skill, `docs/egypt-syllabus.md`, `docs/egypt-prompts.md`, the preamble and first briefs of `courses/egypt/briefs.md`, the form of `courses/egypt/notes/bibliography.md`, the History track's `planned` in `catalog.toml`, and the file names of all filed Greek and Roman modules.", "",
          f"**Checked on the web, {TODAY} (search results read; no page fetched):** that the entries marked \"seen\" in the seed bibliography exist and where they are open.", "",
          "**Not checked:**", "",
          "- **No source was read for what it says.** The briefs were written from the designer's knowledge. Every name, number, designation and passage in a brief is a pointer for the writer, who must open the source; a brief is not evidence. A brief that proves wrong is a flag, by the carry-forward rule.",
          "- The seed bibliography's other entries were not checked for existence (D12).",
          "- Which Greek and Roman modules cover each cross-reference: the row paragraphs name the likely module from its file name; the writer opens it.",
          "- Whether P-EG2 is still open, and the next free Part number, on the day the setup row runs.",
          "- Nothing was built, verified or published to Academy.", ""]
    syllabus = '\n'.join(s)

    # ---------- prompts
    wr = [
     ("Open before citing.", "Every reference is found by a search and read at its publisher's page, its DOI address, an open-access repository or the holding institution's own page before it carries a claim. The seed bibliography says only that an entry is believed to exist."),
     ("Source log.", "`out/sources.md`: one row per reference with the address opened, what was read (full text, chapter, entry, abstract, database or catalogue record), the date, and the claims it carries. A reference that could not be opened is listed as not opened and carries nothing. A title is the work's own title; a figure is cited to the work that reports it, not to one that repeats it; each Sources entry is checked against the publisher's record before hand-in."),
     ("Where to look first.", C['where_first'] + " A book that will not open is not cited from memory: use an opened reporter, named as the reporter, or leave the name out and state the view unattributed with its grade."),
     (f"{C['adj']} texts.", "Cite by standard designation and by the edition or translation opened; name the translator. Quote only what was read, under 15 words."),
     ("Later and outside sources.", C['later_rule']),
     ("Dates and numbers.", f"Every date follows {C['date_conv']} and says what it rests on; a disputed one gives the range. Every number names whose figure it is."),
     ("Grade every claim", f"by {first}'s key. From {K}2 on, the key arrives in the packet inside {first}."),
     ("Dispute boxes.", "Wherever sources or scholars differ: a paragraph opening `**Where sources disagree.**`, a named source or scholar on each side, each from an opened text. Several per module."),
     ("Claims under examination.", "A popular or fringe claim is stated as it circulates, attributed to the kind of source that makes it, set against the evidence, graded, and not mocked. Its promoters' books, sites and films are not Sources."),
     ("Faith and identity.", f"In {C['faith']} ({C['faith_what']}): evidence and named positions; no confession, nation or camp argued for."),
     ("Lane.", f"Every module before this one is filed and in the packet: point to it by code, do not retell it, and open it first. The modules after it are not written: the brief's \"Not here\" line names what is theirs; give it a sentence and hand off by code. Modules of other courses are pointed to by their own codes, after opening the copy in `other-courses/`; one that is not in the packet is not pointed to, and the missing module is listed under Needs. A name keeps the English form {K}2 gave it."),
     ("Anatomy and style.", f"`kit/AGENT-SPEC.md`: the forms allowed, 6 to 10 sections, the Self-test (10) and Carry forward (3) with their exact headings, the brief's own deliverable placed before the Self-test. British spelling, no em dashes, no emoji, no preamble. {C['sign_rule']}"),
     ("Figures.", f"After the draft, the figure pass of `skills/write-unit` §4b. {C['figures']} Every label and number is already in the sourced text."),
     ("Flags and corrections.", "A contradiction with a filed module or a brief, a mistake noticed in a filed module (this course's or another's), a brief that names a source, number or passage the opened evidence does not bear out, or a need the syllabus does not meet, goes to `out/notes.md`: under **Contradictions** with the quoted passage, what is wrong, the source and the exact replacement; under **Needs** with every module it affects and a proposed change. The writer never rewords a brief; it writes what the evidence carries and flags the brief."),
     ("Hand-in.", "`out/unit.md` (front matter, the module, the deliverable, Self-test, Carry forward, Sources); `out/sources.md`; `out/notes.md` with **Case facts** written as \"none\" (the course has no case), **Contradictions** and **Needs**, an empty list written as \"none\"; the figures rendered; `out/unsure.md`, up to ten claims it is unsure of, closing with the `Object:` line; a reply of six lines at most (its model, the files it wrote, the counts of its lists, references opened and not opened, brief items it could not source)."),
    ]
    ck = [
     ("References exist and match.", "Every Sources entry against its publisher's or Crossref's record."),
     ("Claims against sources.", f"Every cited claim opened and read against its source; \"unverifiable\" where the source will not open, never a pass. {C['checker_desig']}"),
     ("Grades.", f"Each grade against {first}'s key. {C['checker_grade']}"),
     ("Time and number.", C['checker_time']),
     ("Names and positions.", "Every view attached to a scholar found in that scholar's opened text or in the named reporter; every dispute box with someone on each side; no claim under examination left standing as fact."),
     ("Lane, pointers, tone.", "Nothing retold from a filed module, and no fact (a date, a number, a spelling of a name, a designation) stated differently from a filed module without a flag; nothing taken from a later module's lane beyond a sentence; every pointer opened and true; the preamble's tone and style rules; the faith-and-identity rule where it applies."),
     ("Closing material and figures.", "The brief's deliverable built in full; ten Self-test questions whose answers agree with the body; three Carry forward ideas; every figure's labels and numbers traced to the text."),
    ]
    starter = f"{CLONE}\n{name}, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course {cid} --bundle 4` and work what it prints in full, unattended."
    setup = f"""{CLONE}
{RULE}
Row {C['setup']}, setup of the course {name}. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. File the design, build, verify, land and publish. Write no module. Unattended: ask nothing unless a repo script is refused or the design cannot be read.

Run `python3 kit/land.py start {C['setup']}`. Before changing anything, save the output of `python3 kit/next_prompt.py --row W-EG1` to a file outside the repo.

The design is four files in `inbox/{cid}/`: `{cid}-syllabus.md`, `briefs.md`, `{cid}-prompts.md` and `bibliography.md`. Check each against the sha256 in `inbox/{cid}/SHA256`. The model of a finished registration is `courses/egypt/` with row S-EG0 in `docs/CHANGELOG.md`: follow what that row did, with its overrides.

A registrar (a fresh Agent on model opus) does the repo work from those four files and `skills/new-course`; a second fresh Agent on model opus checks the registration and edits nothing. You never open a brief. No brief is reworded, by anyone.

The registrar:
1. Follows `skills/new-course` steps 4 to 6 for a markdown course, id `{cid}`, folder `courses/{cid}/`, from `courses/_template/`, as `courses/egypt/` was made: `briefs.md` as given, byte for byte; `course.toml` and `pages/` from the syllabus (identity §2, goal and outcomes §3, units and Takes lines §4, writing order and search flags §5, decisions §8), with the Aim and Gives lines made as the comment in `courses/egypt/course.toml` says they were made there; `notes/bibliography.md`, `notes/syllabus-flags.md` opened with the syllabus's flags (F2's "every module" written as the codes), and an empty `notes/names.md`; private, History track, family label Personal Mythology; proposal P-{K}2 for `catalog.toml`.
2. Saves the syllabus as `docs/{cid}-syllabus.md`, and builds `docs/{cid}-prompts.md` as the prompts file's section 0 says: sections 0 to 7 as given, then the writing template copied from `docs/egypt-prompts.md` as it stands on the day (the code block under "Rows W-EG1 to W-DD-EG21", with its slots line), its course-specific parts replaced by sections 1 to 4 of this course's prompts file and its row table by section 3; `prompts_doc` set in the course's `course.toml`.
3. In `kit/next_prompt.py`, adds `{cid}` to `QUEUE` after `{C['after']}` (after `egypt` if `{C['after']}` is not there) and changes nothing else: no `HOLDS` entry, no `GATES` entry, no new option, no other kit `.py` file edited. Then `python3 kit/next_prompt.py --row W-EG1` prints byte for byte what was saved before; if it does not, the change is undone and redone until it does.
4. Works proposals P-{K}1 to P-{K}5 of the syllabus's §9, each under its warning. No outline is added and `reliefs` is not set (P-{K}4): row G-R-{K} goes under Proposed in `docs/BACKLOG.md`, in the form of G-R-EG.
5. Checks every entry of the seed bibliography for existence at Crossref's or the publisher's record, corrects the entry to the record, strikes any it cannot find, and writes how each was checked, in the form of `courses/egypt/notes/bibliography.md`. It checks no entry for what it says.
6. Adds the course's sourcing part (the syllabus's §6, its items word for word) to `docs/sourcing-standard.md` under the next free Part number, and writes that number wherever the design says Part {part}; adds the {C['short']} section to `kit/AGENT-SPEC.md`; adds the course's section to `docs/courses-index.md` (0 of {total} written; every module in writing order with model Opus 5.5, its search flag and its vault path) and takes {C['short']} out of "Courses to come (Personal Mythology)".
7. Adds the writing rows {mods[0]['row']} to W-{lastcore} and W-DD-{K}1 to {mods[-1]['row']} to the queue of `docs/BACKLOG.md` in a new section after the last course's rows, grouped under one heading per chat exactly as the prompts file's section 0 lists them (Bundle 1 to Bundle {nb}), the first row of each group holding the starter and the others "runs in the chat of <first row>", with {mods[0]['row']}'s prompt saved by `python3 kit/next_prompt.py --row {mods[0]['row']} --save`; removes the setup row's section; and adds an entry to `docs/site-log.md`.
8. Builds and verifies (ALL CHECKS PASSED, `index_check.py`, `private_terms.py`), runs `python3 kit/baseline.py --check` (no page of another course changed but the home, the History track's page and what a new sourcing Part is known to change), and looks at the course home at the three widths.

The checker reads the registration against the four files: every brief byte for byte; every module's title, order, search flag and Takes line; the goal and outcomes; the sourcing part against the syllabus's §6; the template's replaced sections, its clone line and its Reply against the prompts file; the backlog's {nb} groups; the `next_prompt.py` diff (one added queue entry) and the byte-identical row. Its findings are fixed before landing.

Then land (`kit/land.py land`), publish Academy once from a fresh build of the landed HEAD (the artifact, read first, then `kit/deploy.sh`), close the row by `docs/method.md` §8 (the changelog row, the site log, `inbox/{cid}/` deleted once its files are filed, a dated copy of this prompt under `docs/archive/`) and refresh the Project mirrors, adding the course's three data mirrors.

One reply. It says what was registered, the bibliography entries struck, the proposals raised (worked in {mods[0]['row']}'s row unless I veto), and any task only I can do. It schedules bundle 1 as the prompts file's section 5b says, or says it has no scheduling tool. It ends with the starter in a code block: the two lines of the prompts file's section 6."""
    p = [f"# Prompts: {name}", "",
         f"Sections 0 to 7 are the design's prompts file of {TODAY} (Fable 5.2, row S-HIST0). The writing template that `kit/next_prompt.py` prints is added below them by row {C['setup']}.", "",
         f"## 0 · The run plan (the owner, 21 Nov 2026)", "",
         f"These rules govern every chat of this course. Where the copied template says otherwise, these win, and {C['setup']} changes the template to match.", "",
         f"1. **Clone line.** Every prompt meant to be pasted into a session, the setup prompt, the starter and each row's prompt as `kit/next_prompt.py` prints and saves it, opens with exactly this line and says nothing else about cloning, attaching the repo, add_repo, registering it or approval:\n   `{CLONE}`",
         f"2. **Setup runs alone.** Row {C['setup']} files the design, builds, verifies and publishes, and writes no module. In `kit/next_prompt.py` it only adds the course to `QUEUE`, and it checks that another course's row prints byte-identical before and after. No `HOLDS` or `GATES` entry.",
         "3. **Bundles of four.** After setup, the course is written in chats of four modules each, in writing order; the last chat takes what is left. Each is a thin Sonnet 5.5 main chat with fresh Opus 5.5 agents, run with `python3 kit/next_prompt.py --bundle 4`: each module is checked, filed, landed and published before the next begins, so a chat that stops strands nothing.",
         "4. **One starter.** Every writing chat starts from the same two lines (section 6), which also resume a chat that stopped part-way.",
         "5. **No gate rows.** A point where the owner reads before more is written sits on a bundle boundary; his starting the next chat is the go. Nothing for him to close by hand.",
         "6. **Closing corrections.** The last chat works every correction and flag still open itself, and delivers a closing prompt only if something remains, saying why.",
         "7. **Replies.** A chat's one reply ends with the starter in a code block, not a long prompt. A task is left for the owner only where no agent can do it. Proposals are worked in the next row unless he vetoes them.",
         "8. **Record.** The chats are in the syllabus's order section (§5), the backlog's writing rows are grouped the same way, and these rules stand here. Every chat follows the record rule (`docs/method.md` §9).", "",
         f"**The chats.** Setup, then {nb} bundles: {total} modules in writing order, which is the code order.", "", btable('none: files the design'), "",
         f"**The template.** The writing template is not rewritten here. The repo holds a working one for a course of the same build, `docs/egypt-prompts.md` (the code block under \"Rows W-EG1 to W-DD-EG21\"). {C['setup']} copies it into `docs/{cid}-prompts.md` as it stands on the day, replaces its course-specific parts (the course's name, id, codes, paths and sourcing Part; the carry-forward rule; the writer rules; the checker's passes; the row table) with sections 1 to 4 below, and keeps everything else (the thin chat's rules, the agent rules, the web rule, the scripts, the checkpoint commits, `kit/land.py`, the publish, the close, the Reply ending with the starter).", "",
         "## 1 · Writer rules", "", "The writer is one fresh Opus 5.5 agent with its packet and nothing else. One writer per module.", ""]
    p += [f"{i}. **{a}** {t}" for i, (a, t) in enumerate(wr, 1)]
    p += ["", "## 2 · The fresh checker's seven passes", "",
          "One fresh Opus 5.5 agent per module, with live search, that has not seen the module written. It writes findings (error, should-fix, minor) and edits nothing. A reference that does not exist stops the row.", ""]
    p += [f"{i}. **{a}** {t}" for i, (a, t) in enumerate(ck, 1)]
    p += ["", f"It also runs the module against the course's part of `docs/sourcing-standard.md` (designed as Part {part}) line by line.", "",
          "## 3 · This row in particular", "", "One paragraph per row, read by `kit/next_prompt.py` and printed in that row's prompt.", "", "| Row | Paragraph |", "|---|---|"]
    for x in mods:
        p.append(f"| {x['row']} | Search {x['search']}. {m.PARA[x['ui']]} |")
    p += ["", "## 4 · The carry-forward rule (the owner, standing), as this course runs it", "",
          "Nothing found goes unrecorded or waits for a later audit. It applies to every row of this course, the last included.", "",
          "1. **What counts.** Any error, mistake, contradiction, unverified claim, missing source or unmet need, found before, during or after a module is written: by the writer, the fresh checker, the applier, the filer, the corrections checker, a script, or the owner.",
          "2. **About a module already filed** (this course's, or a module of another course that a writer opened). It goes into the next row's prompt as a correction, with the module, the passage, what is wrong and the source. The next row fixes it first, before it writes: each change is checked by a fresh agent against its source and the syllabus, applied as an exact replacement, and recorded.",
          f"3. **About a module not yet written.** It becomes a flag in `courses/{cid}/notes/syllabus-flags.md` naming every module it affects, and it is printed in each of those modules' prompts as a guideline. A flag that would change a brief is proposed, never applied by the chat that raised it.",
          "4. **About the module being written.** It is fixed in the same row before filing. What cannot be fixed (a source that will not open) is cut or marked unverified in the module, and carried as in 2.",
          f"5. **The next row's prompt always exists.** Every row saves the next row's prompt into its row of `docs/BACKLOG.md` (`kit/next_prompt.py --save`), already holding every correction still open, every open flag that names that module, every carried proposal, and any guideline of the template that the row showed needs updating, with the update made in `docs/{cid}-prompts.md`. Inside a bundle the chat prints and works it itself. The chat's reply does not print it: the reply ends with the starter (rule 7 of the run plan), and the starter prints it.",
          "6. **Nothing is dropped silently.** A correction or flag leaves the prompt only when it is resolved, with the row and the report that resolved it written beside it.",
          f"7. **The last chat** (bundle {nb}, after {mods[-1]['row']} is published) works every correction and flag still open itself, under the same limits as any corrections step. It delivers a closing prompt only if something remains, with the reason each item could not be closed; if nothing remains, the reply says the course is complete and ends without a starter.", "",
          "## 5 · When a chat stops, and where the owner reads", "",
          "A bundle runs its rows one after another, each to its publish. It stops before its last row is closed only when: the session's permission check refuses a repo script; an agent states a model that is not Opus 5.5; a module gets a second `rewrite` verdict; `verify.py` fails twice on the same check. It then says why in one line, and its reply still ends with the starter, which resumes at the first module not filed. It never stops to ask a question.", "",
          "There is no gate row. Two bundle boundaries are worth a read, and starting the next chat is the go:", "",
          f"- **After bundle 1** ({', '.join(x['code'] for x in bundles[0])}). The reply states, per module, the references opened and not opened and the brief items that could not be sourced. This is the test of the access rule: if writers could not open enough, say so before starting bundle 2, and the next chat begins with the change.",
          f"- **After bundle {core_b}** ({lastcore} filed). The core is complete.", "",
          "**What the owner does by hand:** paste the setup prompt once. After that the chats schedule one another (section 5b); he pastes the starter only where a chat could not schedule the next, or to resume one that stopped. No file to attach, no gate to close, no proposal to confirm.", "",
          f"## 5b · Scheduling the next bundle (P-{K}5)", "",
          "1. **At its close**, after its last module is published and the row closed, the setup chat and every bundle but the last looks for a scheduling tool that starts a new chat in this Project. If it has one, it schedules one run, ten minutes later, whose prompt is the starter (section 6), word for word, and nothing else.",
          "2. **The reply says** that the next bundle is scheduled and for when, and which approval setting the scheduled chat got. It still ends with the starter in a code block.",
          "3. **Model guard.** A chat started by a schedule states its model first. If it is not Sonnet 5.5, it changes nothing, says so in one line and stops; nothing is rescheduled. The pasted starter then runs that bundle.",
          "4. **No chain after a stop.** A chat that stopped for a reason in section 5 schedules nothing. Neither does a chat with no scheduling tool: its reply says so and ends with the starter.",
          f"5. **The two read points** (after bundle 1 and after bundle {core_b}) are not held by the schedule: the next bundle starts on its own. To hold one, cancel the scheduled run named in that reply.",
          "6. **The last chat** schedules nothing.", "",
          "## 6 · The starter", "", "Every writing chat starts from these two lines, in a new chat in the Learning Project. They also resume a chat that stopped part-way.", "", "```", starter, "```", "",
          f"## 7 · The setup prompt, row {C['setup']}", "", "Pasted once into a new chat in the Learning Project, on Sonnet 5.5, alone: no other chat is writing to the repo while it runs.", "", "```", setup, "```", ""]
    prompts = '\n'.join(p)

    # ---------- bibliography
    nent = sum(len(g[2]) for g in m.BIB); nseen = sum(1 for g in m.BIB for e in g[2] if e[2] == 'seen')
    bl = [f"# Seed bibliography: {name}", "",
          f"Compiled {TODAY} from the designer's knowledge (row S-HIST0, Fable 5.2). **Not yet checked for existence**, but for the {nseen} entries marked \"seen\": each of those appeared, with the details given here, in a web search on {TODAY} (search results read; no page fetched). Row {C['setup']} checks every entry for existence against Crossref's or the publisher's record before the first module is written, corrects each to its record and strikes what it cannot find (syllabus decision D12). Nobody has checked what any entry says. A writer opens an entry before citing it, and an entry that cannot be opened carries no claim (preamble; flag F2).", "",
          f"Kept short on purpose: {nent} entries. A module may add a source it finds and opens; it lists the addition in its notes so this file can take it.", "",
          "\"Open\" says where a writer is likely to be able to read it, as the design judged it: OA (open access at the publisher or an institutional repository), DOI (the journal's page; the abstract at least), Press (a book at its publisher: often the record and contents only, so plan on an opened reporter).", ""]
    for title, letter, ents in m.BIB:
        bl += [f"## {title}", "", "| Code | Reference | Open | Seen in this chat | Modules |", "|---|---|---|---|---|"]
        for i, e in enumerate(ents, 1):
            bl.append(f"| {letter}{i} | {e[0]} | {e[1]} | {'seen in a search, ' + TODAY if e[2] == 'seen' else 'no'} | {e[3]} |")
        bl.append("")
    bib = '\n'.join(bl)

    d_ = OUT / cid; d_.mkdir(parents=True, exist_ok=True)
    files = {f'{cid}-syllabus.md': syllabus, 'briefs.md': briefs, f'{cid}-prompts.md': prompts, 'bibliography.md': bib}
    sha = []
    for fn, tx in files.items():
        if not tx.endswith('\n'): tx += '\n'
        (d_ / fn).write_text(tx, encoding='utf-8')
        sha.append(f"{hashlib.sha256(tx.encode()).hexdigest()}  {fn}")
    (d_ / 'SHA256').write_text('\n'.join(sha) + '\n')
    words = {fn: len(tx.split()) for fn, tx in files.items()}
    return dict(cid=cid, name=name, total=total, ncore=ncore, ndd=ndd, nb=nb, on=on, setup=setup, starter=starter, words=words, mods=mods, C=C, core_b=core_b)

if __name__ == '__main__':
    import json
    res = [build(x) for x in sys.argv[2:]]
    for r in res:
        print(r['cid'], r['total'], r['ncore'], r['ndd'], r['nb'], r['core_b'], r['on'], r['words'])
        pathlib.Path(f"/home/claude/gen/{r['cid']}-setup.txt").write_text(r['setup'] + '\n')
        pathlib.Path(f"/home/claude/gen/{r['cid']}-starter.txt").write_text(r['starter'] + '\n')
