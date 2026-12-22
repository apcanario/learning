---
id: 57-newer-markdown
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: requirements.txt names the new version, and each page that changes is in the expected differences
claim:
---

# A newer Markdown package draws the blanks right

`requirements.txt` pins `markdown==3.11`: it gives the committed pages byte for byte. 3.11.4 draws a line with two blanks (`______ ... ______`) as blanks; 3.11 reads the underscores as bold and italic, so those lines are wrong on the site today (SCE1 and DD-SCE1, among others). Take the new version with the next build that is published.
