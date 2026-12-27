"""The checks of the built site that need no browser (restructure C5; they were in verify.py).

python3 check.py --site [--edition NAME]      this file, in a few seconds
verify.py imports it and runs the same functions before and after its browser checks.

The split on disk and the size table (check_files), figure keys (P52), opening notes (P73), figure rules (P58, P63, P79,
P50, P84), the outline library and the relief mapping (P95, P96, S-NAV1 step G), the blocks that must stop the build
(P55), the plain words of the Backlog and Changelog pages (S-PAGES), the page ids (LE-4), the open elements (LE-dates), the privacy
page and what it says of the site (PV-9), index_check, private terms and the rot check.
It reads the built site and the sources; it builds nothing."""
import sys, json, pathlib, re, html as H
from html.parser import HTMLParser
import index_check, pack, privacy, private_terms, rot_check
from courses import COURSES, THEMES, EDITIONS, DEFAULT_EDITION, LOG_AREAS, brand, sub_pages as _sub_pages

ALL_COURSES = list(COURSES)   # S-DEC4: every course of the repo, before the edition's filter below (the relief library serves them all)
# P70: --edition checks an edition's folder the same way, over the courses and pages it holds (default: the full site,
# the first edition in catalog.toml `edition_order`)
EDITION = sys.argv[sys.argv.index('--edition') + 1] if '--edition' in sys.argv else DEFAULT_EDITION
if EDITION not in EDITIONS:
    raise SystemExit(f'no edition {EDITION!r} in courses.py EDITIONS: {", ".join(EDITIONS)}')
ED = EDITIONS[EDITION]
# S-DEC3: the edition's brand (brands/<name>.toml): the site name the pages carry and the theme's localStorage key
SITE_NAME = brand(EDITION)['name']
THEME_KEY = brand(EDITION)['storage']['theme']
SITE_JSON = json.dumps(SITE_NAME)
OMIT = set(ED['omit'])
if ED['courses'] is not None:
    COURSES = [c for c in COURSES if c['id'] in ED['courses']]
    _tracks = {c.get('theme') for c in COURSES} | {tr for c in COURSES for tr, _ in c.get('tracks', {}).values()}
    THEMES = [t for t in THEMES if t['id'] in _tracks]

import viz, viz_examples

viz.set_metrics(brand(EDITION))   # P-DEC5: the brand's font metrics, as build.py draws with them

PRIVATE = [c['id'] for c in COURSES if c.get('private')]

R = pathlib.Path(__file__).resolve().parent
SITE = R / ED['site']
SHELL_MAX = round(1024 * 1024 * 1.02)   # A2: the shell stays under 1 MB, with a 2% margin (Pedro, 13 Dec 2026: 2,186 bytes over the bare limit stopped a landing)

# S-DEC4 (20 Nov 2026): no course is named in this file. The checks that open a given course's pages read them from the
# edition's own courses (courses/<id>/course.toml): its family, prefix, home and syllabus ids, number, short name and
# label, its tracks (a markdown course's sub-courses), `unit_key`, and three keys kept for the checks: `private` (a
# course of the owner's own, not public: its pages are left out of an edition's private-terms check, P-DEC13),
# `reliefs` (its pages draw object reliefs from design/outlines; was REL_COURSES) and `verify_sample` (its homes are the
# ones the per-page passes sample: topography, motion, shots; an edition holding none samples every course; a full run
# checks every course's drawer, P-DEC14).
# A check that needs a property the edition's courses lack prints what it leaves out and why.
def sub_pages(c):
    """A course's home pages: a history course's one home; a markdown course's one per sub-course (its tracks key),
    <prefix or id>-<key> (build.py md_courses)."""
    return _sub_pages(c)

VX_KINDS = 16  # the examples page carries one figure per kind: four from A8, seven for the IA course (V1), four data kinds

VX_FIGS = VX_KINDS + len(viz_examples.CASES)   # then one hard case per drawing fault P55 fixed

# P95 (8 Nov 2026) · the object reliefs: the library (design/outlines/) and every page uses.json maps
OUTL = R.parent / 'design' / 'outlines'

REL_FIELDS = ('id', 'file', 'depicts', 'courses', 'keywords', 'source', 'author', 'licence', 'licence_url', 'credit', 'texts')

REL_COURSES = tuple(p for c in ALL_COURSES if c.get('reliefs') for p in sub_pages(c))   # S-DEC4: course.toml `reliefs`, every course of the repo (the library serves them all)

# S-PAGES (15 Nov 2026) · the Backlog and Changelog pages: a plain overview by area, rendered from docs/site-log.md alone
SL_AREAS = [a[0] for a in LOG_AREAS] + [brand(EDITION)['log_area'][0]]   # S-DEC4: catalog.toml `log_areas` (courses.LOG_AREAS), as build.py reads them   # S-DEC3: the site's own area from the brand   # S-SP0: course SP; S-SPORTS (19 Nov 2026): Coaching renamed Sports; S-SCE0: course SCE

# the engine's words, which the two pages leave out (a unit's own title, such as "Agents" or "Prompting", is content)
SL_PLAIN = re.compile(r'\b(Opus|Fable|Sonnet|Haiku|subagents?|(?:fresh|isolated|writer|checker|filer|applier|correction) agents?|'
                      r'agent contexts?|audit\w*|tokens?|chats?|backlog rows?|mirrors?|Corrections section|next prompt)\b'
                      r'|\b[\w/-]+\.(?:py|md|json|css|js|sh|txt)\b', re.I)

def site_log_rows():
    """docs/site-log.md's two tables, as build.py reads them: Next [(n, code, area, text)], Done [(iso, code, area, text)]."""
    nxt, done, sec = [], [], None
    for ln in (R.parent / 'docs' / 'site-log.md').read_text(encoding='utf-8').split('\n'):
        if ln.startswith('## '):
            sec = ln[3:].strip(); continue
        if sec in ('Next', 'Done') and ln.startswith('|') and not ln.startswith('|---'):
            c = [x.strip() for x in ln.strip().strip('|').split('|')]
            if c[0] not in ('#', 'Date'):
                (nxt if sec == 'Next' else done).append(tuple(c))
    return nxt, done



