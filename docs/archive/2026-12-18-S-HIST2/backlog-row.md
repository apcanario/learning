# The row S-HIST2 as it stood in docs/BACKLOG.md (section 4n), removed on 18 Dec 2026 when the row closed

### 4n · Units of the History courses in Academy (asked by the owner, 18 Dec 2026)

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| S-HIST2 | Show the units of Egypt (15), Persia (12), Norse (13) and Celts (12) in Academy as Greece (13) and Rome (14) show theirs. The four courses have their units in their syllabuses, but flat codes and module lists with no unit make them look like courses of 60 to 78 units. Independent of the C-…-LEN rows. | Fable (design chat) | Clone apcanario/learning (shallow, push access).
RULE: record everything in the repo. This chat's changelog row goes in the same commit as its work; every report it makes is saved dated under docs/archive/; nothing stays only in the chat.

Row S-HIST2 of `docs/BACKLOG.md` · show the units of Egypt, Persia, Norse and Celts in Academy as Greece and Rome show theirs. Model: Fable, this chat only. First run `python3 kit/land.py start S-HIST2`.

THE PROBLEM. Greece has 13 units and 78 modules; Rome has 14 and 79. Egypt has 15 units and 78 modules, Persia 12 and 65, Norse 13 and 67, Celts 12 and 61 (section 4 of each `docs/<course>-syllabus.md`). But the four courses use flat codes (EG1 to EG57, DD-EG1 to DD-EG21; decision D7 of the Egypt syllabus) and their Academy pages list the modules with no unit. The owner reads them as courses of 60 to 78 units against 13 and 14 (his words, 17 and 18 Dec 2026): "I want courses of the size and depth of Rome and Greece. Same format."

DO. 1. Read how Greece and Rome declare and show units (`courses/greece/course.toml`, `kit/build.py`, `kit/courses.py`, `kit/pack.py`) and how the four courses are built. 2. Give each of the four courses its units in `course.toml`, from section 4 of its syllabus, word for word: number, name, the modules in it; each deep dive is one unit. 3. Make every page that lists modules (course home, index, drawer, Briefs, progress) group them by unit with the unit's number and name, in the form Greece and Rome use. 4. Decide the label a reader sees: keep the file codes (EG12) and show the unit beside them, or show a dotted label (4.2) over the same file. Do not rename a file, a brief heading or a flag unless the review shows the display cannot be right without it; if it must, write the map old to new and a correction row a course. 5. Say if any course's unit count should change to match Greece and Rome (13 and 14); change nothing in the module counts.

RULES. No filed module is edited. Greece, Rome and the other courses do not change. Build, `verify.py`, land with `python3 kit/land.py land S-HIST2`, publish Academy by the Project instructions. The owner vetoes; he does not confirm: list at the end every decision that changes a code, a unit or a rule of his. Reply: the unit table of each course, what a reader now sees, the list for veto, the next prompt in a code block. |

