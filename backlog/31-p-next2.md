---
id: 31-p-next2
type: code
size: S
state: ready
blocked_by: [50-c5-next-slice]
touches:
needs_pedro:
place:
model:
done_when: the budget is the median of three runs, or 36 ms, and three runs in a row pass
claim:
---

# P-NEXT2 · a frame budget that does not swing with the machine

*Proposed (S-NEXT1 verify).* The home's frame budget (32 ms: `P50_MAX` in `kit/tests/frames.spec.ts`; it was `FRAME_P50_MAX` in `kit/verify.py`) swings with the machine: the same HEAD build measured 28.3 to 34.9 ms in six runs on a 2-core workspace, and S-NEXT1's first full verify failed once at 34.5 ms and passed on the rerun. Take the median of three runs, or raise the home's limit to 36 ms. ⚠ Changes a verify budget; it also bears on P-NAV13 (the budget is unproven against the fault it guards).
