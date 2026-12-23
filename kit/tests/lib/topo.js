(pid) => {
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
}
