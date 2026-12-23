(pid) => {
  const P = document.getElementById(pid), out = {tiles: [], grids: [], bad: []};
  if (!P) return out;
  const vis = e => !!e && getComputedStyle(e).display !== 'none' && e.getBoundingClientRect().width > 0;
  const phone = innerWidth < 768;
  P.querySelectorAll('.course.live').forEach(t => {
    if (!vis(t)) return;
    const disc = t.tagName === 'DETAILS', box = disc ? t.querySelector(':scope > summary') : t;
    const kids = [...box.children].map(e => { const k = [...e.classList].filter(x => x !== 'off');   // S-NAV1 step G: not the runtime .off
      return e.tagName.toLowerCase() + (k.length ? '.' + k.join('.') : ''); }).join(' ');
    const p = box.querySelector(':scope > p'), lh = p ? parseFloat(getComputedStyle(p).lineHeight) : 1;
    const patch = box.querySelector(':scope > .topo.topo-patch'), pr = patch && patch.getBoundingClientRect(), tr = t.getBoundingClientRect();
    const sv = patch && patch.querySelector('svg');
    const name = (box.querySelector('.ctitle') || {}).textContent || '?';
    const r = {name, kind: t.classList.contains('ghost') ? 'ghost' : disc ? 'disc' : t.tagName === 'A' ? 'link' : 'other', cls: [...t.classList].filter(c => !['ghost', 'pending'].includes(c)).join(' '),
      mods: [...t.classList].filter(c => ['ghost', 'pending'].includes(c)), spots: sv ? [...sv.querySelectorAll('g.ct-rise')].filter(g => g.querySelector('.ct-spot')).map(g => g.getAttribute('data-label')) : null,
      unseen: sv ? [...sv.querySelectorAll('g.ct-rise')].filter(g => +g.getAttribute('data-rings') === 0 && !g.querySelector('.ct-spot')).map(g => g.getAttribute('data-label')) : null,
      kids, chip: [...box.querySelectorAll('.ctop > .cname > .cpart')].map(x => x.textContent), pill: box.querySelector('.ctop > .pill') ? box.querySelector('.ctop > .pill').textContent : null,
      stats: [...box.querySelectorAll('.cstats > span')].map(x => [x.querySelector('b') ? x.querySelector('b').textContent : null, x.textContent.replace(x.querySelector('b') ? x.querySelector('b').textContent : '', '').trim()]),
      lines: p ? Math.round(p.getBoundingClientRect().height / lh) : 0, ids: t.getAttribute('data-mods'),   /* as painted (P93 check: a stretched line showed a third line under its clamp) */ clipped: p ? p.scrollHeight > p.clientHeight + 1 : false, open: disc ? t.open : null,
      href: t.getAttribute('href'), target: t.getAttribute('data-target'),
      rows: disc ? t.querySelectorAll(':scope > .hrows > .hrow').length : null,
      rises: sv ? [...sv.querySelectorAll('g.ct-rise')].map(g => [g.getAttribute('data-label'), +g.getAttribute('data-words')]) : null,
      plan: sv ? [...sv.querySelectorAll('g.ct-plan')].map(g => g.getAttribute('data-label')) : null,
      aria: patch && patch.getAttribute('aria-hidden'), stroke: sv && sv.querySelector('path, circle') ? getComputedStyle(sv.querySelector('path, circle')).stroke : null,
      tone: getComputedStyle(t).getPropertyValue('--c').trim(),
      pw: pr ? Math.round(pr.width) : 0, ph: pr ? Math.round(pr.height) : 0, pin: pr ? (pr.left >= tr.left - .5 && pr.right <= tr.right + .5) : false,
      sw: t.scrollWidth > t.clientWidth + 1, w: Math.round(tr.width)};
    box.querySelectorAll('.ctitle, .cname, .cstats > span').forEach(e => { if (e.getBoundingClientRect().right > tr.right + .5) out.bad.push(`${name}: ${e.className || e.tagName} runs past the tile's edge`); });
    if (t.querySelector('a') && !disc) out.bad.push(`${name}: a link inside a linked tile`);
    out.tiles.push(r);
  });
  P.querySelectorAll('.cgrid').forEach(g => { if (!vis(g)) return;
    const ts = [...g.children].filter(e => e.classList.contains('course')), gs = getComputedStyle(g), gw = g.getBoundingClientRect().width - parseFloat(gs.paddingLeft) - parseFloat(gs.paddingRight) - parseFloat(gs.borderLeftWidth) - parseFloat(gs.borderRightWidth), gap = parseFloat(getComputedStyle(g).columnGap) || 0;
    const gr = g.getBoundingClientRect();
    if (g.querySelector(':scope > details.course.live[open]')) ts.forEach(t => { if (t.tagName !== 'DETAILS' || t.open) return; const st = t.querySelector(':scope > summary > .cstats'); if (st && parseFloat(getComputedStyle(st).marginTop) > 1) out.bad.push(`${t.querySelector('.ctitle') ? t.querySelector('.ctitle').textContent.trim() : t.className}: closed beside an open tile, yet stretched (${Math.round(parseFloat(getComputedStyle(st).marginTop))} px of slack above its stats)`); });   // P93, after the publish
    ts.forEach(t => { const r = t.getBoundingClientRect(); if (r.left < gr.left - .5 || r.right > gr.right + .5) out.bad.push(`${t.querySelector('.ctitle') ? t.querySelector('.ctitle').textContent.trim() : t.className}: the tile runs ${Math.round(Math.max(gr.left - r.left, r.right - gr.right))} px past its grid`); });   // P93 check 3: a column widened past its grid by a part that would not wrap
    out.grids.push([(t => { if (t.startsWith('repeat(')) return +t.slice(7, t.indexOf(',')); let d = 0, n = 1; for (const ch of t.trim()) { if (ch === '(') d++; else if (ch === ')') d--; else if (ch === ' ' && !d) n++; } return n; })(getComputedStyle(g).gridTemplateColumns), ts.length, ts.length === 1 ? Math.round(ts[0].getBoundingClientRect().width) : null, Math.round((gw - gap) / 2)]); });
  const de = document.documentElement; out.scroll = [de.scrollWidth, de.clientWidth];
  return out;
}
