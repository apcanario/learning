const subpaths = d => { const out = []; let cur = null, x = 0, y = 0; const tk = d.match(/[Mlz]|-?\d*\.?\d+/g) || [];
  for (let i = 0; i < tk.length;) { const t = tk[i];
    if (t === 'M') { x = +tk[i + 1]; y = +tk[i + 2]; cur = {pts: [[x, y]], closed: false}; out.push(cur); i += 3; }
    else if (t === 'l') i++;
    else if (t === 'z') { cur.closed = true; i++; }
    else { x += +tk[i]; y += +tk[i + 1]; cur.pts.push([x, y]); i += 2; } }
  return out; };
const lineOf = p => { const cs = getComputedStyle(p); return {p, d: parseFloat(cs.getPropertyValue('--d')) || 0, o: cs.transformOrigin.split(' ').map(parseFloat), subs: subpaths(p.getAttribute('d') || '')}; };
const scr = (m, x, y) => new DOMPoint(x, y).matrixTransform(m);
