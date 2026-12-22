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
import pack   # S-DEC2: a markdown course's data (its pack)
# (P39: the browser gets the theme fonts from fonts/, never the network)
from courses import brand, path as cpath, provenance
import site_check   # the checks that need no browser (restructure C5), and the edition's config
from site_check import (EDITION, SITE_NAME, THEME_KEY, SITE_JSON, COURSES, THEMES, OMIT, R, SITE, sub_pages)
ED = site_check.EDITIONS[EDITION]
HAS = {c['id'] for c in COURSES}
# the folded planned lists the topography/tile passes open: each track's own `planned_anchor` (catalog.toml; N1, DEC-A checker); an empty match list is a selector that finds nothing
PLANNED_SEL = ', '.join('#' + t['planned_anchor'] for t in THEMES if t.get('planned_anchor')) or '[data-none]'
FULL = ED['courses'] is None   # S-DEC4: the edition holds every course (academy)
import viz
viz.set_metrics(brand(EDITION))   # P-DEC5: the brand's font metrics, as build.py draws with them
# restructure C5 (slice S0): the expected values shared with the Playwright tests, and the fonts served
import expected
from expected import FONTS, FONT_CSS   # importing it also drops an empty Coming next page from OMIT
from expected import (rid, LEAD, SECOND, MDSUBS, SUSUBS, SAMPLE, GROW, BTIME, POSES,
                      AREA_IDS, MULTI, AREA_OF, HIST_HOMES)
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
# P91: where a tapped link landed (P92: a tile, the What's new link): [visible panel, its target inside it, the target's top, a <details> target open, the viewport height]
LAND_JS = '''(t) => { const v = [...document.querySelectorAll('.panel')].find(p => !p.hidden), e = document.getElementById(t);
  return [v && v.id, !!e && !!v && v.contains(e), e ? Math.round(e.getBoundingClientRect().top) : null, e && e.tagName === 'DETAILS' ? e.open : null, innerHeight]; }'''



# P91 (4 Nov 2026); P92 (4 Nov 2026): what the home and What's new must show, read here from the sources, not from the
# build: each live course's units in order (a history course's syllabus units, the audit unit left out, written when
# every module is in its prompts index; a markdown course's units from its data file, written when its vault file is
# filed) with their words (a history unit's: its reports' words, each counted from its vault file as build.py counts
# a report, before the Self-test, figures left out; a markdown unit's: its reading page as published, from its first
# section to the end of its text), each area's words (its live courses' units), every dated unit (vault front matter
# `written`; provenance.json's `written` map for a history report, `written_approx` marking an approximate one) and
# each course's start (its first dated unit), newest first, ties on a day by build order.
FIGBLOCK = re.compile(r'<figure class="viz[ "].*?</figure>', re.S)
def _wc(frag):
    body = re.split(r'<h2>\s*Self-test', FIGBLOCK.sub(' ', frag))[0]
    return len(re.sub(r'<[^>]+>', ' ', body).split())
def home_expect():
    import importlib.util, vault
    prov = provenance()
    from howbuilt import front
    courses, dated, areas, area_pages = {}, [], [], {}
    for t in THEMES:
        aw = 0
        crs, lives, soon = [], [], []   # S-NAV1 step B: the track's courses for its area page and its home tile: [(short, words)], live markdown ones, markdown ones coming soon
        for c in COURSES:
            if c['family'] == 'history' and c['theme'] == t['id']:
                syl = cpath(c, 'syllabus').read_text()
                idx = json.load(open(cpath(c, 'prompts')))
                units = [(u, re.findall(r'data-id="([\d.]+)">', body)) for u, body in re.findall(r'<section class="unit" id="u(\d+)"[^>]*>(.*?)</section>', syl, re.S)]
                order = [m for _, ms in units for m in ms]
                def rw(m):
                    f = vault.report_html(c, m, draw=False)
                    f = re.sub(r'<(/?)(html|head|body|!doctype[^>]*)>', '', f, flags=re.I)
                    f = re.sub(r'<style.*?</style>|<script.*?</script>', '', f, flags=re.S | re.I)
                    return _wc(re.sub(r'\sstyle="[^"]*"', '', f))
                us, tiles = [], []
                for u, ms in units:
                    tiles.append((f'U{u}', [(m, rw(m) if m in idx else None) for m in ms]))   # P93: every unit's tile, the audit unit's too
                    if u == c['audit_unit']:
                        continue
                    done = all(m in idx for m in ms)
                    us.append((f'U{u}', sum(rw(m) for m in ms) if done else None))
                aw += sum(rw(m) for m in idx if m in order)
                crs.append((c['home_id'], c['short'], sum(rw(m) for m in idx if m in order) or None))
                courses[c['home_id']] = dict(short=c['short'], units=us, tiles=tiles, family='history', tone=c['color'])
                ap = set(prov.get('written_approx', {}).get(c['id'], []))
                for m, d in prov.get('written', {}).get(c['id'], {}).items():
                    if m in idx:
                        dated.append(dict(date=d, rank=order.index(m), home=c['home_id'], code=m, pid=c['prefix'] + m.replace('.', ''), approx=m in ap, course=c['short'], words=rw(m)))
        for c in COURSES:
            if c['family'] != 'markdown':
                continue
            d = pack.load(c)                                   # S-DEC2: the course's pack
            vlt = {}
            for f in (sorted((R.parent / c['vault']).glob('*.md')) if (R.parent / c['vault']).is_dir() else []):
                fm = front(f)
                if fm.get('code'): vlt[fm['code']] = fm
            rid = {r['covers'][0]: r['id'] for r in d.READINGS if 'md' not in r and r.get('covers')}
            order = [o[0] if isinstance(o, (tuple, list)) else o for o in getattr(d, 'ORDER', [])]
            for sc in d.COURSES:
                tr, short = c['tracks'][sc['key']]
                if tr != t['id']:
                    continue
                if not any(u[0] in vlt for u in sc['units']):
                    soon.append(short)
                    continue                                   # a course with nothing filed is not live: no tile
                pid = f'{c.get("prefix", c["id"])}-{sc["key"].lower()}'
                read = lambda code: rid.get(code, f'read-{c["id"]}-{code.lower()}')
                def secs(code):   # P93: each section's own text (not its next and previous buttons or its band's numeral)
                    page = (SITE / pid / f'{read(code)}.html')
                    page = page if page.exists() else next(SITE.glob(f'*/{read(code)}.html'))
                    body = page.read_text(encoding='utf-8').split('<div class="report steps">', 1)[1].split('<div class="process"', 1)[0]
                    parts = re.findall(r'<section class="sec" data-step="\d+">(.*?)</section>(?=<section class="sec"|</div>)', body, re.S)
                    return [_wc(re.sub(r'<span class="bn"[^>]*>.*?</span>', ' ', re.sub(r'<nav class="secnav".*?</nav>', ' ', x, flags=re.S), flags=re.S)) for x in parts]
                sw = {u[0]: secs(u[0]) for u in sc['units'] if u[0] in vlt}
                us = [(u[0], sum(sw[u[0]]) if u[0] in vlt else None) for u in sc['units']]
                aw += sum(w for _, w in us if w)
                lives.append((pid, short, sum(w for _, w in us if w) or None))
                courses[pid] = dict(short=short, units=us, tiles=[(u[0], sw.get(u[0])) for u in sc['units']], family='markdown', tone=sc['color'],
                                    pages={u[0]: read(u[0]) for u in sc['units'] if u[0] in vlt}, briefs={u[0]: (f'{pid}-b-' if not c.get('legacy_ids') else 'b-') + u[0].lower() for u in sc['units']})
                if sc.get('sunits'):
                    # S-HIST2 (18 Dec 2026): a course with syllabus units (kit/pack.py) is shown by them, as a history course:
                    # one rise per unit on its card and its hero (written when every module of it is filed), each unit a
                    # tile that opens to its module rows, its patch its modules by their words
                    wd = {code: sum(x) for code, x in sw.items()}
                    courses[pid].update(family='history',
                                        units=[(f'U{n}', sum(wd[x] for x in ms) if all(x in vlt for x in ms) else None) for n, _, _, ms in sc['sunits']],
                                        tiles=[(f'U{n}', [(x, wd.get(x)) for x in ms]) for n, _, _, ms in sc['sunits']])
                for k, u in enumerate(sc['units']):
                    if u[0] in vlt and vlt[u[0]].get('written'):
                        dated.append(dict(date=str(vlt[u[0]]['written']), rank=order.index(u[0]) if u[0] in order else len(order) + k, home=pid,
                                          code=u[0], pid=read(u[0]), approx=False, course=short, words=sum(sw[u[0]])))
        areas.append(dict(name=t['name'], color=t['color'], words=aw))
        plan = [] if 'planned' in OMIT else t.get('planned', [])
        area_pages['track-' + t['id']] = dict(name=t['name'], color=t['color'], lede=t['lede'], courses=[h for h, _, _ in crs + lives], plans=[x[1] for x in plan],
                                              rises=[(l, w) for _, l, w in crs + lives] + [(l, None) for l in soon] + [(x[0], None) for x in plan])
    dated.sort(key=lambda x: (x['date'], x['rank']), reverse=True)
    rows = [dict(x, kind='unit') for x in dated]
    for home in dict.fromkeys(x['home'] for x in dated):
        f = min((x for x in dated if x['home'] == home), key=lambda x: (x['date'], x['rank']))
        k = next(i for i, r in enumerate(rows) if r['kind'] == 'unit' and r['home'] == home and r['code'] == f['code'])
        rows.insert(k + 1, dict(f, kind='course', pid=home))   # below its first unit
    days, dom = {}, {}
    tone_of = {h: e['tone'] for h, e in courses.items()}
    for x in dated:
        days[x['date']] = days.get(x['date'], 0) + x['words']
        dom.setdefault(x['date'], {}); dom[x['date']][tone_of[x['home']]] = dom[x['date']].get(tone_of[x['home']], 0) + x['words']
    return dict(courses=courses, areas=areas, area_pages=area_pages if MULTI else {}, newest=dated[0] if dated else None, rows=rows, days=sorted(days.items()),
                day_tones=[max(dom[d], key=dom[d].get) for d in sorted(days)])

