async ([scope, phone]) => {
  await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)));
  const bad = []; let n = 0, over = 0;
  document.querySelectorAll(scope + ' .viz-scroll').forEach(f => {
    const svg = [...f.querySelectorAll(':scope > svg')].find(s => s.getBoundingClientRect().width > 0); if (!svg || f.clientWidth === 0) return; n++;   // P83: the drawing shown at this width
    const fig = f.closest('figure'), kind = [...fig.classList].find(c => c.startsWith('viz-') && c !== 'viz-wide');
    const nat = svg.viewBox.baseVal.width, w = svg.getBoundingClientRect().width;
    if (phone && Math.abs(w - nat) > 0.6) bad.push(`${kind}: drawn ${w.toFixed(1)} px wide, natural ${nat}`);
    f.scrollLeft = f.scrollWidth;
    const fr = f.getBoundingClientRect(), sr = svg.getBoundingClientRect();
    if (sr.right > fr.right + 1 || f.scrollWidth < Math.floor(w) - 1) bad.push(`${kind}: scroll ${f.scrollWidth} px does not reach the drawing (${w.toFixed(0)} px)`);
    f.scrollLeft = 0; f.dispatchEvent(new Event('scroll'));
    const o = w > f.clientWidth + 1, cue = f.nextElementSibling;
    const shown = !!cue && cue.classList.contains('viz-cue') && !cue.hidden && cue.offsetHeight > 0;
    if (o) over++;
    if (o !== shown) bad.push(`${kind}: drawing ${w.toFixed(0)} px in a ${f.clientWidth} px frame, cue ${shown ? 'shown' : 'not shown'}`);
    if (o && f.getAttribute('data-more') !== 'r') bad.push(`${kind}: an overflowing frame at its start is marked ${f.getAttribute('data-more')}, expected r`);
    if (!o && f.hasAttribute('data-more')) bad.push(`${kind}: a frame that fits is marked ${f.getAttribute('data-more')}`);
    // P83 (3 Nov 2026): on a phone a bars figure and a one- or two-a-row flow fit their frame; a matrix or compare wider than
    // its frame keeps its label column (.viz-stick) at the frame's left edge however far it is scrolled
    if (phone && o && (kind === 'viz-bars' || kind === 'viz-flow' && [...svg.querySelectorAll('rect.viz-node')].filter(r => +r.getAttribute('y') === 8).length <= 2))
      bad.push(`${kind}: ${w.toFixed(0)} px wide, so it scrolls a ${f.clientWidth} px phone frame (P83: it fits)`);
    const st = f.querySelector('.viz-stick');
    if (phone && o && (kind === 'viz-matrix' || kind === 'viz-compare') && !st) bad.push(`${kind}: scrolls with no label column (.viz-stick) to keep in view (P83)`);
    if (phone && st && getComputedStyle(st).display !== 'none') {
      f.scrollLeft = f.scrollWidth; const sr2 = st.getBoundingClientRect(), fr2 = f.getBoundingClientRect(), ss = st.querySelector('svg');
      if (Math.abs(sr2.left - fr2.left) > 1) bad.push(`${kind}: the label column sits ${(sr2.left - fr2.left).toFixed(0)} px from the frame edge when scrolled to the end (P83: sticky)`);
      if (ss && Math.abs(ss.getBoundingClientRect().height - svg.getBoundingClientRect().height) > 1) bad.push(`${kind}: the label column is not as tall as the drawing`);
      f.scrollLeft = 0; f.dispatchEvent(new Event('scroll'));
    }
  });
  return {n, over, bad: bad.slice(0, 8)};
}
