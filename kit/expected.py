"""What the built site should show, read from the sources, and the fonts the browser is served: one place for
verify.py and the Playwright tests (restructure C5, slice S0). `verify_scope.py --routes` writes these values into
kit/.verify-routes.json, so kit/tests/ never reads a source itself. No browser."""
import datetime, json, pathlib, re
import pack   # S-DEC2: a markdown course's data (its pack)
import viz
import viz_examples
from courses import brand, path as cpath, provenance
import site_check
from site_check import EDITION, SITE_NAME, THEME_KEY, COURSES, THEMES, OMIT, R, SITE, VX_KINDS, VX_FIGS, SL_AREAS, site_log_rows, sub_pages, relief_pages

FONTS = R / 'fonts'
# S-DEC4: the vendored faces the edition's theme uses: design/theme.css --sans, --mono and --serif, as the brand's [tokens]
# leaves or sets them (P39: Academy's three). A face a brand names that is not vendored is never served here (the browser
# draws its fallback); the desktop pass of verify.py says so
TOK = {}
for _k, _v in re.findall(r'^\s*--(sans|mono|serif)\s*:\s*([^;]+);', (R / 'shell.css').read_text(encoding='utf-8'), re.M): TOK.setdefault(_k, _v)
TOK.update({k: v for k, v in (brand(EDITION).get('tokens') or {}).items() if k in ('sans', 'mono', 'serif')})
# P-DEC5: fonts.css holds the theme's own faces; a brand's other faces are each a fonts/<face>.css of their own, added
# when the edition's tokens name its family (so an edition that names none serves fonts.css alone, as before)
_FAM = lambda css: re.findall(r"font-family:\s*'([^']+)'", css)
FONT_CSS = (FONTS / 'fonts.css').read_text(encoding='utf-8') + ''.join(
    css for f in sorted(FONTS.glob('*.css')) if f.name != 'fonts.css'
    for css in [f.read_text(encoding='utf-8')] if any(fam in v for fam in set(_FAM(css)) for v in TOK.values()))


# restructure C5 (S2): the courses the split, navigation and desktop checks open, the sampled course homes and the swell's
# poses: moved here from verify.py, which imports them back
# each track and its course cards as the home must show them, from courses.py (A5: a new course needs no edit here)
# G-0 (12 Nov 2026): a markdown course with no unit filed is not live and has no tile on the home (home_expect says the
# same); a unit's file is named by its code, the course's key and a number (A9, DD-IA2, PB1)
def _live(c, k):
    v = pathlib.Path(__file__).resolve().parent.parent / c['vault']
    return any(v.glob(f'{k}[0-9]*.md')) or any(v.glob(f'DD-{k}[0-9]*.md'))
def rid(c, mod):
    """A history course's report id for a module code ('2.3' -> m23 in a course with prefix m)."""
    return c['prefix'] + mod.replace('.', '')
SHELL_IDS = set(re.findall(r'<section class="panel[^"]*" id="([^"]+)"', (SITE / 'index.html').read_text())) if (SITE / 'index.html').exists() else set()
HIST = [c for c in COURSES if c['family'] == 'history']
# the split, navigation and desktop checks open reports 2.3 to 2.5 (one unit's run of three), 5.2 and 5.5 of a history
# course (Greece's structure): LEAD, the first history course of the edition holding them; SECOND, another history
# course with a report 1.2, whose home stays unopened until the split check's failed-fetch test
SPLIT_MODS = ('2.3', '2.4', '2.5', '5.2', '5.5')
LEAD = next((c for c in HIST if all(rid(c, m) in SHELL_IDS for m in SPLIT_MODS)), None)
SECOND = next((c for c in HIST if c is not LEAD and rid(c, '1.2') in SHELL_IDS), None) if LEAD else None
# the markdown navigation block runs on the edition's first markdown course with a unit filed, each of its live
# sub-courses: (page id, short name, key, briefs page id, brief anchor prefix), as build.py md_courses names them
# S-HIST2 (18 Dec 2026): MDNAV is the first such course without syllabus units (the flat form: a Units group, each unit a
# tile that links to its page); MDSU the first with them (kit/pack.py [[pack.courses.syllabus_units]]; Egypt in Academy),
# whose drawer and home have a history course's form; the block runs on both, SUSUBS as MDSUBS
def _has_su(c):
    return any('syllabus_units' in sc for sc in pack.toml_of(c).get('pack', {}).get('courses', []))
