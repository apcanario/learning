() => { const mains = [...document.querySelectorAll('nav.main-nav')], subs = [...document.querySelectorAll('nav.sub-nav')];
  const m = mains[0], s = subs[0], vis = s ? [...s.querySelectorAll('[data-navctx]')].filter(g => !g.hidden) : [];
  const site = ['#new', '#changelog', '#backlog', '#coming'];
  return {nMain: mains.length, nSub: subs.length, inPanels: document.querySelectorAll('.panel nav.main-nav, .panel nav.sub-nav').length,
    inDrawer: !!(m && s && m.parentElement === s.parentElement && m.closest('#drawer')),
    order: m && s ? !!(m.compareDocumentPosition(s) & Node.DOCUMENT_POSITION_FOLLOWING) : false,
    main: m ? [...m.querySelectorAll('a.ditem')].map(a => [a.dataset.target, a.querySelector('.t').textContent, a.classList.contains('is-active'), a.getAttribute('aria-current')]) : [],
    mainOther: m ? m.querySelectorAll(':scope > :not(a.ditem)').length : -1,
    subHidden: s ? s.hidden : null, groups: vis.map(g => g.dataset.navctx),
    subLinks: vis.length ? [...vis[0].querySelectorAll('a.ditem')].map(a => a.dataset.target) : [],
    subActive: vis.length ? [...vis[0].querySelectorAll('a.ditem.is-active')].map(a => a.dataset.target) : [],
    siteInNav: [...document.querySelectorAll('nav.main-nav a, nav.sub-nav a')].filter(a => site.includes(a.getAttribute('href'))).map(a => a.getAttribute('href'))}; }
