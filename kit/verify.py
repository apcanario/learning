"""Browser checks for academy/, the Academy site (run after build.py).

python3 verify.py [--edition NAME] [--full] [--shots DIR] [--page ID ...]
python3 verify.py [--edition NAME] --layout-shots DIR   (S-NAV2 step E: only the shot layouts, no check, nothing recorded)
Restructure C5, slice S0: this file also runs the Playwright tests of kit/tests/ (first `npm ci` in kit/, once; a machine
without Node or the packages is told so and the run fails). Coming next, the Backlog and Changelog layouts and the
examples page are checked there now: coming.spec.ts, site-log.spec.ts, figures.spec.ts.
Slice S1: so is the sweep, tests/sweep.spec.ts: every panel at the five widths (overflow, 6 px gaps, 44 px targets, figure
frames and geometry, console errors), the drawer in each context, the light contrast and the phone layout; wherever this
text speaks of those panel checks, they run there. This file keeps the tablet and desktop drawer and column checks.
Slice S2: so are the reading pages: reading.spec.ts (check_reading), split.spec.ts (check_split, check_split_md),
seps.spec.ts (check_seps: every page at 390 px dark under reduced motion, a sample of two pages an area at the full
matrix), reliefs.spec.ts (check_reliefs) and pause.spec.ts (check_pause); wherever this text speaks of those checks,
they run there.
Slice S4: so are navigation and layouts: nav.spec.ts (check_nav), history.spec.ts (check_history), debug.spec.ts
(check_debug), topbar.spec.ts (check_topbar), layouts.spec.ts (check_layouts), walk.spec.ts (the navigation context walk
of main), columns.spec.ts (its tablet and desktop blocks) and frames.spec.ts (check_frames, a project of 1 worker that
this file runs alone after the others). These run in a full run only; smoke.spec.ts (home to unit and back) runs in
every run. history.spec.ts and pause.spec.ts run again in WebKit (project `webkit`, check_webkit's place) where WebKit
is installed; elsewhere they are skipped with a line that says so.
Slice S5: so are the home, What's new, the topography, the tiles and the motion: home.spec.ts (check_home, check_new and
the taps), topo.spec.ts (check_topo, check_tiles, check_area at rest), motion.spec.ts (the motion passes, check_harea,
the hero's texts), swell.spec.ts (check_swell) and perf.spec.ts (LCP and the longest task, run with frames.spec.ts). A
full run holds the full matrix on the home, What's new, one history home, one markdown home and one area page, and 390
and 1280 px dark at rest on every other course home; a scoped run holds its own pages at 390 and 1280 px at rest, and
leaves the motion, the swell and the load measure to the full run. What stays here runs no check: --shots and
--layout-shots. Wherever this text speaks of the checks above, they run there.
The checks that need no browser (the split on disk, figure keys and rules, opening notes, the outline library, the plain
words of the Backlog and Changelog pages, private terms, index_check, the rot check) are in kit/site_check.py since
restructure C5; this file runs them too, and `python3 check.py --site` runs them alone in seconds. The phone byte
identity check is gone with them (C5: a one-off S-NAV2 guard pinned to commit 445b0c4).
S-DEC4 (20 Nov 2026), verify by scope (kit/verify_scope.py): the default run checks only the pages whose sources changed
since the edition's last passed run, recorded in kit/verify-hashes.json, plus the home, What's new, the Changelog and
the Backlog, and runs every edition-wide check (files and the shell, figure keys, opening notes, figure rules, the
split, the smoke of the navigation, the home at every width with and without motion,
private terms, index_check, the rot check). A page's sources are its built section and fetched file and the course files
the checks hold it against (verify_scope.py says which). A change to kit/*.py, kit/shell.js, kit/shell.css,
design/theme.css, design/tokens.css, kit/fonts/, catalog.toml or the edition's or its brand's file runs everything, as do a first run with
no record and --full. The first line says which mode and why; the record is written only after ALL CHECKS PASSED.
S-DEC4 (20 Nov 2026): the courses named below are Academy's; the checks name none and read the edition's own courses
(see LEAD, SECOND, MDNAV, SAMPLE and PRIVATE after SITE). A check needing a property the edition's courses lack (a
history course with Greece's structure, a second history course, a markdown course) prints what it leaves out and why;
an edition without a history course runs the split on a markdown course (check_split_md). What's new's 10 to 25 levels
hold for every edition whose largest day is 10 words or more (P-DEC15): the build draws an edition whose largest day is under 10 x NEW_INTERVAL words at its
own scale (build.py new_interval, a tenth of that day), checked against that scale, and the run says so. Private terms: the
default edition's public courses; another edition's own files, but for the folders of its courses marked `private`
(P-DEC13; an edition of private courses only is not checked; a `dated_lists` course's pages as in academy, P-DEC10).
The site is a shell plus one file per report (docs/academy.md A2), since P20 one file per syllabus and per Brand + AI
briefs and bibliography page, and since P22 one file per history course home, so it is served over local HTTP from
academy/, as the artifact and Pages serve it, and every pass that measures a fetched panel first navigates to it
through the shell and waits for the fetch. The split itself is checked: every report, syllabus, briefs, bibliography
and history course home panel is an empty stub whose data-src file exists, no file in academy/ is left unreferenced,
a report is fetched once and kept, a section link into an unopened report, syllabus, briefs page or course home
(a unit card) loads it, a failed fetch shows the retry state (a report and a course home, whose continue button and
unit cards arrive with the fetch), the shell is under 1 MB and the size table in README.md matches the files.
Three widths (design/theme.css section 6): phone 390x844, tablet 768x1024, desktop 1280x800 (the 'desktop' pass; since theme
6.22 the tablet landscape layout), and since S-NAV2 step D a desktop at 1920x1080 for the panel checks. On every panel of every
width, with every <details> opened: no horizontal scroll, no boxed elements closer than 6 px, no interactive target
under 44 px tall (inline links in running text exempt), no console error. Phone: the drawer in each context and the
navigation context (drawer, title, arrows, continue) across home -> Rome -> report -> home -> Greece -> report ->
a Brand + AI course and its reading and build pages, every course's "How it was built" page (A4: fetched through the
shell, one row per written report or unit), the drawer groups (a course's units as an accordion) and the Backlog page; the same panel checks again in the light theme. The Backlog and Changelog pages
(S-PAGES, 15 Nov 2026; kit/tests/site-log.spec.ts): rendered from docs/site-log.md alone, every entry in its area and order, newest
first on the Changelog, in plain words with no private term, at 320, 390 and 1280 px, dark and light, without sideways scroll. Tablet: the drawer is still a drawer (off screen until the menu button, 360 px, backdrop).
Desktop pass at 1280 x 800: the drawer is a persistent 240 px sidebar (300 px before theme 6.22; no backdrop, no menu
button, current item highlighted, scrolls on its own) and the top bar spans the content column. Figures (P44): at phone width every figure draws at its natural size
and its frame scrolls to the whole drawing; the cue line shows exactly on the frames that overflow (phone and desktop). With --shots, saves dark and light screenshots (the top 2,600 px, captured from a viewport that tall, P35; the home whole, P90; P92: and the hero's motion sheets, five moments of the area line and the drift, at 390 and 1280 px) at the three widths
of home, What's new (P91; the home and What's new at 320, 360 and 430 px too), Rome and one Rome report, plus every panel id given with --page (a new unit's reading page, a new course home),
and (P41) each figure in a --page panel on its own: <width>-<panel>-fig-<nn>-<kind>-<theme>.png, the figure as its frame
opens; and (P89, p85_frames.py folded in) every frame a reader scrolls that figure across, stacked and numbered in one
sheet: <width>-<panel>-fig-<nn>-<kind>-frames-<theme>.png, at each width, dark and light.
Figures on phones (compare and bars, matrix, line, scatter; P97, P98, C1, P123, P124): kit/tests/phone-figures.spec.ts.
Figure geometry (kit/tests/lib/fig.js; V1, every kind since P55): on the examples page (one figure per kind, then one hard case per
drawing fault P55 fixed, and the blocks that must stop the build) and, in the phone pass, on every panel with figures:
nothing outside the drawing, text inside its box or bar, no two boxes or labels overlapping, no free label over a box.
Links into an unopened panel on a fresh load are measured once the anchor has settled, with one retry (P56).
Reading layout (P68): every unit and report opens on its scope, then the bar and the text, with nothing about how it
was made before the text; each reads one section at a time, every section reached by next, previous and the menu, with
"Section n of N" and the progress bar right at each step; "Whole unit" shows them all; Sources and "How this unit was
made" are closed accordions after the text, and Sources opens from its links; on one page of each course a deep link
to a section and to Sources lands on a fresh load, and Continue and a reload resume at the section last read. The
panel checks measure each reading page whole.
Opening trees (P79): every tree wider than its 358-unit phone frame opens (at data-x0 or data-xr, as shell.js does)
with its root box whole and a box of a lower level in view.
Centred drawings (P50): every sitemap, objects, decision, states and wireflow figure whose drawing starts more than 12 units
in carries data-x0 where it starts, so a phone frame opens on it.
Figure keys (P52): every viz block in the vault, every history figure declaration, every course home figure and every
examples block uses only the keys viz.VIZ_KEYS documents for its kind, and viz.render leaves the block it draws unchanged.
Opening notes (P73): a markdown unit's text before its first heading is a closed accordion after Sources, "The writer's
opening note", on every unit that has one and on none that has not; section 1 opens on its heading; a deep link lands.
Home (P92, 4 Nov 2026; P91's shelf, P90's map and Continue gone), at 320, 360, 390, 430, 768, 1024, 1280 and 1920 px, dark and
light, with reduced motion emulated, and once more at every width with motion allowed: the hero holds the contour
layer and the copy, nothing else: the headline "Academy"; the area line, the areas in courses.py's order, each in
its tone, aria-hidden, no link or focus stop in it; the static line naming them all in their tones, for a screen
reader, and the line shown under reduced motion (with motion allowed the cycling line shows and the static line is for
a screen reader only); the lede; the quiet link "What's new · <code> · <day>" naming the newest dated unit, to #new, at
least 44 px tall, outlined, not filled. The contour layer: aria-hidden, no text, at most HOME_TOPO_MAX (24,148 B from
S-NAV1 step G; 20 KB before), one layout shown (tall
below 900 px, wide from it; 1100 px before theme 6.22), running the full width beside the sidebar while the copy keeps the column; in each layout
one rise per area, its words the area's words as the sources give them (home_expect: a history unit's reports counted
from the vault, a markdown unit from its reading page), standing in the order of its words, in the area's tone. On a
phone the hero is 60 to 80% of the screen and the first area's heading starts inside it; no live totals, no shelf, no
Continue, no map, no eyebrow; the area headers from 768 px the label, the name, the lede and the count, below it the
name only; every tile the chip row with its pill, the title, a tile line of at most two lines, three stats and its own
contour patch (aria-hidden, 4:1, inside the tile; one rise per written unit with its words as the sources give them,
each planned unit marked planned), the whole tile the link and no other link in it; one tile style (P93: History's
planned courses are ghost tiles, checked with every tile by check_tiles); one column below
768 px, two from 768 (three once the width beside the sidebar reaches 960 px, theme 6.22), a track's only tile half the width; History's two folded blocks; the order hero, the area
sections, the constants, the site links (Backlog, Figure kinds, Changelog), New since (What's new's first six rows, its
heading naming its oldest day) and one link to #new, last; no sideways scroll. Every text of the hero is measured
against the pixels under it (the contour lines and the page, shot with the texts made transparent): 4.5:1, 3:1 for
large text. With motion allowed the hero's texts are measured at the five poses of the move (P93; P92's drift, at both
ends and the middle, is gone) with each area word shown in turn. With
reduced motion no animation runs on the home; with motion allowed only transform and opacity animate
(document.getAnimations(), each effect's keyframes), the area words (each harea and harea-y since S-NAV2 step A), the shown contour layout and (P93) every shown
tile's patch.
At 390 px with motion allowed the fresh load's LCP and longest task are printed. On the desktop a history tile, a
markdown tile, the IA tile and the What's new link are clicked and each lands on its page. What's new (P91), at the
same widths: every dated unit and every course start once, newest first, as home_expect orders them, grouped by day
under its heading, each row linking to a page that exists, the approximate dates (provenance.json's written_approx)
marked and no other; its breadcrumbs and title. The drawer on the home: the main nav alone (S-NAV1 step C).
Contrast (P90): in the light theme, every text in the home, What's new (P91), the drawer, the changelog and backlog, each course
home and one reading page of each course, at phone width with every <details> open, reaches 4.5:1 against the
background it sits on (3:1 for large text), the text's opacity and every tint it sits on composited, and no text
and no background under it is pure white; figures are left to the figure checks.
Area pages (S-NAV1 step B, 21 Nov 2026): in an edition of two or more tracks the home's tiles are one per track (the
chip, the status pill, the name, its lede, three stats, its patch: one rise per course of the track, a live course by its
words, a course coming soon or planned flat), each the link to its area page track-<id>; each area page (check_area,
in every run) holds a hero over its courses' topography (check_topo against the sources: the same rises), the
breadcrumbs Home › Area, the eyebrow AREA, the name, the lede and three stats, then the track's band: its live courses'
tiles in catalog order, its own copy and its folded planned list (check_tiles, its ghosts its own planned courses); the
home's tile counts what the band holds; the area pages join the topography, motion, contrast and shot passes; the
navigation walk and the desktop taps reach a course through its area page; the history walk is home -> area -> course
-> unit with three backs. In an edition of one track (greece) none of this applies and the home lists the courses.
Navigation (S-NAV1 step C, 21 Nov 2026; check_nav, at 390 px dark and light and at 1024 x 768, 1280 x 800 and 1920 x 1080): two levels, each one
element in the drawer's list, nav.main-nav before nav.sub-nav, once in the page and in no panel. The main nav is Home and
the areas in catalog order (an edition of one track: Home and its area, whose entry opens the home at the track's band,
#track-<id>, as it has no area page) and marks where the reader is: Home on the home and the site pages under it (What's
new, the Changelog, the Backlog, Figure kinds), an area on its page (aria-current page) and on every page of its courses
(aria-current true). The sub-nav shows the reader's section alone: none on the home and its site pages, an area's
courses (history, then markdown, as courses.py lists them) on its page, a course's group (its home first, the page
itself marked) on its home, syllabus and first reading page. What's new, the Changelog and the Backlog are links at the
home's foot, after its courses, and in neither nav. Below 1100 px the menu opens the drawer with both navs on screen, the
focus on its close button and the current item scrolled into its list; Escape closes it and gives the focus back; an area
entry tapped in it closes it, opens the area and a back returns; from 1100 px under 860 px tall both navs stand in the
sidebar; on a desktop (1100 px and 860 px tall or more) the main nav stands in the top bar and the sub-nav in the sidebar. No console
error. The drawer box checks run on the home, every area page and every course; the light contrast check measures every
group of the sub-nav at once.
Topographies and tiles (P93, 4 Nov 2026), at 320, 360, 390, 430, 768, 1024, 1280 and 1920 px, dark and light: each course home and
What's new carries a contour layer behind its hero (check_topo), against the sources (home_expect: a course home one
rise per unit of the course in its order, a written unit by its words, a planned unit flat; What's new one rise per
day it lists, oldest first, its words the units' and reports' filed that day, the largest day 10 to 25 levels high),
aria-hidden, textless, at most 20 KB, one layout shown, each written rise closing min(2, its levels) rings of its own,
each rise's own rings inside the frame and above its fade, the frame covered by the turned layout; every tile patch
4:1 with its lines inside its frame; no topography on the Changelog, the Backlog, the Figure kinds page or a reading
page. Every tile on every page (check_tiles) has the same classes and fields (the chip of two parts, the status pill,
the title, a line of at most two lines while closed and whole when opened, three stats, its own patch; a planned
course's ghost no stats and one dashed ring), a history unit's tile opens to its module rows with its modules, words
and hours from the vault, a markdown unit's links to its reading page (its brief while it is not written) with its
sections and words from that page, each section's own text counted; one column below 768 px, two from it (three once the
width beside the sidebar reaches 960 px), a lone tile half the width; nothing past an edge, no sideways scroll. With motion allowed (at 1024 and 1920 px the home alone), on every one of these pages and the
home, every running animation animates only transform or opacity, every line of every shown contour drawing swells
(S-NAV1 step D: topo-swell, each line from 1 to 1 + --d x --topo-grow about its rise's core over --topo-breath, read
from shell.css; topo-turn and the whole-layer topo-breathe are gone), each drawing at its own point of the cycle, and at
five poses of the swell (at rest, its quarters, its middle and its top; on the home with each area word shown in turn)
every layer covers its frame, every rise and patch stays inside it and every text over
a topography keeps 4.5:1 (3:1 large) against the pixels under it; under reduced motion no animation runs on any of
them. At 390 px with motion allowed, LCP and the longest task are printed for the home, Greece's home and What's new.
With --shots: the home, What's new and the five course homes at the six widths, and the motion sheets of the home,
Greece and Information architecture at the five poses, 390 and 1280 px.
Section separators (P94, 8 Nov 2026), on every reading page at 320, 390, 768 and 1280 px, dark and light, under reduced
motion and with motion allowed (check_seps): every section with a top-level paragraph ends on one separator, last before
its next and previous, and a section without one has none; its rises, one per paragraph in order, carry the words read
from the page (the cue shell.js puts under a wide figure left out); div.topo.topo-patch.topo-sep, aria-hidden, textless,
at most 6 KB, its lines in the page's tone, its frame 1200:170 and the column's width, 20 px clear at least of the text
above and of the next and previous below (in "Whole unit", of the next section); with motion allowed a swell on each of
its lines (S-NAV1 step D), transform only, each separator at its own phase, and at five poses of the swell every
line inside its frame; none moving under reduced motion; no page wider than the screen. The other topography checks
leave the separators to this one.
Object reliefs (P95, 8 Nov 2026; check_reliefs): the outline library (design/outlines/outlines.json) holds at least ten
outlines for each of the five courses, each with every field, an allowed licence named in its credit, its SVG and its
relief JSON, and a text of each course it serves naming it; every reading page maps a relief exactly when uses.json
maps it one; and each mapped page at 320, 390, 768 and 1280 px, dark and light, with and without motion: the relief under
the scope line as the header's last block, before the section bar; its caption printed exactly (what it shows, "a
stylised outline drawn as a relief from an icon", the credit) with the licence linked to its text; div.topo.relief
aria-hidden and textless, one svg.topo-l with only paths, the halo's path.rl-out and the others without a class (step
G; path.rl-in before), at most viz.REL_MAX bytes (17,821 from S-NAV1 step G; 12 KB before), in the page's
tone, the halo fainter; its frame at the drawing's aspect, the column's width or 280 px tall (340 from 768 px); a swell
on each of its lines (S-NAV1 step D; the paths in groups of one origin, --o, each level's --d) by transform only, at a
phase none of the page's separators has, and at five poses of the swell every line inside its frame; nothing moving
under reduced motion; the page's text naming the object; no page wider than the screen.
The swell (S-NAV1 step D, 22 Nov 2026; check_swell): on the home, an area page, a course home, What's new and a reading
page with a relief and separators, at 320, 390, 768 and 1280 px, dark and light: with motion allowed only transform and
opacity animate, and only the area words and the contour lines; every line of every shown drawing swells, one phase a
drawing; every --d is 0 to 1 (a relief's outer halo 1, a contour drawing's outermost line above 0, an innermost line 0), a rise's own lines move about
its core; at the five poses no join between two lines' stretches opens more than 0.5 px, every patch's, separator's and
relief's lines stay inside the frame, every fitted hero's rises' own rings inside its frame and above its fade (from
390 px); at the top of the swell an innermost line is unmoved and every other at 1 + d x --topo-grow; under reduced
motion no animation runs at all; every relief outline of the library moves (--d > 0; S-NAV1 step G).
Out of view (S-NAV1 step G; check_pause): at 390 px with motion, on the home and a course home (top and foot), back
home through history, at the top level and in a sandboxed iframe: every drawing in view runs and moves, every one out of
view is .off (shell.js's IntersectionObserver), its swells paused and still, every drawing of a hidden panel .off;
under reduced motion no swell exists. The byte and class checks read a drawing without the runtime .off.
The area line's cycle (S-NAV2 step A, Fix 1; check_harea): at every viewport of the home's motion pass (320, 360, 430,
390, 768 and 1280 px, and since step D 1024 and 1920 px), the real line (--n on p.harea the number of its words, the tracks) and a probe copy of it with
3, 4 and 8 words, sampled every 50 ms over two cycles: each word runs harea and harea-y over n x 3 s; at every sample at
most one word above opacity .5 (exactly one but at a cross-fade's middle), never three drawn, two drawn together for
at most the .36 s cross-fade plus a sample, each word shown three seconds a cycle in turn, at rest while fully shown.
The history readout (S-NAV2 step B, Fix 2; check_debug): without ?debug no element, listener or storage key of it
exists and the body is the built shell's; with ?debug at 390 px the panel shows inside the screen, the walk home ->
area -> course -> unit is the same as without it, the log names each go() (pushState, length rising by one) and the
popstate of a history.back(); with pushState refused it names the replaceState fallback on each level; in a sandboxed
iframe it says so; at 1280 x 800 the panel sits inside the screen.
The tablet and desktop layouts (S-NAV2 step D, theme 6.22; check_layouts, check_frames,
check_webkit): at 390 x 844, 800 x 1100, 1024 x 768, 1280 x 800, 1440 x 900 and 1920 x 1080, on the home, What's new, the
Changelog, an area page, two course homes and the first reading page of every course, the sidebar, the top bar and the
outline where the spec puts them and nowhere else (a desktop, 1100 px and 860 px tall or more: the top bar across the
screen with the main nav in it, the sidebar only where there is a sub-nav, the outline at a reading page's right; from
1100 px under 860 px tall the 240 px sidebar with both navs, no outline; below 1100 px the drawer), no sideways scroll,
no heading, figure or table past the column, under the sidebar or the outline, cut or clipped; the home's first tiles'
titles and stats above the fold at 1024 x 768 and 1280 x 800; the hero bound (P-HK1) at 1024, 1280 and 1920 px. The 4x
CPU throttle frame test of S-NAV1's fresh check at 1280 x 800 (the median frame and the longest task, check_frames).
The desktop top bar (S-NAV2 step E, check_topbar): at 1100, 1120, 1140, 1280 and 1440 x 900 and 1920 x 1080, dark and
light, on the home and an area page, with the edition's areas and a probe copy of the bar holding eight: the main nav
does not scroll, no item of it is cut or past its edge, and it ends left of the theme and arrow buttons.
The shot layouts (S-NAV2 step E, layout_shots): --shots DIR, and --layout-shots DIR alone, write the first screen of
the home, an area page, a course home and a unit page at 1440 x 900 (desktop), 1280 x 800 (tablet-landscape) and
800 x 1100 (tablet-portrait), dark and light, as <page>-<layout>-<theme>.png.
The home, What's new, topography, tile, area and navigation passes run
at 1024 x 768 and 1920 x 1080 as well, and the panel checks at 1920 x 1080. A subset runs from a script that imports
this file and calls the checks (each takes the browser and the fails list): out/S-NAV2/step-D-probe.py runs step D's
checks alone (--only names them, --edition as here), step-D-probe2.py the home, topography, tile and area passes at given viewports.
Last, index_check.py: docs/courses-index.md against the syllabi, provenance, the vault and the data files (A5).
Then rot_check.py (P30-F11, P30-F16): kit/shell.css is design/theme.css with design/tokens.css, no live instruction names a retired thing, and
every staleness date past or due within 30 days is printed as a warning.
"""
import sys, json, pathlib, re, threading, functools, shutil, subprocess, time, os
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
# (P39: the browser gets the theme fonts from fonts/, never the network)
from courses import brand
import site_check   # the checks that need no browser (restructure C5), and the edition's config
from site_check import (EDITION, THEME_KEY, COURSES, THEMES, OMIT, R, SITE, sub_pages)
ED = site_check.EDITIONS[EDITION]
HAS = {c['id'] for c in COURSES}
FULL = ED['courses'] is None   # S-DEC4: the edition holds every course (academy)
import viz
viz.set_metrics(brand(EDITION))   # P-DEC5: the brand's font metrics, as build.py draws with them
# restructure C5 (slice S0): the expected values shared with the Playwright tests, and the fonts served
import expected
from expected import FONTS, FONT_CSS   # importing it also drops an empty Coming next page from OMIT
from expected import (rid, LEAD, SECOND, MDSUBS, SUSUBS, SAMPLE, GROW, BTIME, POSES,
                      AREA_IDS, HIST_HOMES)