_mdlive = [c for c in COURSES if c['family'] == 'markdown' and any(_live(c, k) for k in c.get('tracks', {}))]
MDNAV = next((c for c in _mdlive if not _has_su(c)), None)
MDSU = next((c for c in _mdlive if _has_su(c)), None)
SUSUBS = [(f"{MDSU.get('prefix', MDSU['id'])}-{k.lower()}", short, k, f"{MDSU.get('prefix', MDSU['id'])}-{k.lower()}-briefs", f"{MDSU.get('prefix', MDSU['id'])}-{k.lower()}-b-")
          for k, (tr, short) in MDSU['tracks'].items() if _live(MDSU, k)] if MDSU else []
MDSUBS = [(f"{MDNAV.get('prefix', MDNAV['id'])}-{k.lower()}", short, k,
           f'briefs-{k.lower()}' if MDNAV.get('legacy_ids') else f"{MDNAV.get('prefix', MDNAV['id'])}-{k.lower()}-briefs",
           'b-' if MDNAV.get('legacy_ids') else f"{MDNAV.get('prefix', MDNAV['id'])}-{k.lower()}-b-")
          for k, (tr, short) in MDNAV['tracks'].items() if _live(MDNAV, k)] if MDNAV else []
_samp = [c for c in COURSES if c.get('verify_sample')] or COURSES
SAMPLE = [p for c in _samp for p in sub_pages(c)]   # the course homes the per-page passes visit, in course order
_TM = re.search(r'--topo-grow:\s*([\d.]+);\s*--topo-breath:\s*([\d.]+)s', (R / 'shell.css').read_text())
GROW, BTIME = float(_TM.group(1)), float(_TM.group(2)) * 1000   # S-NAV1 step D: the swell, from the theme: the outermost line's growth (1 + GROW at the top) and the time of one sweep
POSES = (0, .25, .5, .75, 1)   # the two ends of the swell (at rest, at its top), its quarters and its middle


# restructure C5 (S4): the navigation and layouts. What kit/tests/{nav,history,debug,topbar,layouts,walk,columns,frames,
# smoke}.spec.ts visit and hold the pages against; verify.py imports what it still reads.
HOME_TRACKS = [t['name'] + ':' + ','.join(
    ['#' + c['home_id'] for c in COURSES if c['family'] == 'history' and c['theme'] == t['id']]
    + ['#' + f"{c.get('prefix', c['id'])}-{k.lower()}" for c in COURSES if c['family'] == 'markdown'
       for k, (tr, _) in c['tracks'].items() if tr == t['id'] and _live(c, k)]) for t in THEMES]
_SUPACK = pack.load(MDSU) if MDSU else None
SU_NAMES = {f"{MDSU.get('prefix', MDSU['id'])}-{sc['key'].lower()}": [u[1] for u in sc.get('sunits', [])] + ['Reference'] * any(not r['covers'] and r['course'] == sc['key'] for r in _SUPACK.READINGS) for sc in _SUPACK.COURSES} if MDSU else {}   # LE-3: a reading that covers no unit has the group Reference after the units
HIST_HOMES = {c['home_id'] for c in HIST}
# S-NAV1 step B (21 Nov 2026): an edition of two or more tracks has an area page per track, track-<id> (build.py
# area pages), between the home and its courses: the home shows one tile per track, each area page its courses' tiles,
# its own copy and its planned courses. An edition of one track has none and its home lists the track's courses, as
# before. AREA_OF: each course page (a history course's home, a markdown sub-course's) to its track.
AREA_IDS = ['track-' + t['id'] for t in THEMES] if len(THEMES) > 1 else []
MULTI = bool(AREA_IDS)
AREA_OF = {c['home_id']: c['theme'] for c in HIST} | {f"{c.get('prefix', c['id'])}-{k.lower()}": tr for c in COURSES if c['family'] == 'markdown' for k, (tr, _) in c['tracks'].items()}
HOME_GRID = '#home > .cgrid.areas' if MULTI else '#home .track .cgrid'   # the home's tile grid the tablet and desktop passes measure


