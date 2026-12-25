---
id: 25-p-nav8
type: code
size: M
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the sidebar shows at 900 to 1099 px, kit/tests pass, each changed page is in the expected differences, and Pedro has the pictures of 25 to 29
claim:
---

# P-NAV8 · the layout chat: a sidebar from 900 px

*Proposed (S-NAV2 step C, NEEDS PEDRO 1; checker note 8).* A sidebar at 900 to 1099 px, as the spec's tablet landscape asks: `kit/shell.js` makes the drawer a sidebar only at `matchMedia('(min-width:1100px)')` (`wide`, `syncWide`, `closeDrawer` set `aria-hidden` from it), so a CSS-only sidebar there would be visible but hidden from a screen reader. Change that query to 900 px and move the theme's sidebar rules to 900 px; `verify.py`'s `layout_of` and `side_px` move with it. ⚠ A `kit/shell.js` change moves the drawer's behaviour on every tablet from 900 to 1099 px in both artifacts and the editions (an expected-differences proof and a republish)

Why: The spec puts a narrower sidebar from 900 px; today 900 to 1099 px keep the drawer

Place: One Academy layout chat, after Pedro has seen S-NAV2 live

25 Dec 2026, decision of the restructure run (row LEARN-4), not words of Pedro: items 25 to 29 are one layout job, one branch and one pull request, ready to start. Pedro sees pictures of each change, before and after, at phone, tablet and desktop, before any publication.
