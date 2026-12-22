(cid) => { const p = document.getElementById(cid); p.querySelectorAll('details').forEach(d => d.open = true);
  const a = [...p.querySelectorAll('a[data-target]')].find(a => { const t = document.getElementById(a.dataset.target); return t && t.getAttribute('data-kind') === 'report'; });
  return a ? a.dataset.target : null; }
