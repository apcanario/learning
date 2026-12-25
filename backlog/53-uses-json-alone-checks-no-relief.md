---
id: 53-uses-json-alone-checks-no-relief
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: after a change of design/outlines/uses.json alone, python3 kit/verify_scope.py --routes names a relief page
claim:
closed: 2026-12-25
---

# A change of uses.json alone checks no relief page

`design/outlines/uses.json` changed alone gives a scoped run with no relief page. The check `gate` runs `reliefs.spec.ts` on every page for that file; the scoped `kit/verify.py` does not. Found in the review of slice S2.
