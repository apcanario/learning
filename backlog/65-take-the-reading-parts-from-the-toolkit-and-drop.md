---
id: 65-take-the-reading-parts-from-the-toolkit-and-drop
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: kit/lib/lock.json names drawer, reader, contents, continue, wide, copy and theme, kit/parts/ is gone, and npm run front in kit/ gives 0 differences
claim:
closed: 2026-12-25
---

# Take the reading parts from the toolkit, and drop kit/parts/

*From LEARN-1 (24 Dec 2026).* `kit/parts/` is a plain copy of `docs/plans/learn-1/lib/`, until the toolkit has the parts. Then: `python3 <toolkit>/ui/take.py button drawer reader contents continue wide copy theme --into kit/lib`, delete `kit/parts/`, take `OWN` and `FROM` out of `kit/library.py`, build. `questions` has no code and is not taken.