# P92 (4 Nov 2026): the home's layout, read on the visible home panel at one width. Returns what was found and the
# faults (bad); check_home compares the hero, the tiles and New since with home_expect().
HOME_JS = r'''([tones, opt]) => {   // P93: opt says what the edition holds (an edition may omit the planned courses and the site links)
  const h = document.getElementById('home'), bad = [], out = {bad};
  const phone = innerWidth < 768, desk = innerWidth >= 900, de = document.documentElement;   // S-NAV2 step D: the wide contour layout from 900 px since theme 6.22 (1100 before)
  const vis = e => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 0;
  const hero = h.querySelector(':scope > header.hero.hhome');
  if (!hero) { bad.push('no hero (header.hero.hhome)'); return out; }
  const resolves = t => !!document.getElementById(t) || [...document.querySelectorAll('.panel[data-anchors]')].some(p => (' ' + p.getAttribute('data-anchors') + ' ').includes(' ' + t + ' '));
  for (const [sel, what] of [['.hbtn.cont, .hbtn.start, [data-long]', 'a Continue button'], ['figure.viz', 'the map (a figure)'], ['.resume, .rmeter', 'the resume card'],
                             ['.tjump', 'the track tiles'], ['.totals, .htot, .htop', 'live totals'], ['.meter', 'a progress meter'], ['.cgo', 'a card button'],
                             ['.shelf, .spine, .shelf-lit', 'the shelf (P91)'], ['.eyebrow', 'an eyebrow line']])
    if (h.querySelector(sel)) bad.push(`the home still has ${what} (${sel})`);
  out.hero = [...hero.children].map(e => e.tagName.toLowerCase() + '.' + [...e.classList].join('.')).join(' ');
  if (out.hero !== 'div.topo div.hcopy') bad.push(`the hero holds ${out.hero}, expected the contour layer and the copy`);
  const copy = hero.querySelector(':scope > .hcopy');
  out.copy = copy ? [...copy.children].map(e => e.tagName.toLowerCase() + '.' + [...e.classList].join('.')).join(' ') : '';
  if (out.copy !== 'h1. p.harea p.harea-all p.lede a.hnew') bad.push(`the hero's copy runs ${out.copy}, expected the headline, the area line, the static line, the lede and the link`);
  const h1 = copy && copy.querySelector(':scope > h1'); if (!h1 || h1.textContent !== __SITE__) bad.push('the headline is not the site name ' + __SITE__);
  // the area line: the four names, in order, each in its tone, hidden from a screen reader; the static line for one
  const al = copy && copy.querySelector('.harea'), st = copy && copy.querySelector('.harea-all');
  const probe = document.createElement('span'); hero.appendChild(probe);
  const tone = v => { probe.style.color = v; return getComputedStyle(probe).color; };
  out.words = al ? [...al.querySelectorAll('.harea-w')].map(w => [w.textContent, getComputedStyle(w).color]) : [];
  out.tones = tones.map(tone); probe.remove();
  if (!al || al.getAttribute('aria-hidden') !== 'true') bad.push('the cycling area line is not hidden from a screen reader');
  if (al && [...al.querySelectorAll('a, button, [tabindex]')].length) bad.push('the area line holds a link or a focus stop');
  out.static = st ? (() => { const c = st.cloneNode(true); c.querySelectorAll('.hsr').forEach(x => x.remove()); return c.textContent; })() : null;   // as seen; the screen reader's commas left out
  out.staticSr = st ? [...st.querySelectorAll('.harea-dot')].map(d => [d.querySelector('[aria-hidden="true"]') ? 1 : 0, d.querySelector('.hsr') ? d.querySelector('.hsr').textContent : null]) : [];
  out.staticTones = st ? [...st.children].filter(e => !e.classList.contains('harea-dot')).map(e => getComputedStyle(e).color) : [];
  out.staticAria = st ? st.getAttribute('aria-hidden') : 'missing';
  out.lineShown = vis(al); out.staticShown = !!st && st.getBoundingClientRect().width > 2 && getComputedStyle(st).clipPath === 'none';
  const lede = copy && copy.querySelector('.lede'); out.lede = lede ? lede.textContent : null;
  // the quiet link: names the newest unit and its day, to #new, at least 44 px, outlined, not filled
  const ln = copy && copy.querySelector('a.hnew');
  if (ln) { const cs = getComputedStyle(ln), r = ln.getBoundingClientRect();
    const vt = e => { const c = e.cloneNode(true); c.querySelectorAll('.hsr').forEach(x => x.remove()); return c.textContent; };   // as seen
    out.linkSr = [...ln.querySelectorAll(':scope > span > [aria-hidden="true"]')].length === 2 && [...ln.querySelectorAll('.hsr')].length === 2;
    out.link = [vt(ln.querySelector('span')), ln.getAttribute('href'), ln.getAttribute('data-target'), Math.round(r.height), cs.backgroundColor, cs.borderTopStyle, parseFloat(cs.borderTopWidth)];
    if (r.height < 43.5) bad.push(`the What's new link is ${r.height.toFixed(0)} px tall, under 44`);
    if (cs.backgroundColor !== 'rgba(0, 0, 0, 0)') bad.push(`the What's new link is filled (${cs.backgroundColor}), not outlined`);
    if (cs.borderTopStyle === 'none' || !(parseFloat(cs.borderTopWidth) > 0)) bad.push('the What\'s new link has no outline');
    if (!out.linkSr) bad.push('the What\'s new link\'s dots are not aria-hidden with a comma for a screen reader');
    if (ln.getAttribute('href') !== '#new' || ln.getAttribute('data-target') !== 'new') bad.push('the What\'s new link does not open #new'); }
  else bad.push('no quiet link to What\'s new');
  // the contour layer: aria-hidden, no text, one layout shown (tall below 900 px, wide from it; 1100 before 6.22), one rise per area
  const topo = hero.querySelector(':scope > .topo');
  if (topo) {
    out.topoBytes = new Blob([(e => { if (!e.classList.contains('off')) return e.outerHTML; const c = e.cloneNode(true); c.classList.remove('off'); return c.outerHTML; })(topo)]).size;   // S-NAV1 step G: the drawing as built, without shell.js's runtime .off
    if (topo.getAttribute('aria-hidden') !== 'true') bad.push('the contour layer is not aria-hidden');
    if (topo.querySelector('text, title, desc') || topo.textContent.trim()) bad.push('the contour layer holds text');
    const shown = [...topo.querySelectorAll('svg.topo-l')].filter(vis);
    out.layout = shown.map(s => s.getAttribute('data-layout'));
    if (out.layout.join() !== (desk ? 'wide' : 'tall')) bad.push(`the contour layout shown is ${out.layout}, expected ${desk ? 'wide' : 'tall'}`);
    out.layouts = [...topo.querySelectorAll('svg.topo-l')].map(s => [s.getAttribute('data-layout'), [...s.querySelectorAll('g.ct-rise, g.ct-plan')].map(g => [g.getAttribute('data-label'), g.classList.contains('ct-plan') ? null : +g.getAttribute('data-words'), +g.getAttribute('data-rings'), getComputedStyle(g.querySelector('path, circle')).stroke, [...g.querySelectorAll('path')].map(e => e.getAttribute('d')).join('').split('z').length - 1])]);
    const tr = topo.getBoundingClientRect(), m = document.querySelector('main').getBoundingClientRect(), cr = copy.getBoundingClientRect();
    out.topoBox = [Math.round(tr.left), Math.round(tr.right), Math.round(cr.left), Math.round(cr.right), Math.round(m.left), Math.round(m.right)];
    const side = innerWidth >= 1100 && innerHeight < 860 ? 240 : 0;   // S-NAV2 step C: the 240 px sidebar of the tablet landscape layout from 1100 px (900 to 1099 px keep the drawer); a desktop home (860 px tall or more) has none
    if (Math.abs(tr.left - side) > 1 || Math.abs(tr.right - de.clientWidth) > 1) bad.push(`the contour layer spans ${tr.left.toFixed(0)}..${tr.right.toFixed(0)}, not the full width beside the sidebar (${side}..${de.clientWidth})`);
    if (cr.left < m.left + 15 || cr.right > m.right - 15) bad.push(`the hero's text runs ${cr.left.toFixed(0)}..${cr.right.toFixed(0)}, outside the column ${m.left.toFixed(0)}..${m.right.toFixed(0)}`);
  } else bad.push('no contour layer');
  // the hero's height: on a phone 60 to 80% of the screen, the first area's heading starting inside the first screen
  const hr = hero.getBoundingClientRect(); out.heroH = [Math.round(hr.height), innerHeight, Math.round(100 * hr.height / innerHeight)];
  if (phone && (hr.height < .6 * innerHeight || hr.height > .8 * innerHeight)) bad.push(`the hero is ${out.heroH[2]}% of the screen, not 60 to 80%`);
  const kids = [...h.children], tracks = kids.filter(e => e.classList.contains('track'));
  const ag = h.querySelector(':scope > .cgrid.areas');   // S-NAV1 step B: with area pages, one tile per track (opt.areas)
  if (opt.areas && (!ag || tracks.length)) bad.push(`the home holds ${tracks.length} track sections and ${ag ? 'a' : 'no'} grid of area tiles; with area pages, one grid of area tiles and no track section`);
  if (!opt.areas && ag) bad.push('the home of an edition of one track holds a grid of area tiles');
  const th = opt.areas ? ag && ag.querySelector('.ctitle') : tracks.length && tracks[0].querySelector('.thead h2');
  out.first = th ? Math.round(th.getBoundingClientRect().top + scrollY) : null;
  if (phone && th && out.first + 10 > innerHeight) bad.push(`the first area's heading starts at ${out.first} px, not inside the first screen (${innerHeight} px)`);
  // nothing sideways, nothing on the hero past the screen
  out.scroll = [de.scrollWidth, de.clientWidth];
  if (de.scrollWidth > de.clientWidth) bad.push(`the page scrolls sideways (${de.scrollWidth} in ${de.clientWidth} px)`);
  copy && copy.querySelectorAll('*').forEach(e => { if (e.closest('.harea-all') && getComputedStyle(e.closest('.harea-all')).clipPath !== 'none') return;   // the static line, clipped for a screen reader
    const r = e.getBoundingClientRect(); if (r.width && (r.right > de.clientWidth + .5 || r.left < -.5)) bad.push(`${e.className || e.tagName} on the hero runs off the screen`); });
  // the order: hero, the area sections, the constants, the site pages, New since, its one link
  out.order = kids.map(e => e.tagName.toLowerCase() + '.' + [...e.classList].join('.')).join(' ');
  const want = ['header.hero.hhome', ...(opt.areas ? ['div.cgrid.areas'] : tracks.map(() => 'section.track')), 'details.howto.rules', ...(opt.site ? ['div.hlinks'] : []), 'section.recent', 'div.hlinks'].join(' ');
  if (out.order !== want) bad.push(`the home runs ${out.order}`);
  // the area headers: from 768 px the label, the name, the lede and the count; below it the name only
  out.heads = tracks.map(t => { const hd = t.querySelector('.thead'); return [t.id, vis(hd.querySelector('.cname')), vis(hd.querySelector('h2')), vis(hd.querySelector('p')), vis(hd.querySelector('.tmeta'))]; });
  out.heads.forEach(([id, c, n, p, m]) => { const ok = phone ? (n && !c && !p && !m) : (n && c && p && m);
    if (!ok) bad.push(`${id}: its header shows label ${c}, name ${n}, lede ${p}, count ${m}; ${phone ? 'below 768 px the name only' : 'from 768 px all four'}`); });
  const site = kids[kids.length - 3], rec = h.querySelector(':scope > .recent'), last = kids[kids.length - 1];
  out.site = site ? [...site.querySelectorAll('a')].map(a => a.getAttribute('href')) : [];
  if (!rec) bad.push('no New since');
  else {
    out.rows = [...rec.querySelectorAll('.hrow')].map(r => [r.getAttribute('data-kind'), r.getAttribute('data-target')]);
    out.since = rec.querySelector('h2').textContent;
    [...rec.querySelectorAll('.hrow')].forEach(r => { if (!r.querySelector('.t small') || !r.querySelector('.pill') || !r.querySelector('.n')) bad.push('a New since row without its date, its course and model line or its pill');
      if (!resolves(r.getAttribute('data-target'))) bad.push(`a New since row links to #${r.getAttribute('data-target')}, no page`); });
    const ln2 = last && last.querySelectorAll('a');
    if (!ln2 || ln2.length !== 1 || ln2[0].getAttribute('href') !== '#new') bad.push('New since is not followed, last on the page, by one link, to What\'s new');
  }
  h.querySelectorAll('.hbtn b, .hbtn span').forEach(el => { if (el.getBoundingClientRect().width > 0 && el.scrollWidth > el.clientWidth + 1) bad.push(`a button's text is cut short: "${el.textContent.trim().slice(0, 40)}"`); });
  // the tiles: every one the same fields, its own contour patch, the whole tile the link
  const cards = [...h.querySelectorAll(opt.areas ? ':scope > .cgrid.areas > a.course.live' : '.track .cgrid > a.course.live')];
  out.cards = cards.map(c => { const p = c.querySelector(':scope > .topo.topo-patch'), s = p && p.querySelector('svg');
    return {home: c.getAttribute('data-target'), href: c.getAttribute('href'),
            rises: p ? [...p.querySelectorAll('g.ct-rise')].map(g => [g.getAttribute('data-label'), +g.getAttribute('data-words')]) : null,
            rings: p ? [...p.querySelectorAll('g.ct-rise')].map(g => [+g.getAttribute('data-words'), +g.getAttribute('data-rings')]) : null,
            plan: p ? [...p.querySelectorAll('g.ct-plan')].map(g => g.getAttribute('data-label')) : null,
            aria: p && p.getAttribute('aria-hidden'), stroke: p && p.querySelector('path') ? getComputedStyle(p.querySelector('path')).stroke : null,
            tone: getComputedStyle(c).getPropertyValue('--c').trim(), pw: p ? Math.round(p.getBoundingClientRect().width) : 0, cw: Math.round(c.querySelector('.ctitle').parentElement.clientWidth),
            ph: p ? Math.round(p.getBoundingClientRect().height) : 0, sw: s ? Math.round(s.getBoundingClientRect().width) : 0}; });
  cards.forEach(c => {
    const name = c.querySelector('.ctitle').textContent;
    const kidc = [...c.children].map(e => e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + [...e.classList].filter(x => x !== 'off').join(' ') : '')).join(' ');   // S-NAV1 step G: not the runtime .off
    if (kidc !== 'div.ctop span.ctitle p div.cstats div.topo topo-patch') bad.push(`${name}: the tile holds ${kidc}, expected the chip row, the title, the tile line, the stats and the patch`);
    const n = c.querySelectorAll('.cstats > span').length; if (n !== 3) bad.push(`${name}: ${n} stats, expected 3`);
    const ctop = c.querySelector('.ctop'); if (!ctop || !ctop.querySelector('.cname') || !ctop.querySelector('.pill')) bad.push(`${name}: no chip and status pill`);
    const pp = c.querySelector(':scope > p'), lh = parseFloat(getComputedStyle(pp).lineHeight);
    if (!opt.areas && pp.scrollHeight > pp.clientHeight + 1) bad.push(`${name}: the tile line is clipped (${pp.scrollHeight} px of ${pp.clientHeight})`);   // S-NAV1 step B: an area tile's line is the track's lede, held to two lines by the tile's clamp as every closed tile's line; the area page shows it whole
    if (Math.round(pp.clientHeight / lh) > 2) bad.push(`${name}: the tile line runs to ${Math.round(pp.clientHeight / lh)} lines`);
    if (c.scrollWidth > c.clientWidth + 1) bad.push(`${name}: the tile scrolls sideways`);
    if (c.querySelectorAll('a').length) bad.push(`${name}: a link inside the tile (the whole tile is the link)`);
    const p = c.querySelector('.topo-patch');
    if (p) { const r = p.getBoundingClientRect(), cr = c.getBoundingClientRect();
      if (Math.abs(r.width / r.height - 4) > .05) bad.push(`${name}: the patch is ${r.width.toFixed(0)} x ${r.height.toFixed(0)}, not 4:1`);
      if (r.left < cr.left || r.right > cr.right + .5) bad.push(`${name}: the patch runs out of its tile`); }
  });
  if (new Set(cards.map(c => c.className)).size > 1) bad.push('the course tiles are not one style');
  (opt.areas ? (ag ? [{id: 'the area tiles', g: ag}] : []) : tracks.map(t => ({id: t.id, g: t.querySelector('.cgrid'), t}))).forEach(({id: tid, g, t}) => {
    const cs = [...g.querySelectorAll(':scope > a.course')];
    const cols = (t => { if (t.startsWith('repeat(')) return +t.slice(7, t.indexOf(',')); let d = 0, n = 1; for (const ch of t.trim()) { if (ch === '(') d++; else if (ch === ')') d--; else if (ch === ' ' && !d) n++; } return n; })(getComputedStyle(g).gridTemplateColumns);
    if (phone && cols !== 1) bad.push(`${tid}: ${cols} columns below 768 px`);
    const bs = getComputedStyle(document.body), want = document.body.clientWidth - parseFloat(bs.paddingLeft) - parseFloat(bs.paddingRight) >= 960 ? 3 : 2;   // S-NAV2 step C: three across once the width beside the sidebar reaches 960 px (theme.css section 6; step D: the body's content box, the container the query reads, not its border box)
    if (!phone && cols !== want) bad.push(`${tid}: ${cols} column(s) from 768 px, expected ${want}`);
    if (!phone && cs.length === 1) {
      const gw = g.getBoundingClientRect().width, cw = cs[0].getBoundingClientRect().width, gap = parseFloat(getComputedStyle(g).columnGap) || 0;
      if (Math.abs(cw - (gw - gap) / 2) > 2) bad.push(`${tid}: its only tile is ${cw.toFixed(0)} px of a ${gw.toFixed(0)} px grid, expected half`);
    }
    const tk = t && opt.tracks[t.id.slice(6)];   // P-DEC12: a track with its own copy (catalog.toml `extra`) or planned courses keeps them
    if (tk && tk.extra && !t.querySelector('details.howto.rules:not(.planned)')) bad.push(`${t.id}: lost its own copy (${tk.extra})`);
    if (tk && tk.plan && opt.planned && !t.querySelector(`details.planned#${tk.plan}`)) bad.push(`${t.id}: lost its folded planned list #${tk.plan}`);
  });
  // what runs: with reduced motion nothing on the home; with motion allowed only transform and opacity, none on a tile
  out.anims = document.getAnimations().filter(a => a.animationName && a.effect && a.effect.target && h.contains(a.effect.target)).map(a => {   // P93: animations; the transitions of a hover or the theme switch are not
    const t = a.effect.target, props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)).filter(k => !['offset', 'computedOffset', 'easing', 'composite'].includes(k)))];
    return [t.className && typeof t.className === 'string' ? t.className : (t.getAttribute('class') || t.tagName), props, a.playState, !!t.closest('.course'), a.animationName]; });
  return out;
}'''
HOME_JS = HOME_JS.replace('__SITE__', SITE_JSON)   # S-DEC3: the brand's site name, as a JS string
# S-NAV1 step D: the lines (paths) of the contour drawings shown in an element, a hero's shown layout and every tile's
# patch (a reading page's separators and relief are check_seps' and check_reliefs')
SWELL_LINES_JS = r"""(sel) => [...document.querySelectorAll(sel + ' .topo:not(.topo-sep):not(.relief) > svg.topo-l')].filter(s => getComputedStyle(s).display !== 'none').reduce((n, s) => n + s.querySelectorAll('path').length, 0)"""
MON3 = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

# P92: the hero's texts against the pixels actually under them (the contour lines, the page), in the theme in use: each
# text's box and colour are read, every text of the copy is made transparent, the hero is shot, and each text's colour
# is measured against every pixel in its box (4.5:1, 3:1 for large text); the texts are put back.
# S-NAV1 step G (checker finding 2; a proposal for Pedro to veto): the home hero's layer at most 24,148 B (20 KB, 20,480,
# before), 1 KB over build.py's HERO_BUDGET (23,124), raised by the bytes step D's swell attributes (a path and a --d
# per line) took, so the hero keeps its levels (academy: 24,500 words a level, History 20). A course home's, an area's
# and What's new's layers keep 20 KB (check_topo).
HOME_TOPO_MAX = 24148
HERO_TEXTS_JS = r'''() => { const out = [], copy = document.querySelector('#home .hcopy');
  copy.querySelectorAll('h1, .harea-w, .harea-all > span, .lede, .hnew > span').forEach(e => { const cs = getComputedStyle(e), r = e.getBoundingClientRect();
    if (!r.width || cs.display === 'none' || (e.closest('.harea-all') && getComputedStyle(e.closest('.harea-all')).clipPath !== 'none')) return;   // the static line read by a screen reader only
    const size = parseFloat(cs.fontSize), large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight) >= 700);
    out.push({what: (e.className || e.tagName.toLowerCase()) + ' "' + e.textContent.trim().slice(0, 18) + '"', color: cs.color, large, x: r.left, y: r.top, w: r.width, h: r.height}); });
  return out; }'''
