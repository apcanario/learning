([pid, side, outline]) => { const P = document.getElementById(pid), W = document.documentElement.clientWidth, bad = [];
  P.querySelectorAll('.stepbar .whole[aria-pressed="false"]').forEach(b => b.click());
  P.querySelectorAll('details:not(.secmenu)').forEach(d => d.open = true);
  const m = document.querySelector('main').getBoundingClientRect(), lo = Math.max(side, m.left) - 1, hi = Math.min(W, m.right) + 1;
  const name = e => e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.split(' ')[0] : '') + ' "' + e.textContent.trim().slice(0, 30) + '"';
  let n = 0;
  const scroller = e => { for (let a = e.parentElement; a && a !== P; a = a.parentElement) if (['auto', 'scroll'].includes(getComputedStyle(a).overflowX)) return a; return null; };
  for (const t of P.querySelectorAll('h1, h2, h3, figure, table')) { const e = t.tagName === 'TABLE' && scroller(t) || t;   // a table scrolls inside its own frame (.tbl): the frame is measured
    const b = e.getBoundingClientRect(); if (!b.width || !b.height) continue; n++;
    if (b.left < lo || b.right > hi) bad.push(`${name(e)} runs ${Math.round(b.left)}..${Math.round(b.right)}, past the column ${Math.round(lo + 1)}..${Math.round(hi - 1)}`);
    if (outline && b.right > outline[0] + 1 && b.left < outline[1]) bad.push(`${name(e)} under the outline`);
    if (/^H[123]$/.test(e.tagName) && getComputedStyle(e).overflowX !== 'visible' && e.scrollWidth > e.clientWidth + 1) bad.push(`${name(e)} cut: ${e.scrollWidth} px in ${e.clientWidth}`);
    if (e.tagName === 'FIGURE') e.querySelectorAll('.viz-scroll').forEach(f => { if (f.clientWidth && f.scrollWidth > f.clientWidth + 1 && !['auto', 'scroll'].includes(getComputedStyle(f).overflowX)) bad.push(`${name(e)}: its frame clips its drawing (${f.scrollWidth} px in ${f.clientWidth}, overflow-x ${getComputedStyle(f).overflowX})`); }); }
  return {n, bad: bad.slice(0, 6)}; }
