async (pid) => { const out = []; const p = document.getElementById(pid);
 for (const [i, f] of [...p.querySelectorAll('figure.viz-compare, figure.viz-bars')].entries()) {
  const sec = f.closest('.sec'); if (sec && !sec.classList.contains('on')) p.querySelector('.seclist a[data-step="' + sec.dataset.step + '"]').click();
  for (const d of p.querySelectorAll('details')) if (d.contains(f)) d.open = true;
  f.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 120));
  const sc = f.querySelector('.viz-scroll'), fr = sc.getBoundingClientRect();
  const s = [...sc.querySelectorAll(':scope > svg')].find(x => getComputedStyle(x).display !== 'none');
  const bars = [...s.querySelectorAll('rect.viz-bar')].map(b => b.getBoundingClientRect()).filter(r => r.height > 0);
  const vals = [...s.querySelectorAll('text.viz-value')].map(t => t.getBoundingClientRect());
  const tracks = [...s.querySelectorAll('rect.viz-track')].map(t => t.getBoundingClientRect());
  const cross = [];
  for (const v of vals) { const cy = (v.top + v.bottom) / 2;
    const t = tracks.find(t => cy > t.top - 2 && cy < t.bottom + 2);
    if (t && v.left < t.right - 0.5 && v.right > t.right + 0.5) cross.push([v.left, v.right, t.right]); }
  out.push({n: i + 1, kind: f.classList.contains('viz-bars') ? 'bars' : 'compare', frame: [fr.left, fr.right],
            bars: bars.map(r => [r.left, r.right]), vals: vals.map(r => [r.left, r.right]), cross: cross,
            open: sc.scrollLeft, alt: s.classList.contains('viz-alt')}); }
 return out; }
