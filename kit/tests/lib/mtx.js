async (pid) => { const out = []; const p = document.getElementById(pid);
 for (const [i, f] of [...p.querySelectorAll('figure.viz-matrix')].entries()) {
  const sec = f.closest('.sec'); if (sec && !sec.classList.contains('on')) p.querySelector('.seclist a[data-step="' + sec.dataset.step + '"]').click();
  for (const d of p.querySelectorAll('details')) if (d.contains(f)) d.open = true;
  f.scrollIntoView({block: 'center'}); await new Promise(r => setTimeout(r, 120));
  const sc = f.querySelector('.viz-scroll'), fr = sc.getBoundingClientRect();
  const s = [...sc.querySelectorAll(':scope > svg')].find(x => getComputedStyle(x).display !== 'none');
  if (!s) { out.push({n: i + 1, none: true}); continue; }
  const w = s.getBoundingClientRect().width, over = w > sc.clientWidth + 1;
  const st = [...sc.querySelectorAll(':scope > .viz-stick, :scope > .viz-stickn')].find(x => getComputedStyle(x).display !== 'none');
  const r = {n: i + 1, over, frame: sc.clientWidth, w, stick: st ? st.getBoundingClientRect().width : 0, cls: st ? st.className : ''};
  if (st) { sc.scrollLeft = sc.scrollWidth; await new Promise(r => setTimeout(r, 60));
    const a = st.getBoundingClientRect(), b = sc.getBoundingClientRect(), ss = st.querySelector('svg');
    r.edge = Math.abs(a.left - b.left); r.tall = ss ? Math.abs(ss.getBoundingClientRect().height - s.getBoundingClientRect().height) : 0;
    sc.scrollLeft = 0; sc.dispatchEvent(new Event('scroll')); }
  out.push(r); }
 return out; }
