() => {   // the links a reader taps, level by level: [selector of the link, the panel it opens]
  const kind = id => { const p = document.getElementById(id); return p && p.getAttribute('data-kind'); };
  const first = (from, k) => [...document.querySelectorAll('#' + from + ' a.course[data-target]')].map(a => a.dataset.target).find(t => kind(t) === k);
  // S-NAV1 step B: with area pages, the home's first area tile, then that area page's first course tile
  const area = first('home', 'area');
  if (area) { const course = first(area, 'course');
    return course ? [['#home a.course[data-target="' + area + '"]', area], ['#' + area + ' a.course[data-target="' + course + '"]', course]] : []; }
  const course = first('home', 'course');
  return course ? [['#home a.course[data-target="' + course + '"]', course]] : []; }