def check_files(fails):
    """The split on disk: every stub's file exists, nothing in academy/ is unreferenced, the shell is under 1 MB, and
    README.md's size table is the one build.py would write for these files."""
    shell = (SITE / 'index.html').read_text()
    heads = re.findall(r'<section class="panel[^"]*"[^>]*>', shell)
    srcs = [m.group(1) for h in heads for m in [re.search(r' data-src="([^"]+)"', h)] if m]
    # every report and syllabus panel, a markdown course's briefs and bibliography pages, every course home (P22 the
    # history homes; P93 the markdown ones, whose unit tiles and topography would have filled the shell) and every
    # course's "How it was built" page leave the shell (A2, P20, P22, A4, P93)
    must = [h for h in heads if ' data-kind="report"' in h or ' data-kind="syllabus"' in h or re.search(r' id="(briefs-[a-z]+|[a-z-]+-briefs|[a-z-]+-bibliography|[a-z-]+-built)"', h)
            or ' data-kind="course"' in h or ' id="viz-examples"' in h or ' id="new"' in h or ' id="changelog"' in h or ' id="backlog"' in h]   # G-0: the changelog too; P-SHELL1: the backlog too   # P91: What's new is fetched too; P93: every course home, a markdown course's too
    kept = [h[:80] for h in must if ' data-src="' not in h]
    if kept: fails.append(f'split: {len(kept)} panels should be fetched but are in the shell: {kept[:2]}')
    if len(srcs) != len(must): fails.append(f'split: {len(must)} panels should be fetched but {len(srcs)} carry data-src')
    noanch = [h[:80] for h in must if ' data-src="' in h and ' data-kind="report"' not in h and ' data-anchors="' not in h]
    if noanch: fails.append(f'split: fetched panels without data-anchors: {noanch[:2]}')
    stubs = re.findall(r'(<section class="panel[^"]*"[^>]* data-src="[^"]+"[^>]*>)(.*?)</section>', shell, re.S)
    for h in heads:                                          # P24 (16 Nov 2026): every How-it-was-built page says its audit files are private
        m = re.search(r' id="([a-z0-9-]+-built)"[^>]* data-src="([^"]+)"', h)
        if m and (SITE / m.group(2)).exists():
            pg = (SITE / m.group(2)).read_text(); i, j = pg.find('data-private=""'), pg.find(brand(EDITION)['repo'] + '/')   # S-DEC3: the brand's repo link base
            if i < 0 or (j >= 0 and j < i):
                fails.append(f'{m.group(1)}: no line saying its audit files are private above its first file link (P24)')
    full = [h for h, body in stubs if body.strip()]
    if full: fails.append(f'split: {len(full)} stubs still hold content: {full[0][:80]}')
    on_disk = sorted(str(f.relative_to(SITE)) for f in SITE.rglob('*.html') if f.name != 'index.html')
    fetched = [x for x in on_disk if x != privacy.FILE]   # PV-9: the privacy page is a document of its own (check_privacy), no part of the shell
    missing = sorted(set(srcs) - set(fetched)); orphans = sorted(set(fetched) - set(srcs))
    if missing: fails.append(f'split: {len(missing)} fetched files missing: {missing[:3]}')
    if orphans: fails.append(f'split: {len(orphans)} files in academy/ no stub fetches: {orphans[:3]}')
    if any(re.search(r'<(style|script|html|body)\b', (SITE / x).read_text(), re.I) for x in fetched): fails.append('split: a fetched file carries a style, script or document tag')
    size = len(shell.encode())
    if size >= SHELL_MAX: fails.append(f'split: shell is {size:,} bytes, over the 1 MB limit')
    by = {}
    for x in on_disk:
        by.setdefault(x.split('/')[0] if '/' in x else '.', []).append((len((SITE / x).read_bytes()), x))   # V1: root pages under ./
    table = re.search(r'<!-- sizes:start -->\n(.*?)<!-- sizes:end -->', (R / 'README.md').read_text(), re.S) if EDITION == DEFAULT_EDITION else True
    kb = lambda n: f'{n / 1024:,.0f} KB' if n < 1024 * 1024 else f'{n / 1024 / 1024:.2f} MB'
    if not table: fails.append('README.md has no size table (sizes:start/sizes:end)')
    elif table is True: print(f'edition {EDITION}: no size table (README.md keeps the default edition\'s)')
    else:
        rows = {r.split(' | ')[0].strip('| '): r for r in table.group(1).splitlines()}
        want = {'Shell (`index.html`)': f'| 1 | {kb(size)} | {kb(size)} |'}
        for ctx, fs in by.items():
            want[next((k for k in rows if f'(`{ctx}/`)' in k), ctx)] = f'| {len(fs)} | {kb(sum(n for n, _ in fs))} | {kb(max(fs)[0])} | largest `{max(fs)[1]}`'
        bad = [k for k, v in want.items() if k not in rows or v not in rows[k]]
        if bad: fails.append(f'README.md size table does not match the files: {bad} (rebuild)')
    vx = SITE / 'viz-examples.html'   # V1: the figure examples page, one figure of every kind in viz.py
    if 'figures' in OMIT:
        if vx.exists(): fails.append(f'edition {EDITION}: viz-examples.html is built though the edition leaves it out')
    elif not vx.exists(): fails.append('viz-examples.html: missing (viz_examples.py, run from build.py)')
    else:
        nfig = len(re.findall(r'<figure class="viz ', vx.read_text()))
        if nfig != VX_FIGS: fails.append(f'viz-examples.html: {nfig} figures, expected {VX_FIGS}')
        print(f'viz-examples.html: {nfig} figures')
    big = max((n, x) for fs in by.values() for n, x in fs)
    print(f'split: shell {size / 1024:,.0f} KB (limit 1,024 KB), {len(on_disk)} fetched files in {len(by)} folders, largest {big[1]} {big[0] / 1024:,.0f} KB')
    for ctx, fs in by.items():
        print(f'  {ctx + "/":10} {len(fs):3} files {sum(n for n, _ in fs) / 1024:7,.0f} KB, largest {max(fs)[1]} {max(fs)[0] / 1024:,.0f} KB')

