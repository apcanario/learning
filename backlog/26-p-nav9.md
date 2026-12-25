---
id: 26-p-nav9
type: code
size: S
state: ready
blocked_by: [25-p-nav8]
touches:
needs_pedro:
place:
model:
done_when: the outline of a unit lists its subsections, and kit/tests pass
claim:
---

# P-NAV9 · subsections in a unit's outline

Part of the layout job of P-NAV8 (item 25).

*Proposed (S-NAV2 step C, NEEDS PEDRO 2; checker note 8).* The desktop outline at a unit's right lists the unit's sections (its h2, from the section menu `.secmenu` > `ol.seclist`), not its subsections: the h3 have no entries in any markup, so listing them needs a nested list built in `kit/mdcourse.py`'s `reading` (and the history equivalent). ⚠ A `kit/build.py`/`mdcourse.py` change alters every unit page's markup in every edition, so the reading pages are no longer byte-identical and the expected-differences proof must be rewritten for it; a republish

Why: The spec asks for an outline made from the unit's headings

Place: The same layout chat, or its own

25 Dec 2026, decision of the restructure run (row LEARN-4), not words of Pedro: items 25 to 29 are one layout job, one branch and one pull request, ready to start. Pedro sees pictures of each change, before and after, at phone, tablet and desktop, before any publication.
