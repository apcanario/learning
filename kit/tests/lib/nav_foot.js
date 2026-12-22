() => { const h = document.getElementById('home'), g = h.querySelector(':scope > .cgrid.areas') || [...h.querySelectorAll(':scope > .track')].pop();
  const out = {}; for (const t of ['new', 'changelog', 'backlog']) { const as = [...h.querySelectorAll(':scope > .hlinks a[href="#' + t + '"]')];
    out[t] = as.length && g ? as.every(a => !!(g.compareDocumentPosition(a) & Node.DOCUMENT_POSITION_FOLLOWING)) : (as.length ? false : null); }
  return out; }
