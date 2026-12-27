---
id: 54-next-prompt-saves-into-the-view
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: python3 kit/next_prompt.py --row <row> --save changes backlog/README.md, and board.py view shows it
claim:
closed: 2026-12-27
---

# next_prompt.py --save writes the generated file

`kit/next_prompt.py` `save()` and `kit/land.py` `resave_prompts()` write `docs/BACKLOG.md`, which `board.py view` makes. Until this is done: make the same change in `backlog/README.md`, then run `view`; the check `gate` fails when the two differ. Not done in step P12, to keep `kit/` as it is. Take it with the next change of `kit/`.
