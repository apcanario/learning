---
id: 35-p-rec1
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: python3 kit/next_prompt.py --course egypt --row W-EG5 prints the RULE line under the clone line
claim:
closed: 2026-12-27
---

# P-REC1 · next_prompt.py prints the RULE line

*Proposed (6 Dec 2026, S-REC).* Make `kit/next_prompt.py` print the record rule's RULE line right after the clone line of every prompt it writes.

Why: `docs/method.md` §9, The record rule: every session prompt carries the line. ⚠ Touches the prompt generator every course uses.

Place: `kit/next_prompt.py`
