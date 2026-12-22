async (pid) => { const out = []; const p = document.getElementById(pid);
 for (const [i, f] of [...p.querySelectorAll('figure.viz-scatter')].entries()) {
  const sec = f.closest('.sec'); if (sec && !sec.classList.contains('on')) p.querySelector('.seclist a[data-step="' + sec.dataset.step + '"]').click();
  for (const d of p.querySelectorAll('details')) if (d.contains(f)) d.open = true;
  f.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 120));
  const sc = f.querySelector('.viz-scroll'), fr = sc.getBoundingClientRect();
  const s = [...sc.querySelectorAll(':scope > svg')].find(x => getComputedStyle(x).display !== 'none');
  const sr = s.getBoundingClientRect();
  const parts = [...s.querySelectorAll('text, circle, rect, line, polyline, path')].map(t => t.getBoundingClientRect()).filter(r => r.width > 0 || r.height > 0);
  out.push({n: i + 1, frame: [fr.left, fr.right], svg: [sr.left, sr.right], open: sc.scrollLeft,
            alt: s.classList.contains('viz-alt'), parts: parts.map(r => [r.left, r.right])}); }
 return out; }
