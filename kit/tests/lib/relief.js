([pid, poses, bt, motion, want]) => { __SWELL_AT__
  const P = document.getElementById(pid), out = {bad: [], bytes: 0, poses: 0};
  if (!P) { out.bad.push('no page'); return out; }
  const figs = P.querySelectorAll('figure.relief-fig'), f = figs[0], hd = P.querySelector(':scope > header.phead');
  if (figs.length !== 1 || !f) { out.bad.push(`${figs.length} relief figures`); return out; }
  if (f.parentElement !== hd) out.bad.push('the relief is not in the page header');
  const sc = hd.querySelector(':scope > p.scope');
  if (sc && !(sc.compareDocumentPosition(f) & Node.DOCUMENT_POSITION_FOLLOWING)) out.bad.push('the relief is not under the scope line');
  if (f.nextElementSibling) out.bad.push('the relief is not the header\'s last block');
  if (!hd.nextElementSibling || !hd.nextElementSibling.matches('.stepbar')) out.bad.push('the section bar does not follow the header');
  if (f.dataset.outline !== want.id) out.bad.push(`outline ${f.dataset.outline}, mapped ${want.id}`);
  const t = f.querySelector(':scope > div.topo.relief'), cap = f.querySelector(':scope > figcaption');
  if (!t || f.children.length !== 2 || !cap) { out.bad.push('the figure is not one drawing and its caption'); return out; }
  if (cap.textContent.trim() !== want.caption) out.bad.push(`caption "${cap.textContent.trim()}", expected "${want.caption}"`);
  if (!cap.textContent.includes(want.credit)) out.bad.push('the credit is not printed exactly');
  const la = cap.querySelectorAll('a');
  if (la.length !== 1 || la[0].getAttribute('href') !== want.lic || la[0].textContent !== want.licence) out.bad.push('the licence is not linked to its text');
  if ([...t.classList].filter(x => x !== 'off').join(' ') !== 'topo relief' || t.getAttribute('aria-hidden') !== 'true')   // S-NAV1 step G: shell.js's runtime .off aside
    out.bad.push(`the drawing is ${t.className}, aria-hidden ${t.getAttribute('aria-hidden')}`);
  if (t.textContent.trim() || t.querySelector('text, title, desc')) out.bad.push('the drawing holds text');
  const svgs = t.querySelectorAll('svg'), sv = svgs[0];
  if (svgs.length !== 1 || !sv.classList.contains('topo-l')) out.bad.push(`${svgs.length} svgs, or not svg.topo-l`);
  // S-NAV1 step D: the paths, each in a group of one origin (<g style="--o:...">) where it moves, a level's d in its style
  const paths = [...sv.querySelectorAll('path')], gs = [...sv.querySelectorAll('g')];
  if (!paths.length || [...sv.children].some(e => !['path', 'g'].includes(e.tagName)) || gs.some(g => g.parentElement !== sv || [...g.children].some(e => e.tagName !== 'path') || [...g.attributes].some(a => a.name !== 'style') || !/^--o:-?\d+px -?\d+px$/.test(g.getAttribute('style') || ''))
      || paths.some(p => (p.hasAttribute('class') && p.getAttribute('class') !== 'rl-out') || [...p.attributes].some(a => !['class', 'd', 'style'].includes(a.name)) || (p.hasAttribute('style') && !/^--d:(?:1|\.\d\d?)$/.test(p.getAttribute('style')))))
    out.bad.push('the drawing holds more than inside paths (no class) and rl-out paths (a d, a --d) in groups of one origin (--o)');
  // S-NAV1 step G: an inside line (the outline and the levels inside it) carries no class; only the halo is rl-out
  if (!sv.querySelector('path:not([class])') || !sv.querySelector('path.rl-out')) out.bad.push('no outline or no halo');
  out.bytes = new Blob([(e => { if (!e.classList.contains('off')) return e.outerHTML; const c = e.cloneNode(true); c.classList.remove('off'); return c.outerHTML; })(t)]).size;
  if (out.bytes > __REL_MAX__) out.bad.push(`the drawing is ${out.bytes} bytes, over __REL_MAX__`);
  const probe = document.createElement('i'); P.appendChild(probe); probe.style.color = 'var(--cc)'; const tone = getComputedStyle(probe).color; probe.remove();
  const st = [...new Set(paths.map(p => getComputedStyle(p).stroke))];
  if (st.length !== 1 || st[0] !== tone) out.bad.push(`lines in ${st.join(' ')}, the page's tone ${tone}`);
  const op = parseFloat(getComputedStyle(sv).opacity), ho = parseFloat(getComputedStyle(sv.querySelector('path.rl-out')).strokeOpacity), io = parseFloat(getComputedStyle(sv.querySelector('path:not([class])')).strokeOpacity);
  if (!(op > 0 && op < 1) || !(ho < io)) out.bad.push(`the layer at ${op}, the halo at ${ho} of the lines' ${io}`);
  // the frame: the drawing's aspect, the column's width at most, 280 px tall at most on a phone (340 from 768)
  const fr = t.getBoundingClientRect(), col = hd.getBoundingClientRect(), vb = sv.viewBox.baseVal;
  out.w = fr.width; out.h = fr.height;
  if (Math.abs(fr.width / fr.height - vb.width / vb.height) > .02) out.bad.push(`frame ${(fr.width / fr.height).toFixed(3)}:1, drawing ${(vb.width / vb.height).toFixed(3)}:1`);
  if (fr.width > col.width + .5) out.bad.push(`frame ${fr.width.toFixed(1)} px in a ${col.width.toFixed(1)} px column`);
  const maxh = innerWidth < 768 ? 280 : 340;
  if (fr.height > maxh + .5) out.bad.push(`frame ${fr.height.toFixed(1)} px tall, over ${maxh}`);
  if (Math.abs(fr.height - maxh) > .5 && Math.abs(fr.width - col.width) > .5) out.bad.push(`frame ${fr.width.toFixed(1)} x ${fr.height.toFixed(1)}: neither the column's width nor ${maxh} px tall`);
  out.scroll = [document.documentElement.scrollWidth, document.documentElement.clientWidth];
  const an = document.getAnimations().filter(a => a.effect && a.effect.target && t.contains(a.effect.target));
  out.anims = [...new Set(an.map(a => a.animationName))].join();
  if (!motion) { if (an.length) out.bad.push(`${an.length} animations under reduced motion`); }
  else {
    if (out.anims !== 'topo-swell' || an.length !== paths.length || paths.some(p => !an.some(a => a.effect.target === p))) out.bad.push(`animations [${out.anims}] on ${an.length} of its ${paths.length} lines, not a swell on each (S-NAV1 step D)`);
    an.forEach(a => { const props = [...new Set(a.effect.getKeyframes().flatMap(k => Object.keys(k)).filter(x => !['offset', 'computedOffset', 'easing', 'composite'].includes(x)))];
      if (props.some(x => x !== 'transform')) out.bad.push(`animates ${props.join(',')}, not transform alone`); });
    out.ph = parseFloat(getComputedStyle(t).getPropertyValue('--ph'));
    out.sepph = [...P.querySelectorAll('.topo-sep')].map(s => parseFloat(getComputedStyle(s).getPropertyValue('--ph')));
    for (const p of poses) {
      an.forEach(a => swellAt(a, p, bt));
      out.poses++;
      const r = t.getBoundingClientRect(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      paths.forEach(e => { const q = e.getBoundingClientRect(); x0 = Math.min(x0, q.left); y0 = Math.min(y0, q.top); x1 = Math.max(x1, q.right); y1 = Math.max(y1, q.bottom); });
      const m = [x0 - r.left, y0 - r.top, r.right - x1, r.bottom - y1];
      if (Math.min(...m) < -.5) out.bad.push(`at pose ${p} its lines leave the frame by ${m.filter(v => v < 0).map(v => (-v).toFixed(1))} px`);
      out.minclear = Math.min(out.minclear === undefined ? 1e9 : out.minclear, ...m);
    }
    an.forEach(a => a.play());
  }
  // the page's text names the object
  const txt = P.querySelector('.report.steps').textContent;
  if (!new RegExp('\\b(?:' + want.kw.map(k => k.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')\\b', 'i').test(txt)) out.bad.push('the page\'s text does not name the object');
  return out;
}
