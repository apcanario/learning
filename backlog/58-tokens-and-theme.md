---
id: 58-tokens-and-theme
type: code
size:
state: inbox
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when:
claim:
---

# Nothing compares tokens.json with theme.css

`design/tokens.json` was read from `design/theme.css` (step G2). `tools/tokens.mjs` compares a token file with a CSS that it built itself, so it cannot check a hand-written theme. The tool that can is `tokens/extract.py --check` of the toolkit.
