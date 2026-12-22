([tones, opt]) => {   // P93: opt says what the edition holds (an edition may omit the planned courses and the site links)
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
}
