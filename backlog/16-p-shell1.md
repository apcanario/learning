---
id: 16-p-shell1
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
closed: 2026-12-17
---

# P-SHELL1 · the shell under 1 MB

*Done (W-CE1, 17 Dec 2026, on the owner's word "Fix it. Cut on size"): `kit/build.py` now fetches the Backlog panel as `backlog.html` (as G-0 did for the changelog) and `kit/verify.py` expects it; the shell fell from 1,073,939 to 895,624 bytes at the time, 935,055 now; `SHELL_MAX` unchanged.* *Carried (W-NS1, 13 Dec 2026; blocks every landing after the first of the four parallel chats).* The shell (`kit/academy/index.html`) grows about 8 KB with each unit filed (EG1: 1,033,311 to 1,042,258 bytes; NS1 alone: to 1,041,185) and `verify.py`'s `SHELL_MAX` is 1,048,576. With EG1 on main, NS1 landing on top gives 1,050,762 and `kit/land.py` stops at `FAIL split: shell is 1,050,762 bytes, over the 1 MB limit`; Persia and Celts will stop the same way. Proposed: move another panel or data block out of the shell into a fetched file, as G-0 did for the changelog (`kit/build.py`, near the `_cl` block), and say what grows 8 KB per unit (the home and What's new hero layers are the likely cause). Done in part (W-NS1, on Pedro's instruction of 13 Dec 2026): `SHELL_MAX` now has a 2% margin (1,069,547 bytes), which gives room for about two more units at 8 KB each; the lasting fix (tiles fetched on navigation) stays proposed.

⚠ `kit/build.py`, `kit/verify.py`; a changed shell is a rebuilt and republished Academy.