def nav_expect():
    """What the navigation holds, from courses.py (the edition's courses and tracks, catalog order): the main nav's
    entries; each area's courses (its group of the sub-nav: history courses, then markdown sub-courses, as build.py
    lists them); each course section (its data-ctx) to its track and its home."""
    main = [['home', 'Home']] + [['track-' + t['id'], t['name']] for t in THEMES]
    area = {'track-' + t['id']: [c['home_id'] for c in HIST if c['theme'] == t['id']]
            + [f"{c.get('prefix', c['id'])}-{k.lower()}" for c in COURSES if c['family'] == 'markdown' for k, (tr, _) in c['tracks'].items() if tr == t['id']]
            for t in THEMES}
    sec = {c['id']: (c['theme'], c['home_id']) for c in HIST}
    sec |= {f"{c.get('prefix', c['id'])}-{k.lower()}": (tr, f"{c.get('prefix', c['id'])}-{k.lower()}") for c in COURSES if c['family'] == 'markdown' for k, (tr, _) in c['tracks'].items()}
    return main, area, sec


def nav_values():
    """The `nav` part of the routes file."""
    viz.set_metrics(brand(EDITION))
    main, area, sec = nav_expect()
    vendored = list(dict.fromkeys(_FAM(FONT_CSS)))
    hs, ms = [x for x in SAMPLE if x in HIST_HOMES], [x for x in SAMPLE if x not in HIST_HOMES]
    def course(c):
        return None if c is None else {'id': c['id'], 'home': c['home_id'], 'syl': c['syl_id'], 'num': c['num'], 'short': c['short'],
                                       'label': c['label'], 'prefix': c['prefix'], 'unitKey': c.get('unit_key', '{id}:{unit}'),
                                       'r': {m: rid(c, m) for m in SPLIT_MODS}}
    return {'main': main, 'area': area, 'sec': sec, 'areaIds': AREA_IDS, 'multi': MULTI, 'areaOf': AREA_OF, 'homeGrid': HOME_GRID,
            'homeTracks': HOME_TRACKS, 'suNames': SU_NAMES, 'siteName': SITE_NAME, 'title': site_check.EDITIONS[EDITION]['title'],
            'themes': [[t['id'], t['name']] for t in THEMES], 'hist': [course(c) for c in HIST], 'lead': course(LEAD), 'second': course(SECOND),
            'splitMods': list(SPLIT_MODS), 'mdsubs': MDSUBS, 'susubs': SUSUBS, 'syls': {c['id']: c['syl_id'] for c in HIST},
            # the fonts the desktop pass asks for by name; a brand's face that is not vendored; and the floor of the
            # reading measure, 560 px in DM Sans scaled by the brand's "0" (P-DEC5)
            'themeFonts': [f for f in vendored if any(f in v for v in TOK.values())],
            'unserved': [v.split(',')[0].strip().strip('"\'') for v in TOK.values() if not any(f in v for f in vendored)],
            'vendored': vendored,
            'measureFloor': 560 * (viz._ADV['sans'].get('0') or viz._DEFAULT[0]['sans']['0']) / viz._DEFAULT[0]['sans']['0'],
            'layoutPages': ['home', 'new'] + [x for x in ('changelog',) if x not in OMIT] + AREA_IDS[:1] + hs[:1] + ms[:1],
            'heroPages': ['home', 'new'] + AREA_IDS + SAMPLE,
            'framePages': ['home'] + AREA_IDS[:1] + hs[:1] + ms[:1]}


def short(iso):
    d = datetime.date.fromisoformat(iso)
    return f'{d.day} {d.strftime("%b %Y")}'   # '%-d' is not known on Windows


