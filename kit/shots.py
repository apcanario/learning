"""The screenshots of the built site (run after build.py). No check and nothing recorded (restructure C5, S6: moved
here from verify.py as they were).

python3 shots.py --shots DIR [--page ID ...] [--edition NAME]     every shot
python3 shots.py --layout-shots DIR [--edition NAME]              only the shot layouts
`python3 verify.py --shots DIR` still works: it runs the checks and then this file.

--shots DIR saves dark and light screenshots (the top 2,600 px, captured from a viewport that tall, P35; the home whole,
P90; P92: and the hero's motion sheets, five moments of the area line and the drift, at 390 and 1280 px) at the three widths
of home, What's new (P91; the home and What's new at 320, 360 and 430 px too), every sampled course home, a second
history course's report, plus every panel id given with --page (a new unit's reading page, a new course home),
and (P41) each figure in a --page panel on its own: <width>-<panel>-fig-<nn>-<kind>-<theme>.png, the figure as its frame
opens; and (P89, p85_frames.py folded in) every frame a reader scrolls that figure across, stacked and numbered in one
sheet: <width>-<panel>-fig-<nn>-<kind>-frames-<theme>.png, at each width, dark and light.
The shot layouts (S-NAV2 step E, layout_shots): both options write the first screen of the home, an area page, a course
home and a unit page at 1440 x 900 (desktop), 1280 x 800 (tablet-landscape) and 800 x 1100 (tablet-portrait), dark and
light, as <page>-<layout>-<theme>.png.
"""
import sys, pathlib, re, threading, functools
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright
# (P39: the browser gets the theme fonts from fonts/, never the network)
from site_check import THEME_KEY, THEMES, OMIT, R, SITE   # the edition's config (--edition)
import expected
from expected import FONTS, FONT_CSS   # importing it also drops an empty Coming next page from OMIT
from expected import (rid, LEAD, SECOND, MDSUBS, SUSUBS, SAMPLE, GROW, BTIME, POSES,
                      AREA_IDS, HIST_HOMES)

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
    the drawing starts (data-begin, set by the part `wide` on a centred drawing, else 0) to its right edge, each half a frame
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
    sw, cw, x_open, x0 = sc.evaluate("s => [s.scrollWidth, s.clientWidth, s.scrollLeft, +s.getAttribute('data-begin') || 0]")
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
    ('3-end-of-1', "(pid) => { const p = document.getElementById(pid); p.querySelector('.secmenu').open = false; p.querySelector('.sec[data-on] .secnav').scrollIntoView({block: 'end'}); }"),
    ('4-section-2', "(pid) => { const a = document.querySelector('#' + pid + ' .sec[data-on] .snext'); if (a) a.click(); }"),
    ('5-last-end', "(pid) => { const p = document.getElementById(pid); [...p.querySelectorAll('.seclist a')].pop().click(); window.scrollTo(0, document.documentElement.scrollHeight); }"),
    ('6-process-open', "(pid) => { const p = document.getElementById(pid); p.querySelectorAll('.process details').forEach(d => d.open = true); document.getElementById(pid + '-sources').scrollIntoView(); }"),
    ('6a-note-open', "(pid) => { const n = document.getElementById(pid + '-note'); if (n) n.scrollIntoView(); }"),
    ('6b-made-open', "(pid) => { document.getElementById(pid + '-made').scrollIntoView(); }"),
    ('7-whole', "(pid) => { const p = document.getElementById(pid); p.querySelectorAll('.process details').forEach(d => d.open = false); p.querySelector('.stepbar .whole').click(); window.scrollTo(0, document.documentElement.scrollHeight * 0.4); }"),
]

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


def main():
    if LAYOUT_SHOTS_DIR:   # S-NAV2 step E: the shot layouts alone
        with sync_playwright() as p:
            br = p.chromium.launch(); layout_shots(br, LAYOUT_SHOTS_DIR); br.close()
        return 0
    if not SHOTS:
        print('usage: python3 shots.py --shots DIR [--page ID ...] | --layout-shots DIR')
        return 2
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
                            fig.evaluate("f => { const s = f.closest('.sec'), p = f.closest('.panel'); if (s && !s.hasAttribute('data-on')) p.querySelector('.seclist a[data-step=\"' + s.dataset.step + '\"]').click(); }")   # P68: its section shown first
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
    return 0

if __name__ == '__main__':
    sys.exit(main())
