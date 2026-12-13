# Prompts: Persian history and mythology

Sections 0 to 7 are the design's prompts file of 13 Dec 2026 (Fable 5.2, row S-HIST0). The writing template that `kit/next_prompt.py` prints is added below them by row S-PE0.

## 0 · The run plan (the owner, 21 Nov 2026)

These rules govern every chat of this course. Where the copied template says otherwise, these win, and S-PE0 changes the template to match.

1. **Clone line.** Every prompt meant to be pasted into a session, the setup prompt, the starter and each row's prompt as `kit/next_prompt.py` prints and saves it, opens with exactly this line and says nothing else about cloning, attaching the repo, add_repo, registering it or approval:
   `Clone apcanario/learning (shallow, push access).`
2. **Setup runs alone.** Row S-PE0 files the design, builds, verifies and publishes, and writes no module. In `kit/next_prompt.py` it only adds the course to `QUEUE`, and it checks that another course's row prints byte-identical before and after. No `HOLDS` or `GATES` entry.
3. **Bundles of four.** After setup, the course is written in chats of four modules each, in writing order; the last chat takes what is left. Each is a thin Sonnet 5.5 main chat with fresh Opus 5.5 agents, run with `python3 kit/next_prompt.py --bundle 4`: each module is checked, filed, landed and published before the next begins, so a chat that stops strands nothing.
4. **One starter.** Every writing chat starts from the same two lines (section 6), which also resume a chat that stopped part-way.
5. **No gate rows.** A point where the owner reads before more is written sits on a bundle boundary; his starting the next chat is the go. Nothing for him to close by hand.
6. **Closing corrections.** The last chat works every correction and flag still open itself, and delivers a closing prompt only if something remains, saying why.
7. **Replies.** A chat's one reply ends with the starter in a code block, not a long prompt. A task is left for the owner only where no agent can do it. Proposals are worked in the next row unless he vetoes them.
8. **Record.** The chats are in the syllabus's order section (§5), the backlog's writing rows are grouped the same way, and these rules stand here. Every chat follows the record rule (`docs/method.md` §9).

**The chats.** Setup, then 17 bundles: 65 modules in writing order, which is the code order.

| Chat | Rows | Units |
|---|---|---|
| Setup | S-PE0 | none: files the design |
| Bundle 1 | W-PE1, W-PE2, W-PE3, W-PE4 | PE1, PE2, PE3, PE4 |
| Bundle 2 | W-PE5, W-PE6, W-PE7, W-PE8 | PE5, PE6, PE7, PE8 |
| Bundle 3 | W-PE9, W-PE10, W-PE11, W-PE12 | PE9, PE10, PE11, PE12 |
| Bundle 4 | W-PE13, W-PE14, W-PE15, W-PE16 | PE13, PE14, PE15, PE16 |
| Bundle 5 | W-PE17, W-PE18, W-PE19, W-PE20 | PE17, PE18, PE19, PE20 |
| Bundle 6 | W-PE21, W-PE22, W-PE23, W-PE24 | PE21, PE22, PE23, PE24 |
| Bundle 7 | W-PE25, W-PE26, W-PE27, W-PE28 | PE25, PE26, PE27, PE28 |
| Bundle 8 | W-PE29, W-PE30, W-PE31, W-PE32 | PE29, PE30, PE31, PE32 |
| Bundle 9 | W-PE33, W-PE34, W-PE35, W-PE36 | PE33, PE34, PE35, PE36 |
| Bundle 10 | W-PE37, W-PE38, W-PE39, W-PE40 | PE37, PE38, PE39, PE40 |
| Bundle 11 | W-PE41, W-PE42, W-PE43, W-PE44 | PE41, PE42, PE43, PE44 |
| Bundle 12 | W-PE45, W-PE46, W-PE47, W-PE48 | PE45, PE46, PE47, PE48 |
| Bundle 13 | W-PE49, W-PE50, W-PE51, W-PE52 | PE49, PE50, PE51, PE52 |
| Bundle 14 | W-PE53, W-DD-PE1, W-DD-PE2, W-DD-PE3 | PE53, DD-PE1, DD-PE2, DD-PE3 |
| Bundle 15 | W-DD-PE4, W-DD-PE5, W-DD-PE6, W-DD-PE7 | DD-PE4, DD-PE5, DD-PE6, DD-PE7 |
| Bundle 16 | W-DD-PE8, W-DD-PE9, W-DD-PE10, W-DD-PE11 | DD-PE8, DD-PE9, DD-PE10, DD-PE11 |
| Bundle 17 | W-DD-PE12 | DD-PE12 |

