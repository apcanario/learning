async (ms) => { const ts = []; const t0 = performance.now(); let last = t0; window.__lt = 0;
  new PerformanceObserver(l => l.getEntries().forEach(e => { window.__lt = Math.max(window.__lt, e.duration); })).observe({type: 'longtask'});
  while (performance.now() - t0 < ms) { await new Promise(r => requestAnimationFrame(r)); const n = performance.now(); ts.push(n - last); last = n; }
  ts.sort((a, b) => a - b); return {n: ts.length, p50: ts[Math.floor(ts.length / 2)], p95: ts[Math.floor(ts.length * .95)], lt: window.__lt}; }
