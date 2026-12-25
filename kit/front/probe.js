// Runs in the page. What a reader sees and an assistive tool reads, as plain data; and small hands for the cases of cases.mjs.
// It names nothing by the state classes of the site (on, closed, stepping, whole, ok) nor by the attributes of the library: they may change, what is seen may not.
(() => {
  const all = (root, sel) => [...root.querySelectorAll(sel)];
  const shown = el => el.checkVisibility({ visibilityProperty: true });
  // a frame round a wide figure or table goes by what is in it here; the name that a screen reader finds is in the tree
  const FRAME = '.viz-scroll,.tbl';
  const box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.width, r.height].map(v => Math.round(v * 10) / 10).join(' '); };
  const name = el => !el || el === document.body ? 'body' : el.id ? '#' + el.id : `${el.tagName.toLowerCase()} "${(!el.matches(FRAME) && el.getAttribute('aria-label') || el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40)}"`;
  const panel = () => all(document, '.panel').find(p => !p.hidden);
  const dbg = () => document.querySelector('.dbg');
  const PSEUDO = ['::before', '::after'];
  const styles = (el, pseudo) => { const s = getComputedStyle(el, pseudo); return [...s].filter(p => !p.startsWith('--')).map(p => `${p}:${s.getPropertyValue(p)}`); };
  const CONTROLS = 'a,button,summary,details,nav,aside,header,.backdrop,.stepbar,.sprog,.sprog i,.sec,.secnav,.viz-scroll,.viz-cue,.tbl,.pbox,.quiz,.process,.pager,.dunit,.ditems,.chev,.band,.seclist,.hlinks,h1,h2';
  const hash = text => { let h = 5381; for (let i = 0; i < text.length; i++) h = (h * 33 ^ text.charCodeAt(i)) >>> 0; return h.toString(36); };

  // each transition, when it begins: what moves and how
  const moves = [];
  addEventListener('transitionrun', e => { const a = document.getAnimations().find(x => x.transitionProperty === e.propertyName && x.effect.target === e.target), t = a?.effect.getTiming(); moves.push(`${name(e.target)} ${e.propertyName} ${t?.delay} ${t?.duration} ${t?.easing}`); }, true);

  window.__front = {
    moves, hash, name, shown, panel, box,
    /** Each control in view of the page: its place and, in one number, all its computed styles. full: the styles as text, to name a difference. */
    styles(full) {
      return [document.documentElement, document.body, ...all(document, '.top *,.drawer,.drawer *,.backdrop'), ...all(panel(), CONTROLS)].filter(el => !(el instanceof SVGElement) || el.tagName === 'svg')
        .filter((el, i) => i < 2 || shown(el)).map(el => { const s = [...styles(el), ...PSEUDO.flatMap(p => getComputedStyle(el, p).content === 'none' ? [] : styles(el, p))]; return [`${name(el)} ${el.tagName.toLowerCase()}`, box(el), full ? s : hash(s.join(';'))]; });
    },
    text: () => document.body.innerText,
    /** What one step of a hand can change. */
    state() {
      const p = panel(), de = document.documentElement, dr = document.getElementById('drawer').getBoundingClientRect(), at = document.activeElement;
      const store = {}; try { for (const k of Object.keys(localStorage).sort()) if (!k.endsWith('.debug')) store[k] = localStorage.getItem(k); } catch { store.blocked = true; }
      return {
        panel: p.id, hash: location.hash, entries: history.length, entry: JSON.stringify(history.state), y: Math.round(scrollY), high: de.scrollHeight, wide: de.scrollWidth, title: document.title,
        focus: name(at), ring: at !== document.body && at.matches(':focus-visible'), store,
        lock: getComputedStyle(de).overflowY, theme: getComputedStyle(document.body).backgroundColor,
        drawer: [Math.round(dr.left), Math.round(dr.width), document.getElementById('drawer').getAttribute('aria-hidden'), document.getElementById('menuB').getAttribute('aria-expanded'), getComputedStyle(document.querySelector('.backdrop')).opacity].join(' '),
        list: document.querySelector('.dlist').scrollTop,
        groups: all(document, '.sub-nav [data-navctx]:not([hidden]) .duh').map(h => `${h.getAttribute('aria-expanded')} ${shown(h.parentElement.querySelector('.ditems')) ? 'seen' : 'folded'}`).join(', '),
        here: all(document, '[aria-current]').filter(shown).map(a => `${name(a)} ${a.getAttribute('aria-current')}`),
        bar: all(p, '.stepbar').map(b => `${b.innerText.replace(/\s+/g, ' ')} | ${b.querySelector('.sprog i').getBoundingClientRect().width.toFixed(0)} px`).join(''),
        sections: all(p, '.report.steps > .sec').map((s, i) => shown(s) ? i + 1 : 0).filter(Boolean).join(' '),
        end: all(p, '.process, .pager').map(e => shown(e)).join(' '), whole: all(p, '.stepbar .whole').map(b => b.getAttribute('aria-pressed')).join(''),
        open: all(p, 'details[open]').map(d => name(d.querySelector('summary'))),
        buttons: all(p, '.hbtn, .copy').filter(shown).map(b => `${b.innerText.replace(/\s+/g, ' ')} -> ${b.getAttribute('href')} ${getComputedStyle(b).borderColor} ${box(b)}`),
        frames: all(p, '.viz-scroll, .report .tbl').filter(shown).map(f => `${Math.round(f.scrollLeft)}/${f.scrollWidth - f.clientWidth} ${hash(getComputedStyle(f).maskImage)} ${f.nextElementSibling?.matches('.viz-cue') && shown(f.nextElementSibling) ? f.nextElementSibling.textContent : '-'}`),
        still: all(p, '.topo').filter(shown).length,
        selected: String(getSelection()).length, seen: hash(document.body.innerText.replace(dbg()?.innerText ?? '', '')), readout: dbg()?.innerText.replace(/\+[\d.]+s/g, '+s').replace(/127\.0\.0\.1:\d+/g, 'site'),
      };
    },
    /** What the page holds, for the walk through every address. */
    count() { const p = panel(); return { panel: p.id, text: hash(p.textContent), seen: hash(p.innerText), long: p.innerText.length, pictures: all(p, 'svg,img,picture,canvas').length, links: all(p, 'a[href]').map(a => a.getAttribute('href')).length, to: hash(all(p, 'a[href]').map(a => a.getAttribute('href')).join('\n')), dead: all(p, 'a[href^="#"]').map(a => a.getAttribute('href').slice(1)).filter(h => !document.getElementById(h) && !document.querySelector(`[data-anchors~="${CSS.escape(h)}"]`) && !document.getElementById(h.replace(/-(\d+|sources|made|note)$/, ''))).length, high: document.documentElement.scrollHeight }; },
    ready() { if (document.fonts.status !== 'loaded') return false; const p = panel(); return !!p && (!p.hasAttribute('data-src') || p.hasAttribute('data-loaded') || p.hasAttribute('data-failed')); },
  };
})();