**The template.** The writing template is not rewritten here. The repo holds a working one for a course of the same build, `docs/egypt-prompts.md` (the code block under "Rows W-EG1 to W-DD-EG21"). S-PE0 copies it into `docs/persia-prompts.md` as it stands on the day, replaces its course-specific parts (the course's name, id, codes, paths and sourcing Part; the carry-forward rule; the writer rules; the checker's passes; the row table) with sections 1 to 4 below, and keeps everything else (the thin chat's rules, the agent rules, the web rule, the scripts, the checkpoint commits, `kit/land.py`, the publish, the close, the Reply ending with the starter).

## 1 · Writer rules

The writer is one fresh Opus 5.5 agent with its packet and nothing else. One writer per module.

1. **Open before citing.** Every reference is found by a search and read at its publisher's page, its DOI address, an open-access repository or the holding institution's own page before it carries a claim. The seed bibliography says only that an entry is believed to exist.
2. **Source log.** `out/sources.md`: one row per reference with the address opened, what was read (full text, chapter, entry, abstract, database or catalogue record), the date, and the claims it carries. A reference that could not be opened is listed as not opened and carries nothing. A title is the work's own title; a figure is cited to the work that reports it, not to one that repeats it; each Sources entry is checked against the publisher's record before hand-in.
3. **Where to look first.** The Encyclopaedia Iranica (iranicaonline.org or Brill's platform; cite the signed entry, its author and its date); the Achaemenid Royal Inscriptions online (ARIo, on Oracc) for every Achaemenid inscription; ISAC's open publications for Persepolis (Schmidt; Hallock, OIP 92; Cameron, OIP 65; Garrison and Root, OIP 117); the Corpus Avesticum Berolinense for the Avesta; the journal article at its DOI; the museum's own record for an object. A book that will not open is not cited from memory: use an opened reporter, named as the reporter, or leave the name out and state the view unattributed with its grade.
4. **Persian texts.** Cite by standard designation and by the edition or translation opened; name the translator. Quote only what was read, under 15 words.
5. **Later and outside sources.** State the gap in centuries whenever Herodotus, Ctesias, Xenophon, a Roman historian, a Pahlavi book of the ninth century, al-Tabari or the Shahnameh is used for an earlier period, and say which side of a war the writer stood on.
6. **Dates and numbers.** Every date follows PE3's convention and says what it rests on; a disputed one gives the range. Every number names whose figure it is.
7. **Grade every claim** by PE1's key. From PE2 on, the key arrives in the packet inside PE1.
8. **Dispute boxes.** Wherever sources or scholars differ: a paragraph opening `**Where sources disagree.**`, a named source or scholar on each side, each from an opened text. Several per module.
9. **Claims under examination.** A popular or fringe claim is stated as it circulates, attributed to the kind of source that makes it, set against the evidence, graded, and not mocked. Its promoters' books, sites and films are not Sources.
10. **Faith and identity.** In PE8, PE33, PE35 to PE44 and PE52 (Zoroastrianism is a living religion; the Bible's Cyrus, the Arab conquest and modern Iranian national feeling are live subjects): evidence and named positions; no confession, nation or camp argued for.
11. **Lane.** Every module before this one is filed and in the packet: point to it by code, do not retell it, and open it first. The modules after it are not written: the brief's "Not here" line names what is theirs; give it a sentence and hand off by code. Modules of other courses are pointed to by their own codes, after opening the copy in `other-courses/`; one that is not in the packet is not pointed to, and the missing module is listed under Needs. A name keeps the English form PE2 gave it.
12. **Anatomy and style.** `kit/AGENT-SPEC.md`: the forms allowed, 6 to 10 sections, the Self-test (10) and Carry forward (3) with their exact headings, the brief's own deliverable placed before the Self-test. British spelling, no em dashes, no emoji, no preamble. Old Persian, Avestan and Middle Persian words are given in a plain transcription set by PE2, with the standard English name beside them; cuneiform, Avestan script and Pahlavi script are described in words and never printed (flag F1).
13. **Figures.** After the draft, the figure pass of `skills/write-unit` §4b. A king list or a campaign is a timeline; a dynasty is a tree; the lands of the empire by source are a matrix; competing dates for Zarathustra are a range. Every label and number is already in the sourced text.
14. **Flags and corrections.** A contradiction with a filed module or a brief, a mistake noticed in a filed module (this course's or another's), a brief that names a source, number or passage the opened evidence does not bear out, or a need the syllabus does not meet, goes to `out/notes.md`: under **Contradictions** with the quoted passage, what is wrong, the source and the exact replacement; under **Needs** with every module it affects and a proposed change. The writer never rewords a brief; it writes what the evidence carries and flags the brief.
15. **Hand-in.** `out/unit.md` (front matter, the module, the deliverable, Self-test, Carry forward, Sources); `out/sources.md`; `out/notes.md` with **Case facts** written as "none" (the course has no case), **Contradictions** and **Needs**, an empty list written as "none"; the figures rendered; `out/unsure.md`, up to ten claims it is unsure of, closing with the `Object:` line; a reply of six lines at most (its model, the files it wrote, the counts of its lists, references opened and not opened, brief items it could not source).

## 2 · The fresh checker's seven passes

One fresh Opus 5.5 agent per module, with live search, that has not seen the module written. It writes findings (error, should-fix, minor) and edits nothing. A reference that does not exist stops the row.

1. **References exist and match.** Every Sources entry against its publisher's or Crossref's record.
2. **Claims against sources.** Every cited claim opened and read against its source; "unverifiable" where the source will not open, never a pass. Every designation of an Iranian text (inscription siglum and paragraph, tablet number, Avestan chapter and stanza, Pahlavi chapter, Shahnameh reign) against an opened edition, translation or record.
3. **Grades.** Each grade against PE1's key. A Greek, Roman or Arabic writer never grades as attested for a Persian event he did not see; the Shahnameh and the Pahlavi books never grade as attested for anything before the Sasanians; an announcement never grades above announced; a single scientific study is scientific, not consensus.
4. **Time and number.** Every regnal date on PE3's convention and naming its system; every gap between source and event stated; every number (an army, a tribute, a ration) with its owner, and a Greek figure for a Persian army never left as fact.
5. **Names and positions.** Every view attached to a scholar found in that scholar's opened text or in the named reporter; every dispute box with someone on each side; no claim under examination left standing as fact.
6. **Lane, pointers, tone.** Nothing retold from a filed module, and no fact (a date, a number, a spelling of a name, a designation) stated differently from a filed module without a flag; nothing taken from a later module's lane beyond a sentence; every pointer opened and true; the preamble's tone and style rules; the faith-and-identity rule where it applies.
7. **Closing material and figures.** The brief's deliverable built in full; ten Self-test questions whose answers agree with the body; three Carry forward ideas; every figure's labels and numbers traced to the text.

It also runs the module against the course's part of `docs/sourcing-standard.md` (designed as Part 13) line by line.

## 3 · This row in particular

One paragraph per row, read by `kit/next_prompt.py` and printed in that row's prompt.

| Row | Paragraph |
|---|---|
| W-PE1 | Search off. First unit group of the course. PE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Persian example each. PE2 fixes the transcription and the English form of every name; PE3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-PE2 | Search off. First unit group of the course. PE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Persian example each. PE2 fixes the transcription and the English form of every name; PE3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-PE3 | Search off. First unit group of the course. PE1 sets the grade key every later module receives: define each of the seven grades so that two readers would agree, with a test and one worked Persian example each. PE2 fixes the transcription and the English form of every name; PE3 fixes the dating convention. Later writers take all three from the filed modules. |
| W-PE4 | Search off. The earliest material rests on Assyrian and Babylonian records and on excavation reports: state the text or the excavator. Herodotus's Median history is later tradition. Copy Greek module 0.1 into the packet for the method it set for Herodotus. |
| W-PE5 | Search off. The earliest material rests on Assyrian and Babylonian records and on excavation reports: state the text or the excavator. Herodotus's Median history is later tradition. Copy Greek module 0.1 into the packet for the method it set for Herodotus. |
| W-PE6 | Search off. The earliest material rests on Assyrian and Babylonian records and on excavation reports: state the text or the excavator. Herodotus's Median history is later tradition. Copy Greek module 0.1 into the packet for the method it set for Herodotus. |
| W-PE7 | Search off. The Babylonian chronicles and the inscriptions come first, the Greek story second, in every section. Read each Achaemenid inscription at ARIo before citing it. Copy Greek module 6.1 into the packet; point to it, do not retell it. |
| W-PE8 | Search off. The Babylonian chronicles and the inscriptions come first, the Greek story second, in every section. Read each Achaemenid inscription at ARIo before citing it. Copy Greek module 6.1 into the packet; point to it, do not retell it. |
| W-PE9 | Search off. The Babylonian chronicles and the inscriptions come first, the Greek story second, in every section. Read each Achaemenid inscription at ARIo before citing it. Copy Greek module 6.1 into the packet; point to it, do not retell it. |
| W-PE10 | Search off. The Babylonian chronicles and the inscriptions come first, the Greek story second, in every section. Read each Achaemenid inscription at ARIo before citing it. Copy Greek module 6.1 into the packet; point to it, do not retell it. |
| W-PE11 | Search off. The Babylonian chronicles and the inscriptions come first, the Greek story second, in every section. Read each Achaemenid inscription at ARIo before citing it. Copy Greek module 6.1 into the packet; point to it, do not retell it. |
| W-PE12 | Search off. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE13 | Search off. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE14 | Search on. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE15 | Search off. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE16 | Search off. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE17 | Search off. The Persepolis tablets and the inscriptions carry this unit; a Greek writer is used only where no Persian document speaks, and the module says so. PE14 is search on: the place and publication state of the tablets are dated facts. |
| W-PE18 | Search off. This unit meets the Greek course head on. Copy Greek modules 6.1, 6.6, 6.7 and 11.3 into the packet; open each before pointing; flag any statement there that the Persian evidence contradicts, as a correction for the next row. |
| W-PE19 | Search off. This unit meets the Greek course head on. Copy Greek modules 6.1, 6.6, 6.7 and 11.3 into the packet; open each before pointing; flag any statement there that the Persian evidence contradicts, as a correction for the next row. |
| W-PE20 | Search off. This unit meets the Greek course head on. Copy Greek modules 6.1, 6.6, 6.7 and 11.3 into the packet; open each before pointing; flag any statement there that the Persian evidence contradicts, as a correction for the next row. |
| W-PE21 | Search off. This unit meets the Greek course head on. Copy Greek modules 6.1, 6.6, 6.7 and 11.3 into the packet; open each before pointing; flag any statement there that the Persian evidence contradicts, as a correction for the next row. |
| W-PE22 | Search off. This unit meets the Greek course head on. Copy Greek modules 6.1, 6.6, 6.7 and 11.3 into the packet; open each before pointing; flag any statement there that the Persian evidence contradicts, as a correction for the next row. |
| W-PE23 | Search off. No Parthian narrative survives: say in each section which outside witness carries it and from which side. Coins are evidence for a king's existence and titles, not for events. Copy Rome modules 5.3, 7.3 and 7.4 into the packet for PE25. |
| W-PE24 | Search off. No Parthian narrative survives: say in each section which outside witness carries it and from which side. Coins are evidence for a king's existence and titles, not for events. Copy Rome modules 5.3, 7.3 and 7.4 into the packet for PE25. |
| W-PE25 | Search off. No Parthian narrative survives: say in each section which outside witness carries it and from which side. Coins are evidence for a king's existence and titles, not for events. Copy Rome modules 5.3, 7.3 and 7.4 into the packet for PE25. |
| W-PE26 | Search off. No Parthian narrative survives: say in each section which outside witness carries it and from which side. Coins are evidence for a king's existence and titles, not for events. Copy Rome modules 5.3, 7.3 and 7.4 into the packet for PE25. |
| W-PE27 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE28 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE29 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE30 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE31 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE32 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE33 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE34 | Search off. The Sasanian inscriptions (ŠKZ, Kerdir, Paikuli) are contemporary; al-Tabari and the Shahnameh are later tradition by two to four centuries; Roman, Syriac and Armenian writers are outside witnesses with a side. Copy Rome modules 8.1, 8.4 and 8.6 into the packet. PE33 follows the faith-and-identity rule. |
| W-PE35 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE36 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE37 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE38 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE39 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE40 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE41 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE42 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE43 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE44 | Search off. The faith-and-identity rule applies to the whole unit: evidence and named positions, no confession argued for. Say of every statement whether it rests on the Old Avesta, the Young Avesta, an inscription or a ninth-century Pahlavi book. Quote the Avesta only from an opened modern translation, named. Copy Rome module 2.5 into the packet for PE38. |
| W-PE45 | Search off. Every figure is traced through its layers (Avesta, Pahlavi books, Shahnameh) and the module says which layer a detail comes from. The Shahnameh is quoted only from an opened, named translation, under 15 words. The poem is evidence for the tradition, never for the events. |
| W-PE46 | Search off. Every figure is traced through its layers (Avesta, Pahlavi books, Shahnameh) and the module says which layer a detail comes from. The Shahnameh is quoted only from an opened, named translation, under 15 words. The poem is evidence for the tradition, never for the events. |
| W-PE47 | Search off. Every figure is traced through its layers (Avesta, Pahlavi books, Shahnameh) and the module says which layer a detail comes from. The Shahnameh is quoted only from an opened, named translation, under 15 words. The poem is evidence for the tradition, never for the events. |
| W-PE48 | Search off. Every figure is traced through its layers (Avesta, Pahlavi books, Shahnameh) and the module says which layer a detail comes from. The Shahnameh is quoted only from an opened, named translation, under 15 words. The poem is evidence for the tradition, never for the events. |
| W-PE49 | Search off. Every figure is traced through its layers (Avesta, Pahlavi books, Shahnameh) and the module says which layer a detail comes from. The Shahnameh is quoted only from an opened, named translation, under 15 words. The poem is evidence for the tradition, never for the events. |
| W-PE50 | Search off. PE51 and PE52 are search on: access, conservation, displays, loans and modern uses are dated facts. PE52 follows the faith-and-identity rule. PE53 is written from the filed modules only and adds no claim. |
| W-PE51 | Search on. PE51 and PE52 are search on: access, conservation, displays, loans and modern uses are dated facts. PE52 follows the faith-and-identity rule. PE53 is written from the filed modules only and adds no claim. |
| W-PE52 | Search on. PE51 and PE52 are search on: access, conservation, displays, loans and modern uses are dated facts. PE52 follows the faith-and-identity rule. PE53 is written from the filed modules only and adds no claim. |
| W-PE53 | Search off. PE51 and PE52 are search on: access, conservation, displays, loans and modern uses are dated facts. PE52 follows the faith-and-identity rule. PE53 is written from the filed modules only and adds no claim. |
| W-DD-PE1 | Search off. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE2 | Search off. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE3 | Search off. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE4 | Search on. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE5 | Search off. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE6 | Search on. Deep dive I. Schmidt's three Persepolis volumes and Hallock's tablets are open at ISAC: read them there. DD-PE4 and DD-PE6 are search on. DD-PE6 is written last in the dive and draws on DD-PE1 to DD-PE5. |
| W-DD-PE7 | Search off. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |
| W-DD-PE8 | Search off. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |
| W-DD-PE9 | Search off. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |
| W-DD-PE10 | Search off. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |
| W-DD-PE11 | Search off. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |
| W-DD-PE12 | Search on. Deep dive II. Each close reading follows one opened, named translation and says where it cuts the text; quotations under 15 words. Do not retell PE45 to PE49: point to them. DD-PE10 and DD-PE12 follow the faith-and-identity rule. DD-PE12 is search on and is written last in the course. |

## 4 · The carry-forward rule (the owner, standing), as this course runs it

Nothing found goes unrecorded or waits for a later audit. It applies to every row of this course, the last included.

1. **What counts.** Any error, mistake, contradiction, unverified claim, missing source or unmet need, found before, during or after a module is written: by the writer, the fresh checker, the applier, the filer, the corrections checker, a script, or the owner.
2. **About a module already filed** (this course's, or a module of another course that a writer opened). It goes into the next row's prompt as a correction, with the module, the passage, what is wrong and the source. The next row fixes it first, before it writes: each change is checked by a fresh agent against its source and the syllabus, applied as an exact replacement, and recorded.
3. **About a module not yet written.** It becomes a flag in `courses/persia/notes/syllabus-flags.md` naming every module it affects, and it is printed in each of those modules' prompts as a guideline. A flag that would change a brief is proposed, never applied by the chat that raised it.
4. **About the module being written.** It is fixed in the same row before filing. What cannot be fixed (a source that will not open) is cut or marked unverified in the module, and carried as in 2.
5. **The next row's prompt always exists.** Every row saves the next row's prompt into its row of `docs/BACKLOG.md` (`kit/next_prompt.py --save`), already holding every correction still open, every open flag that names that module, every carried proposal, and any guideline of the template that the row showed needs updating, with the update made in `docs/persia-prompts.md`. Inside a bundle the chat prints and works it itself. The chat's reply does not print it: the reply ends with the starter (rule 7 of the run plan), and the starter prints it.
6. **Nothing is dropped silently.** A correction or flag leaves the prompt only when it is resolved, with the row and the report that resolved it written beside it.
7. **The last chat** (bundle 17, after W-DD-PE12 is published) works every correction and flag still open itself, under the same limits as any corrections step. It delivers a closing prompt only if something remains, with the reason each item could not be closed; if nothing remains, the reply says the course is complete and ends without a starter.

## 5 · When a chat stops, and where the owner reads

A bundle runs its rows one after another, each to its publish. It stops before its last row is closed only when: the session's permission check refuses a repo script; an agent states a model that is not Opus 5.5; a module gets a second `rewrite` verdict; `verify.py` fails twice on the same check. It then says why in one line, and its reply still ends with the starter, which resumes at the first module not filed. It never stops to ask a question.

There is no gate row. Two bundle boundaries are worth a read, and starting the next chat is the go:

- **After bundle 1** (PE1, PE2, PE3, PE4). The reply states, per module, the references opened and not opened and the brief items that could not be sourced. This is the test of the access rule: if writers could not open enough, say so before starting bundle 2, and the next chat begins with the change.
- **After bundle 14** (PE53 filed). The core is complete.

**What the owner does by hand:** paste the setup prompt once. After that the chats schedule one another (section 5b); he pastes the starter only where a chat could not schedule the next, or to resume one that stopped. No file to attach, no gate to close, no proposal to confirm.

## 5b · Scheduling the next bundle (P-PE5)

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
Persian history and mythology, next bundle. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. Run `python3 kit/next_prompt.py --course persia --bundle 4` and work what it prints in full, unattended.
```

## 7 · The setup prompt, row S-PE0

Pasted once into a new chat in the Learning Project, on Sonnet 5.5, alone: no other chat is writing to the repo while it runs.

```
Clone apcanario/learning (shallow, push access).
RULE: record everything (`docs/method.md` §9, the record rule): a `docs/CHANGELOG.md` entry in the same commit as every change, and every artifact the chat produces saved dated under `docs/archive/`.
Row S-PE0, setup of the course Persian history and mythology. Thin main chat on Sonnet 5.5; every agent a fresh Opus 5.5 agent. File the design, build, verify, land and publish. Write no module. Unattended: ask nothing unless a repo script is refused or the design cannot be read.

Run `python3 kit/land.py start S-PE0`. Before changing anything, save the output of `python3 kit/next_prompt.py --row W-EG1` to a file outside the repo.

The design is four files in `inbox/persia/`: `persia-syllabus.md`, `briefs.md`, `persia-prompts.md` and `bibliography.md`. Check each against the sha256 in `inbox/persia/SHA256`. The model of a finished registration is `courses/egypt/` with row S-EG0 in `docs/CHANGELOG.md`: follow what that row did, with its overrides.

A registrar (a fresh Agent on model opus) does the repo work from those four files and `skills/new-course`; a second fresh Agent on model opus checks the registration and edits nothing. You never open a brief. No brief is reworded, by anyone.

The registrar:
1. Follows `skills/new-course` steps 4 to 6 for a markdown course, id `persia`, folder `courses/persia/`, from `courses/_template/`, as `courses/egypt/` was made: `briefs.md` as given, byte for byte; `course.toml` and `pages/` from the syllabus (identity §2, goal and outcomes §3, units and Takes lines §4, writing order and search flags §5, decisions §8), with the Aim and Gives lines made as the comment in `courses/egypt/course.toml` says they were made there; `notes/bibliography.md`, `notes/syllabus-flags.md` opened with the syllabus's flags (F2's "every module" written as the codes), and an empty `notes/names.md`; private, History track, family label Personal Mythology; proposal P-PE2 for `catalog.toml`.
2. Saves the syllabus as `docs/persia-syllabus.md`, and builds `docs/persia-prompts.md` as the prompts file's section 0 says: sections 0 to 7 as given, then the writing template copied from `docs/egypt-prompts.md` as it stands on the day (the code block under "Rows W-EG1 to W-DD-EG21", with its slots line), its course-specific parts replaced by sections 1 to 4 of this course's prompts file and its row table by section 3; `prompts_doc` set in the course's `course.toml`.
3. In `kit/next_prompt.py`, adds `persia` to `QUEUE` after `egypt` (after `egypt` if `egypt` is not there) and changes nothing else: no `HOLDS` entry, no `GATES` entry, no new option, no other kit `.py` file edited. Then `python3 kit/next_prompt.py --row W-EG1` prints byte for byte what was saved before; if it does not, the change is undone and redone until it does.
4. Works proposals P-PE1 to P-PE5 of the syllabus's §9, each under its warning. No outline is added and `reliefs` is not set (P-PE4): row G-R-PE goes under Proposed in `docs/BACKLOG.md`, in the form of G-R-EG.
5. Checks every entry of the seed bibliography for existence at Crossref's or the publisher's record, corrects the entry to the record, strikes any it cannot find, and writes how each was checked, in the form of `courses/egypt/notes/bibliography.md`. It checks no entry for what it says.
6. Adds the course's sourcing part (the syllabus's §6, its items word for word) to `docs/sourcing-standard.md` under the next free Part number, and writes that number wherever the design says Part 13; adds the Persia section to `kit/AGENT-SPEC.md`; adds the course's section to `docs/courses-index.md` (0 of 65 written; every module in writing order with model Opus 5.5, its search flag and its vault path) and takes Persia out of "Courses to come (Personal Mythology)".
7. Adds the writing rows W-PE1 to W-PE53 and W-DD-PE1 to W-DD-PE12 to the queue of `docs/BACKLOG.md` in a new section after the last course's rows, grouped under one heading per chat exactly as the prompts file's section 0 lists them (Bundle 1 to Bundle 17), the first row of each group holding the starter and the others "runs in the chat of <first row>", with W-PE1's prompt saved by `python3 kit/next_prompt.py --row W-PE1 --save`; removes the setup row's section; and adds an entry to `docs/site-log.md`.
8. Builds and verifies (ALL CHECKS PASSED, `index_check.py`, `private_terms.py`), runs `python3 kit/baseline.py --check` (no page of another course changed but the home, the History track's page and what a new sourcing Part is known to change), and looks at the course home at the three widths.

The checker reads the registration against the four files: every brief byte for byte; every module's title, order, search flag and Takes line; the goal and outcomes; the sourcing part against the syllabus's §6; the template's replaced sections, its clone line and its Reply against the prompts file; the backlog's 17 groups; the `next_prompt.py` diff (one added queue entry) and the byte-identical row. Its findings are fixed before landing.

Then land (`kit/land.py land`), publish Academy once from a fresh build of the landed HEAD (the artifact, read first, then `kit/deploy.sh`), close the row by `docs/method.md` §8 (the changelog row, the site log, `inbox/persia/` deleted once its files are filed, a dated copy of this prompt under `docs/archive/`) and refresh the Project mirrors, adding the course's three data mirrors.

One reply. It says what was registered, the bibliography entries struck, the proposals raised (worked in W-PE1's row unless I veto), and any task only I can do. It schedules bundle 1 as the prompts file's section 5b says, or says it has no scheduling tool. It ends with the starter in a code block: the two lines of the prompts file's section 6.
```