# P58 (30 Oct 2026): the drawing faults the Greek retrofit's checkers met, read from every built figure on every page
# (the shell and each fetched file), so a figure that would show one fails the build. See viz.py's P58 contract.
QUAL = re.compile(r'(?:^|[\s(\[])(c\.|ca\.|by|after|before|from|until)$', re.I)

TEXT_RE = re.compile(r'<text class="([\w-]+)" x="([-\d.]+)" y="([-\d.]+)"[^>]*>(.*?)</text>', re.S)

def _texts(svg):
    return [(m.group(1), float(m.group(2)), float(m.group(3)), H.unescape(re.sub(r'<[^>]+>', '', m.group(4)))) for m in TEXT_RE.finditer(svg)]

def _year(t):
    """A tick label as a signed year (P63): 750 BC or 750 BCE is -750, AD 14 or 14 CE is 14, 1453 is 1453."""
    m = re.fullmatch(r'(\d+) (BC|BCE)', t.strip()) or re.fullmatch(r'(?:AD )?(\d+)(?: CE)?', t.strip())
    return None if not m else -int(m.group(1)) if m.re.pattern.endswith('BCE)') else int(m.group(1))

PHONE_FRAME = 358                                      # P79: a 390 px phone's figure frame (16 px gutters)

def figure_rules(page, name):
    """The P58 faults (and P63's date lines) in one built page's figures, as messages (empty when it has none)."""
    bad, n = [], 0
    prose = re.sub(r'<figure class="viz.*?</figure>', '', page, flags=re.S)
    prose = re.sub(r'<div class="process">.*?<div class="pager">', '', prose, flags=re.S)   # P68: the text, not its sources
    bce = len(re.findall(r'\bBCE\b', prose)) > len(re.findall(r'\bBC\b', prose))
    for m in re.finditer(r'<figure class="viz viz-([\w-]+)[^"]*">(.*?)</figure>', page, re.S):
        kind, svg = m.group(1), m.group(2); n += 1
        where, tx = f'{name} figure {n} ({kind})', _texts(svg)
        if kind == 'timeline':
            for (c1, x1, y1, t1), (c2, x2, y2, t2) in zip(tx, tx[1:]):
                if c1 == c2 == 'viz-label' and x1 == x2 and 0 < y2 - y1 < 20 and QUAL.search(t1) and re.match(r'[(\[]?\d', t2):
                    bad.append(f'{where}: a wrapped event label parts "{t1.split()[-1]}" from its number ("{t1}" / "{t2}")')
            for i, (c, x, y, t) in enumerate(tx):
                if c != 'viz-date':
                    continue
                lab = ' '.join(t2 for c2, x2, y2, t2 in tx[i + 1:i + 8] if c2 == 'viz-label' and x2 == x and 0 < y2 - y < 100)
                if any(g.group(1) in t and 'c.' not in t for g in re.finditer(r'\bc\.\s?(\d+)', lab)):
                    bad.append(f'{where}: the date line "{t}" drops the "c." its label keeps ("{lab}"): give the event "date"')
                if re.search(r'\(c\.\)|\(date approx', lab) and 'c.' not in t:
                    bad.append(f'{where}: the label "{lab}" marks its date approximate because the date line cannot: give the event "date"')
                if any(g.group(1) in t and '/' not in t for g in re.finditer(r'\b(\d+)/(\d+)', lab)):
                    bad.append(f'{where}: the date line "{t}" drops the split year its label keeps ("{lab}"): give the event "date"')
            # P63 (1 Nov 2026): a date line names the year its dot stands at (read from the tick labels), or a century or
            # span of years that contains it; the year is never printed where the text gives only a century.
            ticks = [(x, _year(t)) for c, x, y, t in tx if c == 'viz-ticklabel' and _year(t) is not None]
            if len({x for x, _ in ticks}) >= 2:
                (xa, ya), (xb, yb) = ticks[0], ticks[-1]
                for cx, t in re.findall(r'<circle class="viz-dot[^"]*" cx="([-\d.]+)"[^>]*/>\s*<text class="viz-date"[^>]*>(.*?)</text>', svg):
                    at = ya + (float(cx) - xa) * (yb - ya) / (xb - xa)
                    t = H.unescape(re.sub(r'<[^>]+>', '', t))
                    if not any(viz.date_names(t, round(at) + k) for k in (-1, 0, 1) if round(at) + k):
                        bad.append(f'{where}: the date line "{t}" names neither the year its dot stands at ({round(at)}) nor a century or span that contains it')
        if kind == 'timeline' and 'viz-span ' in svg:         # P84 (16 Nov 2026): a span is a period on the axis, not a key
            ax = re.search(r'<line class="viz-axis" x1="[-\d.]+" y1="([-\d.]+)"', svg)
            guides = [(float(a), float(b)) for a, b in re.findall(r'<line class="viz-spanend" x1="([-\d.]+)" y1="[-\d.]+" x2="[-\d.]+" y2="([-\d.]+)"', svg)]
            groups = re.findall(r'<g data-span="(-?\d+) (-?\d+)" data-text="([^"]*)">(.*?)</g></g>', svg, re.S)
            if len(groups) != svg.count('class="viz-span '):
                bad.append(f'{where}: a span drawn without its data-span group (rebuild with the P84 viz.py)')
            for a, b, want, inner in groups:
                got = ' '.join(t for c, x, y, t in _texts(inner) if c in ('viz-spanlabel', 'viz-spanside'))
                if got != H.unescape(want):
                    bad.append(f'{where}: the span {a} to {b} is labelled {got!r}, not {H.unescape(want)!r}')
                if not viz.span_names(got, a, b):
                    bad.append(f'{where}: the span label {got!r} does not carry its years ({a} to {b})')
                r = re.search(r'<rect class="viz-span[^"]*" x="([-\d.]+)" y="[-\d.]+" width="([-\d.]+)"', inner)
                x1, x2 = float(r.group(1)), float(r.group(1)) + float(r.group(2))
                for gx in (x1, x2):
                    if not ax or not any(abs(g - gx) < 2 and abs(y2 - float(ax.group(1))) < 0.2 for g, y2 in guides):   # round 2: an abutting bar stops 1.5 short of its guide
                        bad.append(f'{where}: the span {got!r} has no guide from its end at {gx:.0f} to the axis')
        if kind == 'timeline':                               # P58 (by eye): no stem runs through another event's text
            import viz as V
            stems = [(float(a), float(b), float(c)) for a, b, c in re.findall(r'<line class="viz-stem" x1="([-\d.]+)" y1="([-\d.]+)" x2="[-\d.]+" y2="([-\d.]+)"', svg)]
            for c, x, y, a, t in re.findall(r'<text class="viz-(label|date)" x="([-\d.]+)" y="([-\d.]+)" text-anchor="(\w+)">(.*?)</text>', svg):
                x, y, t = float(x), float(y), H.unescape(re.sub(r'<[^>]+>', '', t))
                w = V._tw(t, 12, 'sans') if c == 'label' else V._tw(t, 10.5, 'mono')
                x0 = {'start': x, 'middle': x - w / 2, 'end': x - w}[a]
                if any(x0 + 1 < sx < x0 + w - 1 and y1 < y - 4 < y2 for sx, y1, y2 in stems):
                    bad.append(f'{where}: a stem runs through the text "{t}"')
        if kind == 'tree':                                   # P79: a tree wider than its phone frame opens on its root
            wv = float(re.search(r'viewBox="0 0 ([\d.]+)', svg).group(1))
            if wv > PHONE_FRAME:
                nodes = [tuple(map(float, r)) for r in re.findall(r'<rect class="viz-node[^"]*" x="([-\d.]+)" y="([-\d.]+)" width="([\d.]+)"', svg)]
                rx, ry, rw = min(nodes, key=lambda r: (r[1], r[0]))
                x0 = re.search(r'<svg [^>]*?data-x0="([\d.]+)"', svg); xr = re.search(r'<svg [^>]*?data-xr="([\d.]+)"', svg)
                at = min(wv - PHONE_FRAME, max(0, float(x0.group(1)) - 12 if x0 else 0, float(xr.group(1)) - PHONE_FRAME if xr else 0))
                if not (at - 0.5 <= rx and rx + rw <= at + PHONE_FRAME + 0.5):
                    bad.append(f'{where}: a {wv:.0f}-unit tree opens its {PHONE_FRAME}-unit phone frame at {at:.0f}, but its root box spans '
                               f'{rx:.0f} to {rx + rw:.0f}: the first screen shows no root (P79: data-xr)')
                elif not any(at < x + w and x < at + PHONE_FRAME for x, y, w in nodes if y > ry):
                    bad.append(f'{where}: the phone frame opens on the root alone, with no box of a lower level in view')
        if kind in viz.X0_KINDS:                             # P50: a centred drawing names where it starts
            lft, x0 = viz._left(svg), re.search(r'<svg [^>]*?data-x0="([\d.]+)"', svg)
            if lft is not None and lft - 8 > 12 and (not x0 or abs(float(x0.group(1)) - (lft - 8)) > 2):
                bad.append(f'{where}: the drawing starts at {lft:.0f} but the svg ' + (f'names data-x0="{x0.group(1)}"' if x0 else 'carries no data-x0') + ', so a phone frame opens on the margin')
        if bce and kind in ('timeline', 'range') and any(c in ('viz-date', 'viz-ticklabel', 'viz-value') and re.search(r'\b(BC|AD)\b', t) for c, x, y, t in tx):
            bad.append(f'{where}: BC/AD in a figure on a page whose prose writes BCE/CE: set "era": "BCE"')
        if kind == 'range':
            rows = re.split(r'<g data-row="\d+">', svg)[1:]
            if not rows:
                bad.append(f'{where}: a range drawn without its rows (rebuild with the P58 viz.py)')
            for r in rows:
                vals = [t.split(' · ')[0] for c, x, y, t in _texts(r) if c == 'viz-value']
                dup = sorted({v for v in vals if vals.count(v) > 1})
                if dup:
                    bad.append(f'{where}: one range row prints {dup[0]!r} {vals.count(dup[0])} times')
            for e in re.finditer(r'<g data-end="([-\d.]+)"><g data-box=""><rect class="viz-lblbg" x="([-\d.]+)" y="[-\d.]+" width="([-\d.]+)"', svg):
                ex, px, pw = map(float, e.groups())
                if not px - 0.6 <= ex <= px + pw + 0.6:
                    bad.append(f'{where}: a range end label ({px:.0f} to {px + pw:.0f}) does not sit under its end at {ex:.0f}')
            bad += [f'{where}: "{t}": a word unit takes the singular for 1' for c, x, y, t in tx if c == 'viz-value' and re.match(r'1 [a-z]*[^s]s\b', t)]
        if kind == 'objects':
            if svg.count('class="viz-lblbg"') != len(re.findall(r'<g data-box="" data-text=', svg)):
                bad.append(f'{where}: a link label drawn without its data-text, so its lines cannot be checked (rebuild with the P58 viz.py)')
            for g in re.finditer(r'<g data-box="" data-text="([^"]*)">(.*?)</g>', svg, re.S):
                want = ' '.join(H.unescape(g.group(1)).split())
                got = ' '.join(t for c, x, y, t in _texts(g.group(2)) if c == 'viz-linklabel')
                if ' '.join(got.split()) != want:
                    bad.append(f'{where}: the link label {want!r} is cut across lines as {got!r}')
        if kind == 'tree':
            vb = re.search(r'viewBox="0 0 ([\d.]+) ', svg)
            xs = [(float(a), float(w)) for a, w in re.findall(r'<rect class="viz-node[^"]*" x="([-\d.]+)" y="[-\d.]+" width="([\d.]+)"', svg)]
            if vb and xs:
                W_, lo, hi = float(vb.group(1)), min(a for a, w in xs), max(a + w for a, w in xs)
                if hi - lo < W_ - 24 and abs(lo - (W_ - hi)) > 1.5:
                    bad.append(f'{where}: a narrow tree is not centred (margins {lo:.0f} and {W_ - hi:.0f})')
    return bad, n

