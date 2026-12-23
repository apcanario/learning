---
id: 60-ruleset-on-main
type: code
size: S
state: done
blocked_by: []
touches:
needs_pedro: Run the ruleset script once, after the merge of step P12.
place:
model:
done_when: gh api repos/apcanario/learning/rulesets lists the ruleset
claim:
closed: 2026-12-23
---

# The ruleset on main

After the pull request of step P12 is merged. From then on `kit/land.py land` cannot push to `main`: `docs/method.md` section 10 has the steps that replace it.

## For Pedro
Device: laptop
App: Terminal, in a clone of apcanario/toolkit
Button: Enter
Paste: 
```
sh guard/ruleset.sh --apply learning
```
You see: the script says that the ruleset, the label and secret scanning are set
Minutes: 5
