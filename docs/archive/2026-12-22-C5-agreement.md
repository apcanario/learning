# C5: old and new side by side, classes C and D

22 Dec 2026, cloud session, Playwright 1.63.0, Chromium 159. Old: `kit/verify.py` at d328165. New: `kit/site_check.py`.

## Planted faults

One fault at a time, in a clone of the repo, on the committed build. The old side calls the original `verify.py` functions (the browser halves with their page loop emptied). The new side runs all of `check.py --site`. On the clean tree both find nothing.

| # | Planted fault | Old check | Old finds it | New finds it |
|---|---|---|---|---|
| 1 | stub holds content | `check_files` | yes | yes |
| 2 | report panel kept in shell | `check_files` | yes | yes |
| 3 | fetched panel without data-anchors | `check_files` | yes | yes |
| 4 | fetched file missing | `check_files` | yes | yes |
| 5 | orphan file | `check_files` | yes | yes |
| 6 | script tag in a fragment | `check_files` | yes | yes |
| 7 | built page without private-audit line | `check_files` | yes | yes |
| 8 | shell over 1 MB | `check_files` | yes | yes |
| 9 | README size table stale | `check_files` | yes | yes |
| 10 | README size table gone | `check_files` | yes | yes |
| 11 | examples figure count | `check_files` | yes | yes |
| 12 | examples page missing | `check_files` | yes | yes |
| 13 | undocumented figure key | `check_viz_keys` | yes | yes |
| 14 | render changes its block | `check_viz_keys` | yes | yes |
| 15 | opening note missing | `check_notes` | yes | yes |
| 16 | opening note open | `check_notes` | yes | yes |
| 17 | accordions out of order | `check_notes` | yes | yes |
| 18 | note lacks the opening | `check_notes` | yes | yes |
| 19 | section 1 opens on text | `check_notes` | yes | yes |
| 20 | note where no opening | `check_notes` | yes | yes |
| 21 | wrapped label parts number | `figure_rules` | yes | yes |
| 22 | date line drops c. | `figure_rules` | yes | yes |
| 23 | (c.) label, date line without | `figure_rules` | yes | yes |
| 24 | split year dropped | `figure_rules` | yes | yes |
| 25 | date line names wrong year | `figure_rules` | yes | yes |
| 26 | span without data-span | `figure_rules` | yes | yes |
| 27 | span label differs | `figure_rules` | yes | yes |
| 28 | span label without years | `figure_rules` | yes | yes |
| 29 | span without guide | `figure_rules` | yes | yes |
| 30 | stem through text | `figure_rules` | yes | yes |
| 31 | tree opens without root | `figure_rules` | yes | yes |
| 32 | tree opens on root alone | `figure_rules` | yes | yes |
| 33 | centred drawing without data-x0 | `figure_rules` | yes | yes |
| 34 | BC on a BCE page | `figure_rules` | yes | yes |
| 35 | range without rows | `figure_rules` | yes | yes |
| 36 | range row repeats value | `figure_rules` | yes | yes |
| 37 | range end label astray | `figure_rules` | yes | yes |
| 38 | 1 takes a plural unit | `figure_rules` | yes | yes |
| 39 | link label without data-text | `figure_rules` | yes | yes |
| 40 | link label cut | `figure_rules` | yes | yes |
| 41 | narrow tree off centre | `figure_rules` | yes | yes |
| 42 | outline lacks a field | `check_reliefs` | yes | yes |
| 43 | licence not allowed | `check_reliefs` | yes | yes |
| 44 | credit omits licence | `check_reliefs` | yes | yes |
| 45 | outline file missing | `check_reliefs` | yes | yes |
| 46 | no text names outline | `check_reliefs` | yes | yes |
| 47 | course under ten outlines | `check_reliefs` | yes | yes |
| 48 | course uses too few | `check_reliefs` | yes | yes |
| 49 | unused and not spare | `check_reliefs` | yes | yes |
| 50 | used and spare | `check_reliefs` | yes | yes |
| 51 | no deciding sentence | `check_reliefs` | yes | yes |
| 52 | relief on unmapped page | `check_reliefs` | yes | yes |
| 53 | mapped page without relief | `check_reliefs` | yes | yes |
| 54 | outline that does not move | `check_swell (library)` | yes | yes |
| 55 | a must-stop block draws | `check_figures (RAISES)` | yes | yes |
| 56 | stop message wrong | `check_figures (RAISES)` | yes | yes |
| 57 | model name on Changelog | `check_site_log (words)` | yes | yes |
| 58 | private term on Changelog | `check_site_log (words)` | yes | yes |
| 59 | Backlog panel missing | `check_site_log (words)` | yes | yes |
| 60 | courses-index stale | `index_check (tail of main)` | yes | yes |
| 61 | private term in a public course | `private_terms (tail of main)` | yes | yes |
| 62 | theme copy differs | `rot_check (tail of main)` | yes | yes |

62 of 62. No row "old yes, new no".

In the "Backlog panel missing" fault the panel keeps its id and loses one class. With the id removed, the old function ends in a browser exception (the run fails) and the new one reports the fault.

## Clean built sites

| Edition | Old findings | New findings |
|---|---|---|
| academy (committed build) | 0 | 0 |
| greece (built in the session) | 0 | 0 |
| marketing-ai (built in the session) | 0 | 0 |

## Class D: dropped, not ported

| Old check | Why | What is lost |
|---|---|---|
| `check_phone_identity` | C4: a one-off guard for S-NAV2, pinned to commit 445b0c4. It passed on the last old run (24 views). | Nothing now compares the phone layout (390 px and below) byte for byte after a theme change. The other phone checks stay. |

## Not ported

Class A (`check_contrast`, `check_panels`, console errors) and class B (the browser checks) stay in `kit/verify.py`, unchanged.