def check_viz_keys(fails):
    """P52 (1 Nov 2026): every ```viz block in the vault of each markdown course, every figure declaration in a history
    report, every course home figure in courses.py and every block on the examples page carries only the keys
    viz.VIZ_KEYS documents for its kind (a typo or an undocumented key is a figure that does not draw what it says),
    and rendering a block leaves it as it was (viz.render works on a copy)."""
    bad, n = [], 0
    def one(where, d, kind=None):
        nonlocal n
        n += 1
        if kind: d.setdefault('kind', kind)
        bad.extend(f'{where}: {b}' for b in viz.check_keys(d))
    for c in COURSES:
        if (R.parent / c['vault']).is_dir():     # P71-3: a history course's reports are vault Markdown too
            for f in sorted((R.parent / c['vault']).glob('*.md')):
                for i, m in enumerate(viz._FENCE.finditer(f.read_text()), 1):
                    one(f'{c["vault"]}/{f.name} block {i}', json.loads(m.group(1)))
        if c.get('figure'): one(f'courses.py {c["id"]} figure', json.loads(json.dumps(c['figure'])))
    for key, *_, block in viz_examples.EXAMPLES + [(k, w, b) for k, w, b in viz_examples.CASES]:
        before = json.dumps(block, sort_keys=True)
        one(f'viz-examples {key}', json.loads(before)); viz.render(block)
        if json.dumps(block, sort_keys=True) != before: bad.append(f'viz-examples {key}: viz.render changed the block it was given')
    fails += ['figure keys: ' + b for b in bad[:20]]
    print(f'figure keys (P52): {n} blocks read, {len(bad)} undocumented keys')