def hero_contrast(pg, label, fails, motion=False):
    """P92: with motion allowed, every moment that matters; P93: at the five poses of the slow move (POSES; since S-NAV1
    step D the swell: at rest, its top, its quarters and its middle) and, at each, each area word in turn (its animation set to the middle of its showing),
    every animation paused there."""
    if not motion:
        return _hero_contrast(pg, label, fails)
    names = pg.evaluate("[...document.querySelectorAll('#home .harea-w')].map(w => w.textContent)")
    for p in POSES:
        for k, nm in enumerate(names):
            pose(pg, p, k * 3000 + 1500)
            _hero_contrast(pg, f'{label} (pose {p:g} of the sweep, {nm} shown)', fails, only=k)
    pg.evaluate("() => document.getAnimations().forEach(a => a.play())")

def _hero_contrast(pg, label, fails, only=None):
    from PIL import Image
    import io
    pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(60)
    items = pg.evaluate(HERO_TEXTS_JS)
    if only is not None:   # the cycling words: only the one shown at this moment
        ws = [i for i in items if i['what'].startswith('harea-w')]
        items = [i for i in items if not i['what'].startswith('harea-w')] + ws[only:only + 1]
    pg.evaluate("""() => { const s = document.createElement('style'); s.id = 'p92hide'; s.textContent = '#home .hcopy, #home .hcopy * {color: transparent !important; border-color: transparent !important; transition: none !important}'; document.head.appendChild(s); }""")
    pg.wait_for_timeout(60)
    img = Image.open(io.BytesIO(pg.screenshot())).convert('RGB')
    pg.evaluate("document.getElementById('p92hide').remove()")
    k = img.width / pg.evaluate('innerWidth')
    def lum(c):
        f = lambda v: (v / 255) / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4
        return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])
    worst, each = [99, ''], []
    for it in items:
        fg = [float(v) for v in re.findall(r'[\d.]+', it['color'])[:3]]
        lf = lum(fg)
        box = img.crop((int(it['x'] * k), int(it['y'] * k), int((it['x'] + it['w']) * k), int((it['y'] + it['h']) * k)))
        lo = 99
        for c, _ in [(c, n) for n, c in box.getcolors(box.width * box.height or 1) or []]:
            lb = lum(c); r = (max(lf, lb) + .05) / (min(lf, lb) + .05)
            lo = min(lo, r)
        need = 3 if it['large'] else 4.5
        if lo < worst[0]: worst = [round(lo, 2), it['what']]
        each.append(f'{it["what"].split(chr(34))[1] if chr(34) in it["what"] else it["what"]} {lo:.2f}/{need:g}')
        if lo < need - .005: fails.append(f'home {label}: {it["what"]} reaches {lo:.2f}:1 over the contours under it (needs {need}:1)')
    print(f'home {label} ({pg.evaluate("innerWidth")} px): hero texts over the contours, {len(items)} measured pixel by pixel, lowest {worst[0]}:1 ({worst[1]}); each (lowest/needed): ' + '; '.join(each))

# S-NAV2 step A (Fix 1; Pedro, 22 Nov 2026, his phone: "Sports" and "History" drawn on top of each other under
# "Academy"): the area line's cycle, read from the running animations. The theme times it by --n on p.harea (n x 3 s a
# cycle, each word 100/n percent of it, by linear() easings whose stops are calc()ed from --n, theme 4h), so a new area
# needs no CSS edit. Sampled over two cycles, each animation paused at the time: at every sample at most one word is
# above opacity .5, and exactly one but where two cross at .5 (the middle of a cross-fade); two words are both drawn
# (opacity over .01) for at most the cross-fade, HAREA_CROSS (.36 s, 12% of a word's three seconds), plus a sample; three
# never; each word is shown (above .5) for its three seconds in each cycle, in its order, at rest (no transform) while
# fully shown; each word runs harea (opacity) and harea-y (transform) over n x 3 s. The real line (its --n the number
# of its words, the number of tracks), then a probe: a copy of the line beside it with 3, 4 and 8 words (HAREA_PROBES),
# its --n set to match, measured and removed (the catalog untouched).
HAREA_STEP, HAREA_WORD, HAREA_CROSS = 50, 3000, 360   # ms: the sampling step; a word's share of the cycle; the cross-fade
HAREA_PROBES = (3, 4, 8)
HAREA_JS = r"""([probe, step, word, cross]) => {
  const real = document.querySelector('#home .harea'), bad = [];
  if (!real) return {bad: ['no area line (p.harea)']};
  let al = real;
  if (probe) {   // a copy of the line beside it with probe words, the real words' tones reused in turn
    al = real.cloneNode(false); al.classList.add('harea-probe'); al.style.setProperty('--n', String(probe));
    const src = [...real.querySelectorAll('.harea-w')];
    for (let i = 0; i < probe; i++) { const w = src[i % src.length].cloneNode(false); w.textContent = 'Probe ' + (i + 1); w.style.setProperty('--k', String(i)); al.appendChild(w); }
    real.after(al);
  }
  const ws = [...al.querySelectorAll('.harea-w')], n = ws.length;
  getComputedStyle(ws[0]).opacity;   // the probe's animations made
  const nv = getComputedStyle(al).getPropertyValue('--n').trim();
  if (+nv !== n) bad.push(`--n on the line is ${nv || 'missing'}, the line has ${n} words`);
  const an = document.getAnimations().filter(a => a.animationName && a.effect && ws.includes(a.effect.target));
  ws.forEach((w, i) => { const mine = an.filter(a => a.effect.target === w), names = mine.map(a => a.animationName).sort().join();
    if (names !== 'harea,harea-y') bad.push(`word ${i + 1} runs ${names || 'nothing'}, expected harea and harea-y`);
    mine.forEach(a => { const d = a.effect.getTiming().duration; if (Math.abs(d - n * word) > 1) bad.push(`word ${i + 1}'s ${a.animationName} lasts ${d} ms, expected ${n} x ${word}`); }); });
  const all = document.getAnimations(), state = all.map(a => [a, a.playState, a.currentTime]);
  an.forEach(a => a.pause());
  const D = n * word, out = {n, samples: 0, zero: 0, multi: [], three: [], overlapMax: 0, shown: ws.map(() => 0), order: [], moved: []};
  let run = 0, last = -1;
  for (let t = 7; t < 2 * D; t += step) {   // 7 ms off the step's grid, so no sample lands on a cross-fade's exact middle
    an.forEach(a => { a.currentTime = t; });
    const op = ws.map(w => parseFloat(getComputedStyle(w).opacity)); out.samples++;
    const up = op.map((o, i) => o > .5 ? i : -1).filter(i => i >= 0), drawn = op.filter(o => o > .01).length;
    if (up.length > 1) out.multi.push([t, op.map(o => +o.toFixed(2))]);
    if (!up.length && Math.max(...op) < .45) out.zero++;   // none shown, away from the middle of a cross-fade
    if (drawn > 2) out.three.push([t, op.map(o => +o.toFixed(2))]);
    run = drawn > 1 ? run + step : 0; out.overlapMax = Math.max(out.overlapMax, run);
    if (t >= D && up.length === 1) { out.shown[up[0]] += step; if (up[0] !== last) { out.order.push(up[0]); last = up[0]; } }
    op.forEach((o, i) => { if (o > .999) { const m = getComputedStyle(ws[i]).transform; if (m !== 'none' && !/^matrix\(1, 0, 0, 1, 0, 0\)$/.test(m)) out.moved.push([t, i, m]); } });
  }
  state.forEach(([a, ps, ct]) => { if (!an.includes(a)) return; a.currentTime = ct; if (ps === 'running') a.play(); });
  if (probe) al.remove();
  out.bad = bad; return out;
}"""
def check_harea(pg, label, fails):
    """S-NAV2 step A (Fix 1): the area line's cycle at this viewport, the real line and each probe (HAREA_JS); with
    motion allowed, on the home."""
    pg.evaluate("location.hash = 'home'"); ready(pg); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(60)
    rows = []
    for probe in (None,) + HAREA_PROBES:
        r = pg.evaluate(HAREA_JS, [probe, HAREA_STEP, HAREA_WORD, HAREA_CROSS])
        tag = f'home {label}: the area line' + (f' (probe of {probe} words)' if probe else f' ({r.get("n")} areas)')
        fails += [f'{tag}: {b}' for b in r['bad']]
        if 'samples' not in r: continue
        n = r['n']
        if r['multi']: fails.append(f'{tag}: two or more words above opacity .5 at {len(r["multi"])} sampled times, the first {r["multi"][:2]}')
        if r['zero']: fails.append(f'{tag}: no word shown at {r["zero"]} sampled times')
        if r['three']: fails.append(f'{tag}: three or more words drawn at once at {len(r["three"])} sampled times, the first {r["three"][:2]}')
        if r['overlapMax'] > HAREA_CROSS + HAREA_STEP: fails.append(f'{tag}: two words drawn together for {r["overlapMax"]} ms, over the {HAREA_CROSS} ms cross-fade')
        if any(abs(x - HAREA_WORD) > 2 * HAREA_STEP for x in r['shown']): fails.append(f'{tag}: the words are shown {r["shown"]} ms in a cycle, expected {HAREA_WORD} each')
        want = [(k + (r['order'][0] if r['order'] else 0)) % n for k in range(len(r['order']))]
        if r['order'] != want or len(r['order']) < n: fails.append(f'{tag}: the words show in the order {r["order"]}, expected each in turn')
        if r['moved']: fails.append(f'{tag}: a fully shown word is not at rest at {len(r["moved"])} sampled times, the first {r["moved"][:2]}')
        rows.append(f'{n} words: {r["samples"]} samples, shown {sorted(set(r["shown"]))} ms each, overlap at most {r["overlapMax"]} ms')
    print(f'home {label}: the area line cycles one word at a time (step {HAREA_STEP} ms, cross-fade {HAREA_CROSS} ms): ' + '; '.join(rows))

def check_home(pg, label, fails, expect, motion=False):
    """P92: the home's layout at one width (HOME_JS): the hero (the headline, the area line and its static line, the
    lede, the quiet link, the contour layer, its rises against the sources), its height, the area headers, the tiles and
    their patches against the sources, the order, New since as What's new's first six rows; and what animates."""
    pg.evaluate("location.hash = 'home'"); ready(pg); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(160)
    # a theme switched by the test fades the tiles' colours (section 7's .15 s transitions): read the page once they are done
    pg.wait_for_function("() => !document.getAnimations().some(a => typeof CSSTransition !== 'undefined' && a instanceof CSSTransition && a.playState === 'running')", timeout=5000)
    r = pg.evaluate(HOME_JS, [[a['color'] for a in expect['areas']], {'planned': 'planned' not in OMIT, 'site': any(k not in OMIT for k in ('backlog', 'coming', 'figures', 'changelog')), 'tracks': {t['id']: {'extra': t.get('extra'), 'plan': t.get('planned_anchor', 'planned-' + t['id']) if t.get('planned') else None} for t in THEMES}, 'areas': MULTI}])
    fails += [f'home {label}: {b}' for b in r['bad']]
    names = [a['name'] for a in expect['areas']]
    if [w for w, _ in r.get('words', [])] != names: fails.append(f'home {label}: the area line reads {[w for w, _ in r.get("words", [])]}, THEMES gives {names}')
    if [c for _, c in r.get('words', [])] != r.get('tones'): fails.append(f'home {label}: the area words are coloured {[c for _, c in r.get("words", [])]}, their tones are {r.get("tones")}')
    if r.get('static') != ' · '.join(names).replace(' · ', ' · '): fails.append(f'home {label}: the static line reads {r.get("static")!r}')
    if r.get('staticTones') != r.get('tones'): fails.append(f'home {label}: the static line\'s words are coloured {r.get("staticTones")}, not their tones')
    if r.get('staticSr') != [[1, ',']] * (len(names) - 1): fails.append(f'home {label}: the static line\'s dots are not aria-hidden with a comma for a screen reader: {r.get("staticSr")}')
    if r.get('staticAria') is not None: fails.append(f'home {label}: the static line is hidden from a screen reader ({r.get("staticAria")})')
    if motion and (not r.get('lineShown') or r.get('staticShown')): fails.append(f'home {label}: with motion allowed the cycling line shows {r.get("lineShown")} and the static line {r.get("staticShown")}, expected the cycling line only')
    if not motion and (r.get('lineShown') or not r.get('staticShown')): fails.append(f'home {label}: under reduced motion the cycling line shows {r.get("lineShown")} and the static line {r.get("staticShown")}, expected the static line only')
    if r.get('lede') != brand(EDITION)['lede']: fails.append(f'home {label}: the lede reads {r.get("lede")!r}')
    nw = expect['newest']
    want_link = f"What's new · {nw['code']} · {int(nw['date'][8:])} {MON3[int(nw['date'][5:7]) - 1]}" if nw else None
    if r.get('link') and r['link'][0] != want_link: fails.append(f'home {label}: the What\'s new link reads {r["link"][0]!r}, expected {want_link!r}')
    if (r.get('topoBytes') or 0) > HOME_TOPO_MAX: fails.append(f'home {label}: the hero\'s contour SVG is {r["topoBytes"]} bytes, over {HOME_TOPO_MAX:,}')
    for name, rs in r.get('layouts', []):
        got = [(l, w) for l, w, _, _, _ in rs]
        want = [(a['name'], a['words'] or None) for a in expect['areas']]
        if got != want: fails.append(f'home {label}: the {name} contours give the rises {got}, the sources give {want}')
        rings = [k for _, w, k, _, _ in rs if w]
        byw = [k for _, k in sorted((w, k) for _, w, k, _, _ in rs if w)]
        for l, w, k, _, z in rs:   # P92 check: every rise reads as a rise, its own top rings closed, not only a stretch of another's
            if w and z < min(2, k): fails.append(f'home {label}: the {name} rise {l} closes {z} ring(s) of its own, under {min(2, k)}')
        if byw != sorted(byw): fails.append(f'home {label}: the {name} rises stand {rings} levels high, not in the order of their words')
        if [s for _, _, _, s, _ in rs] != r.get('tones'): fails.append(f'home {label}: the {name} rises are drawn in {[x[3] for x in rs]}, not their areas\' tones')
    got = {c['home']: c for c in r.get('cards', [])}
    # S-NAV1 step B: with area pages the home's tiles are the areas, each its courses as rises (a live course by its
    # words, one coming soon or planned flat), each the link to its area page
    tiles_want = {a: dict(short=e['name'], units=e['rises']) for a, e in expect['area_pages'].items()} if MULTI else expect['courses']
    if list(got) != list(tiles_want): fails.append(f'home {label}: the tiles are {list(got)}, the sources give {list(tiles_want)}')
    for home, e in tiles_want.items():
        c = got.get(home)
        if not c: continue
        want_r = [(k, w) for k, w in e['units'] if w]
        if [tuple(x) for x in (c['rises'] or [])] != want_r: fails.append(f'home {label}: {e["short"]}\'s patch has the rises {c["rises"]}, the sources give its written units {want_r}')
        if (c['plan'] or []) != [k for k, w in e['units'] if not w]: fails.append(f'home {label}: {e["short"]}\'s patch marks {c["plan"]} planned, the sources {[k for k, w in e["units"] if not w]}')
        if c['aria'] != 'true': fails.append(f'home {label}: {e["short"]}\'s patch is not aria-hidden')
        byw = [k for _, k in sorted(c['rings'] or [])]
        if byw != sorted(byw): fails.append(f'home {label}: {e["short"]}\'s patch rises stand {[k for _, k in c["rings"]]} levels high, not in the order of their words')
        if c['href'] != '#' + home: fails.append(f'home {label}: {e["short"]}\'s tile links to {c["href"]}')
    want_rows = [[x['kind'], x['pid']] for x in expect['rows'][:6]]
    if r.get('rows') != want_rows: fails.append(f'home {label}: New since lists {r.get("rows")}, What\'s new leads with {want_rows}')
    old6 = expect['rows'][:6][-1] if expect['rows'] else None   # S-DEC4: the oldest of the (at most) six rows, as build.py's RECENT[-1]; an edition with fewer filings lists fewer
    if old6 and r.get('since') != f"New since {int(old6['date'][8:])} {MON3[int(old6['date'][5:7]) - 1]}":
        fails.append(f'home {label}: New since\'s heading reads {r.get("since")!r}, its oldest row is {old6["date"]}')
    want_site = [x for x, k in (('#backlog', 'backlog'), ('#coming', 'coming'), ('#viz-examples', 'figures'), ('#changelog', 'changelog')) if k not in OMIT]   # S-NEXT1: Coming next beside the Backlog
    if r.get('site') != want_site: fails.append(f'home {label}: the site links above New since are {r.get("site")}, expected {want_site}')
    an = r.get('anims', [])
    if motion:
        if [a for a in an if any(p not in ('transform', 'opacity') for p in a[1])]: fails.append(f'home {label}: an animation runs on more than transform and opacity: {[a for a in an if any(p not in ("transform", "opacity") for p in a[1])]}')
        # S-NAV1 step D: every line (path) of the shown contour layout and of every tile's patch swells (topo-swell), and
        # nothing else of theirs moves; besides them only the area words
        sw, other = [a for a in an if a[4] == SWELL], [a for a in an if a[4] != SWELL]
        nlines = pg.evaluate(SWELL_LINES_JS, '#home')   # a patch in the closed Planned list is not drawn, but its lines' swell runs
        # S-NAV2 step A: two animations a word, harea (opacity) and harea-y (transform)
        if sorted({a[0].split()[0] for a in other}) != ['harea-w'] or sorted(a[4] for a in other) != sorted(['harea', 'harea-y'] * len(names)) or len(sw) != nlines or any(a[0] != 'path' for a in sw):
            fails.append(f'home {label}: with motion allowed the animations are {len(other)} others ({sorted({(a[0], a[4]) for a in other})[:4]}) and {len(sw)} swells on {sorted({a[0] for a in sw})}, expected harea and harea-y on each of the {len(names)} area words and one swell on each of the {nlines} lines of the shown contour layout and every tile\'s patch (S-NAV1 step D)')
    elif an: fails.append(f'home {label}: under reduced motion {len(an)} animations run: {an[:3]}')
    print(f'home {label}: hero {r.get("heroH")} (px, screen, %), copy {r.get("copy")!r}; area line {[w for w, _ in r.get("words", [])]}, shown {r.get("lineShown")}, static shown {r.get("staticShown")}; '
          f'link {r.get("link") and r["link"][:4]}; contours {r.get("topoBytes")} B, layout {r.get("layout")}, rises {[(l, k, z) for _, rs in r.get("layouts", [])[:1] for l, _, k, _, z in rs]}; '
          f'tiles {[(c["home"], len(c["rises"] or []), len(c["plan"] or [])) for c in r.get("cards", [])]}; heads {[x[1:] for x in r.get("heads", [])][:1]}; '
          f'first area at {r.get("first")} px; New since {len(r.get("rows") or [])} rows; animations {len(an)}; page {r.get("scroll")}')
    hero_contrast(pg, label, fails, motion)
    return r

