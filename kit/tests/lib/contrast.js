(scope) => {
  const parse = c => {
    let m = c.match(/^rgba?\(([^)]+)\)/);
    if (m) { const v = m[1].split(/[\s,\/]+/).filter(Boolean).map(Number); return [v[0], v[1], v[2], v.length > 3 ? v[3] : 1]; }
    m = c.match(/^color\(srgb ([^)]+)\)/);
    if (m) { const v = m[1].split(/[\s\/]+/).filter(Boolean).map(Number); return [v[0] * 255, v[1] * 255, v[2] * 255, v.length > 3 ? v[3] : 1]; }
    return null; };
  const over = (a, b) => [0, 1, 2].map(i => a[i] * a[3] + b[i] * (1 - a[3])).concat([1]);
  const lum = c => { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const hex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  const roots = [...document.querySelectorAll(scope)];
  const bad = []; let n = 0, min = 99, minAt = '';
  roots.forEach(root => root.querySelectorAll('*').forEach(el => {
    if (el.closest('svg')) return;
    if (![...el.childNodes].some(t => t.nodeType === 3 && t.textContent.trim())) return;
    const cs = getComputedStyle(el); if (cs.visibility !== 'visible') return;
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return;
    if (el.closest('[disabled]')) return;
    let fg = parse(cs.color); if (!fg) return;
    let op = 1, bgs = [];
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e); op *= parseFloat(s.opacity);
      const b = parse(s.backgroundColor); if (b && b[3] > 0) { bgs.push(b); if (b[3] >= 1) break; }
    }
    let bg = [255, 255, 255, 1];
    for (let i = bgs.length - 1; i >= 0; i--) bg = i === bgs.length - 1 && bgs[i][3] >= 1 ? bgs[i] : over(bgs[i], bg);
    const col = over([fg[0], fg[1], fg[2], fg[3] * op], bg);
    const size = parseFloat(cs.fontSize), large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight) >= 700);
    const k = ratio(col, bg), need = large ? 3 : 4.5; n++;
    const d = el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\s+/).join('.') : '');
    if (k < min) { min = k; minAt = d; }
    if (k < need - 0.005) bad.push(`${d} "${el.textContent.trim().slice(0, 24)}" ${hex(col)} on ${hex(bg)} ${k.toFixed(2)}:1`);
    if (fg[0] > 254.5 && fg[1] > 254.5 && fg[2] > 254.5) bad.push(`${d} "${el.textContent.trim().slice(0, 24)}" is pure white text (P90: none in light)`);
    if (bgs.some(c => c[0] > 254.5 && c[1] > 254.5 && c[2] > 254.5 && c[3] > 0)) bad.push(`${d} "${el.textContent.trim().slice(0, 24)}" sits on pure white (P90: none in light)`);
  }));
  return {n, min: Math.round(min * 100) / 100, minAt, bad: [...new Set(bad)].slice(0, 12), nbad: new Set(bad).size};
}