def check_notes(fails):
    """P73 (1 Nov 2026): a markdown unit's text before its first heading is read at the end, in its own closed accordion,
    "The writer's opening note" (#<pid>-note), between Sources and "How this unit was made": present, closed and
    holding that text on every unit that has an opening, absent on one that has none; section 1 no longer carries it."""
    bad, have, none = [], 0, 0
    for c in COURSES:
        if c['family'] != 'markdown' or not (R.parent / c['vault']).is_dir(): continue
        for f in sorted((R.parent / c['vault']).glob('*.md')):
            src = f.read_text()
            m = re.match(r'---\n(.*?)\n---\n', src, re.S)
            if not m: continue
            code = re.search(r'^code:\s*(\S+)', m.group(1), re.M)
            if not code: continue
            built = list(SITE.glob(f'*/read-{code.group(1).lower()}.html'))
            if not built: continue
            pid, page = 'read-' + code.group(1).lower(), built[0].read_text()
            opening = re.sub(r'^#\s.*$', '', src[m.end():].split('\n## ', 1)[0], flags=re.M).strip()
            words = ' '.join(re.sub(r'[*_`\[\]()]', '', opening).split()[:6])
            note = re.search(rf'<details class="acc note"( open)? id="{pid}-note">(.*?)</details>', page, re.S)
            order = [x for x in re.findall(r'<details class="acc (src|note|made)"', page)]
            if opening:
                have += 1
                if not note: bad.append(f'{pid}: the opening note is missing'); continue
                if note.group(1): bad.append(f'{pid}: the opening note is open by default')
                if order != ['src', 'note', 'made']: bad.append(f'{pid}: the accordions run {order}, expected Sources, the note, How this unit was made')
                body = re.sub(r'<[^>]+>', '', note.group(2))
                if words and ' '.join(re.sub(r'[*_`\[\]()]', '', H.unescape(body)).split()).find(words.split()[0]) < 0:
                    bad.append(f'{pid}: the opening note does not hold the unit\'s opening ("{words}…")')
                sec0 = re.search(r'<section class="sec" data-step="0">(.*?)</section>', page, re.S)
                if sec0 and not sec0.group(1).lstrip().startswith('<h2'):
                    bad.append(f'{pid}: section 1 still opens on text before its heading')
            else:
                none += 1
                if note: bad.append(f'{pid}: an opening note on a unit with no opening')
    fails += ['opening note: ' + b for b in bad]
    print(f'opening notes (P73): {have} units with an opening, each with its closed note after Sources; {none} without, none shown')

def check_figure_rules(fails):
    bad, n = [], 0
    for f in [SITE / 'index.html'] + sorted(x for x in SITE.rglob('*.html') if x.name != 'index.html'):
        b, k = figure_rules(f.read_text(), str(f.relative_to(SITE))); bad += b; n += k
    fails += ["figure rules: " + b for b in bad[:20]]
    print(f'figure rules (P58): {n} built figures read, {len(bad)} faults')

def relief_pages():
    """(library, reading pages on disk {id: html}, the pages uses.json maps in this edition)."""
    import mdcourse
    lib = json.loads((OUTL / 'outlines.json').read_text())
    pages = {}
    shell = (SITE / 'index.html').read_text()
    for m in re.finditer(r'<section class="panel[^"]*" id="([^"]+)"[^>]*data-kind="report"[^>]*data-src="([^"]+)"', shell):
        pages[m.group(1)] = (SITE / m.group(2)).read_text()
    mapped = {pid: oid for pid, oid in mdcourse.USES.items() if pid in pages}
    return lib, pages, mapped

