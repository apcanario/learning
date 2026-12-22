(sel) => { __LINES__
  const t = document.querySelector(sel), fr = t.getBoundingClientRect(), g = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo-grow'));
  const sv = [...t.querySelectorAll(':scope > svg.topo-l')].find(s => getComputedStyle(s).display !== 'none'), m = sv.getScreenCTM();
  let amp = 0;
  sv.querySelectorAll('path').forEach(p => { const l = lineOf(p), o = scr(m, l.o[0], l.o[1]);
    l.subs.forEach(s => s.pts.forEach(([x, y]) => { const q = scr(m, x, y);
      if (q.x >= fr.left && q.x <= fr.right && q.y >= fr.top && q.y <= fr.bottom) amp = Math.max(amp, l.d * g * Math.hypot(q.x - o.x, q.y - o.y)); })); });
  return [amp, Math.round(fr.width), Math.round(fr.height)]; }
