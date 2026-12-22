() => { const g = document.querySelector('#home > .cgrid.areas') || document.querySelector('#home .track .cgrid'); if (!g) return null;
  const ts = [...g.querySelectorAll(':scope > a.course')], t0 = ts.length && ts[0].getBoundingClientRect().top;
  return ts.filter(t => Math.abs(t.getBoundingClientRect().top - t0) < 2).map(t => [t.getAttribute('data-target'), Math.round(t.querySelector('.ctitle').getBoundingClientRect().bottom), Math.round(t.querySelector('.cstats').getBoundingClientRect().bottom), Math.round(t.getBoundingClientRect().top)]); }
