---
id: 17-p-ver1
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
closed: 2026-12-13
---

# P-VER1 · the navigation walk counts written units only

*Done (W-EG1, 13 Dec 2026, on the owner's word "Fix it").* `kit/verify.py` line 4013 now selects `a.course.live:not(.pending)`, so the markdown navigation walk counts written units only. Raised because the first course with some units pending (Egypt) failed 'written units do not open reading pages' and 'unit rows for N written units'.

⚠ None to built output (`kit/verify.py` only).
