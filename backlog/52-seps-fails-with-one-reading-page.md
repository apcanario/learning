---
id: 52-seps-fails-with-one-reading-page
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the test passes with an area of one reading page, and still fails when a page of the sample is missing
claim:
closed: 2026-12-25
---

# The separator test fails on a correct site when an area has one reading page

`kit/tests/seps.spec.ts:43` wants two sample pages for each area. An area with one reading page can give only one. Found in the review of slice S2.
