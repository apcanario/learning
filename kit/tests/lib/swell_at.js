const swellAt = (a, p, bt) => { const d = a.effect.getTiming().delay; let t = p * bt + d; if (t < 0) t = 2 * bt - p * bt + d; a.pause(); a.currentTime = t; };
