## How work runs here (router, from the vault system/pipeline/router.md)
1. Read `.agent/profile.toml`, then `docs/NEXT.md`. Pedro's `Notes:` line and carried items come first.
2. Before you start, say in one line where the task should run (`system/pipeline/places.md` in the vault). If it can run cheaper with the same quality, say so and give the line to paste there.
3. Class the request: type `code`, `text` or `data` (default: the profile's `type`); size `trivial`, `row`, `bundle` or `product`.
4. Say in one line which stages will run. The list is in the vault's `system/pipeline/manifest.toml`: the type's stages, less the ones its size drops.
5. Open a stage file (`system/pipeline/stages/<stage>.md` in the vault) only when that stage starts. Do not read them all.
6. Ask one question only when the type is unclear. Otherwise decide and write one `Ruling:` line.
7. No "done" without fresh output of the profile's commands. Agents never run `commands.full`.
8. End each session: write `docs/NEXT.md` in the hand-off shape of `stages/record.md`. Every hand-off names the next step, its place and its model.
9. All text for Pedro follows the Minto Pyramid Principle: the main point first, then at most three points that do not overlap, then the proof under each.

The process is defined in `apcanario/personal-assistant-vault`, `system/pipeline/`. This repo holds only what is special to it.

# learning

The one home of the Learning Project: the courses, the Academy site builder and the method docs.

## This repo's own rules
They stay where they were. Read them there:
- `README.md`: the layout, how a chat works here, the steps after a theme change.
- `docs/method.md`: the method of every course; section 8 (backlog and changelog), section 9 (standing rules), section 10 (how a change lands: a branch and a pull request).
- `docs/sourcing-standard.md`: the sourcing rules.
- `docs/project-instructions.md`: the rules of a Learning Project chat.
- `kit/README.md`: the build and the checks. `design/README.md`: the theme.
- `.claude/skills/` and `.agents/skills/`: `write-unit`, `file-unit`, `audit-units`, `new-course`. Generated from the vault; do not edit them here.

## Branch, board and gate
- **Never push to `main`.** Work on a branch and open a pull request: the checks `gate` and `guard` run there. Pedro merges. The steps, with the build, the scoped `kit/verify.py` and the publish of Academy: `docs/method.md` section 10.
- **The work is `backlog/`**, one file for each item. `docs/BACKLOG.md` is made from it: never edit it. The Queue (the units still to write, read by `kit/next_prompt.py`) is in `backlog/README.md`.
  - `python3 .agent/board.py next --agent`: what to work. `python3 .agent/board.py next`: what Pedro does.
  - `python3 .agent/board.py add "<title>" --size S --done-when "<line>"`, `claim <id>`, `done <id>`.
  - After each change: `python3 .agent/board.py view`, then `check`.
- **The gate:** `python3 .agent/gate.py run --base origin/main` (`.agent/gate.toml`, parts in `tools/gate_part.py`). `sh scripts/guard/verify.sh` is what the check `gate` runs on a pull request. A change of records runs nothing; a course text runs the fast check; the built site, the kit and the theme also run the files of `kit/tests/` that they can break.
- Guard files (`scripts/guard/`, `.agent/gate.py`, `.agent/board.py`, `tools/tokens.mjs`, `gate.yml`, `guard.yml`) come from `apcanario/toolkit`. Do not edit them here.
- **Packages in a new session:** `pip install -r requirements.txt`, and in `kit/`: `npm ci` and `npx playwright install chromium` (where Chromium is there already, set `CHROMIUM_PATH` in its place).
- This repo is public: nothing private goes into it.
