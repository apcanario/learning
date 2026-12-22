(pid) => { const h = document.querySelector('#' + pid + ' > header.hero'), out = [];
  h.querySelectorAll('*').forEach(e => { if (e.closest('.topo')) return;
    if (![...e.childNodes].some(t => t.nodeType === 3 && t.textContent.trim())) return;
    const cs = getComputedStyle(e), r = e.getBoundingClientRect(); if (!r.width || cs.display === 'none' || cs.visibility !== 'visible' || e.closest('[hidden]')) return;
    let op = 1; for (let x = e; x && x !== h; x = x.parentElement) op *= parseFloat(getComputedStyle(x).opacity);
    const size = parseFloat(cs.fontSize), large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight) >= 700);
    out.push({what: (e.getAttribute('class') || e.tagName.toLowerCase()) + ' "' + e.textContent.trim().slice(0, 18) + '"', color: cs.color, op, large,
              sep: !!e.closest('[aria-hidden="true"]'), x: r.left, y: r.top, w: r.width, h: r.height}); });
  return out; }