def check_relief_library(fails):
    """P95, P96: the static half of check_reliefs: the outline library, its use per course and one relief figure per mapped page."""
    import mdcourse
    lib = json.loads((OUTL / 'outlines.json').read_text())
    allowed = set(lib['allowed_licences'])
    bad, per = [], {c: 0 for c in REL_COURSES}
    for o in lib['outlines']:
        miss = [k for k in REL_FIELDS if not o.get(k)] + [k for k in ('repository', 'path', 'commit') if not o.get('source', {}).get(k)]
        if miss: bad.append(f'{o.get("id")}: no {", ".join(miss)}')
        if o.get('licence') not in allowed: bad.append(f'{o.get("id")}: licence {o.get("licence")!r} not in {sorted(allowed)}')
        if o.get('licence') not in o.get('credit', ''): bad.append(f'{o.get("id")}: the credit does not name its licence')
        for f in (o['file'], f'{o["id"]}.json'):
            if not (OUTL / f).exists(): bad.append(f'{o["id"]}: {f} missing')
        for c in o['courses']:
            per[c] = per.get(c, 0) + 1
            if not o['texts'].get(c): bad.append(f'{o["id"]}: no text of {c} names it')
    thin = {c: n for c, n in per.items() if n < 10}
    if thin: bad.append(f'the library holds fewer than ten outlines for {thin}')
    print(f'reliefs: the library holds {len(lib["outlines"])} outlines ({", ".join(f"{c} {n}" for c, n in per.items())}), {len(lib["rejected"])} rejected; licences {sorted({o["licence"] for o in lib["outlines"]})}')
    # every reading page on disk: a relief where uses.json maps one, none elsewhere
    lib_, pages, mapped = relief_pages()
    # P96: the roll-out. Every course keeps at least ten outlines in use (a course with fewer than ten reading pages, as
    # many as it has pages with a relief, each its own); every outline is in use or marked spare, not both; every
    # mapped page has its deciding sentence in uses-why.md
    if len(mapped) == len(mdcourse.USES):   # the full site, not an edition
        crs = {}
        for pid in pages:
            c = next((h['home_id'] for h in ALL_COURSES if h['family'] == 'history' and re.match(re.escape(h['prefix']) + r'\d', pid)), None) or next((k for k in REL_COURSES if (SITE / k / f'{pid}.html').exists()), None)   # a history report by its course's prefix
            crs.setdefault(c, []).append(pid)
        inuse = {}
        for c, pids in crs.items():
            if c is None:   # a course without `reliefs` (REL_COURSES) (Sport Psychology for Coaches until row G-R-SP, public-courses.md rule 10) shows no relief
                continue
            ids = {mapped[p] for p in pids if p in mapped}
            need = 10 if len(pids) >= 10 else sum(1 for p in pids if p in mapped)
            inuse[c] = len(ids)
            if len(ids) < need: bad.append(f'{c}: {len(ids)} outlines in use, fewer than {need}')
        used = set(mapped.values())
        for o in lib['outlines']:
            if o['id'] not in used and not o.get('spare'): bad.append(f'{o["id"]}: neither in use nor marked spare')
            if o['id'] in used and o.get('spare'): bad.append(f'{o["id"]}: in use and marked spare')
        why = (OUTL / 'uses-why.md').read_text()
        for pid, oid in mapped.items():
            if not re.search(r'\(`' + re.escape(pid) + r'`\) \| ' + re.escape(oid) + r' \| \d+ \| \S', why): bad.append(f'{pid}: no deciding sentence for {oid} in uses-why.md')
        print(f'reliefs: outlines in use per course {", ".join(f"{c} {n}" for c, n in inuse.items())}; {len(used)} of {len(lib["outlines"])} in use, '
              f'{sum(1 for o in lib["outlines"] if o.get("spare"))} spare; {len(mapped)} deciding sentences in uses-why.md')
    for pid, h in pages.items():
        n = h.count('<figure class="relief-fig"')
        if n != (1 if pid in mapped else 0): bad.append(f'{pid}: {n} reliefs, {"1" if pid in mapped else "none"} mapped')
    fails += ['reliefs ' + b for b in bad[:30]]
    if len(bad) > 30: fails.append(f'reliefs: {len(bad) - 30} more')

def check_relief_moves(fails):
    """S-NAV1 step G: every relief outline (level 0) of the library moves, d > 0 as the page carries it (two decimals)."""
    lib, still = json.loads((OUTL / 'outlines.json').read_text())['outlines'], []
    for o in lib:
        ls = viz.rel_lines(json.loads((OUTL / f'{o["id"]}.json').read_text())['lines'])
        n = sum(1 for ln, dl, _ in ls if ln['lv'] == 0 and not round(dl, 2) > 0)
        if n: still.append(f'{o["id"]} ({n})')
    if still: fails.append(f'swell: relief outlines that do not move (--d 0): {", ".join(still)}')
    print(f'swell: every outline of the {len(lib)} in the library moves (its outline rings at --d > 0)' if not still else f'swell: outlines held still: {still}')

def check_raises(fails):
    """P55: every block the renderer cannot draw honestly stops the build, with a message that says what to change."""
    if 'figures' in OMIT:
        return
    for what, block, want in viz_examples.RAISES:
        try:
            viz.render(json.loads(json.dumps(block))); fails.append(f'viz-examples: {what!r} drew; it must stop the build')
        except SystemExit as e:
            if want not in str(e): fails.append(f'viz-examples: {what!r} stopped with {e!s}, which does not say {want!r}')
    print(f'figures: {len(viz_examples.RAISES)} blocks stop the build as they should')

def check_site_log_words(fails):
    """S-PAGES: the Backlog panel is in the shell; both pages say no model name, engine word, file name or private term."""
    if 'backlog' in OMIT and 'changelog' in OMIT:
        return
    bad = []
    # the words, on disk: the backlog panel in the shell and the changelog page beside it
    shell = (SITE / 'index.html').read_text()
    texts = {}
    if 'backlog' not in OMIT:
        m = re.search(r'<section class="panel log slog" id="backlog".*?</section>\s*(?=<section class="panel|$)', shell, re.S)
        texts['backlog'] = m.group(0) if m else ''
        if not m: bad.append('site log: the Backlog panel (.panel.log.slog#backlog) is not in the shell')
    if 'changelog' not in OMIT:
        texts['changelog'] = (SITE / 'changelog.html').read_text() if (SITE / 'changelog.html').exists() else ''
    ft, _ = private_terms.terms()
    PT = private_terms.rx(ft)
    for pid, t in texts.items():
        plain = H.unescape(re.sub(r'<[^>]+>', ' ', t))
        for m in SL_PLAIN.finditer(plain): bad.append(f'site log: the {pid} page says "{m.group(0)}" (not plain)')
        for m in PT.finditer(plain): bad.append(f'site log: the {pid} page carries the private term "{m.group(0)}"')
    fails += bad
    print(f'site log words (S-PAGES): {len(texts)} pages read, {len(bad)} faults')