# S-NEXT1 (23 Nov 2026) · the Coming next page (#coming, in the shell beside the Backlog): every course not yet complete,
# from the sources as build.py reads them. In progress: a registered course with some units written ("n of N", a history
# course's units complete of its card units, a markdown sub-course's units filed of its units); Ready to write: one with
# none (its build status 'coming soon'; a history course with no report), "0 of N" and "syllabus and prompts filed";
# Planned: every row of every track's `planned` ('planned' not in OMIT), "theme chosen". Each in course_order (planned:
# tracks in catalog order, then each track's own), exactly once, in its section and with its count, its track's name in
# the track's colour, its link (a course's home; a planned row its track's planned list); no complete course is a row;
# an empty section is left out; the closing line counts the complete courses and links to the home.
def coming_expect():
    """(registered [(state, name, track, home id, done, total)] in course order, planned [(name, track, anchor)])."""
    from howbuilt import front
    reg = []
    for c in COURSES:
        if c['family'] == 'history':
            syl = cpath(c, 'syllabus').read_text(encoding='utf-8')
            idx = json.loads(cpath(c, 'prompts').read_text(encoding='utf-8'))
            units = [(u, re.findall(r'data-id="([\d.]+)">', body)) for u, body in re.findall(r'<section class="unit" id="u(\d+)"[^>]*>(.*?)</section>', syl, re.S)]
            done = sum(1 for u, ms in units if u != c['audit_unit'] and all(m in idx for m in ms))
            started = any(m in idx for _, ms in units for m in ms)
            # 'complete' reads the course.toml's typed status, the same value the build reads, so it is not checked independently
            reg.append(('complete' if c['status'] == 'available' else 'progress' if started else 'ready', c['name'], c['theme'], c['home_id'], done, c['card_units']))
        else:
            d = pack.load(c)
            v = R.parent / c['vault']
            codes = {front(f).get('code') for f in (sorted(v.glob('*.md')) if v.is_dir() else [])}
            for sc in d.COURSES:
                tr, _ = c['tracks'][sc['key']]
                n, N = sum(1 for u in sc['units'] if u[0] in codes), len(sc['units'])
                state = 'complete' if n == N else 'progress' if n else 'ready'
                if sc.get('sunits'):   # S-HIST2: counted by its syllabus units, complete of all, as a history course
                    n, N = sum(1 for _, _, _, ms in sc['sunits'] if all(x in codes for x in ms)), len(sc['sunits'])
                reg.append((state, sc['name'], tr, f"{c.get('prefix', c['id'])}-{sc['key'].lower()}", n, N))
    plan = [] if 'planned' in OMIT else [(row[1], t['id'], t.get('planned_anchor', 'planned-' + t['id'])) for t in THEMES for row in t.get('planned', [])]
    return reg, plan


# with no course to list (every registered course complete, no planned row) the build leaves the page and its site link
# out, as an edition's omit would; the checks that read OMIT then expect neither
COMING_EMPTY = 'coming' not in OMIT and (lambda r, p: not p and all(x[0] == 'complete' for x in r))(*coming_expect())
if COMING_EMPTY: OMIT.add('coming')


def reading_expect():
    """What kit/tests/{reading,split,seps,reliefs,pause}.spec.ts visit and hold the pages against (C5 S2).
    sample: the pages the separators are checked on at the full matrix: in each area (track), the shortest and the
    longest reading page by the words of the file it fetches (ties by id)."""
    import mdcourse
    theme = {c['home_id']: c['theme'] for c in HIST} | {f"{c.get('prefix', c['id'])}-{k.lower()}": tr
                                                        for c in COURSES if c['family'] == 'markdown' for k, (tr, _) in c['tracks'].items()}
    shell = (SITE / 'index.html').read_text(encoding='utf-8')
    by_track = {}
    for m in re.finditer(r'<section class="panel[^"]*" id="([^"]+)" data-ctx="([^"]+)" data-kind="report"[^>]* data-src="([^"]+)"', shell):
        pid, ctx, src = m.groups()
        words = len(re.sub(r'<[^>]+>', ' ', (SITE / src).read_text(encoding='utf-8')).split())
        by_track.setdefault(theme[ctx], []).append((words, pid))
    sample = list(dict.fromkeys(pid for t in sorted(by_track) for _, pid in (min(by_track[t]), max(by_track[t]))))
    lib, _, mapped = relief_pages()
    lb = {o['id']: o for o in lib['outlines']}
    reliefs = {pid: dict(id=oid, caption=mdcourse.relief_caption(lb[oid]), credit=lb[oid]['credit'], kw=lb[oid]['keywords'],
                         lic=lb[oid]['licence_url'], licence=lb[oid]['licence']) for pid, oid in mapped.items()}
    hist_homes = {c['home_id'] for c in HIST}
    live = {f"{c.get('prefix', c['id'])}-{k.lower()}" for c in COURSES if c['family'] == 'markdown' for k in c['tracks'] if _live(c, k)}
    course = next((x for x in SAMPLE if x in hist_homes or x in live), None)
    L, S = LEAD, SECOND
    split = {'mods': list(SPLIT_MODS), 'lead': None, 'second': None, 'briefs': []}
    for key, c in (('lead', L), ('second', S)):
        if c: split[key] = {'home': c['home_id'], 'syl': c['syl_id'], 'sylAnchor': c['syl_anchor'], 'r': {m: rid(c, m) for m in SPLIT_MODS + ('1.2',)}}
    if MDNAV:   # each live sub-course's briefs page, at the brief of its second unit
        units = {sc['key']: sc['units'] for sc in pack.load(MDNAV).COURSES}
        split['briefs'] = [[ba + units[k][min(1, len(units[k]) - 1)][0].lower(), bp] for _, _, k, bp, ba in MDSUBS]
    return {'tracks': sorted(by_track), 'trackPages': {t: [pid for _, pid in sorted(ps)] for t, ps in sorted(by_track.items())}, 'sample': sample, 'reliefs': reliefs, 'relMax': viz.REL_MAX, 'poses': list(POSES), 'btime': BTIME,
            'pause': course, 'split': split,
            'contexts': [p for c in COURSES for p in sub_pages(c)]}



