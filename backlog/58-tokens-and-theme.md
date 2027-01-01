---
id: 58-tokens-and-theme
type: code
size:
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when:
claim:
closed: 2027-01-01
---

# Nothing compares tokens.json with theme.css

`design/tokens.json` was read from `design/theme.css` (step G2). `tools/tokens.mjs` compares a token file with a CSS that it built itself, so it cannot check a hand-written theme. The tool that can is `tokens/extract.py --check` of the toolkit.

Closed 1 January 2027: `design/theme.css` has no values of its own any more. The build puts `design/tokens.css` into it (`@tokens`), which is made from `design/tokens.json`, and `tools/gate_part.py` checks the one against the other.