# P93 (4 Nov 2026): a page's topography at the pose it is in: its hero's layer (header.hero > .topo) and every visible
# tile patch. For each: bytes, aria-hidden, no text, the layouts shown, each layout's rises (label, words or null for a
# planned one, levels, stroke, own closed rings) and, on the shown layout, (a) whether the frame is covered: each corner of
# the frame mapped back through the layout's transform (its computed matrix about its origin) into the layout's own box;
# (b) for a hero, which rises' own rings (data-box, through the SVG's screen matrix) leave the frame or reach into its
# fade (its last 10%); (c) for a patch, whether every line stays inside its frame. And every animation on the page with
# its properties and its directed progress.
TOPO_JS = r"""(pid) => {
  const P = document.getElementById(pid), out = {pid, patches: []};
  if (!P) return out;
  const vis = e => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 0;
  const covered = (svg, frame) => {
    const cs = getComputedStyle(svg), fr = frame.getBoundingClientRect();
    const lx = parseFloat(cs.left), ly = parseFloat(cs.top), lw = parseFloat(cs.width), lh = parseFloat(cs.height);
    const o = cs.transformOrigin.split(' ').map(parseFloat);
    const M = cs.transform === 'none' ? new DOMMatrix() : new DOMMatrix(cs.transform), I = M.inverse();
    const bad = [];
    for (const [qx, qy] of [[0, 0], [fr.width, 0], [0, fr.height], [fr.width, fr.height]]) {
      const v = I.transformPoint(new DOMPoint(qx - lx - o[0], qy - ly - o[1]));
      const x = v.x + o[0], y = v.y + o[1];
      if (x < -0.5 || y < -0.5 || x > lw + 0.5 || y > lh + 0.5) bad.push([Math.round(qx), Math.round(qy), Math.round(x), Math.round(y)]);
    }
    return {bad, size: [Math.round(lw), Math.round(lh), Math.round(fr.width), Math.round(fr.height)], m: cs.transform};
  };
  const rises = svg => [...svg.querySelectorAll('g.ct-rise, g.ct-plan')].map(g => { const pa = g.querySelector('path, circle');
    return [g.getAttribute('data-label'), g.classList.contains('ct-plan') ? null : +g.getAttribute('data-words'), g.classList.contains('ct-plan') ? null : +g.getAttribute('data-rings'),
            getComputedStyle(pa).stroke, g.classList.contains('ct-plan') ? 0 : ([...g.querySelectorAll('path')].map(e => e.getAttribute('d')).join('').split('z').length - 1)]; });
  const one = (t, hero) => {
    const r = {bytes: new Blob([(e => { if (!e.classList.contains('off')) return e.outerHTML; const c = e.cloneNode(true); c.classList.remove('off'); return c.outerHTML; })(t)]).size, aria: t.getAttribute('aria-hidden'), text: !!(t.querySelector('text, title, desc') || t.textContent.trim()),
               shown: [...t.querySelectorAll(':scope > svg.topo-l')].filter(vis).map(x => x.getAttribute('data-layout')),
               layouts: [...t.querySelectorAll(':scope > svg.topo-l')].map(x => [x.getAttribute('data-layout'), rises(x)]), ph: getComputedStyle(t).getPropertyValue('--ph').trim()};
    const sv = [...t.querySelectorAll(':scope > svg.topo-l')].find(vis);
    if (sv) {
      r.cover = covered(sv, t);
      const fr = t.getBoundingClientRect(), m = sv.getScreenCTM();
      if (hero) {
        r.outside = [];
        sv.querySelectorAll('g.ct-rise[data-box]').forEach(g => { const b = g.getAttribute('data-box').split(' ').map(Number);   // S-NAV1 step D: data-box is the rings' box over every pose of the swell (viz.swell_box)
          for (const [x, y] of [[b[0], b[1]], [b[2], b[1]], [b[0], b[3]], [b[2], b[3]]]) { const q = new DOMPoint(x, y).matrixTransform(m);
            if (q.x < fr.left - .5 || q.x > fr.right + .5 || q.y < fr.top - .5 || q.y > fr.top + .9 * fr.height + .5) { r.outside.push(g.getAttribute('data-label')); break; } } });
        r.frame = [Math.round(fr.left), Math.round(fr.right), Math.round(fr.top + scrollY), Math.round(fr.height)];
      } else {
        let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        sv.querySelectorAll('path, circle').forEach(e => { const b = e.getBoundingClientRect(); if (!b.width && !b.height) return; x0 = Math.min(x0, b.left); y0 = Math.min(y0, b.top); x1 = Math.max(x1, b.right); y1 = Math.max(y1, b.bottom); });
        r.lines = [x0 - fr.left, y0 - fr.top, fr.right - x1, fr.bottom - y1].map(v => Math.round(v * 10) / 10);
        r.ratio = Math.round(fr.width / fr.height * 1000) / 1000;
      }
    }
    return r;
  };
  const hl = P.querySelector(':scope > header.hero > .topo');
  out.hero = hl ? one(hl, true) : null;
  out.anyTopo = P.querySelectorAll('.topo:not(.topo-sep):not(.relief)').length; out.allPatches = P.querySelectorAll('.topo.topo-patch:not(.topo-sep)').length;
  out.lines = [...P.querySelectorAll('.topo:not(.topo-sep):not(.relief) > svg.topo-l')].filter(s => getComputedStyle(s).display !== 'none').reduce((n, s) => n + s.querySelectorAll('path').length, 0);   // S-NAV1 step D   // P94: a reading page's section separators are checked by check_seps; P96: its relief by check_reliefs
  P.querySelectorAll('.topo.topo-patch:not(.topo-sep)').forEach(t => { if (vis(t)) out.patches.push(one(t, false)); });
  out.anims = document.getAnimations().filter(a => a.animationName && a.effect && a.effect.target && P.contains(a.effect.target) && !a.effect.target.closest('.topo-sep')).map(a => {   // animations, not the transitions of a hover or the theme switch
    const t = a.effect.target, props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)).filter(k => !['offset', 'computedOffset', 'easing', 'composite'].includes(k)))];
    return [(t.getAttribute('class') || t.tagName).split(' ')[0], props, a.playState, a.animationName || '', a.effect.getComputedTiming().progress, !!t.closest('.topo-patch')]; });
  return out;
}"""

# P93: every tile of a page (.course.live): its kind (a link, a disclosure, a ghost), its fields, its patch, its link or
# its rows, the grid it stands in, and anything cut
TILES_JS = r"""(pid) => {
  const P = document.getElementById(pid), out = {tiles: [], grids: [], bad: []};
  if (!P) return out;
  const vis = e => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 0;
  const phone = innerWidth < 768;
  P.querySelectorAll('.course.live').forEach(t => {
    if (!vis(t)) return;
    const disc = t.tagName === 'DETAILS', box = disc ? t.querySelector(':scope > summary') : t;
    const kids = [...box.children].map(e => { const k = [...e.classList].filter(x => x !== 'off');   // S-NAV1 step G: not the runtime .off
      return e.tagName.toLowerCase() + (k.length ? '.' + k.join('.') : ''); }).join(' ');
    const p = box.querySelector(':scope > p'), lh = p ? parseFloat(getComputedStyle(p).lineHeight) : 1;
    const patch = box.querySelector(':scope > .topo.topo-patch'), pr = patch && patch.getBoundingClientRect(), tr = t.getBoundingClientRect();
    const sv = patch && patch.querySelector('svg');
    const name = (box.querySelector('.ctitle') || {}).textContent || '?';
    const r = {name, kind: t.classList.contains('ghost') ? 'ghost' : disc ? 'disc' : t.tagName === 'A' ? 'link' : 'other', cls: [...t.classList].filter(c => !['ghost', 'pending'].includes(c)).join(' '),
      mods: [...t.classList].filter(c => ['ghost', 'pending'].includes(c)), spots: sv ? [...sv.querySelectorAll('g.ct-rise')].filter(g => g.querySelector('.ct-spot')).map(g => g.getAttribute('data-label')) : null,
      unseen: sv ? [...sv.querySelectorAll('g.ct-rise')].filter(g => +g.getAttribute('data-rings') === 0 && !g.querySelector('.ct-spot')).map(g => g.getAttribute('data-label')) : null,
      kids, chip: [...box.querySelectorAll('.ctop > .cname > .cpart')].map(x => x.textContent), pill: box.querySelector('.ctop > .pill') ? box.querySelector('.ctop > .pill').textContent : null,
      stats: [...box.querySelectorAll('.cstats > span')].map(x => [x.querySelector('b') ? x.querySelector('b').textContent : null, x.textContent.replace(x.querySelector('b') ? x.querySelector('b').textContent : '', '').trim()]),
      lines: p ? Math.round(p.getBoundingClientRect().height / lh) : 0, ids: t.getAttribute('data-mods'),   /* as painted (P93 check: a stretched line showed a third line under its clamp) */ clipped: p ? p.scrollHeight > p.clientHeight + 1 : false, open: disc ? t.open : null,
      href: t.getAttribute('href'), target: t.getAttribute('data-target'),
      rows: disc ? t.querySelectorAll(':scope > .hrows > .hrow').length : null,
      rises: sv ? [...sv.querySelectorAll('g.ct-rise')].map(g => [g.getAttribute('data-label'), +g.getAttribute('data-words')]) : null,
      plan: sv ? [...sv.querySelectorAll('g.ct-plan')].map(g => g.getAttribute('data-label')) : null,
      aria: patch && patch.getAttribute('aria-hidden'), stroke: sv && sv.querySelector('path, circle') ? getComputedStyle(sv.querySelector('path, circle')).stroke : null,
      tone: getComputedStyle(t).getPropertyValue('--c').trim(),
      pw: pr ? Math.round(pr.width) : 0, ph: pr ? Math.round(pr.height) : 0, pin: pr ? (pr.left >= tr.left - .5 && pr.right <= tr.right + .5) : false,
      sw: t.scrollWidth > t.clientWidth + 1, w: Math.round(tr.width)};
    box.querySelectorAll('.ctitle, .cname, .cstats > span').forEach(e => { if (e.getBoundingClientRect().right > tr.right + .5) out.bad.push(`${name}: ${e.className || e.tagName} runs past the tile's edge`); });
    if (t.querySelector('a') && !disc) out.bad.push(`${name}: a link inside a linked tile`);
    out.tiles.push(r);
  });
  P.querySelectorAll('.cgrid').forEach(g => { if (!vis(g)) return;
    const ts = [...g.children].filter(e => e.classList.contains('course')), gs = getComputedStyle(g), gw = g.getBoundingClientRect().width - parseFloat(gs.paddingLeft) - parseFloat(gs.paddingRight) - parseFloat(gs.borderLeftWidth) - parseFloat(gs.borderRightWidth), gap = parseFloat(getComputedStyle(g).columnGap) || 0;
    const gr = g.getBoundingClientRect();
    if (g.querySelector(':scope > details.course.live[open]')) ts.forEach(t => { if (t.tagName !== 'DETAILS' || t.open) return; const st = t.querySelector(':scope > summary > .cstats'); if (st && parseFloat(getComputedStyle(st).marginTop) > 1) out.bad.push(`${t.querySelector('.ctitle') ? t.querySelector('.ctitle').textContent.trim() : t.className}: closed beside an open tile, yet stretched (${Math.round(parseFloat(getComputedStyle(st).marginTop))} px of slack above its stats)`); });   // P93, after the publish
    ts.forEach(t => { const r = t.getBoundingClientRect(); if (r.left < gr.left - .5 || r.right > gr.right + .5) out.bad.push(`${t.querySelector('.ctitle') ? t.querySelector('.ctitle').textContent.trim() : t.className}: the tile runs ${Math.round(Math.max(gr.left - r.left, r.right - gr.right))} px past its grid`); });   // P93 check 3: a column widened past its grid by a part that would not wrap
    out.grids.push([(t => { if (t.startsWith('repeat(')) return +t.slice(7, t.indexOf(',')); let d = 0, n = 1; for (const ch of t.trim()) { if (ch === '(') d++; else if (ch === ')') d--; else if (ch === ' ' && !d) n++; } return n; })(getComputedStyle(g).gridTemplateColumns), ts.length, ts.length === 1 ? Math.round(ts[0].getBoundingClientRect().width) : null, Math.round((gw - gap) / 2)]); });
  const de = document.documentElement; out.scroll = [de.scrollWidth, de.clientWidth];
  return out;
}"""

