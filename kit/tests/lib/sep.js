([pid, poses, bt, motion]) => { __SWELL_AT__
  const P = document.getElementById(pid), out = {secs: 0, seps: 0, none: 0, bytes: 0, maxb: 0, bad: [], ph: [], anims: 0, poses: 0};
  if (!P) { out.bad.push('no page'); return out; }
  const r = P.querySelector('.report.steps'), bar = P.querySelector('.stepbar'), whole = bar.querySelector('.whole');
  const words = e => { let t = ''; const walk = n => { for (const c of n.childNodes) { if (c.nodeType === 3) t += c.data; else if (c.nodeType === 1) { t += ' '; walk(c); t += ' '; } } }; walk(e); return t.split(/\s+/).filter(Boolean).length; };
  const probe = document.createElement('i'); P.appendChild(probe); probe.style.color = 'var(--cc)'; const tone = getComputedStyle(probe).color; probe.remove();
  const secs = [...r.children].filter(x => x.classList.contains('sec')); out.secs = secs.length;
  const seps = [];
  secs.forEach((sec, k) => {
    const paras = [...sec.children].filter(e => e.tagName === 'P' && !e.classList.contains('viz-cue')).map(words).filter(n => n > 0);   // the cue shell.js puts under a figure or table wider than its frame is the figure's, not a paragraph
    const ts = sec.querySelectorAll('.topo'), t = sec.querySelector(':scope > .topo-sep');
    if (!paras.length) { out.none++; if (ts.length) out.bad.push(`section ${k + 1}: no paragraph, yet ${ts.length} drawing(s)`); return; }
    if (ts.length !== 1 || !t) { out.bad.push(`section ${k + 1}: ${paras.length} paragraphs, ${ts.length} drawings, separator ${!!t}`); return; }
    out.seps++; seps.push([k, t]);
    if ([...t.classList].filter(x => x !== 'off').join(' ') !== 'topo topo-patch topo-sep' || t.tagName !== 'DIV') out.bad.push(`section ${k + 1}: the separator is ${t.tagName}.${t.className}`);
    if (!t.nextElementSibling || !t.nextElementSibling.matches('nav.secnav')) out.bad.push(`section ${k + 1}: the separator is not last before the next and previous`);
    if (t.getAttribute('aria-hidden') !== 'true') out.bad.push(`section ${k + 1}: the separator is not aria-hidden`);
    if (t.textContent.trim() || t.querySelector('text, title, desc')) out.bad.push(`section ${k + 1}: the separator holds text`);
    const b = new Blob([(e => { if (!e.classList.contains('off')) return e.outerHTML; const c = e.cloneNode(true); c.classList.remove('off'); return c.outerHTML; })(t)]).size; out.bytes += b; out.maxb = Math.max(out.maxb, b);
    const cap = 6144 + 135 * Math.max(0, t.querySelectorAll('svg.topo-l g.ct-rise').length - 38);   // W-SCE2: build.py SEP_MAX, SEP_PER for each rise over SEP_FREE
    if (b > cap) out.bad.push(`section ${k + 1}: the separator is ${b} bytes, over ${cap}`);
    const gs = [...t.querySelectorAll('svg.topo-l g.ct-rise')], got = gs.map(g => +g.getAttribute('data-words'));
    if (t.querySelectorAll('svg.topo-l').length !== 1 || t.querySelector('g.ct-plan')) out.bad.push(`section ${k + 1}: ${t.querySelectorAll('svg.topo-l').length} layouts, or a planned ring`);
    const blank = gs.filter(g => !g.querySelector('circle.ct-spot') && !(g.querySelector('path') && g.querySelector('path').getAttribute('d'))).map(g => g.getAttribute('data-label'));   // P94 check: every paragraph shows
    if (blank.length) out.bad.push(`section ${k + 1}: rises ${blank.join(' ')} draw nothing`);
    if (got.join() !== paras.join()) out.bad.push(`section ${k + 1}: rises by words ${got.join(',')}, its paragraphs ${paras.join(',')}`);
    const st = [...new Set([...t.querySelectorAll('path, circle')].map(e => getComputedStyle(e).stroke))];
    if (st.length !== 1 || st[0] !== tone) out.bad.push(`section ${k + 1}: lines in ${st.join(' ')}, the page's tone ${tone}`);
    out.ph.push(parseFloat(getComputedStyle(t).getPropertyValue('--ph')));
  });
  // one section at a time: each separator between its text and its next and previous
  const links = [...bar.querySelectorAll('.seclist a')];
  seps.forEach(([k, t]) => { links[k].click();
    const fr = t.getBoundingClientRect(), up = t.previousElementSibling.getBoundingClientRect(), nav = t.nextElementSibling.getBoundingClientRect(), col = secs[k].getBoundingClientRect();
    if (!fr.width) { out.bad.push(`section ${k + 1}: the separator does not show in its section`); return; }
    if (Math.abs(fr.width / fr.height - 1200 / 170) > .05) out.bad.push(`section ${k + 1}: the separator is ${(fr.width / fr.height).toFixed(3)}:1, not 1200:170`);
    if (Math.abs(fr.width - col.width) > 1) out.bad.push(`section ${k + 1}: the separator is ${fr.width.toFixed(1)} px wide in a ${col.width.toFixed(1)} px column`);
    t.nextElementSibling.querySelectorAll('a').forEach(a => { const sp = a.querySelector('span'), ar = a.getBoundingClientRect(), pr = parseFloat(getComputedStyle(a).paddingRight);   // P94 check: a label past its button
      if (sp && (sp.scrollWidth > sp.clientWidth + 1 || sp.getBoundingClientRect().right > ar.right - pr + .5 || sp.getBoundingClientRect().left < ar.left - .5)) out.bad.push(`section ${k + 1}: "${sp.textContent}" runs past its button`); });
    if (fr.top - up.bottom < 20 || nav.top - fr.bottom < 20) out.bad.push(`section ${k + 1}: the separator ${Math.round(fr.top - up.bottom)} px under the text and ${Math.round(nav.top - fr.bottom)} px over the next and previous (20 at least)`);
  });
  links[0].click();
  // "Whole unit": every separator between its section and the next
  whole.click();
  seps.forEach(([k, t]) => { const fr = t.getBoundingClientRect(), nx = secs[k + 1];
    if (!fr.width) out.bad.push(`section ${k + 1}: no separator shown in "Whole unit"`);
    else if (nx && nx.getBoundingClientRect().top - fr.bottom < 20) out.bad.push(`section ${k + 1}: in "Whole unit" the separator is ${Math.round(nx.getBoundingClientRect().top - fr.bottom)} px over the next section`); });
  out.scroll = [document.documentElement.scrollWidth, document.documentElement.clientWidth];
  // the move
  const an = document.getAnimations().filter(a => a.effect && a.effect.target && a.effect.target.closest && a.effect.target.closest('#' + pid + ' .topo-sep'));
  out.anims = an.length;
  if (!motion) { if (an.length) out.bad.push(`${an.length} animations run on the separators under reduced motion`); }
  else {
    seps.forEach(([k, t]) => { const ls = [...t.querySelectorAll('svg.topo-l path')], mine = an.filter(a => ls.includes(a.effect.target));
      if (mine.length !== ls.length || mine.some(a => a.animationName !== 'topo-swell') || an.some(a => t.contains(a.effect.target) && !ls.includes(a.effect.target)))
        out.bad.push(`section ${k + 1}: ${mine.length} of its ${ls.length} lines swell (${[...new Set(mine.map(a => a.animationName))].join()}), and nothing else may move`); });
    an.forEach(a => { const props = [...new Set(a.effect.getKeyframes().flatMap(f => Object.keys(f)).filter(x => !['offset', 'computedOffset', 'easing', 'composite'].includes(x)))];
      if (props.some(x => x !== 'transform')) out.bad.push(`a separator animates ${props.join(',')}, not transform alone`); });
    for (const p of poses) {
      an.forEach(a => swellAt(a, p, bt));
      out.poses++;
      seps.forEach(([k, t]) => { const fr = t.getBoundingClientRect(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
        t.querySelectorAll('path, circle').forEach(e => { const q = e.getBoundingClientRect(); if (!q.width && !q.height) return; x0 = Math.min(x0, q.left); y0 = Math.min(y0, q.top); x1 = Math.max(x1, q.right); y1 = Math.max(y1, q.bottom); });
        const m = [x0 - fr.left, y0 - fr.top, fr.right - x1, fr.bottom - y1];
        if (Math.min(...m) < -.5) out.bad.push(`section ${k + 1}: at pose ${p} its lines leave the frame by ${m.filter(v => v < 0).map(v => (-v).toFixed(1))} px`);
        out.minclear = Math.min(out.minclear === undefined ? 1e9 : out.minclear, ...m); });
    }
    an.forEach(a => a.play());
  }
  whole.click(); links[0].click(); window.scrollTo(0, 0);
  return out;
}
