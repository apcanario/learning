(pid) => { const ts = [...document.getElementById(pid).querySelectorAll('.topo')].filter(t => t.getBoundingClientRect().height && t.getAnimations({subtree: true}).length);
  const r = ts[ts.length - 1].getBoundingClientRect(); window.scrollTo(0, scrollY + r.top + r.height / 2 - innerHeight / 2); }