SWELL = 'topo-swell'   # S-NAV1 step D: the one animation of a contour drawing's lines (topo-turn and topo-breathe are gone)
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
POSE_JS = r"""([p, ta, bt]) => { """ + SWELL_AT_JS + r""" document.getAnimations().forEach(a => { if (!a.animationName) { a.finish(); return; }   // a transition (a hover, the theme switch) is let run out: paused half-way it would outrank every rule
  if (a.animationName === 'topo-swell') swellAt(a, p, bt);
  else { a.pause(); if (ta !== null) a.currentTime = ta; } }); }"""
def pose(pg, p, ta=None):
    """Every contour drawing on the page paused at the point p (0 to 1) of its swell, its own phase taken into account;
    the area words (the home) at ta ms of their cycle."""
    pg.evaluate(POSE_JS, [p, ta, BTIME]); pg.wait_for_timeout(80)

# the texts of a hero over a topography (a course home's, What's new's), as the eye reads them: every element of the
# hero with a text of its own, its colour, the opacity it is drawn at and whether it is large text
HERO_ALL_JS = r"""(pid) => { const h = document.querySelector('#' + pid + ' > header.hero'), out = [];
  h.querySelectorAll('*').forEach(e => { if (e.closest('.topo')) return;
    if (![...e.childNodes].some(t => t.nodeType === 3 && t.textContent.trim())) return;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect(); if (!r.width || cs.display === 'none' || cs.visibility !== 'visible' || e.closest('[hidden]')) return;
    let op = 1; for (let x = e; x && x !== h; x = x.parentElement) op *= parseFloat(getComputedStyle(x).opacity);
    const size = parseFloat(cs.fontSize), large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight) >= 700);
    out.push({what: (e.getAttribute('class') || e.tagName.toLowerCase()) + ' "' + e.textContent.trim().slice(0, 18) + '"', color: cs.color, op, large,
              sep: !!e.closest('[aria-hidden="true"]'), x: r.left, y: r.top, w: r.width, h: r.height}); });
  return out; }"""

def _lum(c):
    f = lambda v: (v / 255) / 12.92 if v / 255 <= 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])

def texts_contrast(pg, pid, label, fails, tag=''):
    """P93: a hero's texts against the pixels under them, as on the home (P92): every text made transparent, the hero
    shot, each text's colour (at the opacity it is drawn with) measured against every pixel in its box: 4.5:1, 3:1 for
    large text. Returns the lowest ratio."""
    from PIL import Image
    import io
    pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(40)
    items = pg.evaluate(HERO_ALL_JS, pid)
    pg.evaluate("""(pid) => { const s = document.createElement('style'); s.id = 'p93hide'; s.textContent = '#' + pid + ' > header.hero *:not(.topo):not(.topo *) {color: transparent !important; text-decoration-color: transparent !important; transition: none !important}'; document.head.appendChild(s); }""", pid)
    pg.wait_for_timeout(50)
    hb = pg.evaluate(f"(() => {{ const r = document.querySelector('#{pid} > header.hero').getBoundingClientRect(); return Math.ceil(r.bottom + scrollY); }})()")
    img = Image.open(io.BytesIO(pg.screenshot(full_page=True, clip=dict(x=0, y=0, width=pg.evaluate('innerWidth'), height=hb)))).convert('RGB')   # the hero whole, past the screen's foot on a short phone
    pg.evaluate("document.getElementById('p93hide').remove()")
    k = img.width / pg.evaluate('innerWidth')
    worst, each = [99, ''], []
    for it in items:
        nums = [float(v) for v in re.findall(r'[\d.]+', it['color'])]
        fg = [v * 255 for v in nums[:3]] if it['color'].startswith('color(') else nums[:3]   # a color-mix() computes as color(srgb r g b), 0 to 1
        a = it['op'] * (nums[3] if len(nums) > 3 else 1)
        box = img.crop((int(it['x'] * k), int(it['y'] * k), int((it['x'] + it['w']) * k), int((it['y'] + it['h']) * k)))
        lo = 99
        for _, c in box.getcolors(box.width * box.height or 1) or []:
            col = [fg[i] * a + c[i] * (1 - a) for i in range(3)]
            l1, l2 = _lum(col), _lum(c)
            lo = min(lo, (max(l1, l2) + .05) / (min(l1, l2) + .05))
        need = 3 if it['large'] else 4.5
        if lo < worst[0]: worst = [round(lo, 2), it['what']]
        each.append(f'{it["what"][:28]} {lo:.2f}/{need:g}')
        if lo < need - .005:
            fails.append(f'{pid} {label}{tag}: {it["what"]} reaches {lo:.2f}:1 over the contours under it (needs {need}:1)')
    print(f'{pid} {label}{tag} ({pg.evaluate("innerWidth")} px): hero texts over the contours, {len(items)} measured pixel by pixel, lowest {worst[0]}:1 ({worst[1]})')
    return worst[0]

def _build_const(name):
    """S-DEC4: a constant of kit/build.py, read from its source (importing build.py would build the site)."""
    import ast
    for n in ast.parse((R / 'build.py').read_text(encoding='utf-8')).body:
        if isinstance(n, ast.Assign) and any(getattr(t, 'id', None) == name for t in n.targets): return ast.literal_eval(n.value)
    raise SystemExit(f'verify.py: no {name} in kit/build.py')
