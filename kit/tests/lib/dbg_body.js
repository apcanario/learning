async () => { const sig = els => [...els].map(e => e.tagName + '#' + e.id + '.' + e.className).join(' | ');
  const t = await (await fetch(location.pathname)).text(), d = new DOMParser().parseFromString(t, 'text/html');
  return [sig(d.body.children), sig(document.body.children)]; }
