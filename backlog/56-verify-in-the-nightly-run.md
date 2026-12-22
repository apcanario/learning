---
id: 56-verify-in-the-nightly-run
type: code
size: S
state: ready
blocked_by: [50-c5-next-slice, 31-p-next2]
touches:
needs_pedro:
place:
model:
done_when: a part verify of the nightly run is green three nights in a row
claim:
---

# verify.py in the nightly run

The nightly run has the fast check and every file of `kit/tests/`. `kit/verify.py` is not in it: it takes longer than a part may, its frame budget swings with the machine (P-NEXT2), and the slices of C5 move its checks to `kit/tests/`. Add what is left after slice S6.
