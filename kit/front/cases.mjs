// What a reader does, step by step. Each case runs in both sites; after each step the whole state is read (probe.js), at `look` also the picture and the tree.
// hand: tap (a finger, or the mouse where the size has none), key, wheel, note. A case names what a person sees: an id, a class of the markup, never a state class.
const MENU = '#menuB', UNIT = 'm73', LONG = 'read-dd-sp3', WIDE = 'read-ia7';
const link = to => `#drawer a.ditem[data-target="${to}"]`;
const sec = (id, n) => `#${id} .seclist li:nth-child(${n}) a`;
const next = (id, n) => `#${id} .report.steps > .sec:nth-child(${n}) .secnav .snext`, prev = (id, n) => `#${id} .report.steps > .sec:nth-child(${n}) .secnav .sprev`;
const summary = id => `#${id} .secmenu > summary`, whole = id => `#${id} .stepbar .whole`;
const group = n => `:nth-match(#drawer [data-navctx]:not([hidden]) .duh, ${n})`, inGroup = (g, n) => `:nth-match(#drawer [data-navctx]:not([hidden]) .dunit, ${g}) .ditem:nth-child(${n})`;

async function menu(h) {
  await h.tap(MENU); await h.look('the menu is open');
  await h.tap(group(2)); await h.tap(group(3)); await h.look('another group is open'); await h.tap(group(3));
  await h.key('Escape'); await h.look('Escape');
  await h.tap(MENU); await h.tap('#closeB'); await h.look('closed by its button');
  await h.tap(MENU); await h.beside(); await h.look('closed by a tap beside it');
  await h.key('Tab'); await h.key('Tab');
  await h.tap(MENU); await h.tap(group(1)); await h.tap(inGroup(1, 1)); await h.look('a page from the menu');
}
async function area(h) {
  await h.tap(MENU); await h.tap(link('track-history')); await h.tap(MENU); await h.look('the courses of an area');
  await h.tap(link('rome')); await h.tap(MENU); await h.tap(group(4)); await h.reload(); await h.tap(MENU); await h.look('the groups after a reload');
}
async function reader(h) {
  await h.look('the first section');
  await h.tap(next(LONG, 1)); await h.look('the next section'); await h.tap(next(LONG, 2)); await h.tap(prev(LONG, 3));
  await h.tap(summary(LONG)); await h.look('the list of sections'); await h.tap(`#${LONG} h1, #${LONG} .report.steps > .sec:nth-child(2) h2`, { force: true }); await h.tap(summary(LONG)); await h.tap(sec(LONG, 21)); await h.look('the last section: what comes after it');
  await h.tap(prev(LONG, 21)); await h.look('not the last any more');
  await h.tap(summary(LONG)); await h.tap(`#${LONG} .secx a`); await h.look('the sources');
  await h.tap(summary(LONG)); await h.tap(sec(LONG, 1)); await h.look('the first again, from the top');
}
async function all(h) {
  await h.tap(next(LONG, 1)); await h.tap(next(LONG, 2));
  await h.tap(summary(LONG)); await h.tap(whole(LONG)); await h.look('the whole unit');
  for (const y of [6000, 9000, 200, 14000]) await h.scroll(y);
  await h.tap(summary(LONG)); await h.look('the place in the list'); await h.tap(sec(LONG, 9)); await h.look('a section from the list');
  await h.reload(); await h.look('one section again after a reload');
}
const from = (id, more = {}) => ({ at: id, ...more });

