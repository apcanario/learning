---
id: 32-p-next1
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the comment in the three editions/*.toml names 'coming', and python3 kit/baseline.py --check shows no difference
claim:
---

# P-NEXT1 · name "coming" in the omit comment of three editions

*Proposed (S-NEXT1 checker, should-fix 1).* The omit-kinds comment in `editions/academy.toml`, `editions/greece.toml` and `editions/marketing-ai.toml` ("by panel kind ('changelog', 'backlog', 'build', 'figures')") does not name 'coming' or 'planned'. S-NEXT1 left an edition without a Coming next page by code (no non-complete course and no planned row), so no omit list needed a change. Add 'coming' to the comment. ⚠ None: comment lines only, no build output changes.
