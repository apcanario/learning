---
id: 66-the-closed-menu-out-of-the-way-of-the-tab-key
type: code
size: S
state: waiting
blocked_by: []
touches:
needs_pedro: Do you want the closed menu out of the way of the Tab key? Yes or no.
place:
model:
done_when: visibility hidden on the closed drawer in design/theme.css, and npm run front in kit/ shows that difference and no other
claim:
---

# The closed menu out of the way of the Tab key

*From LEARN-1 (24 Dec 2026).* On a phone and a small window the closed menu is only moved out of sight. From the top bar a keyboard goes through each of its links, unseen: the fifth Tab is in it. A finger sees no difference. The repair is one rule: `visibility: hidden` on the closed drawer under 1100 px, after the way out. It was not made, because the row had to change nothing.

## For Pedro
Device: laptop
App: Chrome: https://apcanario.github.io/academy/
Button: Make the window narrow, about 600 px, click the address bar and press the Tab key about ten times
Paste: nothing
You see: after the four buttons of the top bar the mark goes away for many steps: it is in the closed menu. Answer yes or no in the next chat
Minutes: 2
