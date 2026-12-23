([pid, poses, bt, motion, phone]) => { __SWELL_AT____LINES__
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
  return out; }
