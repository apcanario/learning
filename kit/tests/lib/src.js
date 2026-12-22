async (pid) => {
  const p = document.getElementById(pid), d = document.getElementById(pid + '-sources'), out = [];
  const seen = async () => { await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); const t = d.getBoundingClientRect().top; return d.open && t > -5 && t < innerHeight - 40; };
  p.querySelector('.secmenu').open = true; p.querySelector('.secx a[href="#' + pid + '-sources"]').click();
  if (!await seen()) out.push(`the menu's Sources link: open ${d.open}, top ${Math.round(d.getBoundingClientRect().top)}`);
  d.open = false; const secs = p.querySelectorAll('.report.steps > .sec');
  [...p.querySelectorAll('.seclist a')].pop().click();
  secs[secs.length - 1].querySelector('.secnav .send').click();
  if (!await seen()) out.push(`the last section's Sources link: open ${d.open}, top ${Math.round(d.getBoundingClientRect().top)}`);
  d.open = false; [...p.querySelectorAll('.seclist a')][0].click(); window.scrollTo(0, 0);
  return out;
}
