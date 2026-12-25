# What the checks hold the site to

`cd kit && python3 verify.py` runs them (`kit/verify.py` says in what order). This text stood in the docstring of
`verify.py` until the restructure C5; the function names in it (`check_nav` and the rest) are the old names, and the
table says where each check is now.

| Old name | Now |
|---|---|
| `check_coming`, `check_site_log`, `check_figures` | `kit/tests/{coming,site-log,figures}.spec.ts` |
| `check_panels`, the drawer loop, `check_contrast` | `kit/tests/sweep.spec.ts` |
| `check_reading`, `check_split`, `check_split_md`, `check_seps`, `check_reliefs`, `check_pause` | `kit/tests/{reading,split,seps,reliefs,pause}.spec.ts` |
| `check_phone_figures`, `check_matrix_320`, `check_phone_lines`, `check_phone_scatters` | `kit/tests/phone-figures.spec.ts` |
| `check_nav`, `check_history`, `check_debug`, `check_topbar`, `check_layouts`, the walk and the column blocks of `main` | `kit/tests/{nav,history,debug,topbar,layouts,walk,columns}.spec.ts` |
| `check_frames` | `kit/tests/frames.spec.ts` (full run only) |
| `check_home`, `check_new`, `check_topo`, `check_tiles`, `check_area`, `check_harea`, `check_swell`, the load measure | `kit/tests/{home,topo,motion,swell,perf}.spec.ts` |
| `check_phone_identity` | `kit/tests/phone.spec.ts` (full run only; since C5 S6 against the merge base with `origin/main`, boxes and styles, not pixels) |
| the checks with no browser | `kit/site_check.py` |

A scoped run checks at rest, at 390 and 1280 px, the home, What's new and its own pages; the navigation and layout
tests (but for `smoke.spec.ts`, home to unit and back), the motion passes, the swell and the load measure are in a full
run only. The full matrix of viewports and themes is on a sample of pages (each spec file says which).

## The checks

The checks that need no browser (the split on disk, figure keys and rules, opening notes, the outline library, the plain
words of the Backlog and Changelog pages, private terms, index_check, the rot check) are in kit/site_check.py since
restructure C5; `verify.py` runs them too, and `python3 check.py --site` runs them alone in seconds. 
S-DEC4 (20 Nov 2026), verify by scope (kit/verify_scope.py): the default run checks only the pages whose sources changed
since the edition's last passed run, recorded in kit/verify-hashes.json, plus the home, What's new, the Changelog and
the Backlog, and runs every edition-wide check (files and the shell, figure keys, opening notes, figure rules, the
split, the smoke of the navigation, the home at every width with and without motion,
private terms, index_check, the rot check). A page's sources are its built section and fetched file and the course files
the checks hold it against (verify_scope.py says which). A change to kit/*.py, kit/shell.js, kit/shell.css, kit/lib/,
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
and its frame scrolls to the whole drawing; the cue line shows exactly on the frames that overflow (phone and desktop).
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
The ear and the keyboard (backlog 67, 25 Dec 2026; the end of reading.spec.ts), in every run: in a copy box an element with
role="status" is there and empty before a copy, says what the button says, "copied" or "selected, copy manually", and is empty
again; next, back and the list of sections put the focus on the heading of the section, in view, with the ring of the site;
each figure and table that is wider than the screen is a stop for the Tab key with the role group and a name of its own words (on every page of the run), the arrows scroll it, and one that
fits is no stop.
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
Last, index_check.py: docs/courses-index.md against the syllabi, provenance, the vault and the data files (A5).
Then rot_check.py (P30-F11, P30-F16): kit/shell.css is design/theme.css with design/tokens.css, no live instruction names a retired thing, and
every staleness date past or due within 30 days is printed as a warning.
