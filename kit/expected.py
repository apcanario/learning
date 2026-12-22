"""What the built site should show, read from the sources, and the fonts the browser is served: one place for
verify.py and the Playwright tests (restructure C5, slice S0). `verify_scope.py --routes` writes these values into
kit/.verify-routes.json, so kit/tests/ never reads a source itself. No browser."""
import datetime, json, re
import pack   # S-DEC2: a markdown course's data (its pack)
import viz_examples
from courses import brand, path as cpath
from site_check import EDITION, THEME_KEY, COURSES, THEMES, OMIT, R, SITE, VX_KINDS, VX_FIGS, SL_AREAS, site_log_rows, sub_pages

FONTS = R / 'fonts'
# S-DEC4: the vendored faces the edition's theme uses: design/theme.css --sans, --mono and --serif, as the brand's [tokens]
# leaves or sets them (P39: Academy's three). A face a brand names that is not vendored is never served here (the browser
# draws its fallback); the desktop pass of verify.py says so
TOK = {}
for _k, _v in re.findall(r'^\s*--(sans|mono|serif)\s*:\s*([^;]+);', (R.parent / 'design' / 'theme.css').read_text(encoding='utf-8'), re.M): TOK.setdefault(_k, _v)
TOK.update({k: v for k, v in (brand(EDITION).get('tokens') or {}).items() if k in ('sans', 'mono', 'serif')})
# P-DEC5: fonts.css holds the theme's own faces; a brand's other faces are each a fonts/<face>.css of their own, added
# when the edition's tokens name its family (so an edition that names none serves fonts.css alone, as before)
_FAM = lambda css: re.findall(r"font-family:\s*'([^']+)'", css)
FONT_CSS = (FONTS / 'fonts.css').read_text(encoding='utf-8') + ''.join(
    css for f in sorted(FONTS.glob('*.css')) if f.name != 'fonts.css'
    for css in [f.read_text(encoding='utf-8')] if any(fam in v for fam in set(_FAM(css)) for v in TOK.values()))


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


def expected():
    """The `expect` and `omit` parts of kit/.verify-routes.json: what kit/tests/*.spec.ts hold the pages against."""
    out = {'edition': EDITION, 'themeKey': THEME_KEY, 'omit': sorted(OMIT), 'fontCss': FONT_CSS,
           'figures': {'kinds': VX_KINDS, 'figures': VX_FIGS}, 'siteLog': None, 'coming': {'empty': bool(COMING_EMPTY)}}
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
