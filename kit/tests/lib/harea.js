([probe, step, word, cross]) => {
  const real = document.querySelector('#home .harea'), bad = [];
  if (!real) return {bad: ['no area line (p.harea)']};
  let al = real;
  if (probe) {   // a copy of the line beside it with probe words, the real words' tones reused in turn
    al = real.cloneNode(false); al.classList.add('harea-probe'); al.style.setProperty('--n', String(probe));
    const src = [...real.querySelectorAll('.harea-w')];
    for (let i = 0; i < probe; i++) { const w = src[i % src.length].cloneNode(false); w.textContent = 'Probe ' + (i + 1); w.style.setProperty('--k', String(i)); al.appendChild(w); }
    real.after(al);
  }
  const ws = [...al.querySelectorAll('.harea-w')], n = ws.length;
  getComputedStyle(ws[0]).opacity;   // the probe's animations made
  const nv = getComputedStyle(al).getPropertyValue('--n').trim();
  if (+nv !== n) bad.push(`--n on the line is ${nv || 'missing'}, the line has ${n} words`);
  const an = document.getAnimations().filter(a => a.animationName && a.effect && ws.includes(a.effect.target));
  ws.forEach((w, i) => { const mine = an.filter(a => a.effect.target === w), names = mine.map(a => a.animationName).sort().join();
    if (names !== 'harea,harea-y') bad.push(`word ${i + 1} runs ${names || 'nothing'}, expected harea and harea-y`);
    mine.forEach(a => { const d = a.effect.getTiming().duration; if (Math.abs(d - n * word) > 1) bad.push(`word ${i + 1}'s ${a.animationName} lasts ${d} ms, expected ${n} x ${word}`); }); });
  const all = document.getAnimations(), state = all.map(a => [a, a.playState, a.currentTime]);
  an.forEach(a => a.pause());
  const D = n * word, out = {n, samples: 0, zero: 0, multi: [], three: [], overlapMax: 0, shown: ws.map(() => 0), order: [], moved: []};
  let run = 0, last = -1;
  for (let t = 7; t < 2 * D; t += step) {   // 7 ms off the step's grid, so no sample lands on a cross-fade's exact middle
    an.forEach(a => { a.currentTime = t; });
    const op = ws.map(w => parseFloat(getComputedStyle(w).opacity)); out.samples++;
    const up = op.map((o, i) => o > .5 ? i : -1).filter(i => i >= 0), drawn = op.filter(o => o > .01).length;
    if (up.length > 1) out.multi.push([t, op.map(o => +o.toFixed(2))]);
    if (!up.length && Math.max(...op) < .45) out.zero++;   // none shown, away from the middle of a cross-fade
    if (drawn > 2) out.three.push([t, op.map(o => +o.toFixed(2))]);
    run = drawn > 1 ? run + step : 0; out.overlapMax = Math.max(out.overlapMax, run);
    if (t >= D && up.length === 1) { out.shown[up[0]] += step; if (up[0] !== last) { out.order.push(up[0]); last = up[0]; } }
    op.forEach((o, i) => { if (o > .999) { const m = getComputedStyle(ws[i]).transform; if (m !== 'none' && !/^matrix\(1, 0, 0, 1, 0, 0\)$/.test(m)) out.moved.push([t, i, m]); } });
  }
  state.forEach(([a, ps, ct]) => { if (!an.includes(a)) return; a.currentTime = ct; if (ps === 'running') a.play(); });
  if (probe) al.remove();
  out.bad = bad; return out;
}
