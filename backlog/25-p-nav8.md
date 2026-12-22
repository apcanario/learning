---
id: 25-p-nav8
type: code
size: M
state: waiting
blocked_by: []
touches:
needs_pedro: Do you want one layout chat for Academy (P-NAV8, 9, 10, 12 and 14)? Yes or no.
place:
model:
done_when: the sidebar shows at 900 to 1099 px, kit/tests pass, and each changed page is in the expected differences
claim:
---

# P-NAV8 · the layout chat: a sidebar from 900 px

*Proposed (S-NAV2 step C, NEEDS PEDRO 1; checker note 8).* A sidebar at 900 to 1099 px, as the spec's tablet landscape asks: `kit/shell.js` makes the drawer a sidebar only at `matchMedia('(min-width:1100px)')` (`wide`, `syncWide`, `closeDrawer` set `aria-hidden` from it), so a CSS-only sidebar there would be visible but hidden from a screen reader. Change that query to 900 px and move the theme's sidebar rules to 900 px; `verify.py`'s `layout_of` and `side_px` move with it. ⚠ A `kit/shell.js` change moves the drawer's behaviour on every tablet from 900 to 1099 px in both artifacts and the editions (an expected-differences proof and a republish)

Why: The spec puts a narrower sidebar from 900 px; today 900 to 1099 px keep the drawer

Place: One Academy layout chat, after Pedro has seen S-NAV2 live

## For Pedro
Device: laptop
App: Chrome: https://apcanario.github.io/academy/
Button: Make the window about 1000 px wide, open a unit, and look at the menu and the top bar
Paste: nothing
You see: the menu is a drawer and not a sidebar. Answer yes or no in the next chat
Minutes: 3