# restructure C5 (S5): the home, What's new, the topography, the tiles and the motion. home_expect() moved from verify.py,
# which imports it back for --shots; home_values() is what kit/tests/{home,topo,motion,swell,perf}.spec.ts read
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
    import vault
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


def _build_const(name):
    """S-DEC4: a constant of kit/build.py, read from its source (importing build.py would build the site)."""
    import ast
    for n in ast.parse((R / 'build.py').read_text(encoding='utf-8')).body:
        if isinstance(n, ast.Assign) and any(getattr(t, 'id', None) == name for t in n.targets): return ast.literal_eval(n.value)
    raise SystemExit(f'expected.py: no {name} in kit/build.py')


def home_values():
    """The `home` part of the routes file."""
    import mdcourse
    viz.set_metrics(brand(EDITION))
    ex = home_expect()
    topo_all = [x for x in SAMPLE if x in HIST_HOMES or x in ex['courses']] + AREA_IDS + ['new']   # S-DEC4: course.toml `verify_sample`; S-NAV1 step B: every area page
    courses = topo_all[:-1 - len(AREA_IDS)]
    hist, md = [x for x in courses if x in HIST_HOMES], [x for x in courses if x not in HIST_HOMES]
    # the plan of C5: the full matrix on the home, What's new, one history home, one markdown home and one area page
    matrix = ['home', 'new'] + hist[:1] + md[-1:] + AREA_IDS[:1]
    shell = (SITE / 'index.html').read_text(encoding='utf-8')
    reads = re.findall(r'<section class="panel[^"]*" id="([^"]+)"[^>]*data-kind="report"', shell)
    course = next((x for x in SAMPLE if x in HIST_HOMES or x in ex['courses']), None)
    hs, ms = [x for x in SAMPLE if x in HIST_HOMES], [x for x in SAMPLE if x not in HIST_HOMES]
    # S-NAV1 step B: with area pages a course's tile is tapped on its area page, and the home's first area tile too
    taps = [('track-' + AREA_OF[x] if MULTI else 'home', f'a.course.live[data-target="{x}"]') for x in dict.fromkeys(hs[:1] + ms[:1] + ms[-1:])] + [('home', 'a.hnew')]
    if MULTI: taps.insert(0, ('home', f'a.course.live[data-target="{AREA_IDS[0]}"]'))
    return {'expect': ex, 'lede': brand(EDITION)['lede'], 'siteName': SITE_NAME, 'interval': _build_const('NEW_INTERVAL'),
            'themes': [{'id': t['id'], 'color': t['color'], 'lede': t['lede'], 'extra': t.get('extra'), 'anchor': t.get('planned_anchor'),
                        'planned': [n[1] for n in t.get('planned', [])]} for t in THEMES],
            # the folded planned lists the topography/tile passes open: each track's own `planned_anchor` (catalog.toml; N1, DEC-A checker)
            'plannedSel': ', '.join('#' + t['planned_anchor'] for t in THEMES if t.get('planned_anchor')) or '[data-none]',
            'areaIds': AREA_IDS, 'multi': MULTI, 'topoAll': topo_all, 'fullMatrix': matrix,
            'nonePages': [x for x in ('changelog', 'backlog', 'coming', 'viz-examples') if (x != 'viz-examples' or 'figures' not in OMIT) and (x not in ('changelog', 'backlog', 'coming') or x not in OMIT)],   # S-NEXT1: Coming next
            'taps': taps,
            'swellPages': [x for x in ['home'] + AREA_IDS[:1] + [course, 'new', next((p for p in reads if p in mdcourse.USES), None)] if x],   # S-NAV1 step D
            'perfPages': ['home'] + topo_all[:1] + ['new'],   # S-DEC4: a course home the edition holds (Greece in Academy), never one it lacks
            'grow': GROW, 'btime': BTIME, 'poses': list(POSES)}


