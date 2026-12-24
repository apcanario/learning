(pid) => { const de = document.documentElement, P = document.getElementById(pid), r = e => e.getBoundingClientRect();
  const dr = document.getElementById('drawer'), drr = r(dr), tp = r(document.querySelector('.top')), mn = document.querySelector('nav.main-nav'), mr = r(mn);
  const sn = document.querySelector('nav.sub-nav'), sr = r(sn), mainR = r(document.querySelector('main')), bs = getComputedStyle(document.body);
  const sm = P.querySelector('.secmenu'), ol = sm && sm.querySelector('.seclist'), sb = P.querySelector('.stepbar');
  if (sb) { window.scrollTo(0, 0); window.scrollTo(0, Math.max(0, sb.getBoundingClientRect().top - tp.height)); }   // the section bar stuck under the top bar, as the outline beside it is read
  const olr = ol && r(ol), mh = sm ? parseFloat(getComputedStyle(sm, '::details-content').maxHeight) : NaN;   // the outline scrolls inside the menu's ::details-content, at most the window less the bar
  const box = b => [b.left, b.right, b.top, b.bottom].map(Math.round);
  return {W: de.clientWidth, H: innerHeight, kind: P.getAttribute('data-kind'),
    sidebar: getComputedStyle(dr).visibility === 'visible' && drr.right > 0 && drr.width > 0 && !dr.hasAttribute('data-open'),
    drawer: box(drr), aria: dr.getAttribute('aria-hidden'), menu: getComputedStyle(document.getElementById('menuB')).display !== 'none',
    top: box(tp), mainNav: box(mr), mainFixed: getComputedStyle(mn).position === 'fixed', mainVis: getComputedStyle(mn).visibility,
    subHidden: sn.hidden, sub: box(sr), main: box(mainR), pad: [parseFloat(bs.paddingLeft), parseFloat(bs.paddingRight)],
    menuOpen: !!(sm && sm.open), outline: sm && !sm.open && ol.checkVisibility() && olr.width > 0 && olr.height > 0 ? [olr.left, olr.right, olr.top, olr.top + Math.min(olr.height, mh || Infinity)].map(Math.round) : null,   // shown while the menu is closed: the outline (a closed menu's list is content-visibility hidden)
    supports: CSS.supports('selector(::details-content)'), scroll: [de.scrollWidth, de.clientWidth]}; }
