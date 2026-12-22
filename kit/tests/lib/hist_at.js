() => ({id: [...document.querySelectorAll('.panel')].find(p => !p.hidden).id, y: Math.round(scrollY),
  max: Math.round(document.documentElement.scrollHeight - innerHeight), n: history.length, hash: location.hash})