def phone_figure_pages():
    """The pages kit/tests/phone-figures.spec.ts measures (C5 S3), from the built files: every panel of the shell whose
    fetched file holds the figure kind. No sampling; a scoped run takes those of its own pages."""
    shell = (SITE / 'index.html').read_text(encoding='utf-8')
    pages = [(pid, (SITE / src).read_text(encoding='utf-8'))
             for pid, src in re.findall(r'<section class="panel" id="([^"]+)"[^>]*data-src="([^"]+)"', shell)
             if (SITE / src).exists()]
    pats = {'compare': r'viz-(compare|bars)\b', 'matrix': 'viz-matrix', 'line': r'viz-linechart\b', 'scatter': r'viz-scatter\b'}
    return {k: [pid for pid, text in pages if re.search(p, text)] for k, p in pats.items()}


def expected(home=True):
    """The `expect` and `omit` parts of kit/.verify-routes.json: what kit/tests/*.spec.ts hold the pages against."""
    out = {'edition': EDITION, 'themeKey': THEME_KEY, 'omit': sorted(OMIT), 'fontCss': FONT_CSS, 'fontsHref': brand(EDITION)['fonts_href'],
           'figures': {'kinds': VX_KINDS, 'figures': VX_FIGS}, 'siteLog': None, 'coming': {'empty': bool(COMING_EMPTY)},
           'reading': reading_expect(), 'phoneFigures': phone_figure_pages(), 'nav': nav_values(), 'home': home_values() if home else None}
    # the drawer's contexts (the sweep): the area pages, and every course's own (a history course's home, each markdown
    # sub-course's)
    out['areas'] = ['track-' + t['id'] for t in THEMES] if len(THEMES) > 1 else []
    out['coursePages'] = [p for c in COURSES for p in sub_pages(c)]
    if not ('backlog' in OMIT and 'changelog' in OMIT):
        nxt, done = site_log_rows()
        out['siteLog'] = {
            'areas': list(SL_AREAS), 'next': [list(r) for r in nxt], 'done': [list(r) for r in done],
            # each area's dates as the Changelog must show them, newest first
            'dates': {a: [short(d) for d in sorted((d for d, c, ar, t in done if ar == a), reverse=True)] for a in SL_AREAS}}
    if 'coming' not in OMIT:
        reg, plan = coming_expect()
        th = {t['id']: t for t in THEMES}
        want = {'progress': [], 'ready': [], 'planned': []}
        for st, name, tr, home, n, N in reg:
            if st == 'complete': continue
            want[st].append(dict(target=home, name=name, area=th[tr]['name'], tone=th[tr]['color'], count=f'{n} of {N}',
                                 note='syllabus and prompts filed' if st == 'ready' else None))
        for name, tr, anchor in plan:
            want['planned'].append(dict(target=anchor, name=name, area=th[tr]['name'], tone=th[tr]['color'], count=None, note='theme chosen'))
        out['coming'].update(want=want, complete=[[r[1], r[3]] for r in reg if r[0] == 'complete'])
    return out
