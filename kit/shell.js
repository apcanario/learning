(function(parts){
  // LEARN-1 (24 Dec 2026): what a part does is the library's (kit/lib/; kit/library.py puts them in this script as
  // `parts`): the menu, the reader bar, the list of sections, continue, the wide figure, the copy box and the theme button. Here
  // is what is the site's: its pages, addresses and history, what is stored, and the words. The library sends `partchange`
  // before a change; its state is in attributes, which design/theme.css draws.
  // Panels carry their own context: data-ctx is the course id (or "root"), data-kind is root/course/syllabus/report,
  // and data-t / data-u / data-c give the top-bar title, label and colour. Report titles come from the drawer.
  // A report panel arrives as an empty stub with data-src, its file's path relative to this page (docs/academy.md A2),
  // and so do the syllabi and a markdown course's briefs and bibliography pages (P20) and the history course homes
  // (P22): the first visit fetches the file into the panel, which keeps it for the rest of the visit (data-loaded).
  // A stub that is not a report lists the ids inside its file in data-anchors, so a link to one of them loads the
  // panel first. Clicks and copy buttons are delegated, so content that arrives by fetch works like content that was
  // in the page.
  var panels=[].slice.call(document.querySelectorAll('.panel'));
  var ids=panels.map(function(p){return p.id;});
  var ctxOf={},kindOf={},meta={},reportsBy={};
  panels.forEach(function(p){
    var ctx=p.getAttribute('data-ctx')||'root',kind=p.getAttribute('data-kind')||'';
    ctxOf[p.id]=ctx;kindOf[p.id]=kind;
    if(p.hasAttribute('data-t'))meta[p.id]={t:p.getAttribute('data-t'),u:p.getAttribute('data-u')||'',c:p.getAttribute('data-c')||''};
    if(kind==='report')(reportsBy[ctx]=reportsBy[ctx]||[]).push(p.id);
  });
  var items=[].slice.call(document.querySelectorAll('.ditem'));
  // S-NAV1 step C: two levels of navigation. nav.main-nav holds Home and the areas; nav.sub-nav one group per section
  // ([data-navctx]: an area page's id, track-<id>, or a course's ctx), of which show() shows the reader's (none on the
  // home and the site pages under it). An area entry lists the course sections it holds (data-secs).
  var subNav=document.querySelector('.sub-nav'),navs=[].slice.call(document.querySelectorAll('.sub-nav [data-navctx]'));
  var mainItems=[].slice.call(document.querySelectorAll('.main-nav .ditem'));
  function secOf(id){var c=ctxOf[id];if(c&&c!=='root')return c;return kindOf[id]==='area'?id:null;}
  items.forEach(function(a){var un=a.closest('.dunit');if(!un||meta[a.getAttribute('data-target')])return;meta[a.getAttribute('data-target')]={t:a.querySelector('.t').textContent,n:a.querySelector('.n').textContent,u:un.getAttribute('data-ulabel'),c:un.style.getPropertyValue('--c')};});
  function isReport(id){return kindOf[id]==='report';}
  function seqFor(ctx){return ids.filter(function(i){return ctxOf[i]===ctx;});}
  // KEY keeps the last report read in any course (the name predates the second course); LKEY+ctx the last per course.
  var KEY='__STORE_TAB__', LKEY='__STORE_LAST__', UKEY='__STORE_UNITS__';
  var drawer=document.getElementById('drawer'),prevB=document.getElementById('prevB'),nextB=document.getElementById('nextB'),homeB=document.getElementById('homeB'),arrows=document.getElementById('arrows');
  var curU=document.getElementById('curU'),curT=document.getElementById('curT'),cur=document.getElementById('cur');
  var current=null;
  // top-bar context stays on one line: full "ROME · UNIT 1 · 1.2", shortened to "U1" only when the bar is too narrow
  var curFull='';
  function fitCur(){curU.textContent=curFull;if(curU.scrollWidth>curU.clientWidth)curU.textContent=curFull.replace('UNIT ','U');}
  window.addEventListener('resize',fitCur);
  try{document.fonts.ready.then(fitCur);}catch(e){}
  function get(k){try{return localStorage.getItem(k);}catch(e){return null;}}
  function put(k,v){try{localStorage.setItem(k,v);}catch(e){}}

  // groups in the drawer (.dunit): a course's units are an accordion (data-accordion), one open at a time, closed by default (a
  // markdown course's groups are independent, Units open by default, in its markup). The reader's choice is remembered per
  // group (1 open, 0 closed; keys are namespaced per course).
  var opened={};try{opened=JSON.parse(get(UKEY)||'{}')||{};}catch(e){}
  [].slice.call(document.querySelectorAll('.dunit')).forEach(function(un){
    var st=opened[un.getAttribute('data-unit')];if(st!==undefined)un.querySelector('.duh').setAttribute('aria-expanded',st===1?'true':'false');});
  drawer.addEventListener('partchange',function(e){var d=e.detail;if(!d.group)return;
    d.closes.forEach(function(o){opened[o.getAttribute('data-unit')]=0;});
    opened[d.group.getAttribute('data-unit')]=d.open?1:0;put(UKEY,JSON.stringify(opened));});

  // the parts of a page (LEARN-1). A fetched file is as the build wrote it, with no word of the library in it: here it gets the
  // names of its parts when it lands, so an open page of last week reads a file of today, and the other way round.
  function each(root,sel,f){[].slice.call(root.querySelectorAll(sel)).forEach(f);}
  function part(el,name){if(el)el.setAttribute('data-part',name);}
  function named(root,sel,name){each(root,sel,function(el){el.setAttribute('data-el',name);});}
  // backlog 67: a wide figure or table that has a name is a stop for the keyboard while it scrolls (lib/wide.json). The name is of words
  // that the reader sees: the title of the figure or the first sentence of its caption, the first row with words of a table.
  // The role is group and not the region of the library: a name needs a role also while all is in view, and a page can have 28 of them, too many landmarks
  function nameOf(f){
    var fig=f.closest('figure'),kind=f.classList.contains('tbl')?'Table':'Figure',words='';
    function text(el){return el?el.textContent.replace(/[\s\u2060]+/g,' ').trim():'';}
    if(kind==='Table')[].some.call(f.querySelectorAll('tr'),function(r){return words=[].map.call(r.children,text).filter(Boolean).join(', ');});
    else if(fig)words=text(fig.querySelector('.viz-title'))||text(fig.querySelector('figcaption')).replace(/^(.*?[^\s.(]{2})\.\s["“‘']?[A-Z].*$/,'$1').replace(/\.$/,'');   // "c. AD 10" and "D. R." end no sentence
    if(words.length>110)words=words.slice(0,110).replace(/[\s,;:(]+\S*$/,'')+'…';
    return kind+(words?': '+words:'');}
  function dress(root){
    // figure frames (P44, 29 Oct 2026): below 768 px a figure keeps its natural size and scrolls sideways in its .viz-scroll
    // frame; the theme fades the edges that data-more names, and the cue line shows only while the drawing is wider than the
    // frame. P68: a wide table's frame (.tbl) gets the same. P58: a drawing centred in a wider svg (a narrow tree) names where
    // it starts (data-x0), P79: a tree also its root's right edge (data-xr): the frame opens there, as shares of its width
    each(root,'.viz-scroll, .report .tbl',function(f){if(f.hasAttribute('data-part'))return;
      var cue=f.nextElementSibling;
      if(!cue||!cue.classList.contains('viz-cue')){cue=document.createElement('p');cue.className='viz-cue';cue.hidden=true;cue.textContent='scroll sideways for the whole '+(f.classList.contains('tbl')?'table':'figure');f.parentNode.insertBefore(cue,f.nextSibling);}
      cue.setAttribute('data-el','cue');
      var sv=f.querySelector('svg[data-x0], svg[data-xr]'),vb=sv&&sv.viewBox&&sv.viewBox.baseVal;
      if(vb&&vb.width){sv.setAttribute('data-el','drawing');f.setAttribute('data-from',(+sv.getAttribute('data-x0')||0)/vb.width);f.setAttribute('data-to',(+sv.getAttribute('data-xr')||0)/vb.width);}
      f.setAttribute('role','group');f.setAttribute('aria-label',nameOf(f));part(f,'wide');});
    each(root,'.pbox',function(b){named(b,'pre','text');named(b,'.copy','button');b.setAttribute('data-words','copied|selected, copy manually');
      // backlog 67: a screen reader hears here what the button says. It is there, and empty, before the words come
      if(!b.querySelector('[data-el="said"]')){var s=document.createElement('span');s.className='hsr';s.setAttribute('role','status');s.setAttribute('data-el','said');b.appendChild(s);}
      part(b,'copy');});
    each(root,'.hbtn.cont',function(b){var box=b.parentNode;b.setAttribute('data-el','link');named(b,'b','words');named(box,'.hbtn.start','start');part(box,'continue');});}
  // show a page's parts as they are now, before anything is measured or scrolled
  function bring(p){if(p){dress(p);parts.sync(p);}}
  // S-NAV1 step G (the fresh check's finding 1): every line of a drawing swells by its own SVG transform, which runs on
  // the main thread, so a drawing (.topo: a hero's layer, a tile's patch, a separator, a relief) out of the viewport
  // holds still: one IntersectionObserver marks it .off (theme 4i pauses its lines' swell there) and unmarks it in
  // view, where its lines go on from where they stopped. A hidden panel's drawings never intersect, so they hold still
  // too; a panel fetched later has its drawings watched when it lands (load). Under reduced motion nothing animates and
  // the class changes nothing; without IntersectionObserver every drawing runs, as before.
  var topoSeen=typeof WeakSet==='function'?new WeakSet():null,topoIO=null;
  try{if(topoSeen&&window.IntersectionObserver)topoIO=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('off',!e.isIntersecting);});});}catch(e){topoIO=null;}
  function watchTopo(root){if(!topoIO||!root)return;[].slice.call(root.querySelectorAll('.topo')).forEach(function(t){if(topoSeen.has(t))return;topoSeen.add(t);topoIO.observe(t);});}
  watchTopo(document);
  // P68 · the reading layout (1 Nov 2026). A unit or report (built by mdcourse.reading) reads one section at a time:
  // .report.steps holds one .sec per h2; the sticky .stepbar shows "Section n of N", the progress bar, the section
  // menu and the "Whole unit" toggle. The part `reader` does it; the section last read is kept here per page (SKEY+id, from 0),
  // so Continue, a drawer item or a reload reopens it there. A link to an id inside the page (the menu, a section's next and
  // previous, a deep link #m54-3, a link into the Sources or "How this unit was made" accordion) shows that section or opens
  // that accordion first, then scrolls to it. "Whole unit" shows every section for search and print; the bar follows the scroll.
  var SKEY='__STORE_SECTION__';
  function initSteps(p){
    var r=p&&p.querySelector('.report.steps'),bar=p&&p.querySelector('.stepbar');if(!r||!bar||p.getAttribute('data-part')==='reader')return;
    var n=0;[].slice.call(r.children).forEach(function(s){if(s.classList.contains('sec')){s.setAttribute('data-el','step');n++;}});
    named(r,'h2.band','head');each(r,'h2.band',function(h){h.tabIndex=-1;});   // backlog 67: the focus goes to the heading when the link that was used goes away with its section
    named(p,'.secnav a[data-step], .seclist a','link');named(p,'.process','end');
    named(bar,'.sof b','number');named(bar,'.stt','title');named(bar,'.seclist .t','words');named(bar,'.sprog i','progress');named(bar,'.secmenu','menu');
    named(bar,'.whole','whole');part(bar.querySelector('.whole'),'button');
    var list=bar.querySelector('.seclist');bar.setAttribute('data-el','bar');list.setAttribute('data-current','step');part(list,'contents');
    var k=parseInt(get(SKEY+p.id),10);if(!(k>=0&&k<n))k=0;
    p.setAttribute('data-at',k+1);part(p,'reader');put(SKEY+p.id,String(k));
    parts.sync(p);}
  document.addEventListener('partchange',function(e){var p=e.target;if(p.getAttribute('data-part')==='reader'&&e.detail.at)put(SKEY+p.id,String(e.detail.at-1));});
  function lastAny(){var s=get(KEY);return s&&isReport(s)&&meta[s]?s:null;}
  function lastIn(ctx){var s=get(LKEY+ctx);if(s&&isReport(s)&&ctxOf[s]===ctx&&meta[s])return s;s=lastAny();return s&&ctxOf[s]===ctx?s:null;}

  function show(id,scroll){
    if(ids.indexOf(id)<0)id='home';
    current=id;var ctx=ctxOf[id];
    panels.forEach(function(p){var off=p.id!==id;if(p.hidden!==off)p.hidden=off;});   // a write that changes nothing is heard by the library too
    bring(document.getElementById(id));
    var sec=secOf(id),any=false;
    navs.forEach(function(n){var on=n.getAttribute('data-navctx')===sec;n.hidden=!on;any=any||on;});
    if(subNav)subNav.hidden=!any;
    items.forEach(function(a){var on=a.getAttribute('data-target')===id;a.classList.toggle('is-active',on);if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
      if(on){var un=a.closest('.dunit');if(un&&un.querySelector('.duh').getAttribute('aria-expanded')!=='true')parts.unfold(un);}});
    // the main nav marks where the reader is: Home on the home and the site pages under it, an area on its page and on
    // every page of its courses (aria-current "page" on the page itself, "true" inside its section)
    mainItems.forEach(function(a){var t=a.getAttribute('data-target'),secs=' '+(a.getAttribute('data-secs')||'')+' ';
      var exact=t===id,here=exact||(t==='home'?!sec:!!sec&&(t===sec||secs.indexOf(' '+sec+' ')>=0));
      a.classList.toggle('is-active',here);if(here)a.setAttribute('aria-current',exact?'page':'true');else a.removeAttribute('aria-current');});
    var m=meta[id]||{};
    curFull=m.n?(m.u||'')+' · '+m.n:(m.u||'');fitCur();curT.textContent=m.t||'';cur.style.setProperty('--c',m.c||'');
    homeB.classList.toggle('is-here',id==='home');
    if(id==='home')homeB.setAttribute('aria-current','page');else homeB.removeAttribute('aria-current');
    var seq=seqFor(ctx),k=seq.indexOf(id);
    arrows.hidden=seq.length<2||ctx==='root';
    prevB.disabled=k<=0;nextB.disabled=k>=seq.length-1;
    if(isReport(id)){put(KEY,id);put(LKEY+ctx,id);}
    updateContinue();
    if(scroll)window.scrollTo(0,0);
    var done=load(id);
    // a fetched panel's continue button and unit cards (a course home, P22) only exist once its file has landed
    done.then(function(ok){if(ok&&current===id){initSteps(document.getElementById(id));pager(id);prefetch(id);if(kindOf[id]==='course')updateContinue();}});
    return done;
  }
  function pager(id){
    var pg=document.querySelector('#'+id+' .pager');
    if(pg&&!pg.innerHTML){
      var ctx=ctxOf[id],rs=reportsBy[ctx]||[],r=rs.indexOf(id),h='';
      // P68: each card says which way it goes, then the code and the title
      if(r>0){var p=meta[rs[r-1]];h+='<a href="#'+rs[r-1]+'" class="prev"><span>Previous unit'+(p.n?' · '+p.n:'')+'</span><b>'+p.t+'</b></a>';}
      if(r>=0&&r<rs.length-1){var n=meta[rs[r+1]];h+='<a href="#'+rs[r+1]+'" class="next"><span>Next unit'+(n.n?' · '+n.n:'')+'</span><b>'+n.t+'</b></a>';}
      pg.innerHTML=h;
    }
  }
  // fetch a panel's file into its stub; resolves true when the panel holds its content (at once for a panel in the page)
  var loading={};
  function load(id){
    var p=document.getElementById(id),src=p&&p.getAttribute('data-src');
    if(!src||p.hasAttribute('data-loaded'))return Promise.resolve(true);
    if(loading[id])return loading[id];
    if(!p.innerHTML||p.hasAttribute('data-failed'))p.innerHTML='<p class="hnote">Loading…</p>';
    p.removeAttribute('data-failed');
    loading[id]=fetch(src).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);return r.text();}).then(function(t){
      p.innerHTML=t.replace(/^<meta name="tdm-reservation"[^>]*>\s*/,'');p.setAttribute('data-loaded','');p.removeAttribute('data-failed');delete loading[id];bring(p);watchTopo(p);return true;
    },function(err){
      delete loading[id];p.setAttribute('data-failed','');
      var m=meta[id]||{},esc=function(x){return String(x).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
      p.innerHTML='<header class="phead"><h1>'+esc(m.t||'This page')+'</h1></header><p class="prov flag">The page could not be loaded ('+esc(err&&err.message||'network error')+'). Check the connection and try again.</p><div class="hlinks" data-one><a class="hbtn alt" href="#'+id+'" data-target="'+id+'"><span>Try again</span><b>'+esc((m.n?m.n+' ':'')+(m.t||''))+'</b></a></div>';
      return false;
    });
    return loading[id];
  }
  // the next report in the course is fetched in the background, so turning the page does not wait
  function prefetch(id){
    var rs=reportsBy[ctxOf[id]]||[],r=rs.indexOf(id);
    if(r<0||r>=rs.length-1)return;
    setTimeout(function(){load(rs[r+1]);},400);
  }
  // on each course home, open the unit card holding that course's last report (or the first card), once
  function openCards(){
    [].slice.call(document.querySelectorAll('.panel[data-kind="course"]')).forEach(function(home){
      var ctx=home.getAttribute('data-ctx'),s=lastIn(ctx)||(reportsBy[ctx]||[])[0];
      var cards=[].slice.call(home.querySelectorAll('details[data-mods]')),hit=null;   // P93: a history unit's tile, the summary of its disclosure
      if(s)cards.forEach(function(c){if((' '+c.getAttribute('data-mods')+' ').indexOf(' '+s+' ')>=0)hit=c;});
      if(!hit)hit=cards[0];
      if(hit&&!hit.dataset.auto){hit.open=true;hit.dataset.auto='1';}
    });
  }
  // continue buttons: each course home's resumes within its course (P91, 4 Nov 2026: the home has none; Pedro: one
  // state across every course is "kind of useless until we create a login system")
  function updateContinue(){
    [].slice.call(document.querySelectorAll('.hbtn.cont')).forEach(function(b){
      var s=lastIn(b.getAttribute('data-course')),box=b.parentNode;if(box.getAttribute('data-part')!=='continue')dress(box.parentNode);
      // the course's Start button shows only while there is nothing to continue; data-one when a single button is left
      parts.resume(box,s?{href:'#'+s,words:(meta[s].n?meta[s].n+' ':'')+meta[s].t}:null);if(s)b.setAttribute('data-target',s);
      var vis=[].filter.call(box.querySelectorAll('.hbtn'),function(x){return !x.hidden;}).length;
      if(vis===1)box.setAttribute('data-one','');else box.removeAttribute('data-one');
    });
    openCards();}
  // P91: a target that is not a panel but an id inside one (a shelf spine's #greece-u3, a unit's breadcrumb) is routed
  // as a link to it would be: its panel is shown (fetched first if need be) and the id revealed
  // S-NAV1 (21 Nov 2026): each move is a real history entry, so a back swipe walks the site, not out of it. go() saves the
  // scroll of the entry it leaves in that entry's state ({y}), then pushes '#'+id; popstate (back, forward, a plain hash
  // link) routes and puts back the y its entry kept, once the panel holds its content. The first load only routes (no
  // push). Where pushState throws (the artifact's sandboxed frame may refuse it) go() falls back to replaceState, the
  // behaviour before S-NAV1; where that throws too, the panel is shown without touching the address.
  // S-NAV2 Fix 2 (P-NAV7, 22 Nov 2026): a readout of history, only with ?debug in the page's address (Pedro: the left-edge
  // swipe leaves the artifact's frame but walks the site on Pages). Without it DBG stays null: no element, no listener,
  // no storage key, and every dbg() call returns at once, so go(), popstate and hashchange behave exactly as before.
  // With it: a small fixed panel (theme section 10, .dbg) lists the frame's context on load (top level or a frame, the
  // address, the referrer, history.length and state), each go() (which branch: pushState, replaceState for a place inside
  // the page, pushState threw and the replaceState fallback, or the same address), each popstate and hashchange, a
  // replaceState refused while saving the scroll, and pagehide; its first line is the summary (history.length, whether
  // pushState threw, the last branch). The log is kept in localStorage (KEY+'.debug', the last 300 lines), so a swipe that
  // leaves the frame and comes back shows the earlier load's lines above the new ones; Copy puts the whole text on the
  // clipboard (or selects it, where the frame refuses the clipboard), Clear empties it, Hide folds the panel to its bar.
  var DBG=null;
  try{if(/[?&]debug(=|&|$)/.test(location.search))DBG={lines:[],threw:0,last:'none yet',t0:Date.now()};}catch(e){}
  function dbgH(){try{return location.hash||'(none)';}catch(e){return '?';}}
  function dbgS(s){try{return s===null||s===undefined?String(s):JSON.stringify(s);}catch(e){return '?';}}
  function dbgSum(){if(!DBG||!DBG.sum)return;var n='?';try{n=history.length;}catch(e){}
    DBG.sum.textContent='history.length '+n+' · pushState threw '+(DBG.threw?'yes ('+DBG.threw+')':'no')+' · last go(): '+DBG.last;}
  function dbg(s){if(!DBG)return;var n='?';try{n=history.length;}catch(e){}
    var line='+'+((Date.now()-DBG.t0)/1000).toFixed(2)+'s  '+s+'  [length '+n+', hash '+dbgH()+']';
    DBG.lines.push(line);try{localStorage.setItem(KEY+'.debug',JSON.stringify(DBG.prev.concat(DBG.lines).slice(-300)));}catch(e){}
    if(DBG.pre){DBG.pre.textContent=DBG.prev.concat(DBG.lines).join('\n');DBG.pre.scrollTop=DBG.pre.scrollHeight;}
    dbgSum();}
  if(DBG){(function(){
    var prev=[];try{prev=JSON.parse(localStorage.getItem(KEY+'.debug')||'[]')||[];}catch(e){prev=[];}
    DBG.prev=prev.length?prev.concat(['--- a new load ---']):[];
    var box=document.createElement('section');box.className='dbg';box.setAttribute('aria-label','History readout');
    var bar=document.createElement('div');bar.className='dbg-bar';
    var sum=document.createElement('p');sum.className='dbg-sum';
    function btn(t,f){var b=document.createElement('button');b.type='button';b.className='dbg-b';b.textContent=t;b.addEventListener('click',f);bar.appendChild(b);return b;}
    var pre=document.createElement('pre');pre.className='dbg-log';
    btn('Copy',function(){var t=sum.textContent+'\n'+pre.textContent;
      function sel(){try{var r=document.createRange();r.selectNodeContents(pre);var s=window.getSelection();s.removeAllRanges();s.addRange(r);}catch(e){}}
      try{if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(function(){dbg('copied to the clipboard');},function(){sel();dbg('clipboard refused: the text is selected, copy it by hand');});else sel();}catch(e){sel();}});
    btn('Clear',function(){DBG.prev=[];DBG.lines=[];try{localStorage.removeItem(KEY+'.debug');}catch(e){}pre.textContent='';dbg('cleared');});
    btn('Hide',function(){var on=box.classList.toggle('dbg-min');this.textContent=on?'Show':'Hide';});
    box.appendChild(sum);box.appendChild(bar);box.appendChild(pre);
    (document.body||document.documentElement).appendChild(box);
    DBG.sum=sum;DBG.pre=pre;
    var top='?';try{top=window.top===window?'top level':'in a frame';}catch(e){top='in a frame (top not readable)';}
    var anc='';try{if(location.ancestorOrigins&&location.ancestorOrigins.length)anc=[].slice.call(location.ancestorOrigins).join(' < ');}catch(e){}
    dbg('load: '+top+(anc?' (ancestors '+anc+')':''));
    dbg('address '+location.origin+location.pathname+location.search+' · referrer '+(document.referrer||'(none)'));
    var sr='?';try{sr=history.scrollRestoration;}catch(e){}
    dbg('state '+dbgS(history.state)+' · scrollRestoration '+sr+' · '+navigator.userAgent);
    window.addEventListener('pagehide',function(e){dbg('pagehide'+(e.persisted?' (to the back-forward cache)':''));});
    window.addEventListener('pageshow',function(e){if(e.persisted)dbg('pageshow from the back-forward cache');});
  })();}
  try{if('scrollRestoration' in history)history.scrollRestoration='manual';}catch(e){}
  var saveT=0,routed=null;
  function saveY(){clearTimeout(saveT);try{var y=Math.round(window.scrollY||0),s=history.state;if(!s||s.y!==y)history.replaceState({y:y},'');}catch(e){if(DBG)dbg('saveY: replaceState threw '+e.name);}}
  window.addEventListener('scroll',function(){clearTimeout(saveT);saveT=setTimeout(saveY,200);},{passive:true});
  // S-NAV1 step G (the fresh check's finding 8): a link the browser follows itself (a unit's pager card, a plain hash
  // link) saves the scroll first, at once, so a tap inside the debounce (a momentum scroll) leaves the entry its y
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#"]');if(a)saveY();},true);
  function go(id){
    var h='#'+id,br='the same address, no history call',n0=DBG?history.length:0;
    if(location.hash!==h){saveY();
      // S-NAV1 step G (finding 9): a place inside the page shown (an edition of one track: its area's band on the home,
      // #track-<id>) changes the address without a new entry, since the reader has not left the page
      var el=ids.indexOf(id)<0&&document.getElementById(id),pn=el&&el.closest('.panel'),here=!!pn&&pn.id===current;
      // br names the branch taken, for the ?debug readout only
      try{if(here){history.replaceState(history.state,'',h);br='replaceState (a place inside the page shown)';}else{history.pushState({y:0},'',h);br='pushState';}}
      catch(e){br=(here?'replaceState':'pushState')+' threw '+e.name;if(DBG&&!here)DBG.threw++;
        try{history.replaceState(null,'',h);br+=', replaceState fallback';}catch(e2){br+=', the fallback threw '+e2.name+' too: the address is unchanged';}}}
    if(DBG){DBG.last=br;dbg('go '+id+': '+br+' (length was '+n0+')');}
    routed=location.hash;
    if(ids.indexOf(id)<0){route();return;}show(id,true);}
  prevB.addEventListener('click',function(){var seq=seqFor(ctxOf[current]),k=seq.indexOf(current);if(k>0)go(seq[k-1]);});
  nextB.addEventListener('click',function(){var seq=seqFor(ctxOf[current]),k=seq.indexOf(current);if(k<seq.length-1)go(seq[k+1]);});
  homeB.addEventListener('click',function(e){e.preventDefault();go('home');});
  document.addEventListener('click',function(e){
    if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;
    var a=e.target.closest&&e.target.closest('[data-target]');if(!a||a.classList.contains('ditem'))return;
    var t=a.getAttribute('data-target');if(!t)return;e.preventDefault();go(t);});
  items.forEach(function(a){a.addEventListener('click',function(e){var t=a.getAttribute('data-target');if(parts.shut(drawer))document.getElementById('menuB').focus();if(!t)return;e.preventDefault();go(t);});});

  // the head of the page puts the stored theme on it before the first picture (build.py)
  document.getElementById('themeB').addEventListener('partchange',function(e){put('__STORE_THEME__',e.detail.value);});

  // route() returns a promise that settles once the panel holds its content (and any target inside it is revealed)
  function route(){
    routed=location.hash;
    var h=(location.hash||'').slice(1);
    if(h==='next')h='home';
    if(!h)return show('home',false);
    if(ids.indexOf(h)>=0)return show(h,true);
    var el=document.getElementById(h);
    if(el){var p=el.closest('.panel');if(p)return show(p.id,false).then(function(){if(current===p.id)parts.reveal(el);});}
    // an id inside a file not yet fetched: a report section (#m23-2) by its numbering, its accordions (#m23-sources,
    // #m23-made, P68; #m23-note, P73) by their suffix, any other (#rs-u3) by data-anchors
    var pid=h.replace(/-(\d+|sources|made|note)$/,'');
    if(pid===h||!isReport(pid)){pid=null;panels.some(function(p){if((' '+(p.getAttribute('data-anchors')||'')+' ').indexOf(' '+h+' ')>=0){pid=p.id;return true;}});}
    if(pid)return show(pid,false).then(function(){var t=document.getElementById(h);if(t&&current===pid)parts.reveal(t);});
    return show('home',false);
  }
  // route, then put back the scroll the entry kept (an entry without one keeps what route did: the top, or the target)
  function routeTo(st){clearTimeout(saveT);var y=st&&typeof st.y==='number'?st.y:null,h=location.hash;
    route().then(function(){if(y!==null&&location.hash===h)window.scrollTo(0,y);});}
  window.addEventListener('popstate',function(e){if(DBG)dbg('popstate, state '+dbgS(e.state));routeTo(e.state);});
  // a hash change popstate has not routed already (an older browser fires hashchange alone for a plain hash link)
  window.addEventListener('hashchange',function(e){if(DBG)dbg('hashchange '+String(e.oldURL||'').replace(/^[^#]*/,'')+' -> '+String(e.newURL||'').replace(/^[^#]*/,'')+(location.hash!==routed?', routed here':', already routed'));
    if(location.hash!==routed)routeTo(history.state);});
  // LEARN-2: the library asks checkVisibility() before it gives the focus back; Safari has it since 17.4. Without it the menu and "Whole unit" would stop half way
  if(!Element.prototype.checkVisibility)Element.prototype.checkVisibility=function(){return this.getClientRects().length>0&&getComputedStyle(this).visibility==='visible';};
  // the listeners of the library come last: a link that the site routes is routed by then
  parts.mount(document);
  // LEARN-2: back to the first section is the top of the page here, with the unit's title, also when its heading is under the
  // fold (102 of 270 units on a phone of 360 px). The library goes to the heading then. And after "Whole unit" with a finger or a mouse (detail
  // is 0 for a key) the library puts the focus on the bar: Space would open the list and not scroll. docs/plans/learn-2/README.md has both changes
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-part="reader"] :is([data-el="link"],[data-el="whole"])');
    if(!a||a.dataset.el==='link'&&!e.defaultPrevented)return;
    var p=a.closest('[data-part="reader"]'),bar=p.querySelector('.secmenu>summary');if(e.detail&&a.dataset.el==='whole'&&document.activeElement===bar)bar.blur();
    if(p.dataset.at==='1'&&!p.hasAttribute('data-whole'))window.scrollTo(0,0);});
  routeTo(history.state);
})(__PARTS__);
