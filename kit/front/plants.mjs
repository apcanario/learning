// Planted faults: a style, a script after the site's own, or a word in a file, in the new site only. Each one must be found by the cases it names.
// They name nothing of how the site is built (no state class, no attribute of the library), so the same faults are planted before and after a part moves.
import { serve } from './site.mjs';

const css = rule => ['index.html', t => t.replace('</style>', () => `${rule}</style>`)];
const js = code => ['index.html', t => `${t}<script>(()=>{${code}})()</script>`];
const word = (file, from, to) => [file, t => { if (!t.includes(from)) throw new Error(`${file}: "${from}" is not there`); return t.replace(from, () => to); }];
const stop = (type, when) => js(`window.addEventListener('${type}',e=>{if(${when})e.stopImmediatePropagation()},true)`);

export const PLANTS = [
  ['a corner of 1 px', css('.ib{border-radius:3px!important}'), 'menu, a tablet'],
  ['the menu is 1 px wider', css('.drawer{width:361px!important}'), 'menu, a tablet'],
  ['the list at the side is 1 px wider', css('@media(min-width:1100px){.drawer{width:301px!important}}'), 'side list, wide'],
  ['the menu slides for 0.3 s', css('.drawer{transition-duration:.3s!important}'), 'menu, with motion'],
  ['the line of the progress is 1 px higher', css('.sprog{height:4px!important}'), 'reader, with motion'],
  ['the edge of a wide figure does not fade', css('.viz-scroll{-webkit-mask-image:none!important;mask-image:none!important}'), 'wide figures, a finger'],
  ['Escape does not close the menu', stop('keydown', "e.key==='Escape'"), 'menu, a finger'],
  ['a tap beside the menu does not close it', stop('click', "e.target.matches('.backdrop')"), 'menu, a finger'],
  ['the closed menu is in the way of the Tab key again', css('.drawer{visibility:visible!important}'), 'menu, a small window'],
  ['the focus does not go into the menu', js("document.getElementById('menuB').addEventListener('click',()=>setTimeout(()=>document.activeElement.blur()))"), 'menu, a small window'],
  ['the button of the menu does not say that it is open', js("const b=document.getElementById('menuB');new MutationObserver(()=>{if(b.getAttribute('aria-expanded')==='true')b.setAttribute('aria-expanded','false')}).observe(b,{attributes:true})"), 'menu, a finger'],
  ['the groups of the menu are not kept', js("const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k!=='hellas-units-open')s.call(this,k,v)}"), 'a course with free groups'],
  ['the section is not kept', js("const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(!k.startsWith('pm-sec-'))s.call(this,k,v)}"), 'reader, the whole unit'],
  ['the mode is not kept', js("const s=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k!=='hellas-theme')s.call(this,k,v)}"), 'theme'],
  ['a tap outside does not close the list of sections', stop('click', "e.target.closest('h1,h2')"), 'reader, a finger'],
  ['the bar does not follow the scroll', stop('scroll', '1'), 'reader, the whole unit'],
  ['the first section does not begin at the top', js('const s=window.scrollTo;window.scrollTo=(x,y)=>s.call(window,x,y||40)'), 'reader, a finger'],
  ['the list of sections says "true" and not "step"', js("new MutationObserver(()=>document.querySelectorAll('[aria-current=step]').forEach(a=>a.setAttribute('aria-current','true'))).observe(document,{subtree:true,attributes:true,childList:true,attributeFilter:['aria-current']})"), 'reader, wide'],
  ['continue shows a space more', js("const b=()=>document.querySelectorAll('.hbtn.cont b').forEach(x=>{if(x.textContent&&!x.textContent.endsWith('.'))x.append('.')});setInterval(b,20)"), 'continue'],
  ['the last letter is not copied', js('const w=navigator.clipboard.writeText;navigator.clipboard.writeText=t=>w(t.slice(0,-1))'), 'copy, copied'],
  ['"copied" stays too long', js('const s=window.setTimeout;window.setTimeout=(f,t,...a)=>s(f,t===1600?4000:t,...a)'), 'copy, copied'],
  ['a wide figure begins at its empty edge', js("setInterval(()=>document.querySelectorAll('#viz-examples .viz-scroll').forEach(f=>{if(!f.x){f.scrollLeft=0;if(f.clientWidth)f.x=1}}),5)"), 'wide figures that begin'],
  ['the way back does not find its place', js("const r=history.replaceState;history.replaceState=(s,...a)=>r.call(history,s&&{y:0},...a)"), 'back and forward'],
  ['a page is no entry of its own', js('history.pushState=history.replaceState.bind(history)'), 'back and forward'],
  ['a button is out of the way of the keys', js("document.getElementById('themeB').tabIndex=-1"), 'keys'],
  ['an answer closes the others', js("document.addEventListener('toggle',e=>{if(e.target.open)e.target.closest('.quiz')?.querySelectorAll('details').forEach(d=>{if(d!==e.target)d.open=false})},true)"), 'questions'],
  ['back to the first section does not land at the top of the page', js("document.addEventListener('click',e=>{if(e.target.closest('.sprev'))document.querySelector('.panel:not([hidden]) .sec h2').scrollIntoView()})"), 'a first section under the fold'],
  ['the focus is lost with the button of the whole unit', js("document.addEventListener('click',e=>{if(e.target.closest('.whole'))document.activeElement.blur()})"), 'keys, the whole unit from the list'],
  ['Space opens the list after "Whole unit" with a mouse', js("document.addEventListener('click',e=>{const w=e.target.closest('.whole');if(w)w.closest('.stepbar').querySelector('summary').focus()})"), 'the whole unit with a mouse'],
  ['the button of the open menu opens it again', js("const b=document.getElementById('menuB');b.addEventListener('click',()=>{if(b.getAttribute('aria-expanded')==='true')setTimeout(()=>b.click())})"), 'keys, the button of the menu'],
  ['"selected" stays on the button', js("const s=window.setTimeout;window.setTimeout=(f,t,...a)=>s(f,t===8000?60000:t,...a)"), 'copy, refused and left alone'],
  ['a screen reader does not hear "copied"', js("new MutationObserver(()=>document.querySelectorAll('.pbox [role=status]').forEach(s=>{if(s.textContent)s.textContent=''})).observe(document,{subtree:true,childList:true,characterData:true})"), 'copy, copied'],
  ['the focus does not go to the heading of the next section', js("document.addEventListener('focusin',e=>{if(e.target.matches('.sec h2'))e.target.blur()})"), 'keys, a small window'],
  ['a wide figure has no name', js("setInterval(()=>document.querySelectorAll('.viz-scroll').forEach(f=>f.removeAttribute('aria-label')),5)"), 'wide figures, a finger'],
  ['a wide figure is no stop for the keyboard', js("setInterval(()=>document.querySelectorAll('.viz-scroll').forEach(f=>f.tabIndex=-1),5)"), 'keys, the whole unit from the list'],
  ['an error in the page', js("setTimeout(()=>{throw new Error('planted')},0)"), 'theme of the system'],
  ['a section is not on paper', css('@media print{.report.steps>.sec:nth-child(4){display:none!important}}'), 'paper'],
  ['a word of a unit', word('greece/r-7.3.html', 'the ', 'a '), 'address #m73'],
  ['a link of a unit goes elsewhere', word('greece/r-12.2.html', 'href="#', 'href="#x'), 'address #m122'],
  ['a figure is gone', word('ux-ia/read-ia7.html', '<svg', '<b'), 'address #read-ia7'],
  ['a word of the page with no script', word('index.html', 'aria-label="Switch theme"', 'aria-label="Turn theme"'), 'no script'],
];

export async function plant({ browser, folder, run, print, only }) {
  const lost = [], list = PLANTS.filter(([name]) => !only || name.includes(only)); let i = 0;
  const good = await serve(folder);
  await Promise.all(Array.from({ length: 5 }, async () => {
    while (i < list.length) {
      const [name, [file, change], at] = list[i++], bad = await serve(folder, (f, t) => f === file ? change(t.toString()) : t);
      const { found } = await run(browser, [good.url, bad.url], { only: at, meant: [] }), real = found.filter(f => !f.what.startsWith('the case itself'));
      if (real.length) console.log(`found  ${name}: ${real[0].where}: ${real[0].what}, and ${real.length - 1} more`); else { lost.push(name); console.log(`LOST   ${name}`); found.forEach(print); }
      await bad.stop();
    }
  }));
  await good.stop();
  console.log(`${list.length - lost.length} of ${list.length} planted faults found`);
  return lost.length ? 1 : 0;
}