NEW_INTERVAL = _build_const('NEW_INTERVAL')   # words between two of What's new's contour levels
def new_interval(top):
    """P-DEC15: build.py new_interval, repeated (importing build.py would build the site): NEW_INTERVAL for an edition
    whose largest day reaches 10 levels at it, else a tenth of that day, rounded down, at least 1."""
    return NEW_INTERVAL if top >= 10 * NEW_INTERVAL else max(1, int(top) // 10)
_NEW_SAID = []

def check_topo(pg, pid, label, fails, expect, motion=False, phase=True):
    """P93: one page's topography against the sources: the hero's layer (a course home: one rise per unit of the course
    in its order, a written unit by its words, a planned one flat; What's new: one rise per day it lists, oldest first,
    its words that day's; the largest day standing 10 to 25 levels), aria-hidden, no text, at most 20 KB, one layout
    shown (tall below 900 px, wide from it; 1100 before theme 6.22), each written rise closing min(2, levels) rings of its own, in its tone,
    the frame covered at the pose it is in, each rise's own rings inside the frame and above the fade (at 390 px: inside
    the phone's view); every patch 4:1, its lines inside its frame; with motion allowed only transform or opacity
    animating, every drawing at its own point of the cycle; under reduced motion nothing running. Returns the layer's
    info."""
    r = pg.evaluate(TOPO_JS, pid)
    w = pg.evaluate('innerWidth')
    desk = w >= 900   # S-NAV2 step D: every hero's contours the wide layout from 900 px (theme 6.22; 1100 before)
    h = r.get('hero')
    want = None
    if pid == 'new':
        want = [(d, wd) for d, wd in expect['days']]
    elif pid in expect['courses']:
        want = [(k, wd) for k, wd in expect['courses'][pid]['units']]
    elif pid in expect.get('area_pages', {}) and any(wd for _, wd in expect['area_pages'][pid]['rises']):   # S-NAV1 step B: an area page, one rise per course of the track
        want = list(expect['area_pages'][pid]['rises'])
    if want is not None:
        if not h: fails.append(f'{pid} {label}: no topography behind the hero')
        else:
            if h['aria'] != 'true': fails.append(f'{pid} {label}: the hero\'s layer is not aria-hidden')
            if h['text']: fails.append(f'{pid} {label}: the hero\'s layer holds text')
            if h['bytes'] > 20 * 1024: fails.append(f'{pid} {label}: the hero\'s layer is {h["bytes"]} bytes, over 20 KB')
            if h['shown'] != (['wide'] if desk else ['tall']): fails.append(f'{pid} {label}: the layout shown is {h["shown"]}, expected {"wide" if desk else "tall"}')
            for name, rs in h['layouts']:
                got = [(l, wd) for l, wd, _, _, _ in rs]
                if got != want: fails.append(f'{pid} {label}: the {name} layout gives the rises {got[:4]}..., the sources {want[:4]}...')
                for l, wd, k, _, z in rs:
                    if wd and z < min(2, k): fails.append(f'{pid} {label}: the {name} rise {l} closes {z} ring(s) of its own, under {min(2, k)}')
                strokes = [st for _, _, _, st, _ in rs]
                want_t = expect['day_tones'] if pid == 'new' else None
                if pid != 'new' and len(set(strokes)) != 1: fails.append(f'{pid} {label}: the {name} rises are drawn in {set(strokes)}, not the course\'s one tone')
                if pid == 'new' and len(strokes) == len(want_t) and any(pg.evaluate(f"(() => {{ const e = document.createElement('i'); e.style.color = '{c}'; document.body.appendChild(e); const v = getComputedStyle(e).color; e.remove(); return v; }})()") != st for c, st in zip(want_t, strokes)):
                    fails.append(f'{pid} {label}: the days are drawn in {strokes}, not each in the tone of the course that filed the most words that day ({want_t})')
                if pid == 'new':
                    top = max(rs, key=lambda x: x[1] or 0)
                    iv = new_interval(top[1] or 0)
                    if (top[1] or 0) >= 10:   # P93's 10 to 25 levels; P-DEC15: every edition, at its own scale
                        if not 10 <= top[2] <= 25: fails.append(f'{pid} {label}: its largest day ({top[0]}) stands {top[2]} levels, not 10 to 25')
                    if (top[1] or 0) >= 10 * NEW_INTERVAL: iv = None   # P-HK2: the interval is derived from a byte budget (build.py new_fit), between NEW_INTERVAL and a tenth of the largest day
                    if iv is None:
                        if top[2] > int((top[1] or 0) // NEW_INTERVAL): fails.append(f'{pid} {label}: its largest day stands {top[2]} levels, more than NEW_INTERVAL allows')
                    elif top[2] != int((top[1] or 0) // iv): fails.append(f'{pid} {label}: its largest day ({top[0]}, {top[1]} words) stands {top[2]} levels, not {int((top[1] or 0) // iv)} (a level every {iv:,} words, build.py new_interval)')
                    if iv is not None and iv != NEW_INTERVAL and not _NEW_SAID:
                        _NEW_SAID.append(1)
                        print(f"What's new: edition {EDITION}'s largest day ({top[0]}, {top[1] or 0:,} words) is under {10 * NEW_INTERVAL:,} words, so it is drawn at its own scale, "
                              f"a level every {iv:,} words (build.py new_interval, not NEW_INTERVAL's {NEW_INTERVAL:,}), {int((top[1] or 0) // iv)} levels")
            c = h.get('cover') or {}
            if c.get('bad'): fails.append(f'{pid} {label}: the frame\'s corners {c["bad"]} fall outside the layout {c.get("size")}: an edge of the drawing shows')
            if h.get('outside') and w >= 390: fails.append(f'{pid} {label}: the rises {h["outside"]} have rings outside the frame or in its fade')
            elif h.get('outside') and not motion: print(f'{pid} {label}: below 390 px the rises {h["outside"]} reach past the narrower window (the row sets 390 px)')
    for k, pt in enumerate(r['patches']):
        if pt['aria'] != 'true' or pt['text']: fails.append(f'{pid} {label}: patch {k + 1} is not aria-hidden or holds text')
        if pt.get('lines') and min(pt['lines']) < -.5: fails.append(f'{pid} {label}: patch {k + 1}\'s lines leave its frame by {[-x for x in pt["lines"] if x < 0]} px')
        if pt.get('ratio') and abs(pt['ratio'] - 4) > .05: fails.append(f'{pid} {label}: patch {k + 1} is {pt["ratio"]}:1, not 4:1')
    an = r['anims']
    if motion:
        odd = [a for a in an if any(x not in ('transform', 'opacity') for x in a[1])]
        if odd: fails.append(f'{pid} {label}: an animation runs on more than transform and opacity: {odd[:3]}')
        nt = (1 if h else 0) + r['allPatches']
        sw = [a for a in an if a[3] == SWELL]   # S-NAV1 step D: one swell on each line of each drawing, nothing else moving there
        if len(sw) != r['lines'] or any(a[0] != 'path' for a in sw): fails.append(f'{pid} {label}: {len(sw)} lines swell, the page\'s {nt} contour drawings have {r["lines"]} lines')
        if [a for a in an if a[3] not in (SWELL, 'harea', 'harea-y')]: fails.append(f'{pid} {label}: other animations run: {[a for a in an if a[3] not in (SWELL, "harea", "harea-y")][:3]}')   # S-NAV2 step A: the area words' two
        # each drawing at its own point of the cycle: the phases build.py gives (--ph), at least 0.9 / n apart for the n
        # drawings of the page (P93 follow-up: at a 10 s sweep the measured progress also carried when each drawing was
        # first shown, a fifth of a second for the tiles in History's Planned list opened after the home, so the check
        # reads the phases themselves; the animations' running is checked above)
        phs = sorted(float(x['ph']) for x in ([h] if h else []) + r['patches'] if x.get('ph'))
        close = [(a, b) for a, b in zip(phs, phs[1:]) if b - a < .9 / max(nt, 1)]
        if phase and (close or len(phs) < len(r['patches']) + (1 if h else 0)): fails.append(f'{pid} {label}: drawings share or lack a phase ({close[:3]}; {len(phs)} phases)')
    elif an: fails.append(f'{pid} {label}: under reduced motion {len(an)} animations run: {an[:2]}')
    if want is None and pid != 'home' and pid not in AREA_IDS and r['anyTopo']: fails.append(f'{pid} {label}: a topography on a page that has none')
    return r

def check_tiles(pg, pid, label, fails, expect):
    """P93: every tile of a page the same fields and its own patch, against the sources: a history unit's tile (its
    modules as rises by their words, the modules written, in all and its hours) opens to its module rows; a markdown
    unit's (its sections by their words; sections, words, hours) links to its reading page, or its brief while it is not
    written; a planned course's ghost (the chip, the title, its scope, no stats, one dashed ring); one class set; a line
    of two lines at most while closed; one column below 768 px, two from it (three once the width beside the sidebar
    reaches 960 px), a lone tile half the width of the grid's content box (P-AC14: its padded box less padding and border); nothing past an edge, no sideways scroll."""
    r = pg.evaluate(TILES_JS, pid)
    w = pg.evaluate('innerWidth')
    fails += [f'{pid} {label}: {b}' for b in r['bad']]
    if r['scroll'][0] > r['scroll'][1]: fails.append(f'{pid} {label}: the page scrolls sideways {r["scroll"]}')
    ts = r['tiles']
    if len({t['cls'] for t in ts}) > 1: fails.append(f'{pid} {label}: the tiles are not one style: {sorted({t["cls"] for t in ts})}')
    for t in ts:
        nm = t['name']
        base = 'div.ctop span.ctitle p' + ('' if t['kind'] == 'ghost' else ' div.cstats') + ' div.topo.topo-patch' + (' svg.chev' if t['kind'] in ('disc', 'ghost') else '')
        if t['kids'] != base: fails.append(f'{pid} {label}: {nm}: the tile holds {t["kids"]}, expected {base}')
        if len(t['chip']) != 2: fails.append(f'{pid} {label}: {nm}: its chip has {len(t["chip"])} parts')
        if t['kind'] != 'ghost' and not t['pill']: fails.append(f'{pid} {label}: {nm}: no status pill')
        if t['kind'] != 'ghost' and len(t['stats']) != 3: fails.append(f'{pid} {label}: {nm}: {len(t["stats"])} stats, expected 3')
        if not t['open'] and t['lines'] > 2: fails.append(f'{pid} {label}: {nm}: its line runs to {t["lines"]} lines')
        if t['open'] and t['clipped']: fails.append(f'{pid} {label}: {nm}: opened, its line is still cut short')
        if t['aria'] != 'true': fails.append(f'{pid} {label}: {nm}: its patch is not aria-hidden')
        if not t['pin'] or abs(t['pw'] / max(t['ph'], 1) - 4) > .06: fails.append(f'{pid} {label}: {nm}: its patch is {t["pw"]} x {t["ph"]}, not 4:1 inside the tile')
        if t['sw']: fails.append(f'{pid} {label}: {nm}: the tile scrolls sideways')
        if t['unseen']: fails.append(f'{pid} {label}: {nm}: the written parts {t["unseen"]} draw no ring of their own (P93 check: a part under one level takes a spot ring)')
        if (t['kind'] == 'ghost') != ('ghost' in t['mods']): fails.append(f'{pid} {label}: {nm}: a ghost tile without the ghost class, or the reverse')
    want = 3 if pg.evaluate('(s => document.body.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight))(getComputedStyle(document.body))') >= 960 else 2   # S-NAV2 step C: three across once the width beside the sidebar reaches 960 px (step D: the body's content box)
    for cols, n, lone, half in r['grids']:
        if w < 768 and cols != 1: fails.append(f'{pid} {label}: a tile grid in {cols} columns below 768 px')
        if w >= 768 and cols != want: fails.append(f'{pid} {label}: a tile grid in {cols} column(s) from 768 px, expected {want}')
        if w >= 768 and lone is not None and abs(lone - half) > 2: fails.append(f'{pid} {label}: a lone tile {lone} px wide, half the grid is {half}')
    e = expect['courses'].get(pid)
    if e:
        units = [t for t in ts if t['kind'] in ('disc', 'link') or (t['kind'] == 'other')]
        if len(units) != len(e['tiles']): fails.append(f'{pid} {label}: {len(units)} unit tiles, the sources give {len(e["tiles"])} units')
        for t, (code, parts) in zip(units, e['tiles']):
            if e['family'] == 'history':
                want_r = [(m, wd) for m, wd in parts if wd]
                want_p = [m for m, wd in parts if wd is None]
                done = len(want_r)
                if t['kind'] != 'disc': fails.append(f'{pid} {label}: {code}: a history unit tile that is not a disclosure')
                if t['rows'] != len(parts): fails.append(f'{pid} {label}: {code}: {t["rows"]} module rows, {len(parts)} modules')
                if [x[0] for x in t['stats']] != [str(done), str(len(parts)), f'{sum(wd for _, wd in want_r) / 250 / 60:.1f}']: fails.append(f'{pid} {label}: {code}: its stats read {t["stats"]}')
            else:
                want_r = [(f'{code} §{j + 1}', wd) for j, wd in enumerate(parts or [])]
                want_p = [] if parts else [code]
                href = '#' + (e['pages'][code] if parts else e['briefs'][code])
                if t['kind'] != 'link' or t['href'] != href: fails.append(f'{pid} {label}: {code}: the tile links to {t["href"]}, expected {href}')
                ww = sum(parts or [])
                if [x[0] for x in t['stats']] != [str(len(parts or [])), f'{ww:,}', f'{ww / 250 / 60:.1f}']: fails.append(f'{pid} {label}: {code}: its stats read {t["stats"]}')
            if [tuple(x) for x in t['rises'] or []] != want_r: fails.append(f'{pid} {label}: {code}: its patch gives {t["rises"]}, the sources {want_r}')
            if ('pending' in t['mods']) != (not want_r): fails.append(f'{pid} {label}: {code}: marked pending {"pending" in t["mods"]}, but {len(want_r)} of its parts are written')
            if (t['plan'] or []) != want_p: fails.append(f'{pid} {label}: {code}: its patch marks {t["plan"]} planned, the sources {want_p}')
    if pid == 'home' or pid in AREA_IDS:   # S-NAV1 step B: with area pages, each area page holds its track's planned courses and the home none
        gh = [t for t in ts if t['kind'] == 'ghost']
        plans = [n[1] for t in THEMES if pid == 'home' or pid == 'track-' + t['id'] for n in t.get('planned', [])]   # S-SPORTS: a track's own planned courses; P-DEC12: History's too (catalog.toml `next` before)
        if (MULTI and pid == 'home') or 'planned' in OMIT: plans = []
        if (gh or pid in AREA_IDS) and [t['name'] for t in gh] != plans: fails.append(f'{pid} {label}: the ghost tiles are {[t["name"] for t in gh]}, courses.py plans {plans}')
        for t in gh:
            if t['stats'] or t['rises'] or len(t['plan'] or []) != 1: fails.append(f'home {label}: the ghost {t["name"]} shows stats {t["stats"]} or rises, or not one dashed ring ({t["plan"]})')
    return r

# S-NAV1 step B (21 Nov 2026): an area page (track-<id>), read on the shown page at one width: the breadcrumbs (the
# site, then the area, current), the eyebrow AREA, the area's name and lede, three stats; its hero's layer (check_topo
# holds it against the sources); then the track's band: its live courses' tiles in catalog order, each the link to its
# course, its own copy (catalog.toml `extra`) and its folded planned list; nothing sideways. And the home's tile for it:
# its three stats are the band's: its course tiles, their units written and in all.
AREA_JS = r"""(pid) => {
  const P = document.getElementById(pid), out = {bad: []}, bad = out.bad;
  if (!P || P.hidden) { bad.push('not shown'); return out; }
  const hero = P.querySelector(':scope > header.hero.has-topo');
  if (!hero) bad.push('no hero over a topography (header.hero.has-topo)');
  const cr = P.querySelector('.hero .crumbs');
  out.crumbs = cr ? [...cr.children].filter(e => !e.classList.contains('sep')).map(e => [e.textContent, e.getAttribute('href')]) : null;
  out.eyebrow = (P.querySelector('.hero .eyebrow .u') || {}).textContent || null;
  out.h1 = (P.querySelector('.hero h1') || {}).textContent || null;
  out.lede = (P.querySelector('.hero .lede') || {}).textContent || null;
  out.stats = [...P.querySelectorAll('.hero .stats > div > b')].map(b => b.textContent);
  out.kids = [...P.children].map(e => e.tagName.toLowerCase() + '.' + [...e.classList].join('.')).join(' ');
  const band = P.querySelector(':scope > section.track');
  out.tiles = band ? [...band.querySelectorAll(':scope > .cgrid > a.course.live')].map(a => [a.getAttribute('href'), a.getAttribute('data-target'), [...a.querySelectorAll('.cstats > span > b')].map(b => b.textContent)]) : [];
  out.extra = band ? !!band.querySelector(':scope > details.howto.rules:not(.planned)') : false;
  out.plan = band ? [...band.querySelectorAll(':scope > details.planned')].map(d => d.id) : [];
  const home = document.querySelector('#home a.course.live[data-target="' + pid + '"]');
  out.homeTile = home ? [...home.querySelectorAll('.cstats > span > b')].map(b => b.textContent) : null;
  const de = document.documentElement; if (de.scrollWidth > de.clientWidth) bad.push(`the page scrolls sideways (${de.scrollWidth} in ${de.clientWidth} px)`);
  return out;
}"""

def check_area(pg, pid, label, fails, expect):
    """S-NAV1 step B: one area page against catalog.toml and the sources (AREA_JS), and the home's tile for it."""
    pg.evaluate(f"location.hash = '{pid}'"); ready(pg); pg.evaluate('window.scrollTo(0, 0)'); pg.wait_for_timeout(80)
    e = expect['area_pages'][pid]
    t = next(x for x in THEMES if 'track-' + x['id'] == pid)
    r = pg.evaluate(AREA_JS, pid)
    fails += [f'{pid} {label}: {b}' for b in r['bad']]
    if r.get('crumbs') != [[SITE_NAME, '#home'], [e['name'], None]]: fails.append(f'{pid} {label}: the breadcrumbs are {r.get("crumbs")}, expected {SITE_NAME} › {e["name"]}')
    if r.get('eyebrow') != 'AREA' or r.get('h1') != e['name'] or r.get('lede') != e['lede']: fails.append(f'{pid} {label}: the hero reads {r.get("eyebrow")!r}, {r.get("h1")!r}, {(r.get("lede") or "")[:40]!r}; expected AREA, its name and its lede')
    if r.get('kids') != 'header.hero.has-topo section.track': fails.append(f'{pid} {label}: the page holds {r.get("kids")}, expected the hero and the track\'s band')
    got = [h for h, _, _ in r.get('tiles', [])]
    if got != ['#' + c for c in e['courses']] or any(h != '#' + tg for h, tg, _ in r.get('tiles', [])): fails.append(f'{pid} {label}: the course tiles link to {got}, the sources give {e["courses"]}')
    if t.get('extra') and not r.get('extra'): fails.append(f'{pid} {label}: lost its own copy ({t["extra"]})')
    want_plan = [t.get('planned_anchor', 'planned-' + t['id'])] if t.get('planned') and 'planned' not in OMIT else []
    if r.get('plan') != want_plan: fails.append(f'{pid} {label}: its folded planned lists are {r.get("plan")}, expected {want_plan}')
    sums = [str(len(r.get('tiles', []))), str(sum(int(s[0]) for _, _, s in r.get('tiles', []))), str(sum(int(s[1]) for _, _, s in r.get('tiles', [])))]
    if r.get('homeTile') != sums: fails.append(f'{pid} {label}: the home\'s tile counts {r.get("homeTile")}, its band holds {sums} (courses, units written, in all)')
    if (r.get('stats') or [None])[:2] != sums[:2]: fails.append(f'{pid} {label}: the hero\'s stats read {r.get("stats")}, its band holds {sums[:2]} (courses, units written)')
    print(f'{pid} {label}: crumbs {" › ".join(x for x, _ in r.get("crumbs") or [])}; {len(got)} course tiles; copy {r.get("extra")}; planned {r.get("plan")}; home tile {r.get("homeTile")}; stats {r.get("stats")}')
    return r

# P91: What's new (#new), fetched through the shell: every dated unit and every course start once, newest first,
# grouped by day under the day's heading, each row linking to a page that exists, approximate dates marked
NEW_JS = r'''() => {
  const p = document.getElementById('new'), bad = [], out = {bad};
  const resolves = t => !!document.getElementById(t) || [...document.querySelectorAll('.panel[data-anchors]')].some(q => (' ' + q.getAttribute('data-anchors') + ' ').includes(' ' + t + ' '));
  const crumbs = p.querySelector('.hero .crumbs'), cr = crumbs ? [...crumbs.children].filter(e => !e.classList.contains('sep')).map(e => e.textContent).join(' › ') : '';
  if (cr !== __SITE__ + " › What's new") bad.push(`the breadcrumbs read "${cr}", not ${__SITE__} › What's new`);
  if (!p.querySelector('.hero h1') || p.querySelector('.hero h1').textContent !== "What's new") bad.push('no "What\'s new" title');
  const days = [...p.querySelectorAll(':scope > section.newday')];
  out.days = days.map(d => d.getAttribute('data-day'));
  out.rows = [];
  days.forEach(d => { const day = d.getAttribute('data-day'), hd = d.querySelector(':scope > h2');
    if (!hd || !hd.textContent.trim()) bad.push(`the day ${day} has no heading`);
    d.querySelectorAll('a.hrow').forEach(r => { const t = r.getAttribute('data-target');
      out.rows.push([r.getAttribute('data-kind'), t, r.getAttribute('data-date'), r.hasAttribute('data-approx'), !!r.querySelector('.approx'), r.getAttribute('href') === '#' + t]);
      if (r.getAttribute('data-date') !== day) bad.push(`#${t} sits under ${day} but is dated ${r.getAttribute('data-date')}`);
      if (!resolves(t)) bad.push(`a row links to #${t}, no page`);
      if (!r.querySelector('.pill') || !r.querySelector('.t small')) bad.push(`#${t}: a row without its pill or its course and model line`); }); });
  if (new Set(out.days).size !== out.days.length) bad.push('a day appears twice');
  for (let i = 1; i < out.days.length; i++) if (out.days[i] >= out.days[i - 1]) { bad.push(`the days are not newest first (${out.days[i - 1]} then ${out.days[i]})`); break; }
  const de = document.documentElement; if (de.scrollWidth > de.clientWidth) bad.push(`the page scrolls sideways (${de.scrollWidth} in ${de.clientWidth} px)`);
  return out;
}'''
NEW_JS = NEW_JS.replace('__SITE__', SITE_JSON)   # S-DEC3: the brand's site name, as a JS string

def check_new(pg, label, fails, expect):
    """P91: What's new against home_expect()'s rows: each once, in order, grouped by day, approximate dates marked."""
    pg.evaluate("location.hash = 'new'"); ready(pg); pg.wait_for_timeout(80)
    r = pg.evaluate(NEW_JS)
    fails += [f"what's new {label}: {b}" for b in r['bad']]
    got = [(k, t) for k, t, *_ in r['rows']]
    want = [(x['kind'], x['pid']) for x in expect['rows']]
    if len(set(got)) != len(got): fails.append(f"what's new {label}: a row appears twice")
    if got != want: fails.append(f"what's new {label}: {len(got)} rows, first {got[:4]}; the sources give {len(want)}, first {want[:4]}")
    ap = {x['pid'] for x in expect['rows'] if x['approx'] and x['kind'] == 'unit'}
    apc = {x['pid'] for x in expect['rows'] if x['approx'] and x['kind'] == 'course'}
    for k, t, d, da, mark, hr in r['rows']:
        if (t in (ap if k == 'unit' else apc)) != da: fails.append(f"what's new {label}: #{t} ({k}) marked approximate {da}, the sources say {not da}")
        if da != mark: fails.append(f"what's new {label}: #{t} carries data-approx {da} but its ≈ mark {mark}")
        if not hr: fails.append(f"what's new {label}: #{t}'s href is not its target")
    print(f"what's new {label}: {sum(1 for x in r['rows'] if x[0] == 'unit')} unit rows, {sum(1 for x in r['rows'] if x[0] == 'course')} course rows, "
          f"{sum(1 for x in r['rows'] if x[3])} approximate, on {len(r['days'])} days")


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


# S-NAV1 step D (22 Nov 2026) · the swell (Pedro: "the core will stay the same... the outward lines are moving away from
# the core proportionally to their distance to the core"): every line illustration drawn by viz.py (a hero's layer, a
# tile's patch, a section separator, an object relief) moves its lines only, each about its rise's core by
# 1 + --d x --topo-grow. LINES_JS reads a drawing's lines as the page draws them: each path's subpaths in the drawing's
# units (viz.py writes M x y, then whole-unit relative steps l dx dy, z for a closed ring), its d and its origin.
LINES_JS = r"""const subpaths = d => { const out = []; let cur = null, x = 0, y = 0; const tk = d.match(/[Mlz]|-?\d*\.?\d+/g) || [];
  for (let i = 0; i < tk.length;) { const t = tk[i];
    if (t === 'M') { x = +tk[i + 1]; y = +tk[i + 2]; cur = {pts: [[x, y]], closed: false}; out.push(cur); i += 3; }
    else if (t === 'l') i++;
    else if (t === 'z') { cur.closed = true; i++; }
    else { x += +tk[i]; y += +tk[i + 1]; cur.pts.push([x, y]); i += 2; } }
  return out; };
const lineOf = p => { const cs = getComputedStyle(p); return {p, d: parseFloat(cs.getPropertyValue('--d')) || 0, o: cs.transformOrigin.split(' ').map(parseFloat), subs: subpaths(p.getAttribute('d') || '')}; };
const scr = (m, x, y) => new DOMPoint(x, y).matrixTransform(m);"""
# the amplitude (px) of the furthest-moving point of a line inside a hero's frame, and the frame's size
SWELL_AMP_JS = r"""(sel) => { """ + LINES_JS + r"""
  const t = document.querySelector(sel), fr = t.getBoundingClientRect(), g = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo-grow'));
  const sv = [...t.querySelectorAll(':scope > svg.topo-l')].find(s => getComputedStyle(s).display !== 'none'), m = sv.getScreenCTM();
  let amp = 0;
  sv.querySelectorAll('path').forEach(p => { const l = lineOf(p), o = scr(m, l.o[0], l.o[1]);
    l.subs.forEach(s => s.pts.forEach(([x, y]) => { const q = scr(m, x, y);
      if (q.x >= fr.left && q.x <= fr.right && q.y >= fr.top && q.y <= fr.bottom) amp = Math.max(amp, l.d * g * Math.hypot(q.x - o.x, q.y - o.y)); })); });
  return [amp, Math.round(fr.width), Math.round(fr.height)]; }"""
# one page: every contour drawing in it (the hero's shown layout, the tiles' patches, the separators of every section
# shown at once, the relief), with motion allowed: what animates; each line's d, origin and scale at the top of the
# swell; every join between two lines (an end of one line's open stretch on an end of another's) at each pose; and every
# drawing's lines in its frame at each pose (a hero: each rise's own rings, its closed rings, inside the frame and above
# its fade; a patch, a separator, a relief: every line inside its frame). Under reduced motion: no animation at all.
SWELL_JS = r"""([pid, poses, bt, motion, phone]) => { """ + SWELL_AT_JS + LINES_JS + r"""
  const P = document.getElementById(pid), out = {bad: [], drawings: 0, lines: 0, joins: 0, gap: {}, clear: 1e9, moved: 0};
  if (!P) { out.bad.push('no page'); return out; }
  const whole = P.querySelector('.stepbar .whole'), wasWhole = whole && whole.getAttribute('aria-pressed') === 'true';
  if (whole && !wasWhole) whole.click();   // every section's separator shown at once
  const css = [...document.getAnimations()].filter(a => a.animationName !== undefined);
  if (!motion) { if (css.length) out.bad.push(`under reduced motion ${css.length} animations run (${[...new Set(css.map(a => a.animationName))].join()})`);
    if (whole && !wasWhole) whole.click(); return out; }
  const g = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo-grow'));
  css.forEach(a => { const props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)).filter(k => !['offset', 'computedOffset', 'easing', 'composite'].includes(k)))];
    if (props.some(x => x !== 'transform' && x !== 'opacity')) out.bad.push(`${a.animationName} animates ${props.join(',')}`); });
  const mine = css.filter(a => a.effect && a.effect.target && P.contains(a.effect.target));
  const allPaths = [...P.querySelectorAll('.topo svg.topo-l path')];
  mine.forEach(a => { if (a.animationName === 'topo-swell' && !allPaths.includes(a.effect.target)) out.bad.push(`a swell on ${a.effect.target.tagName}, not a contour line`);
    else if (a.animationName !== 'topo-swell' && a.animationName !== 'harea' && a.animationName !== 'harea-y') out.bad.push(`${a.animationName} runs on ${a.effect.target.tagName}.${a.effect.target.getAttribute('class')}`); });   // a spot or planned ring (a circle) never moves
  const swell = new Map(mine.filter(a => a.animationName === 'topo-swell').map(a => [a.effect.target, a]));
  const vis = e => !!e && e.getBoundingClientRect().width > 0 && getComputedStyle(e).display !== 'none';
  const draws = [...P.querySelectorAll('.topo')].filter(vis).map(t => ({t, sv: [...t.querySelectorAll(':scope > svg.topo-l')].find(s => getComputedStyle(s).display !== 'none')})).filter(x => x.sv);
  const kind = t => t.classList.contains('relief') ? 'relief' : t.classList.contains('topo-sep') ? 'sep' : t.classList.contains('topo-patch') ? 'patch' : 'hero';
  const lines = new Map();
  draws.forEach(({t, sv}) => { out.drawings++;
    const ps = [...sv.querySelectorAll('path')], ls = ps.map(lineOf); lines.set(t, ls); out.lines += ps.length;
    const miss = ps.filter(p => !swell.has(p) && (p.getAttribute('d') || '').length);
    if (miss.length) out.bad.push(`${kind(t)}: ${miss.length} of its ${ps.length} lines do not swell`);
    const delays = new Set(ps.filter(p => swell.has(p)).map(p => swell.get(p).effect.getTiming().delay));
    if (delays.size > 1) out.bad.push(`${kind(t)}: its lines swell at ${delays.size} phases, not one`);
    const ds = ls.map(l => l.d);
    if (ds.some(d => !(d >= 0 && d <= 1))) out.bad.push(`${kind(t)}: a --d outside 0 to 1`);
    // the relief's outer halo is 1; in a contour drawing a line shared with a rise of one level (its only line is its
    // innermost, 0) blends below 1, so there the outermost line only has to move
    if (kind(t) === 'relief' ? Math.max(...ds) !== 1 : (ds.length > 1 && sv.querySelector('g.ct-rise path[d^="M"]') && !(Math.max(...ds) > 0))) out.bad.push(`${kind(t)}: its outermost line has --d ${Math.max(...ds)}`);
    if (kind(t) !== 'relief' && ls.length && !ls.some(l => l.d === 0) && sv.querySelector('g.ct-rise path')) out.bad.push(`${kind(t)}: no line stands still (an innermost line has --d 0)`);
    sv.querySelectorAll('g.ct-rise[data-at]').forEach(gr => { const at = gr.getAttribute('data-at').split(' ').map(Number);   // a line of the rise's own moves about its core
      gr.querySelectorAll('path').forEach(p => { const l = ls[ps.indexOf(p)]; if (!l.d || p.style.getPropertyValue('--o')) return;
        if (Math.abs(l.o[0] - at[0]) > .5 || Math.abs(l.o[1] - at[1]) > .5) out.bad.push(`${kind(t)} ${gr.dataset.label}: a line of its own moves about ${l.o}, its core is ${at}`); }); });
  });
  // the joins: an end of an open stretch on the end of another line's stretch, at rest
  const ends = [];
  draws.forEach(({t}) => lines.get(t).forEach(l => l.subs.forEach(s => { if (!s.closed && s.pts.length > 1) { ends.push([t, l, s.pts[0]]); ends.push([t, l, s.pts[s.pts.length - 1]]); } })));
  const key = new Map(); ends.forEach(e => { const kk = e[2][0] + ',' + e[2][1]; if (!key.has(kk)) key.set(kk, []); key.get(kk).push(e); });
  const joins = []; key.forEach(es => { for (let i = 0; i < es.length; i++) for (let j = i + 1; j < es.length; j++) if (es[i][0] === es[j][0] && es[i][1] !== es[j][1]) joins.push([es[i], es[j]]); });
  out.joins = joins.length;
  const anims = [...swell.values()];
  for (const p of poses) {
    anims.forEach(a => swellAt(a, p, bt));
    let gap = 0;
    joins.forEach(([a, b]) => { const qa = scr(a[1].p.getScreenCTM(), ...a[2]), qb = scr(b[1].p.getScreenCTM(), ...b[2]); gap = Math.max(gap, Math.hypot(qa.x - qb.x, qa.y - qb.y)); });
    out.gap[p] = Math.round(gap * 1000) / 1000;
    if (gap > .5) out.bad.push(`at pose ${p} a join opens ${gap.toFixed(2)} px`);
    draws.forEach(({t, sv}) => { const fr = t.getBoundingClientRect(), k = kind(t);
      if (k === 'hero') {   // each rise's own rings (its closed stretches) inside the frame and above its fade; the home's hero is
        if (phone || pid === 'home') return;   // not fitted to its frame (P92: its rises' peaks are placed in the phone's view; History's outer rings span it), as check_topo
        sv.querySelectorAll('g.ct-rise').forEach(gr => gr.querySelectorAll('path').forEach(pth => { const l = lineOf(pth), m = pth.getScreenCTM();
          l.subs.forEach(s => { if (!s.closed) return; s.pts.forEach(([x, y]) => { const q = scr(m, x, y);
            const c = Math.min(q.x - fr.left, fr.right - q.x, q.y - fr.top, fr.top + .9 * fr.height - q.y); out.clear = Math.min(out.clear, c);
            if (c < -.5) { out.bad.push(`hero ${gr.dataset.label}: at pose ${p} its own ring leaves the frame or reaches its fade by ${(-c).toFixed(1)} px`); } }); }); })); }
      else { let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        sv.querySelectorAll('path, circle').forEach(e => { const q = e.getBoundingClientRect(); if (!q.width && !q.height) return; x0 = Math.min(x0, q.left); y0 = Math.min(y0, q.top); x1 = Math.max(x1, q.right); y1 = Math.max(y1, q.bottom); });
        const c = Math.min(x0 - fr.left, y0 - fr.top, fr.right - x1, fr.bottom - y1); out.clear = Math.min(out.clear, c);
        if (c < -.5) out.bad.push(`${k}: at pose ${p} its lines leave the frame by ${(-c).toFixed(1)} px`); } });
    if (p === 1) draws.forEach(({t}) => lines.get(t).forEach(l => { const m = new DOMMatrix(getComputedStyle(l.p).transform === 'none' ? undefined : getComputedStyle(l.p).transform);
      if (!l.d) { if (!m.isIdentity) out.bad.push(`${kind(t)}: an innermost line (--d 0) moves (${getComputedStyle(l.p).transform})`); }
      else { out.moved++; if (Math.abs(m.a - (1 + l.d * g)) > 2e-3 || Math.abs(m.d - (1 + l.d * g)) > 2e-3 || Math.abs(m.b) > 1e-6 || Math.abs(m.c) > 1e-6) out.bad.push(`${kind(t)}: a line of --d ${l.d} is at scale ${m.a.toFixed(4)} at the top of the swell, not ${(1 + l.d * g).toFixed(4)}`); } }));
  }
  anims.forEach(a => a.play());
  if (whole && !wasWhole) whole.click();
  return out; }"""


def swell_pages():
    """S-NAV1 step D: the pages check_swell visits: the home, the first area page (an edition of one track has none),
    the first sampled course home, What's new, and the first reading page that shows an object relief (its separators
    with it)."""
    import mdcourse
    shell = (SITE / 'index.html').read_text()
    reads = re.findall(r'<section class="panel[^"]*" id="([^"]+)"[^>]*data-kind="report"', shell)
    rel = next((p for p in reads if p in mdcourse.USES), None)
    course = next((x for x in SAMPLE if x in HIST_HOMES or x in home_expect()['courses']), None)
    return [x for x in ['home'] + AREA_IDS[:1] + [course, 'new', rel] if x]


SWELL_WIDTHS = [('phone320', 320, 640, True), ('phone', 390, 844, True), ('tablet', 768, 1024, True), ('desktop', 1280, 800, False)]

def check_swell(br, fails, pages=None):
    """S-NAV1 step D: SWELL_JS on the home, an area page, a course home, What's new and a reading page with a relief and
    separators (swell_pages), at 320, 390, 768 and 1280 px, dark and light, with motion allowed and under reduced
    motion: with motion, only transform and opacity animate on the page and only the area words and the lines move;
    every line of every shown drawing swells, one phase a drawing; every --d is 0 to 1, a relief's outer halo at 1, a
    contour drawing's outermost line moving (a line it shares with a rise of one level, whose only line is its innermost
    and so 0, blends below 1) and an innermost at 0, and a rise's own lines move about its core; at the five poses of the swell
    (POSES) no join between two lines opens more than 0.5 px, every patch's, separator's and relief's lines stay inside
    its frame and every hero rise's own rings inside the hero's frame and above its fade (from 390 px, and not on the
    home, whose hero is not fitted to its frame, as check_topo);
    at the top of the swell an innermost line has not moved and every other is at 1 + d x --topo-grow; under reduced
    motion no animation runs at all; and (S-NAV1 step G) every relief outline of the library moves, --d > 0. Prints each
    page's joins, its widest gap at each pose and its closest clearance."""
    pages = pages or swell_pages()
    errs, bad, rows = [], [], {}
    # S-NAV1 step G (the fresh check's finding 5): every relief outline (level 0) in the library moves, d > 0 as the page
    # carries it (two decimals), a piece with no level inside its outline too (trireme, toga, bough)
    for name, w, h, mobile in SWELL_WIDTHS:
        for motion in (True, False):
            ctx, pg, _ = new_page(None, br, errs, f'swell {name}', w, h, mobile, motion=motion)
            for theme in ('dark', 'light'):
                if theme == 'light': pg.evaluate(f"localStorage.setItem('{THEME_KEY}', 'light'); document.documentElement.setAttribute('data-theme', 'light')")
                for pid in pages:
                    pg.evaluate(f"location.hash = '{pid}'"); ready(pg); pg.wait_for_timeout(150)
                    if pid in AREA_IDS or pid == 'home': pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = true)"); pg.wait_for_timeout(60)
                    r = pg.evaluate(SWELL_JS, [pid, list(POSES), BTIME, motion, w < 390])
                    tag = f'{pid} {name} {theme}{" motion" if motion else " reduced"}'
                    bad += [f'{tag}: {b}' for b in r['bad'][:4]]
                    if motion:
                        rw = rows.setdefault(pid, dict(drawings=0, lines=0, joins=0, gap=0.0, clear=1e9, moved=0, runs=0))
                        rw['runs'] += 1; rw['drawings'] = max(rw['drawings'], r['drawings']); rw['lines'] = max(rw['lines'], r['lines']); rw['joins'] = max(rw['joins'], r['joins'])
                        rw['gap'] = max([rw['gap']] + list(r['gap'].values())); rw['clear'] = min(rw['clear'], r['clear']); rw['moved'] = max(rw['moved'], r['moved'])
                        rw.setdefault('gaps', {})
                        for k_, v_ in r['gap'].items(): rw['gaps'][k_] = max(rw['gaps'].get(k_, 0), v_)
                    if pid in AREA_IDS or pid == 'home': pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = false)")
            ctx.close()
    fails += ['swell ' + b for b in bad[:30]]
    if len(bad) > 30: fails.append(f'swell: {len(bad) - 30} more')
    if errs: fails.append('swell: console errors: ' + ' | '.join(errs[:3]))
    for pid, rw in rows.items():
        print(f'swell {pid}: {rw["drawings"]} drawings, {rw["lines"]} lines ({rw["moved"]} moving), {rw["joins"]} joins; widest join at each pose '
              + ', '.join(f'{k}: {v:.3f} px' for k, v in sorted(rw.get('gaps', {}).items())) + f'; closest line {rw["clear"]:.1f} px inside its frame; {rw["runs"]} runs with motion')
    print(f'swell: {len(pages)} pages ({", ".join(pages)}) at {", ".join(str(x[1]) for x in SWELL_WIDTHS)} px, dark and light, with motion and under reduced motion')
    return rows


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
    errors, fails = [], []
    site_check.check_built(fails)   # no browser
    run_playwright(fails)   # before sync_playwright: the two never hold a browser at once
    with sync_playwright() as p:
        br = p.chromium.launch()
        check_swell(br, fails)   # S-NAV1 step D
        # ---- phone ------------------------------------------------------------------------------------------
        ctx, pg, lay = new_page(p, br, errors, 'phone', 390, 844, True)
        # from a clean slate
        pg.evaluate('localStorage.clear()'); pg.goto(URL + '#home'); pg.reload(); pg.wait_for_timeout(300)
        EXPECT = home_expect()
        check_home(pg, 'phone', fails, EXPECT)
        check_new(pg, 'phone', fails, EXPECT)
        pg.evaluate(f"localStorage.setItem('{THEME_KEY}', 'light'); document.documentElement.setAttribute('data-theme', 'light')")
        check_home(pg, 'phone light', fails, EXPECT)
        ctx.close()

        # P91: the home and What's new at 320, 360 and 430 px (390 is the phone pass above), tablet and desktop, dark and
        # light; P92: on the desktop a history tile, a markdown tile, the IA tile and the hero's What's new link each open
        # their page
        for name, w, h, mobile in HOME_WIDTHS + VIEWPORTS[1:] + NEW_VIEWPORTS:   # S-NAV2 step D: and 1024 x 768, 1920 x 1080
            ctx, pg, _ = new_page(p, br, errors, name, w, h, mobile)
            check_home(pg, name, fails, EXPECT)
            check_new(pg, name, fails, EXPECT)
            pg.evaluate(f"localStorage.setItem('{THEME_KEY}', 'light'); document.documentElement.setAttribute('data-theme', 'light')")
            check_home(pg, name + ' light', fails, EXPECT)
            if name == 'desktop':
                hs, ms = [x for x in SAMPLE if x in HIST_HOMES], [x for x in SAMPLE if x not in HIST_HOMES]   # S-DEC4: the sampled courses' tiles: the first history one, the first and last markdown ones
                # S-NAV1 step B: with area pages a course's tile is tapped on its area page, and the home's first area tile too
                taps = [('track-' + AREA_OF[x] if MULTI else 'home', f'a.course.live[data-target="{x}"]') for x in dict.fromkeys(hs[:1] + ms[:1] + ms[-1:])] + [('home', 'a.hnew')]
                if MULTI: taps.insert(0, ('home', f'a.course.live[data-target="{AREA_IDS[0]}"]'))
                for at, sel in taps:   # P92: a tile of each family and the quiet link
                    pg.evaluate(f"location.hash = '{at}'"); ready(pg); pg.wait_for_timeout(60)
                    t = pg.evaluate(f"(() => {{ const a = document.querySelector('#{at} {sel}'); return a && a.getAttribute('data-target'); }})()")
                    if not t:
                        continue
                    pg.click(f'#{at} {sel}'); pg.wait_for_timeout(300); ready(pg); pg.wait_for_timeout(300)
                    land = pg.evaluate(LAND_JS, t)
                    if not land[1] or (land[2] is not None and not (-5 if land[0] == t else 56) <= land[2] <= land[4]) or land[3] is False:   # an id inside a page stops clear of the 56 px bar
                        fails.append(f'{at} desktop: tapping {sel} (#{t}) lands on {land}')
                    else:
                        print(f'{at} desktop: {sel} opens #{t} on {land[0]}, at {land[2]} px' + (', its card open' if land[3] else ''))
            ctx.close()

        # P93: the course homes, What's new and the pages without a topography, at every width, dark and light, under
        # reduced motion: each page's topography and tiles against the sources (check_topo, check_tiles), two history
        # unit tiles opened (their rows, their line whole); the home's tiles too
        TOPO_ALL = [x for x in SAMPLE if x in HIST_HOMES or x in EXPECT['courses']] + AREA_IDS + ['new']   # S-DEC4: course.toml `verify_sample` (every course where the edition holds none); S-NAV1 step B: every area page
        NONE_ALL = [x for x in ('changelog', 'backlog', 'coming', 'viz-examples') if (x != 'viz-examples' or 'figures' not in OMIT) and (x not in ('changelog', 'backlog', 'coming') or x not in OMIT)]   # S-NEXT1: Coming next
        TOPO_PAGES, NONE_PAGES = SCOPE.only(TOPO_ALL), SCOPE.only(NONE_ALL)   # S-DEC4: the run's pages (the shots and the LCP pages below take every sampled one)
        for name, w, h, mobile in HOME_WIDTHS + VIEWPORTS + NEW_VIEWPORTS:   # S-NAV2 step D: and 1024 x 768, 1920 x 1080
            ctx, pg, _ = new_page(p, br, errors, name + ' pages', w, h, mobile)
            reads = pg.evaluate("""() => { const seen = {}, out = []; document.querySelectorAll('.panel[data-kind="report"]').forEach(p => { const c = p.getAttribute('data-ctx'); if (!seen[c]) { seen[c] = 1; out.push(p.id); } }); return out; }""")
            for theme in ('dark', 'light'):
                if theme == 'light': pg.evaluate(f"localStorage.setItem('{THEME_KEY}', 'light'); document.documentElement.setAttribute('data-theme', 'light')")
                pg.evaluate("location.hash = 'home'"); ready(pg); pg.wait_for_timeout(120)
                pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = true)"); pg.wait_for_timeout(60)
                check_topo(pg, 'home', f'{name} {theme}', fails, EXPECT); check_tiles(pg, 'home', f'{name} {theme}', fails, EXPECT)
                pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = false)")
                for pid in TOPO_PAGES + NONE_PAGES + SCOPE.only(reads):
                    pg.evaluate(f"location.hash = '{pid}'"); ready(pg); pg.wait_for_timeout(120)
                    if pid in AREA_IDS:   # S-NAV1 step B: an area page whole (check_area), its planned courses opened for the tile checks
                        check_area(pg, pid, f'{name} {theme}', fails, EXPECT)
                        pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = true)"); pg.wait_for_timeout(60)
                    t = check_topo(pg, pid, f'{name} {theme}', fails, EXPECT)
                    if pid in TOPO_PAGES and pid != 'new':
                        pg.evaluate(f"document.querySelectorAll('#{pid} details[data-mods]').forEach((d, k) => d.open = k < 2)"); pg.wait_for_timeout(60)
                        tl = check_tiles(pg, pid, f'{name} {theme}', fails, EXPECT)
                        pg.evaluate(f"document.querySelectorAll('#{pid} details[data-mods]').forEach(d => d.open = false)")
                        if pid in AREA_IDS: pg.evaluate(f"document.querySelectorAll({PLANNED_SEL!r}).forEach(d => d.open = false)")
                        if theme == 'dark': print(f"{pid} {name}: layer {t['hero'] and t['hero']['bytes']} B, layout {t['hero'] and t['hero']['shown']}, frame {t['hero'] and t['hero'].get('frame')}; {len(tl['tiles'])} tiles, {len(t['patches'])} patches, grids {tl['grids'][:2]}")
                    elif pid == 'new' and theme == 'dark':
                        print(f"new {name}: layer {t['hero'] and t['hero']['bytes']} B, layout {t['hero'] and t['hero']['shown']}, frame {t['hero'] and t['hero'].get('frame')}, days {[(l, k) for l, _, k, _, _ in t['hero']['layouts'][0][1]] if t['hero'] else None}")
            ctx.close()

        # P92: with motion allowed, at every width, dark and light: only transform and opacity animate, the cycling area
        # line shows and the static line is for a screen reader only; the hero's texts over the contours; and at 390 px
        # the weight of a fresh load (LCP and the longest task, from the browser's performance entries). P93: on every
        # page: every contour drawing moves (the hero's layer and every tile's patch, transform only, each at its own
        # point of the cycle; nothing else on a page without one; S-NAV1 step D: every line swells), and at the five poses of the swell every layer covers
        # its frame, every rise and patch stays inside it, and every text over a topography keeps its contrast; LCP and
        # the longest task on the home, a course home and What's new
        def perf_of(pg, pid):
            pg.evaluate(f"localStorage.clear(); location.hash = '{pid}'")
            pg.evaluate('''() => { window.__p92 = {lcp: 0, lt: 0, n: 0}; }''')
            pg.reload(); pg.wait_for_timeout(100)
            pg.evaluate('''() => { window.__p92 = {lcp: 0, lt: 0, n: 0};
              new PerformanceObserver(l => l.getEntries().forEach(e => { window.__p92.lcp = Math.max(window.__p92.lcp, e.startTime); })).observe({type: 'largest-contentful-paint', buffered: true});
              new PerformanceObserver(l => l.getEntries().forEach(e => { window.__p92.lt = Math.max(window.__p92.lt, e.duration); window.__p92.n++; })).observe({type: 'longtask', buffered: true}); }''')
            pg.wait_for_timeout(3000)
            return pg.evaluate('window.__p92')
        PERF = {}
        for name, w, h, mobile in HOME_WIDTHS + VIEWPORTS:   # P92 check: every width, not two
            ctx, pg, _ = new_page(p, br, errors, name + ' motion', w, h, mobile, motion=True)
            if name == 'phone':
                PERF_PAGES = ['home'] + TOPO_ALL[:1] + ['new']   # S-DEC4: a course home the edition holds (Greece in Academy), never one it lacks
                if len(PERF_PAGES) < 3 or TOPO_ALL[0] == 'new': fails.append('phone motion: the edition holds no course home to measure LCP and the longest task on')
                for pid in [x for x in dict.fromkeys(PERF_PAGES)]:
                    if not pg.evaluate(f"!!document.getElementById('{pid}')"): fails.append(f'phone motion: #{pid} is not in the edition; nothing measured on it'); continue
                    PERF[pid] = perf_of(pg, pid)
                    print(f"{pid} phone motion: LCP {PERF[pid]['lcp']:.0f} ms, longest task {PERF[pid]['lt']:.0f} ms ({PERF[pid]['n']} long tasks over 50 ms), on a fresh load from the local server")
                pg.evaluate("location.hash = 'home'"); ready(pg)
                # P93 follow-up (Pedro, 4 Nov 2026, 20:16: "The animations dont work, at least on mobile"): at 120 s a sweep the
                # move ran, at 0.6 px/s at most, and read as still. The move must be seen and still be slow. S-NAV1 step D: the
                # peak speed of the furthest-moving point of a line in the home's frame at 390 px (its distance from its core
                # times its d times --topo-grow, over --topo-breath; CSS ease-in-out peaks at 1.6 times the average), between 2
                # and 12 px/s; and an outer line must have moved between two reads 2 s apart
                amp, fw, fh = pg.evaluate(SWELL_AMP_JS, '#home .hhome > .topo')
                v = 1.6 * amp / (BTIME / 1000)
                sel = "[...document.querySelectorAll('#home .hhome > .topo .topo-tall path')].find(p => +getComputedStyle(p).getPropertyValue('--d') === 1)"
                m0 = pg.evaluate(f"getComputedStyle({sel}).transform"); pg.wait_for_timeout(2000)
                m1 = pg.evaluate(f"getComputedStyle({sel}).transform")
                print(f"home phone motion: the swell peaks at {v:.1f} px/s at its furthest-moving point in the frame ({fw} x {fh} px frame, {amp:.1f} px each way, the outermost lines to {1 + GROW:g} over {BTIME / 1000:g} s); an outer line moved in 2 s: {m0 != m1}")
                if not 2 <= v <= 12: fails.append(f"home phone motion: the swell peaks at {v:.1f} px/s, outside 2 to 12 px/s (seen, and still slow; Pedro, 5 Nov 2026: \"it could be faster\")")
                if m0 == m1: fails.append('home phone motion: the outer lines did not move in 2 s')
            for theme in ('dark', 'light'):
                if theme == 'light': pg.evaluate(f"localStorage.setItem('{THEME_KEY}', 'light'); document.documentElement.setAttribute('data-theme', 'light')")
                pg.evaluate("location.hash = 'new'"); ready(pg); pg.evaluate("location.hash = 'home'"); ready(pg); pg.wait_for_timeout(200)   # the home shown afresh, each drawing at its own phase, before any pose
                check_topo(pg, 'home', f'{name} motion {theme}', fails, EXPECT, motion=True)
                check_home(pg, name + (' motion' if theme == 'dark' else ' motion light'), fails, EXPECT, motion=True)
                if theme == 'dark': check_harea(pg, name + ' motion', fails)   # S-NAV2 step A: one area word at a time, at every viewport
                for p_ in POSES:
                    pose(pg, p_, 1500)
                    check_topo(pg, 'home', f'{name} motion {theme} pose {p_:g}', fails, EXPECT, motion=True, phase=False)
                pg.evaluate("() => document.getAnimations().forEach(a => a.play())")
                for pid in TOPO_PAGES + NONE_PAGES:
                    pg.evaluate(f"location.hash = '{pid}'"); ready(pg); pg.wait_for_timeout(250)
                    check_topo(pg, pid, f'{name} motion {theme}', fails, EXPECT, motion=True)
                    if pid in TOPO_PAGES:
                        lows = []
                        for p_ in POSES:
                            pose(pg, p_)
                            check_topo(pg, pid, f'{name} motion {theme} pose {p_:g}', fails, EXPECT, motion=True, phase=False)
                            lows.append(texts_contrast(pg, pid, f'{name} motion {theme}', fails, f' pose {p_:g}'))
                        pg.evaluate("() => document.getAnimations().forEach(a => a.play())")
            ctx.close()
        # S-NAV2 step D: at 1024 x 768 and 1920 x 1080 the home with motion allowed (its layer, its texts, the area line's
        # cycle); the course and area pages' poses stay at the widths above
        for name, w, h, mobile in NEW_VIEWPORTS:
            ctx, pg, _ = new_page(p, br, errors, name + ' motion', w, h, mobile, motion=True)
            pg.evaluate("location.hash = 'new'"); ready(pg); pg.evaluate("location.hash = 'home'"); ready(pg); pg.wait_for_timeout(200)
            check_topo(pg, 'home', f'{name} motion', fails, EXPECT, motion=True)
            check_home(pg, name + ' motion', fails, EXPECT, motion=True)
            check_harea(pg, name + ' motion', fails)
            ctx.close()

        if SHOTS:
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
    errs = [e for e in errors if 'fonts.g' not in e]
    if errs: fails.append('console errors: ' + ' | '.join(errs[:5]))
    site_check.check_repo(fails)
    if fails: print(f'{SCOPE.mode}\nverify-hashes.json: not written (a failed run marks no page as checked)')
    else:   # S-DEC4: only a passed run records the pages' sources as checked
        SCOPE.save(); print(f'{SCOPE.mode}\nverify-hashes.json: edition {EDITION} recorded, {len(SCOPE.pages_now)} pages')
    print('\n'.join('FAIL ' + f for f in fails) if fails else 'ALL CHECKS PASSED')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
