([p, ta, bt]) => { __SWELL_AT__ document.getAnimations().forEach(a => { if (!a.animationName) { a.finish(); return; }   // a transition (a hover, the theme switch) is let run out: paused half-way it would outrank every rule
  if (a.animationName === 'topo-swell') swellAt(a, p, bt);
  else { a.pause(); if (ta !== null) a.currentTime = ta; } }); }