def check_unit_homes(fails):
    """LEARN-4 (25 Dec 2026): the home of a markdown course with syllabus units shows what its pack gives it, as a history
    course's home does: every unit's sentence, every part with its number, dates and sentence, and the era ribbon."""
    bad, n = [], 0
    for c in COURSES:
        if c['family'] != 'markdown':
            continue
        for sc in pack.load(c).COURSES:
            if not sc.get('sunits'):
                continue
            pid = f"{c.get('prefix', c['id'])}-{sc['key'].lower()}"
            page, n, esc = (SITE / pid / 'home.html').read_text(encoding='utf-8'), n + 1, H.escape
            want = [(f'the sentence of unit {u}', f'<p>{esc(w)}</p>') for u, w in sc.get('swhy', {}).items()]
            for num, title, us, when, ctx in sc.get('sparts', []):
                want.append((f'part {num}', f'<span>{esc(when)}</span></div><h2>{esc(title)}</h2><p>{esc(ctx)}</p>'))
            if sc.get('sparts') and page.count('<section class="part') != len(sc['sparts']):
                bad.append(f'{pid}: {page.count("<section class=" + chr(34) + "part")} parts, {len(sc["sparts"])} in the pack')
            if sc.get('era'):
                E = sc['era']
                want += [('the era title', f'<h2>{esc(E["title"])}</h2>'), ('the era note', esc(E['note']))]
                want += [(f'era {e[0]}', f'style="flex-grow:{e[2] - e[1]};--c:{e[3]}" title="{esc(e[0])}"') for e in E['eras']]
                want += [(f'tick {t}', f'<span style="left:{at}">{esc(t)}</span>') for t, at in E['ticks']]
            bad += [f'{pid}: {what} is not on the home' for what, frag in want if frag not in page]
    fails += ['course home: ' + b for b in bad]
    print(f'course homes with syllabus units: {n} read, {len(bad)} faults')


def check_evidence_key(fails):
    """LEARN-4: the History courses that grade their claims print one key: module 1's table has the grades of
    docs/evidence-key.md in their order, with its definitions and tests word for word."""
    rows = lambda t: [tuple(x.strip().strip('*') for x in l.strip().strip('|').split('|')[:3]) for l in t.split('\n') if l.startswith('|')]
    key = [r for r in rows((R.parent / 'docs' / 'evidence-key.md').read_text(encoding='utf-8')) if r[0] not in ('Grade', '---')]
    bad, n = [] if len(key) == 7 else [f'docs/evidence-key.md has {len(key)} grades, not 7'], 0
    for c in COURSES:
        if c['family'] == 'markdown' and any(sc.get('sunits') for sc in pack.load(c).COURSES):
            first = next(iter(sorted((R.parent / c['vault']).glob('??1-*.md'))), None)
            if first:
                n += 1
                got = [r for r in rows(first.read_text(encoding='utf-8')) if r[0] in {k[0] for k in key}]
                if got != key:
                    bad.append(f'{first.name}: its key is not the one of docs/evidence-key.md')
            else:
                bad.append(f'{c["id"]}: no module 1 found')
    fails += ['evidence key: ' + b for b in bad]
    print(f'evidence key: {n} courses read, {len(bad)} faults')


def check_page_ids(fails):
    """LE-4: each page of the shell has an id of its own. A link finds its page by the id, so of two pages with one id the
    second can never be opened (Egypt's and Persia's Reference were both read-reference)."""
    ids = re.findall(r'<section class="panel\b[^>]*? id="([^"]+)"', (SITE / 'index.html').read_text(encoding='utf-8'))
    bad = [f'{ids.count(i)} pages have the id {i}' for i in sorted(set(ids)) if ids.count(i) > 1]
    bad += [] if ids else ['no page found in the shell']
    fails += ['page ids: ' + b for b in bad]
    print(f'page ids: {len(ids)} pages read, {len(bad)} faults')


class _Open(HTMLParser):
    """The elements of one file that are never closed, as (tag, line)."""
    VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
    def __init__(self):
        super().__init__(); self.stack, self.left = [], []
    def handle_starttag(self, tag, attrs):
        if tag not in self.VOID: self.stack.append((tag, self.getpos()[0]))
    def handle_endtag(self, tag):
        at = next((i for i in range(len(self.stack) - 1, -1, -1) if self.stack[i][0] == tag), None)
        if at is not None: self.left += self.stack[at + 1:]; del self.stack[at:]

def check_open_elements(fails):
    """LE-dates: every element of the shell and of each fetched file is closed. The browser carries an open <code> into
    all that follows, so one placeholder written raw in a changelog line (records-<code>.md) set every later page of the
    shell in the code font and let its table words break at any letter."""
    n, bad = 0, []
    for f in sorted(SITE.rglob('*.html')):
        p = _Open(); p.feed(f.read_text(encoding='utf-8')); p.close(); n += 1
        bad += [f'{f.relative_to(SITE)} line {ln}: <{tag}> is never closed (a placeholder in a text is written &lt;{tag}&gt;)' for tag, ln in p.left + p.stack]
    fails += ['open elements: ' + b for b in bad]
    print(f'open elements: {n} files read, {len(bad)} faults')


# what makes a browser ask for something by itself: an element with an address, a stylesheet, a request of a script
_LOADS = re.compile(r'<(?:img|script|iframe|video|audio|source|track|embed|object|input|image|use|link)\b[^>]*?\s(?:src|srcset|href|xlink:href|data|poster)\s*=\s*["\']?\s*((?:https?:)?//[^"\'\s>]+)'
                    r'|@import\s+(?:url\()?["\']?((?:https?:)?//[^"\')\s]+)|url\(\s*["\']?((?:https?:)?//[^"\')\s]+)', re.I)
_ASKS = re.compile(r'\b(?:XMLHttpRequest|sendBeacon|WebSocket|EventSource|RTCPeerConnection|importScripts|serviceWorker|document\.cookie|indexedDB)\b|\bnew Image\b|\bimport\(')
_TAKES = re.compile(r'<(?:form|input|textarea|select|iframe)\b|\sping\s*=', re.I)

