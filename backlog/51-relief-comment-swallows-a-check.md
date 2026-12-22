---
id: 51-relief-comment-swallows-a-check
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: 8 of 8 tests of kit/tests/reliefs.spec.ts pass on the clean site, and a relief with a wrong class fails
claim:
closed: 2026-12-22
---

# A comment swallows one check of the drawings

`kit/tests/lib/relief.js` line 18: the comment `// S-NAV1 step G: ...` stands before `out.bad.push(...)` on the same line, so the check of the class and of aria-hidden never reports, and the `if` takes the next line in its place. The repair is one line break before `out.bad.push`. Proof from the review of slice S2: with the break, 8 of 8 pass on the clean site.
