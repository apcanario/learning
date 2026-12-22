(probe) => { const n = document.querySelector('nav.main-nav');
  if (probe) { const ar = [...n.querySelectorAll(':scope > .ditem')].slice(1); for (let k = 0; ar.length + k < probe; k++) { const c = ar[k % ar.length].cloneNode(true); c.removeAttribute('aria-current'); c.classList.remove('is-active'); c.setAttribute('aria-hidden', 'true'); c.removeAttribute('href'); n.appendChild(c); } }
  const r = n.getBoundingClientRect(), cs = getComputedStyle(n), lo = r.left + n.clientLeft, hi = lo + n.clientWidth;
  const btn = [...document.querySelectorAll('.top-in > *')].filter(e => e.getBoundingClientRect().width > 0).map(e => e.getBoundingClientRect().left);
  const its = [...n.querySelectorAll(':scope > .ditem')].map(a => { const b = a.getBoundingClientRect(); return [a.textContent.trim(), Math.round(b.left), Math.round(b.right), a.scrollWidth > a.clientWidth + 1]; });
  return {fixed: cs.position === 'fixed', items: its, lo: Math.round(lo), hi: Math.round(hi), sw: n.scrollWidth, cw: n.clientWidth, sl: n.scrollLeft, btn: btn.length ? Math.round(Math.min(...btn)) : null}; }
