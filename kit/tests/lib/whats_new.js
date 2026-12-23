() => {
  const p = document.getElementById('new'), bad = [], out = {bad};
  const resolves = t => !!document.getElementById(t) || [...document.querySelectorAll('.panel[data-anchors]')].some(q => (' ' + q.getAttribute('data-anchors') + ' ').includes(' ' + t + ' '));
  const crumbs = p.querySelector('.hero .crumbs'), cr = crumbs ? [...crumbs.children].filter(e => !e.classList.contains('sep')).map(e => e.textContent).join(' › ') : '';
  if (cr !== __SITE__ + " › What's new") bad.push(`the breadcrumbs read "${cr}", not ${__SITE__} › What's new`);
  if (!p.querySelector('.hero h1') || p.querySelector('.hero h1').textContent !== "What's new") bad.push('no "What\'s new" title');
  const days = [...p.querySelectorAll(':scope > section.newday')];
  out.days = days.map(d => d.getAttribute('data-day'));
  out.rows = [];
  days.forEach(d => { const day = d.getAttribute('data-day'), hd = d.querySelector(':scope > h2');
    if (!hd || !hd.textContent.trim()) bad.push(`the day ${day} has no heading`);
    d.querySelectorAll('a.hrow').forEach(r => { const t = r.getAttribute('data-target');
      out.rows.push([r.getAttribute('data-kind'), t, r.getAttribute('data-date'), r.hasAttribute('data-approx'), !!r.querySelector('.approx'), r.getAttribute('href') === '#' + t]);
      if (r.getAttribute('data-date') !== day) bad.push(`#${t} sits under ${day} but is dated ${r.getAttribute('data-date')}`);
      if (!resolves(t)) bad.push(`a row links to #${t}, no page`);
      if (!r.querySelector('.pill') || !r.querySelector('.t small')) bad.push(`#${t}: a row without its pill or its course and model line`); }); });
  if (new Set(out.days).size !== out.days.length) bad.push('a day appears twice');
  for (let i = 1; i < out.days.length; i++) if (out.days[i] >= out.days[i - 1]) { bad.push(`the days are not newest first (${out.days[i - 1]} then ${out.days[i]})`); break; }
  const de = document.documentElement; if (de.scrollWidth > de.clientWidth) bad.push(`the page scrolls sideways (${de.scrollWidth} in ${de.clientWidth} px)`);
  return out;
}
