(pid) => { const P = document.getElementById(pid), out = {draws: [], hiddenOn: 0, swells: 0};
  if (!P) return out;
  const vh = innerHeight, vw = innerWidth;
  out.swells = document.getAnimations().filter(a => a.animationName === 'topo-swell').length;
  [...P.querySelectorAll('.topo')].forEach((t, i) => {
    const sv = [...t.querySelectorAll(':scope > svg.topo-l')].find(s => getComputedStyle(s).display !== 'none'); if (!sv) return;
    const r = t.getBoundingClientRect(); if (!r.width || !r.height) return;
    const inView = r.bottom > 2 && r.top < vh - 2 && r.right > 2 && r.left < vw - 2, outView = r.bottom < -2 || r.top > vh + 2 || r.right < -2 || r.left > vw + 2;
    if (!inView && !outView) return;
    const an = t.getAnimations({subtree: true}).filter(a => a.animationName === 'topo-swell');
    out.draws.push({i, view: inView, kind: t.classList.contains('relief') ? 'relief' : t.classList.contains('topo-sep') ? 'sep' : t.classList.contains('topo-patch') ? 'patch' : 'hero',
      off: t.classList.contains('off'), st: [...new Set(an.map(a => a.playState))].join(), n: an.length, ct: an.slice(0, 3).map(a => a.currentTime)}); });
  out.hiddenOn = [...document.querySelectorAll('.panel[hidden] .topo')].filter(t => !t.classList.contains('off')).length;
  return out; }