def privacy_faults(files, words=True):
    """What is not as the privacy page says, in {name: text} of a site's HTML and CSS files. words: the page is part of the site."""
    bad = []
    for name, t in sorted(files.items()):
        bad += [f'{name} asks another server: {next(filter(None, m.groups()))}' for m in _LOADS.finditer(t)]
        if not name.endswith('.html'): continue
        n, head = t.count(privacy.MARK), re.split(r'<(?:header|body|section|div|nav|main)\b', t, maxsplit=1)[0]
        if n != 1 or privacy.MARK not in head: bad.append(f'{name}: the mark tdm-reservation is there {n} times, or not in the head')
        bad += [f'{name} has {m.group(0).strip()!r}' for m in _TAKES.finditer(re.sub(r'<script\b.*?</script>', '', t, flags=re.S))]
        for s in re.findall(r'<script\b[^>]*>(.*?)</script>', t, re.S):
            bad += [f'{name}: its script uses {m.group(0)}' for m in _ASKS.finditer(s)]
            bad += [f'{name}: its script fetches {a!r}, not a file of the site (data-src)' for a in re.findall(r'\bfetch\(([^)]*)\)', s) if a != 'src']
    if words:
        page = files.get(privacy.FILE, '')
        body = page[page.find('<main>'):]
        got = [H.unescape(re.sub(r'<[^>]+>', '', x)) for x in re.findall(r'<(?:h1|h2|p)\b[^>]*>(.*?)</(?:h1|h2|p)>', body, re.S)]
        want = [privacy.TITLE, privacy.DATE, *(x for pair in privacy.WORDS for x in pair)]
        if got != want: bad.append(f'{privacy.FILE}: its words are not the approved ones of kit/privacy.py')
        main = files.get('index.html', '').rsplit('</main>', 1)[0]
        if not re.search(r'</section>\s*<footer class="foot"><a href="' + re.escape(privacy.FILE) + r'">[^<]+</a></footer>\s*$', main):
            bad.append(f'index.html: the foot of the pages, last in main, has no link to {privacy.FILE}')
    return bad

def check_privacy(fails):
    """PV-9 (27 Dec 2026): what privacy.html says is true of the built site. No file asks another server for anything, no form and no
    way to send, the mark that reserves the text and data mining rights in each HTML file, the approved words, a link from every page."""
    if '//' in brand(EDITION)['fonts_href']:
        print(f'privacy: the brand of edition {EDITION} takes its fonts from another server; not checked, and it has no privacy page')
        if (SITE / privacy.FILE).exists(): fails.append(f'privacy: {privacy.FILE} is built, and the page asks another server for its fonts')
        return
    files = {str(f.relative_to(SITE)): f.read_text(encoding='utf-8') for f in SITE.rglob('*') if f.suffix in ('.html', '.css')}
    bad = privacy_faults(files, privacy.has(ED))
    css = SITE / brand(EDITION)['fonts_href']
    faces = re.findall(r'url\(([^)]+)\)', css.read_text(encoding='utf-8')) if css.exists() else []
    if not faces: bad.append(f'no font named in {brand(EDITION)["fonts_href"]}')
    bad += [f'the font {x} is not in the site' for x in [*faces, 'OFL.txt'] if not (css.parent / x).is_file()]
    fails += ['privacy: ' + b for b in bad[:20]]
    print(f'privacy: {len(files)} files read, {len(faces)} fonts in the site, {len(bad)} faults')


def check_repo(fails):
    """index_check, the private terms of the edition and the rot check (standalone modules)."""
    ix = index_check.check()   # A5: docs/courses-index.md against the sources it summarises
    fails += ['courses-index.md: ' + x for x in ix]
    print('courses-index.md: ' + (f'{len(ix)} mismatches' if ix else 'matches the sources'))
    # G-0 (11 Nov 2026): no private term in a public course's vault, data folder or built pages. S-DEC4: the default
    # edition (Academy) as before, its public courses (private_terms.py with no argument); another edition over its own
    # built files (private_terms.py --edition; a `dated_lists` course's pages as academy's, P-DEC10). An edition holding
    # only courses marked `private` in their course.toml (the owner's own courses, which name him) is left out and said
    # so; a mixed edition (P-DEC13) is checked over every file but the private courses' folders, which it names, and
    # (P-DEC24) less the private courses' own text in the shell files (private_terms.private_text)
    if EDITION == DEFAULT_EDITION:
        pt = private_terms.check()
        fails += ['private term in a public course: ' + x for x in pt]
        print('private terms in the public courses: ' + (f'{len(pt)} found' if pt else 'none'))
    elif PRIVATE and len(PRIVATE) == len(COURSES):
        print(f'private terms: edition {EDITION} holds a private course ({", ".join(PRIVATE)}), which names its owner; its files are not checked (the public courses are, in the default edition)')
    else:
        fs = private_terms.text_only(private_terms.edition_files(EDITION, skip=PRIVATE))
        pt = private_terms.scan(fs)[0]
        fails += ['private term in the edition: ' + x for x in pt]
        if PRIVATE:
            print(f'private terms: edition {EDITION} holds a private course ({", ".join(PRIVATE)}), which names its owner; its pages are not checked ('
                  + ', '.join(d + '/' for c in COURSES if c['id'] in PRIVATE for d in private_terms.folders(c)) + '), nor its own text in the shell (P-DEC24: its panels, '
                  'its drawer section and every link to one of its pages: its drawer entries, its home and area tiles, its What\'s new rows, which may name '
                  'it as its course.toml and units do); every other file of the edition is, and the shell\'s own text and every public course\'s in it')
        print(f'private terms in edition {EDITION}: {len(fs)} files, ' + (f'{len(pt)} found' if pt else 'none'))
    rf, rw = rot_check.check()   # P30-F11, P30-F16 (17 Nov 2026)
    fails += ['rot: ' + x for x in rf]
    print('rot check: ' + (f'{len(rf)} failures' if rf else 'none') + ''.join('\n  warn ' + x for x in rw))

def check_built(fails):
    """The checks of the built files, in verify.py's order."""
    check_files(fails)
    check_viz_keys(fails)
    check_notes(fails)
    check_figure_rules(fails)
    check_relief_library(fails)
    check_relief_moves(fails)
    check_raises(fails)
    check_site_log_words(fails)
    check_unit_homes(fails)
    check_evidence_key(fails)
    check_page_ids(fails)
    check_open_elements(fails)
    check_privacy(fails)

def main():
    fails = []
    check_built(fails)
    check_repo(fails)
    print('\n'.join('FAIL ' + f for f in fails) if fails else 'NO-BROWSER CHECKS PASSED')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
