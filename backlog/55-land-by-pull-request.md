---
id: 55-land-by-pull-request
type: code
size: M
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: python3 kit/land.py land <row> runs its checks and pushes a branch when main refuses a direct push; its old way still works without the ruleset
claim:
closed: 2026-12-27
---

# land.py ends with a pull request

`kit/land.py` pushes its lock and its result to `main`. The GitHub ruleset refuses both. `docs/method.md` section 10 has the steps by hand until this is done.
