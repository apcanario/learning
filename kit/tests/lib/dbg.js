() => { const b = document.querySelector('.dbg'), r = b && b.getBoundingClientRect();
  return {n: document.querySelectorAll('.dbg, [class*="dbg"]').length, shown: !!b && getComputedStyle(b).display !== 'none',
    pos: b ? getComputedStyle(b).position : null, box: r ? [r.left, r.top, r.right, r.bottom].map(Math.round) : null,
    vw: innerWidth, vh: innerHeight, sw: document.documentElement.scrollWidth,
    btns: b ? [...b.querySelectorAll('button.dbg-b')].map(x => [x.textContent, Math.round(x.getBoundingClientRect().height)]) : [],
    sum: b ? b.querySelector('.dbg-sum').textContent : '', log: b ? b.querySelector('.dbg-log').textContent : '',
    logShown: !!b && getComputedStyle(b.querySelector('.dbg-log')).display !== 'none',
    keys: Object.keys(localStorage).filter(k => /\.debug$/.test(k))}; }
