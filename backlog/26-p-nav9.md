---
id: 26-p-nav9
type: code
size:
state: inbox
blocked_by: [25-p-nav8]
touches:
needs_pedro:
place:
model:
done_when:
claim:
---

# P-NAV9 · subsections in a unit's outline

Part of the layout chat of P-NAV8: ready when Pedro says yes there.

*Proposed (S-NAV2 step C, NEEDS PEDRO 2; checker note 8).* The desktop outline at a unit's right lists the unit's sections (its h2, from the section menu `.secmenu` > `ol.seclist`), not its subsections: the h3 have no entries in any markup, so listing them needs a nested list built in `kit/mdcourse.py`'s `reading` (and the history equivalent). ⚠ A `kit/build.py`/`mdcourse.py` change alters every unit page's markup in every edition, so the reading pages are no longer byte-identical and the expected-differences proof must be rewritten for it; a republish

Why: The spec asks for an outline made from the unit's headings

Place: The same layout chat, or its own
