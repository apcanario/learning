() => { const d = document.getElementById('drawer'), r = d.getBoundingClientRect();
              const main = document.querySelector('main').getBoundingClientRect(), top = document.querySelector('.top').getBoundingClientRect();
              const act = d.querySelector('.sub-nav [data-navctx]:not([hidden]) .ditem.is-active');
              const list = d.querySelector('.dlist');   // S-NAV1 step C: the list holding the main nav and the sub-nav scrolls
              return {left: r.left, w: r.width, h: r.height, vh: innerHeight, hidden: d.getAttribute('aria-hidden'),
                      menu: getComputedStyle(document.getElementById('menuB')).display, close: getComputedStyle(document.getElementById('closeB')).display,
                      backdrop: getComputedStyle(document.getElementById('backdrop')).display,
                      mainLeft: main.left, mainW: main.width, topLeft: top.left, topRight: top.right,
                      active: act ? act.dataset.target : null, listScroll: list ? getComputedStyle(list).overflowY : null,
                      measure: getComputedStyle(document.querySelector('#__DESK__ .report p')).maxWidth,
                      ch68: (() => { const p = document.querySelector('#__DESK__ .report p'), t = document.createElement('span');
                        t.style.whiteSpace = 'nowrap'; t.textContent = '0'.repeat(68); p.appendChild(t); const w = t.getBoundingClientRect().width; t.remove(); return w; })(),
                      fonts: __THEME_FONTS__.filter(n => ![...document.fonts].some(f => f.family.replace(/"/g, '') === n && f.status === 'loaded')),
                      home: (t => { if (t.startsWith('repeat(')) return +t.slice(7, t.indexOf(',')); let d = 0, n = 1; for (const ch of t.trim()) { if (ch === '(') d++; else if (ch === ')') d--; else if (ch === ' ' && !d) n++; } return n; })(getComputedStyle(document.querySelector(__HOME_GRID__)).gridTemplateColumns),
                      ml: (t => { if (t.startsWith('repeat(')) return +t.slice(7, t.indexOf(',')); let d = 0, n = 1; for (const ch of t.trim()) { if (ch === '(') d++; else if (ch === ')') d--; else if (ch === ' ' && !d) n++; } return n; })(document.querySelector(__ML_GRID__) ? getComputedStyle(document.querySelector(__ML_GRID__)).gridTemplateColumns : '')}; }
