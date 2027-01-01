---
id: 76-a-change-of-portfolio-alone-starts-no-build-chec
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: portfolio/ is in NOBUILD of kit/land.py, with the proof that no build script reads it, and docs/method.md says so
claim:
---

# A change of portfolio/ alone starts no build check

From item 068 of `apcanario/portfolio` (1 January 2027). `portfolio/` is the case for the portfolio site. It is not in `NOBUILD` of `kit/land.py`, so a change of its text starts the build check without need.