# S-DEC4 (20 Nov 2026): verify by scope (verify_scope.py). The default run checks the pages whose sources changed since
# the edition's last passed run (kit/verify-hashes.json) plus the home, What's new, the Changelog and the Backlog, and
# runs every edition-wide check; a change to kit/*.py, shell.js, shell.css, theme.css, the fonts, catalog.toml or the
# edition's or brand's file, a first run and --full check everything. Its first line says which and why. The per-page
# passes below take their pages through SCOPE.only(); the record is written only after ALL CHECKS PASSED.
import verify_scope
SCOPE = verify_scope.Scope(SITE, EDITION, ED['brand'], COURSES, sub_pages, full='--full' in sys.argv)
print(SCOPE.mode, flush=True)
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class Server(ThreadingHTTPServer):
    def handle_error(self, request, client_address):   # a fetch the browser dropped on navigating away is not a fault
        if not isinstance(sys.exc_info()[1], (BrokenPipeError, ConnectionResetError)): super().handle_error(request, client_address)
SERVER = Server(('127.0.0.1', 0), functools.partial(Quiet, directory=str(SITE)))
threading.Thread(target=SERVER.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{SERVER.server_port}/index.html'
# the visible panel holds its content: a panel in the shell at once, a report once its fetch has landed (or failed)
READY_JS = (R / 'tests' / 'lib' / 'ready.js').read_text(encoding='utf-8').strip()   # one copy, shared with tests/lib/site.ts
def ready(pg):
    pg.wait_for_function(READY_JS, timeout=15000)
SHOTS = pathlib.Path(sys.argv[sys.argv.index('--shots') + 1]) if '--shots' in sys.argv else None
PAGES = [a for i, a in enumerate(sys.argv) if i > 0 and sys.argv[i - 1] == '--page']   # extra panels to screenshot
               # and the numeric matrix (P44)
VIEWPORTS = [('phone', 390, 844, True), ('tablet', 768, 1024, True), ('desktop', 1280, 800, False)]
HOME_WIDTHS = [('phone320', 320, 640, True), ('phone360', 360, 780, True), ('phone430', 430, 932, True)]   # P91: the home only
def eased(p):
    """CSS ease-in-out, cubic-bezier(.42, 0, .58, 1), at the point p of the sweep: the share of the move made."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        t = (lo + hi) / 2
        x = 3 * (1 - t) ** 2 * t * .42 + 3 * (1 - t) * t * t * .58 + t ** 3
        lo, hi = (t, hi) if x < p else (lo, t)
    t = (lo + hi) / 2
    return 3 * (1 - t) * t * t + t ** 3
# S-NAV1 step D: a swell paused at the point p (0 at rest, 1 at its top) of its sweep, its phase (the negative delay)
# taken into account: in the forward iteration where that time is not before the start, else in the reverse one
SWELL_AT_JS = (R / 'tests' / 'lib' / 'swell_at.js').read_text(encoding='utf-8').strip()   # one copy, shared with tests/seps.spec.ts and reliefs.spec.ts
POSE_JS = (R / 'tests' / 'lib' / 'pose.js').read_text(encoding='utf-8').strip().replace('__SWELL_AT__', SWELL_AT_JS)   # one copy, shared with tests/lib/homechecks.ts
def pose(pg, p, ta=None):
    """Every contour drawing on the page paused at the point p (0 to 1) of its swell, its own phase taken into account;
    the area words (the home) at ta ms of their cycle."""
    pg.evaluate(POSE_JS, [p, ta, BTIME]); pg.wait_for_timeout(80)

SHOT_H = 2600
def shoot(pg, path, w, h):
    """The top SHOT_H px of the page (P35, 1 Nov 2026). A full-page capture renders the whole document before it clips,
    which on a long unit at device scale 3 took 80 s (DD-B3, about 10,300 words) and failed past the timeout on longer
    pages; the viewport is made SHOT_H tall and captured as it is, then put back, so the time no longer grows with the
    page."""
    pg.set_viewport_size({'width': w, 'height': SHOT_H}); pg.wait_for_timeout(120)
    pg.screenshot(path=str(path), full_page=False, timeout=60000)
    pg.set_viewport_size({'width': w, 'height': h}); pg.wait_for_timeout(60)

def frames(pg, fig, path, label):
    """P89 (2 Nov 2026; p85_frames.py folded in): every frame a reader scrolls a figure across, shot in turn and stacked
    top to bottom with its number, so a checker sees the whole drawing as the reader meets it. The frames run from where
    the drawing starts (data-x0px, set by shell.js on a centred drawing, else 0) to its right edge, each half a frame
    on from the last, so anything up to half a frame wide (a box, a label) is whole in at least one frame, as it is to a
    reader who scrolls on; a figure that fits its frame is one frame. While they are shot,
    sticky bars are made static (they keep their place in the flow) and fixed ones hidden, so none covers the figure;
    both are put back after and the frame is scrolled back to where it opened. Returns the number of frames."""
    from PIL import Image, ImageDraw, ImageFont
    sc = fig.query_selector('.viz-scroll')
    if not sc:
        return 0
    pg.evaluate("""() => { for (const el of document.querySelectorAll('body *')) { const p = getComputedStyle(el).position;
      if (p === 'sticky' && !el.closest('.viz-scroll')) { el.dataset.p89 = 's'; el.style.setProperty('position', 'static', 'important'); }   // P83: a figure's own label column stays sticky, so the sheets show it as the reader sees it
      else if (p === 'fixed') { el.dataset.p89 = 'f'; el.style.setProperty('visibility', 'hidden', 'important'); } } }""")
    fig.scroll_into_view_if_needed(); pg.wait_for_timeout(60)
    sw, cw, x_open, x0 = sc.evaluate("s => [s.scrollWidth, s.clientWidth, s.scrollLeft, +s.getAttribute('data-x0px') || 0]")
    x, xs, shots = min(x0, x_open), [], []
    # W-BW8 (16 Nov 2026): beside a sticky label column (and its 36 px fades) the clear room is narrower than the frame; the
    # step is a third of that room, so a matrix column up to two thirds of it is clear of both fades in at least one frame
    # (BW8 figure 4's Desktop column was under a fade in every half-frame stop at 360 and 390 px)
    stick = sc.evaluate("s => { for (const e of s.children) if (e.matches('.viz-stick,.viz-stickn') && getComputedStyle(e).display !== 'none') return e.getBoundingClientRect().width; return 0; }")
    step = max(cw // 2, 1) if not stick else max((cw - int(stick) - 72) // 3, 16)
    while True:
        sc.evaluate(f's => {{ s.scrollLeft = {x}; }}'); pg.wait_for_timeout(120)
        x = sc.evaluate('s => s.scrollLeft'); xs.append(x)
        tmp = path.with_name(f'_{path.stem}-{len(shots)}.png')
        fig.screenshot(path=str(tmp), timeout=120000); shots.append(tmp)
        if x + cw >= sw - 1 or len(shots) >= 60:
            break
        x = min(x + step, sw - cw)
    sc.evaluate(f's => {{ s.scrollLeft = {x_open}; }}')
    pg.evaluate("() => { for (const el of document.querySelectorAll('[data-p89]')) { el.style.removeProperty(el.dataset.p89 === 's' ? 'position' : 'visibility'); delete el.dataset.p89; } }")
    ims = [Image.open(s) for s in shots]
    scale = max(1, round(ims[0].width / fig.evaluate('f => f.getBoundingClientRect().width')))   # the device scale
    font, band = ImageFont.load_default(size=12 * scale), 40 * scale
    sheet = Image.new('RGB', (max(i.width for i in ims), sum(i.height + band for i in ims)), (128, 128, 128))
    d, y, n = ImageDraw.Draw(sheet), 0, len(ims)
    for k, (im, xk) in enumerate(zip(ims, xs)):
        note = 'the whole figure fits' if n == 1 else f'scrolled to {xk} of {sw - cw} px; opens at {x_open}'
        d.text((6 * scale, y + 4 * scale), label, fill=(0, 0, 0), font=font)
        d.text((6 * scale, y + 21 * scale), f'frame {k + 1} of {n} ({note})', fill=(0, 0, 0), font=font)
        y += band; sheet.paste(im, (0, y)); y += im.height
    sheet.save(path)
    for s in shots:
        s.unlink()
    return n

def font_file(route):
    f = FONTS / route.request.url.rsplit('/', 1)[1]
    if '/learning-vendored/' in route.request.url and f.suffix == '.woff2' and f.exists():
        route.fulfill(status=200, content_type='font/woff2', body=f.read_bytes(), headers={'Access-Control-Allow-Origin': '*'})
    else:
        route.abort()

def new_page(p, br, errors, name, w, h, mobile, motion=False):
    ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=3 if mobile else 1,
                         is_mobile=mobile, has_touch=mobile,  # a real phone or tablet honours the viewport tag
                         color_scheme='dark',                 # P92: the site's default theme; a pass without the toggle is dark (Playwright's default system setting is light, so every 'dark' pass before P92 measured the light theme)
                         reduced_motion='no-preference' if motion else 'reduce')   # P91: every measure and shot sees the home at rest; P92: one pass with motion allowed
    # the theme fonts, from the vendored copy in fonts/ (P39): the page measures and draws what a reader's phone does
    ctx.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=FONT_CSS))
    ctx.route('**/fonts.gstatic.com/**', font_file)
    pg = ctx.new_page()
    pg.on('console', lambda m: errors.append(f'{name}: {m.text}') if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errors.append(f'{name}: {e}'))
    pg.goto(URL + '#home'); pg.wait_for_timeout(300)
    lay = pg.evaluate('[document.documentElement.clientWidth, visualViewport.scale]')
    return ctx, pg, lay


# P68: with --shots, a --page reading page is also shot in the states its top does not show, one viewport each: the
# section menu open, the end of section 1 (its next button), section 2 just opened by it, the end of the last section
# with the two accordions closed, the two accordions open (at Sources, then at "How this unit was made"), and
# "Whole unit" mid-page
READING_SHOTS = [
    ('2-menu', "(pid) => { window.scrollTo(0, 0); document.querySelector('#' + pid + ' .secmenu').open = true; }"),
    ('3-end-of-1', "(pid) => { const p = document.getElementById(pid); p.querySelector('.secmenu').open = false; p.querySelector('.sec.on .secnav').scrollIntoView({block: 'end'}); }"),
    ('4-section-2', "(pid) => { const a = document.querySelector('#' + pid + ' .sec.on .snext'); if (a) a.click(); }"),
    ('5-last-end', "(pid) => { const p = document.getElementById(pid); [...p.querySelectorAll('.seclist a')].pop().click(); window.scrollTo(0, document.documentElement.scrollHeight); }"),
    ('6-process-open', "(pid) => { const p = document.getElementById(pid); p.querySelectorAll('.process details').forEach(d => d.open = true); document.getElementById(pid + '-sources').scrollIntoView(); }"),
    ('6a-note-open', "(pid) => { const n = document.getElementById(pid + '-note'); if (n) n.scrollIntoView(); }"),
    ('6b-made-open', "(pid) => { document.getElementById(pid + '-made').scrollIntoView(); }"),
    ('7-whole', "(pid) => { const p = document.getElementById(pid); p.querySelectorAll('.process details').forEach(d => d.open = false); p.querySelector('.stepbar .whole').click(); window.scrollTo(0, document.documentElement.scrollHeight * 0.4); }"),
]


# S-NAV1 step G (the fresh check's finding 1): a drawing out of view holds still. shell.js's IntersectionObserver marks
# V1, every kind since P55 (30 Oct 2026): inside every figure, the geometry the eye would otherwise have to check.
#  1. nothing leaves the drawing: no child of the SVG and no text outside its viewBox;
#  2. every text of a box group (<g data-box>, the box its first child: a node, a plate, a bar or a span carrying its
#     label) lies inside that box;
#  3. no two boxes overlap;
#  4. no two texts overlap, and no text outside a box group overlaps a box: a label is never drawn over another label,
#     a bar or a node. A text's box is its em box, which is taller than its ink, so it is inset vertically by a fifth
#     of its height (at most 3 units) on each side before it is compared: two lines of one label sit 13 to 14 apart.
# Measured in the SVG's own units with getBBox, so the width of the page does not matter. Run on the examples page
# (every kind and every fault case P55 added) and, in the phone pass, on every panel that carries figures.

NEW_VIEWPORTS = [('tab1024', 1024, 768, False), ('wide1920', 1920, 1080, False)]   # beside VIEWPORTS' 1280 x 800 ('desktop': the tablet landscape layout since 6.22)

# S-NAV2's shot layouts (the row's "Before publishing, stop": shots to Pedro): the first screen of the home, an area
# page, a course home and a unit page in the three layouts he judges, dark and light, reduced motion, scale 1.
LAYOUT_SHOTS = [('desktop', 1440, 900, False), ('tablet-landscape', 1280, 800, True), ('tablet-portrait', 800, 1100, True)]
LAYOUT_SHOTS_DIR = pathlib.Path(sys.argv[sys.argv.index('--layout-shots') + 1]) if '--layout-shots' in sys.argv else None
def layout_shots(br, out):
    """Writes <page>-<layout>-<theme>.png to out: page home, area (the first area page), course (the first history
    course home, or the first sampled one) and unit (that course's report 2.3, or the first reading page in the shell);
    layout desktop 1440 x 900, tablet-landscape 1280 x 800, tablet-portrait 800 x 1100; theme dark and light. Each is
    the first screen, as the reader opens the page (a unit on section 1). Run alone with --layout-shots DIR (no check
    runs and nothing is recorded); --shots DIR also writes them into DIR."""
    out = pathlib.Path(out); out.mkdir(parents=True, exist_ok=True)
    shell = (SITE / 'index.html').read_text()
    course = LEAD['home_id'] if LEAD else ([x for x in SAMPLE if x in HIST_HOMES] + SAMPLE)[0]
    m = re.search(r'<section class="panel[^"]*" id="(read-[^"]+)"', shell)
    unit = rid(LEAD, '2.3') if LEAD else (m.group(1) if m else None)
    pages = [('home', 'home'), ('area', AREA_IDS[0] if AREA_IDS else None), ('course', course), ('unit', unit)]
    n = 0
    for lay, w, h, touch in LAYOUT_SHOTS:
        for th in ('dark', 'light'):
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, is_mobile=touch and w < 900, has_touch=touch, color_scheme=th, reduced_motion='reduce')
            ctx.route('**/fonts.googleapis.com/**', lambda r: r.fulfill(status=200, content_type='text/css', body=FONT_CSS))
            ctx.route('**/fonts.gstatic.com/**', font_file)
            pg = ctx.new_page(); pg.goto(URL + '#home'); pg.wait_for_timeout(150)
            for name, pid in pages:
                if not pid or not pg.evaluate(f"!!document.getElementById('{pid}')"): print(f'layout shots: no {name} page in this edition'); continue
                pg.evaluate(f"localStorage.clear(); localStorage.setItem('{THEME_KEY}', '{th}')")
                pg.goto(URL + '#' + pid); pg.reload(); ready(pg); pg.wait_for_timeout(300); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(60)
                pg.screenshot(path=str(out / f'{name}-{lay}-{th}.png')); n += 1
            ctx.close()
    print(f'layout shots: {n} in {out} (' + ', '.join(f'{a} #{b}' for a, b in pages if b) + '; ' + ', '.join(f'{l} {w}x{h}' for l, w, h, _ in LAYOUT_SHOTS) + '; dark and light)')

def shot_targets(br):
    """The course home and the report that --shots takes too: the second history course's (its report: the fourth row),
    or the first's, or the first markdown course's (the walk of main picked them until it moved to kit/tests/, C5 S4)."""
    ctx, pg, _ = new_page(None, br, [], 'shot targets', 390, 844, True)
    reps, md_read = [], None
    if SECOND:
        pg.evaluate(f"location.hash = '{SECOND['home_id']}'"); ready(pg)
        reps = pg.eval_on_selector_all(f"#{SECOND['home_id']} a.hrow", 'as => as.map(a => a.dataset.target)')
    elif not LEAD and MDSUBS + SUSUBS:
        bid = (MDSUBS + SUSUBS)[0][0]
        pg.evaluate(f"location.hash = '{bid}'"); ready(pg)
        md_read = pg.evaluate(f"(document.querySelector('#{bid} a[href^=\\'#read-\\']') || {{hash: ''}}).hash.slice(1)") or None
    ctx.close()
    rp = reps[3] if len(reps) > 3 else (reps[0] if reps else (SECOND['syl_id'] if SECOND else (rid(LEAD, '5.5') if LEAD else md_read)))
    return (SECOND['home_id'] if SECOND else (LEAD['home_id'] if LEAD else (MDSUBS[0][0] if MDSUBS else 'home'))), rp

# restructure C5 (slice S0): the checks that moved to kit/tests/ (Playwright for Node, pinned in kit/package.json). This
# command stays the one to run; a machine without Node or the packages is told what to run, and the run fails: no check
# is ever left out in silence.
PW_CLI = R / 'node_modules' / '@playwright' / 'test' / 'cli.js'

def playwright_missing():
    """None when the Playwright tests can run here, else one line saying what to run."""
    node = shutil.which('node')
    if not node: return 'Node is missing: install Node 22 LTS (https://nodejs.org), then run `npm ci` in kit/'
    want = json.loads((R / 'package.json').read_text(encoding='utf-8'))['devDependencies']['@playwright/test']
    have = R / 'node_modules' / '@playwright' / 'test' / 'package.json'
    if not have.exists() or json.loads(have.read_text(encoding='utf-8'))['version'] != want:
        return f'the Node packages are missing or not the pinned ones (@playwright/test {want}): run `npm ci` in kit/'
    probe = ("const p = process.env.CHROMIUM_PATH; require('@playwright/test').chromium.launch(p ? {executablePath: p} : {})"
             ".then(b => b.close())")
    if subprocess.run([node, '-e', probe], cwd=R, capture_output=True).returncode:
        return 'the Chromium of the Node packages does not start: run `npx playwright install chromium` in kit/ (or set CHROMIUM_PATH)'

def run_playwright(fails):
    sys.stdout.flush()   # site_check's lines stay above the Node process's when the output is a pipe
    verify_scope.write_routes(SCOPE, expected.expected())
    t0 = time.time()
    env = {**os.environ, 'PYTHON': sys.executable}
    env.pop('FRAMES', None)
    r = subprocess.run([shutil.which('node'), str(PW_CLI), 'test'], cwd=R, env=env)
    print(f'playwright (kit/tests/): {time.time() - t0:.0f} s', flush=True)
    if r.returncode: fails.append('playwright: the tests of kit/tests/ did not pass (their output is above)')
    if SCOPE.full:   # S-NAV2 step D: the frame rate, alone on the machine, after the others (C5 S4: tests/frames.spec.ts)
        t0 = time.time()
        r = subprocess.run([shutil.which('node'), str(PW_CLI), 'test', '--project=frames'], cwd=R, env={**env, 'FRAMES': '1'})
        print(f'playwright, frames alone: {time.time() - t0:.0f} s', flush=True)
        if r.returncode: fails.append('playwright: the frame test of kit/tests/frames.spec.ts did not pass (its output is above)')

def main():
    if LAYOUT_SHOTS_DIR:   # S-NAV2 step E: the shot layouts alone
        with sync_playwright() as p:
            br = p.chromium.launch(); layout_shots(br, LAYOUT_SHOTS_DIR); br.close()
        return
    missing = playwright_missing()
    if missing:
        print(f'FAIL {missing}')
        return 1
    fails = []
    site_check.check_built(fails)   # no browser
    run_playwright(fails)   # before sync_playwright: the two never hold a browser at once
    if SHOTS:
        TOPO_ALL = expected.home_values()['topoAll']   # the sampled course homes, the area pages, What's new
        with sync_playwright() as p:
            br = p.chromium.launch()
            SHOTS.mkdir(parents=True, exist_ok=True)
            TAB, rp = shot_targets(br)
            for name, w, h, mobile in HOME_WIDTHS + VIEWPORTS:   # P91: the home and What's new at 320, 360 and 430 px too
                ctx, pg, _ = new_page(p, br, [], name, w, h, mobile)
                for theme in ('dark', 'light'):
                    pg.evaluate(f"localStorage.setItem('{THEME_KEY}', '{theme}')")
                    COURSE_SHOTS = ['home', 'new'] + TOPO_ALL[:-1]   # P93: the home, What's new and every course home at every width
                    for pid in ((COURSE_SHOTS + [x for x in PAGES if x not in COURSE_SHOTS]) if name.startswith('phone3') or name == 'phone430' else COURSE_SHOTS + [x for x in [TAB, rp] + PAGES if x not in COURSE_SHOTS]):
                        pg.evaluate(f"localStorage.removeItem('pm-sec-{pid}')")   # P68: each shot opens on section 1
                        if pid == 'home':   # P90: the home is shot as a fresh visit (P91: nothing on it depends on the visit, but the shot stays clean)
                            pg.evaluate(f"localStorage.clear(); localStorage.setItem('{THEME_KEY}', '{theme}')")
                        pg.goto(URL + '#' + pid); pg.reload(); ready(pg); pg.wait_for_timeout(250); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(50)
                        if pid == 'home':   # P90: the home whole, to New since and the changelog link at its foot (it is a few screens long)
                            pg.screenshot(path=str(SHOTS / f'{name}-{pid}-{theme}.png'), full_page=True, timeout=120000)
                        else:
                            shoot(pg, SHOTS / f'{name}-{pid}-{theme}.png', w, h)
                        if pid in PAGES and pg.query_selector(f'[id="{pid}"] .report.steps'):   # P68: the reading states the top does not show
                            for state, js in READING_SHOTS:
                                pg.evaluate(js, pid); pg.wait_for_timeout(200)
                                pg.screenshot(path=str(SHOTS / f'{name}-{pid}-{state}-{theme}.png'))
                            pg.evaluate("(pid) => { const p = document.getElementById(pid); p.querySelectorAll('details').forEach(d => d.open = false); const w = p.querySelector('.stepbar .whole'); if (w.getAttribute('aria-pressed') === 'true') w.click(); [...p.querySelectorAll('.seclist a')][0].click(); window.scrollTo(0, 0); }", pid)
                        if pid in PAGES:   # P41: each figure of a --page panel, as the reader sees it in its frame (P91: the home has no figure; P92: its contours are not figures, and are in the home shot and the motion sheets)
                            for k, fig in enumerate(pg.query_selector_all(f'[id="{pid}"] figure.viz')):
                                kind = ([c for c in fig.get_attribute('class').split() if c.startswith('viz-') and c != 'viz-wide'] or ['viz-figure'])[0][4:]
                                fig.evaluate("f => { const s = f.closest('.sec'), p = f.closest('.panel'); if (s && !s.classList.contains('on')) p.querySelector('.seclist a[data-step=\"' + s.dataset.step + '\"]').click(); }")   # P68: its section shown first
                                fig.scroll_into_view_if_needed(); pg.wait_for_timeout(30)
                                fig.screenshot(path=str(SHOTS / f'{name}-{pid}-fig-{k + 1:02d}-{kind}-{theme}.png'), timeout=120000)
                                nf = frames(pg, fig, SHOTS / f'{name}-{pid}-fig-{k + 1:02d}-{kind}-frames-{theme}.png', f'{name} · {pid} · figure {k + 1} · {theme}')   # P89
                                print(f'shots: {name} {pid} figure {k + 1} ({kind}) {theme}: {nf} frame' + ('s' if nf != 1 else ''))
                            pg.evaluate('window.scrollTo(0, 0)')
                ctx.close()
            # P92: the hero at five moments; P93: at the five poses of the slow move (POSES: since S-NAV1 step D the
            # swell at rest, at its top, its quarters and its middle; the home's area line at 0, 3, 6, 9 and 12 s of its n x 3 s cycle, n its words (S-NAV2 Fix 1: 18 s with six areas,
            # so words 1 to 5 are posed and the sixth is not; check_harea samples every word), at 390 and 1280 px
            # with motion allowed, dark and light, for the home, a history course home (Greece) and a markdown course
            # home (Information architecture): every animation paused and set to the pose, the hero shot, the five
            # stacked with their times in one sheet (<width>-<page>-motion-<theme>.png)
            from PIL import Image, ImageDraw, ImageFont
            for name, w, h, mobile in (('phone', 390, 844, True), ('desktop', 1280, 800, False)):
                ctx, pg, _ = new_page(p, br, [], name, w, h, mobile, motion=True)
                for pid in ['home'] + list(dict.fromkeys([x for x in TOPO_ALL[:-1] if x in HIST_HOMES][:1] + [x for x in TOPO_ALL[:-1] if x not in HIST_HOMES][-1:])):   # S-DEC4: a history course home and the last sampled markdown one
                    sel = '#home .hhome > .topo' if pid == 'home' else f'#{pid} > header.hero > .topo'   # the layer's own frame: from the top bar to the hero's foot, the full width beside the sidebar (the hero's box is the column), the texts on it
                    for theme in ('dark', 'light'):
                        pg.evaluate(f"localStorage.clear(); localStorage.setItem('{THEME_KEY}', '{theme}')"); pg.goto(URL + '#' + pid); pg.reload(); ready(pg); pg.wait_for_timeout(500)
                        ims, tags = [], []
                        for k, p_ in enumerate(POSES):
                            pose(pg, p_, k * 3000); pg.wait_for_timeout(60)
                            tmp = SHOTS / f'_{name}-{pid}-{k}.png'
                            pg.locator(sel).screenshot(path=str(tmp), animations='allow')
                            ims.append(Image.open(tmp)); tmp.unlink()
                            tags.append(f'{name} · {pid} · {theme} · pose {k + 1} of 5: {p_:g} of the swell ({p_ * BTIME / 1000:.1f} s of {BTIME / 1000:.0f} s: the outermost lines at {1 + GROW * eased(p_):.3f}, the innermost still)' + (f'; area line at {k * 3:.0f} s of its {3 * len(THEMES)} s cycle, word {k % len(THEMES) + 1} of {len(THEMES)}' if pid == 'home' else ''))
                        sc = max(1, round(ims[0].width / pg.evaluate(f"document.querySelector('{sel}').getBoundingClientRect().width")))
                        font, band = ImageFont.load_default(size=12 * sc), 26 * sc
                        sheet = Image.new('RGB', (ims[0].width, sum(i.height + band for i in ims)), (128, 128, 128))
                        d, y = ImageDraw.Draw(sheet), 0
                        for im, tg in zip(ims, tags):
                            d.text((6 * sc, y + 6 * sc), tg, fill=(0, 0, 0), font=font); y += band; sheet.paste(im, (0, y)); y += im.height
                        sheet.save(SHOTS / f'{name}-{pid}-motion-{theme}.png')
                        print(f'shots: {name} {pid} motion sheet, {theme}')
                ctx.close()
            # V1: each figure of the examples page as the reader sees it in its frame, then one sheet per width and theme
            for name, w, h, mobile in (VIEWPORTS if 'figures' not in OMIT else []):
                ctx, pg, _ = new_page(p, br, [], name, w, h, mobile)
                for theme in ('dark', 'light'):
                    pg.evaluate(f"localStorage.setItem('{THEME_KEY}', '{theme}')")
                    pg.goto(URL + '#viz-examples'); pg.reload(); ready(pg); pg.wait_for_timeout(250)
                    shots = []
                    for k, fig in enumerate(pg.query_selector_all('#viz-examples figure.viz')):
                        kind = [c for c in fig.get_attribute('class').split() if c.startswith('viz-') and c != 'viz-wide'][0][4:]
                        fig.scroll_into_view_if_needed(); pg.wait_for_timeout(30)
                        path = SHOTS / f'{name}-viz-{k + 1:02d}-{kind}-{theme}.png'
                        fig.screenshot(path=str(path)); shots.append(path)
                    try:
                        from PIL import Image
                        ims = [Image.open(x) for x in shots]
                        sheet = Image.new('RGB', (max(i.width for i in ims), sum(i.height for i in ims) + 12 * len(ims)), (10, 10, 12) if theme == 'dark' else (232, 228, 220))   # the page colour of each theme (P90: the light paper)
                        yy = 0
                        for im in ims:
                            sheet.paste(im, (0, yy)); yy += im.height + 12
                        sheet.save(SHOTS / f'{name}-viz-examples-{theme}.png')
                    except ImportError:
                        pass
                ctx.close()
            layout_shots(br, SHOTS)   # S-NAV2 step E: the row's three shot layouts
            print('screenshots in', SHOTS)
            br.close()
    site_check.check_repo(fails)
    if fails: print(f'{SCOPE.mode}\nverify-hashes.json: not written (a failed run marks no page as checked)')
    else:   # S-DEC4: only a passed run records the pages' sources as checked
        SCOPE.save(); print(f'{SCOPE.mode}\nverify-hashes.json: edition {EDITION} recorded, {len(SCOPE.pages_now)} pages')
    print('\n'.join('FAIL ' + f for f in fails) if fails else 'ALL CHECKS PASSED')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