export const CASES = [
  { name: 'menu, a finger', want: from('greece', { size: 'phone' }), go: menu },
  { name: 'menu, a tablet', want: from('greece', { size: 'tablet', light: true }), go: menu },
  { name: 'menu, a small window and a mouse', want: from('greece', { size: 'mouse' }), go: menu },
  { name: 'menu, the courses of an area', needs: 'rome', want: from('greece', { size: 'phone' }), go: area },
  { name: 'menu, the courses of an area, a tablet', needs: 'rome', want: from('greece', { size: 'tablet' }), go: area },
  { name: 'menu, with motion', want: from('greece', { size: 'phone', motion: true }), go: async h => { for (const [what, on] of [['opens', MENU], ['closes', '#closeB']]) { await h.moves(what, on); await h.look(what); } } },
  { name: 'side list, wide', want: from('rome', { size: 'wide' }), go: async h => { await h.look('the list at the side'); await h.tap(group(5)); await h.tap(group(6)); await h.look('a group'); await h.tap(inGroup(6, 2)); await h.key('Escape'); await h.look('a unit'); await h.tap('#nextB'); await h.tap('#prevB'); await h.tap('#drawer .dhome'); await h.look('home'); } },
  { name: 'side list, the screen turns with the menu open', want: from('greece', { size: 'tablet' }), go: async h => { await h.tap(MENU); await h.size(1180, 820); await h.look('turned'); await h.key('Escape'); await h.size(820, 1180); await h.look('turned back'); await h.tap(MENU); await h.look('the menu again'); } },
  { name: 'a course with free groups', want: from('brand-a', { size: 'phone' }), go: async h => { await h.tap(MENU); await h.look('units open'); await h.tap(group(2)); await h.look('both open'); await h.tap(group(1)); await h.tap('#closeB'); await h.reload(); await h.tap(MENU); await h.look('kept'); } },
  { name: 'reader, a finger', want: from(LONG, { size: 'phone' }), go: reader },
  { name: 'reader, a tablet', want: from(LONG, { size: 'tablet' }), go: reader },
  { name: 'reader, wide', want: from(LONG, { size: 'wide', light: true }), go: async h => { await h.look('the list at the right'); for (const n of [4, 12, 21, 1]) await h.tap(sec(LONG, n)); await h.look('the first'); await h.tap(whole(LONG)); for (const y of [3000, 8000, 12000]) await h.scroll(y); await h.look('the list follows'); await h.tap(sec(LONG, 5)); await h.look('a section'); } },
  { name: 'reader, the whole unit', want: from(LONG, { size: 'phone' }), go: all },
  { name: 'reader, the whole unit on and off', want: from(UNIT, { size: 'phone' }), go: async h => { await h.tap(summary(UNIT)); await h.tap(whole(UNIT)); await h.tap(summary(UNIT)); await h.tap(whole(UNIT)); await h.look('at the top'); await h.tap(next(UNIT, 1)); await h.tap(summary(UNIT)); await h.tap(whole(UNIT)); await h.look('from the second'); await h.tap(sec(UNIT, 4), { list: summary(UNIT) }); await h.tap(summary(UNIT)); await h.tap(whole(UNIT)); await h.look('off from the fourth'); } },
  { name: 'reader, the whole unit off between two sections', want: from(LONG, { size: 'phone' }), go: async h => { await h.tap(summary(LONG)); await h.tap(whole(LONG)); await h.scroll(14000); await h.tap(summary(LONG)); await h.look('the bar names the ninth'); await h.tap(whole(LONG)); await h.look('where it lands'); } },
  { name: 'reader, the sources and back to the same section', want: from(UNIT, { size: 'phone' }), go: async h => { for (const on of [sec(UNIT, 3), `#${UNIT} .secx a`, sec(UNIT, 3)]) { await h.tap(summary(UNIT)); await h.tap(on); } await h.look('nothing after the section'); } },
  { name: 'paper', want: from(WIDE, { size: 'phone' }), go: async h => { await h.tap(next(WIDE, 1)); await h.paper(); await h.look('one section again'); await h.address('m73'); await h.paper(); } },
  { name: 'reader, with motion', want: from(UNIT, { size: 'phone', motion: true }), go: async h => { await h.moves('the next section', next(UNIT, 1)); await h.pause(500); await h.note('moved'); } },
  { name: 'addresses with a part in them', want: from('m73-3', { size: 'phone' }), go: async h => { await h.look('a section'); for (const to of ['m73-sources', 'm73-made', 'm12-2', 'greece-u3', 'r12', 'read-ia7-2', 'nothing-here', 'next', 'changelog', 'read-dd-sp3-note']) { await h.address(to); await h.look(to); } } },
  { name: 'a link into the sources', want: from('read-ia7', { size: 'phone' }), go: async h => { await h.tap('#read-ia7 .report.steps a[href^="#"]:not([data-step])', { first: true, optional: true }); await h.look('where it goes'); } },
  { name: 'continue', want: from('greece', { size: 'phone' }), go: async h => { await h.look('start'); await h.address(UNIT); await h.tap(next(UNIT, 1)); await h.address('greece'); await h.look('continue'); await h.tap('#greece .hbtn.cont'); await h.look('where I was'); await h.address('brand-b'); await h.look('another course: start'); await h.address('greece'); await h.reload(); await h.look('continue after a reload'); } },
  { name: 'back and forward', want: from('home', { size: 'phone' }), go: async h => { await h.tap(MENU); await h.tap(link('track-history')); await h.scroll(300); await h.tap('#track-history a[data-target="greece"]', { first: true }); await h.scroll(500); await h.address(UNIT); await h.tap(next(UNIT, 1)); await h.scroll(700); await h.tap('#nextB'); await h.look('the next unit'); for (const way of ['back', 'back', 'back', 'forward', 'forward', 'back']) await h.way(way); await h.look('back'); } },
  { name: 'wide figures, a finger', want: from(WIDE, { size: 'phone' }), go: async h => { await h.tap(summary(WIDE)); await h.tap(whole(WIDE)); await h.look('cues'); for (const x of [40, 5000, 0]) await h.across(`#${WIDE} .viz-scroll`, x); await h.across(`#${WIDE} .tbl`, 60); await h.size(844, 390); await h.look('turned'); await h.size(390, 844); await h.look('turned back'); } },
  { name: 'wide figures that begin at the drawing', want: from('viz-examples', { size: 'phone' }), go: async h => { await h.look('the figures'); for (const x of [0, 90, 9000]) await h.across('#viz-examples .viz-scroll', x); await h.address('m13-4'); await h.address('r74'); await h.address('viz-examples'); await h.look('again'); } },
  { name: 'questions', want: from('m73', { size: 'phone' }), go: async h => { await h.tap(summary(UNIT)); await h.tap(`#${UNIT} .seclist li:nth-last-child(2) a`); await h.look('questions'); for (const n of [1, 2]) await h.tap(`#${UNIT} .quiz li:nth-child(${n}) summary`); await h.look('two answers'); await h.tap(`#${UNIT} .quiz li:nth-child(1) summary`); await h.focus(`#${UNIT} .quiz li:nth-child(3) summary`); await h.key('Enter'); await h.look('one with a key'); } },
  ...[[undefined, 'copied'], ['refused', 'the browser refuses'], ['none', 'no clipboard']].map(([clipboard, what]) => ({ name: `copy, ${what}`, want: from('syllabus', { size: 'phone', clipboard }), go: async h => { const box = await h.first('#syllabus .copy'); await h.tap(box); await h.look(what); await h.tap(box); await h.copied(); await h.pause(1700); await h.look('after a while'); await h.tap(box); await h.copied(); } })),
  { name: 'theme', want: from('home', { size: 'wide' }), go: async h => { await h.tap('#themeB'); await h.look('light'); await h.reload(); await h.look('kept'); await h.tap('#themeB'); await h.look('dark'); await h.system('light'); await h.look('the system changes, the choice stays'); } },
  { name: 'theme of the system', want: from('home', { size: 'phone', light: true }), go: async h => { await h.system('dark'); await h.look('dark'); await h.system('light'); await h.tap('#themeB'); await h.look('the other one'); } },
  { name: 'keys', want: from(UNIT, { size: 'wide' }), go: async h => { for (let i = 0; i < 6; i++) await h.key('Tab'); await h.focus('#nextB'); await h.key('Shift+Tab'); await h.key('Shift+Tab'); await h.focus(group(8)); await h.key('Enter'); await h.key('Space'); await h.focus(whole(UNIT)); await h.key('Space'); await h.key('End'); await h.look('the end'); await h.key('Home'); await h.focus('#themeB'); await h.key('Enter'); await h.focus('#nextB'); await h.key('Enter'); await h.look('the next unit'); } },
  { name: 'keys, a small window', want: from(UNIT, { size: 'mouse' }), go: async h => { await h.focus(MENU); await h.key('Enter'); await h.key('Tab'); await h.key('Shift+Tab'); await h.key('Escape'); await h.look('closed'); await h.focus(summary(UNIT)); await h.key('Enter'); await h.key('Tab'); await h.key('Tab'); await h.key('Enter'); await h.look('the second section'); } },
  { name: 'keys, the whole unit from the list', want: from(UNIT, { size: 'mouse' }), go: async h => { await h.focus(summary(UNIT)); await h.key('Enter'); await h.focus(whole(UNIT)); await h.key('Enter'); await h.look('the whole unit'); await h.key('Tab'); await h.look('the next key'); } },
  { name: 'reader, the whole unit with a mouse, then keys', want: from(UNIT, { size: 'mouse' }), go: async h => { await h.tap(summary(UNIT)); await h.tap(whole(UNIT)); await h.key('Space'); await h.look('a screen further'); await h.key('Tab'); await h.look('the next key'); } },
  { name: 'keys, the button of the menu while it is open', want: from('greece', { size: 'mouse' }), go: async h => { await h.focus(MENU); await h.key('Enter'); await h.focus(MENU); await h.key('Enter'); await h.look('its button again'); } },
  { name: 'reader, a phone on its side', want: from(UNIT, { size: 'turned' }), go: async h => { await h.look('the first section'); await h.tap(next(UNIT, 1)); await h.look('the second'); await h.tap(prev(UNIT, 2)); await h.look('the first again'); await h.address(LONG); await h.tap(next(LONG, 1)); await h.tap(prev(LONG, 2)); await h.look('the first of a long title'); } },
  { name: 'reader, a small phone', want: from(LONG, { size: 'small' }), go: async h => { await h.tap(next(LONG, 1)); await h.look('the second'); await h.tap(prev(LONG, 2)); await h.look('the first again'); await h.tap(MENU); await h.look('the menu'); } },
  { name: 'reader, a small phone and a first section under the fold', want: from('read-ia10', { size: 'small' }), go: async h => { const id = 'read-ia10'; await h.tap(next(id, 1)); await h.tap(prev(id, 2)); await h.look('the first again'); await h.scroll(300); await h.tap(summary(id)); await h.tap(sec(id, 1)); await h.look('the first from the first'); for (let i = 0; i < 2; i++) { await h.tap(summary(id)); await h.tap(whole(id)); } await h.look('the whole on and off'); } },
  { name: 'reader, a laptop', want: from(LONG, { size: 'laptop' }), go: async h => { await h.tap(sec(LONG, 2), { list: summary(LONG) }); await h.look('the second'); await h.tap(sec(LONG, 1), { list: summary(LONG) }); await h.look('the first again'); } },
  { name: 'copy, refused and left alone', want: from('syllabus', { size: 'phone', clipboard: 'refused' }), go: async h => { const box = await h.first('#syllabus .copy'); await h.tap(box); await h.look('refused'); await h.pause(8500); await h.look('nine seconds later'); } },
  ...['blocked', 'full'].map(storage => ({ name: `storage that is ${storage}`, want: from(UNIT, { size: 'phone', storage }), go: async h => { await h.tap(next(UNIT, 1)); await h.address('greece'); await h.look('the course'); await h.tap('#themeB'); await h.tap(MENU); await h.tap(group(2)); await h.look('the menu'); await h.key('Escape'); await h.address(UNIT); await h.look('the unit'); } })),
  { name: 'storage from another time', want: from('greece', { size: 'phone', storage: { 'hellas-units-open': 'no json', 'pm-last-greece': 'gone', 'hellas-reports-tab': 'm73', 'pm-sec-m73': '99', 'hellas-theme': 'blue' } }), go: async h => { await h.look('the course'); await h.address(UNIT); await h.look('the unit'); await h.tap('#themeB'); } },
  { name: 'a file that does not come', want: from('greece', { size: 'phone', fail: 'r-7.3.html' }), go: async h => { await h.address(UNIT); await h.look('it says so'); await h.comes(); await h.tap(`#${UNIT} .hbtn`); await h.look('again'); } },
  { name: 'the readout of the addresses', want: from('home', { size: 'phone', query: '?debug' }), go: async h => { await h.address('greece'); await h.way('back'); await h.tap('.dbg-b:nth-child(3)'); await h.note('folded'); } },
];
