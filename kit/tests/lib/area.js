(pid) => {
  const P = document.getElementById(pid), out = {bad: []}, bad = out.bad;
  if (!P || P.hidden) { bad.push('not shown'); return out; }
  const hero = P.querySelector(':scope > header.hero.has-topo');
  if (!hero) bad.push('no hero over a topography (header.hero.has-topo)');
  const cr = P.querySelector('.hero .crumbs');
  out.crumbs = cr ? [...cr.children].filter(e => !e.classList.contains('sep')).map(e => [e.textContent, e.getAttribute('href')]) : null;
  out.eyebrow = (P.querySelector('.hero .eyebrow .u') || {}).textContent || null;
  out.h1 = (P.querySelector('.hero h1') || {}).textContent || null;
  out.lede = (P.querySelector('.hero .lede') || {}).textContent || null;
  out.stats = [...P.querySelectorAll('.hero .stats > div > b')].map(b => b.textContent);
  out.kids = [...P.children].map(e => e.tagName.toLowerCase() + '.' + [...e.classList].join('.')).join(' ');
  const band = P.querySelector(':scope > section.track');
  out.tiles = band ? [...band.querySelectorAll(':scope > .cgrid > a.course.live')].map(a => [a.getAttribute('href'), a.getAttribute('data-target'), [...a.querySelectorAll('.cstats > span > b')].map(b => b.textContent)]) : [];
  out.extra = band ? !!band.querySelector(':scope > details.howto.rules:not(.planned)') : false;
  out.plan = band ? [...band.querySelectorAll(':scope > details.planned')].map(d => d.id) : [];
  const home = document.querySelector('#home a.course.live[data-target="' + pid + '"]');
  out.homeTile = home ? [...home.querySelectorAll('.cstats > span > b')].map(b => b.textContent) : null;
  const de = document.documentElement; if (de.scrollWidth > de.clientWidth) bad.push(`the page scrolls sideways (${de.scrollWidth} in ${de.clientWidth} px)`);
  return out;
}
