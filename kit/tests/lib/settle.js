async (id) => { let last = null, same = 0; const t0 = performance.now();
  const foot = () => { const s = document.scrollingElement; return s.scrollTop >= s.scrollHeight - innerHeight - 1; };
  while (performance.now() - t0 < 3000) { await new Promise(r => requestAnimationFrame(r));
    const el = document.getElementById(id), t = el ? Math.round(el.getBoundingClientRect().top) : null;
    same = (t !== null && t === last) ? same + 1 : 0; last = t;
    if (same >= 5 && t >= -5 && t <= 200) break; }   // a page that stops short of the band is read after the full 3 s
  const el = document.getElementById(id), p = [...document.querySelectorAll('.panel')].find(p => !p.hidden);
  const top = el ? Math.round(el.getBoundingClientRect().top) : null;
  return [p && p.id, !!el, top, top !== null && top > 200 && top < innerHeight && foot()]; }
