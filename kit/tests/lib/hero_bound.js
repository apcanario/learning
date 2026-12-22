(pid) => { const P = document.getElementById(pid), h = P && P.querySelector(':scope > header.hero'); if (!h) return null;
  const bs = getComputedStyle(document.body), W = document.body.clientWidth - parseFloat(bs.paddingLeft) - parseFloat(bs.paddingRight);
  return {H: h.getBoundingClientRect().height, W, root: P.classList.contains('root'), log: P.classList.contains('log'), topo: h.classList.contains('has-topo') || P.classList.contains('root')}; }
