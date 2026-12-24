() => { const d = document.getElementById('drawer'), m = d.querySelector('nav.main-nav'), s = d.querySelector('nav.sub-nav'), l = d.querySelector('.dlist');
  const box = e => { if (!e || e.hidden) return null; const r = e.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.right), Math.round(r.top), Math.round(r.height)]; };
  const act = d.querySelector('.sub-nav:not([hidden]) [data-navctx]:not([hidden]) .ditem.is-active'), lr = l.getBoundingClientRect(), ar = act && act.getBoundingClientRect();
  return {on: d.hasAttribute('data-open'), locked: getComputedStyle(document.documentElement).overflowY === 'hidden', focus: document.activeElement && document.activeElement.id,
    hidden: d.getAttribute('aria-hidden'), expanded: document.getElementById('menuB').getAttribute('aria-expanded'), main: box(m), sub: box(s), vw: innerWidth,
    actIn: ar ? ar.top >= lr.top - 1 && ar.bottom <= lr.bottom + 1 : null}; }
