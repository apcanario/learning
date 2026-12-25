# LEARN-1: the reading parts of the Academy as parts of the library

Since LEARN-2 (25 Dec 2026) the parts come from the toolkit into `kit/lib/`, with their contracts. `kit/parts/`, `lib/*.js` and the contracts here are gone; `lib/parts/` keeps the examples that `npm run parts` reads. See `../learn-2/README.md`.

What a part does came out of `kit/shell.js` into `lib/`, in the form of `ui/lib/` of apcanario/toolkit (read at 9514fb4). The site runs on a plain copy (`kit/parts/`); `kit/library.py` finds a difference and puts the files into the one script of the page. The figures: `figures.md`.

## The parts

| Part | What it does (the library) | What draws it (`design/theme.css`) | What stays here (`kit/shell.js`, `kit/build.py`) |
|---|---|---|---|
| **drawer** | opens and closes; at the side from a given width; folds its groups, one at a time if asked; brings the page one is on into view; Escape, a tap beside it, the focus back | the panel, the scrim, the slide, the fold, the page that does not move behind it | the two levels of links, which group is shown, which groups are kept |
| **reader** | one step or the whole; the number, the title, the progress; next, previous, the list; `reveal()` finds the step and the blocks round an element | a step that is not on, the sticky bar, what comes after the last step | the cut into sections (`kit/mdcourse.py`), the place that is kept, the addresses |
| **contents** | marks the link of the place that is read, by the app or by the scroll | the mark | the links, in the build |
| **continue** | `resume(part, place or null)`: the link back or the way to begin | the buttons | which page was last, for each course, and where that is kept |
| **wide** | on which side there is more; the words under it only then; opens where the drawing begins | the fade | the words, and where a drawing begins (`data-x0`, `data-xr` of `kit/viz.py`) |
| **copy** | copies, says so, says its own words again; selects the text when the browser refuses | the button that did it | the words |
| **theme** | turns `data-theme`; begins at what the system asks for | both palettes, sun and moon | the choice that is kept, and the line in the head that puts it on the page before the first picture |
| **questions** | nothing: a contract with no code, as card and row. A native `details` opens an answer | the list and its marks | the build finds the questions in the text |

`button` came from the library (`take.py`): "Whole unit" is one.

**Not a part.** The breadcrumbs: links in a `nav`, with no behaviour. The previous and next arrows of the top bar: two buttons of the router. The mark of the menu's current page: the router writes `aria-current`. The held drawings out of view (`.topo.off`): an observer of 5 lines for one drawing of this site.

## Is the drawer not a sheet with disclosures in it?

Looked at first. No, for three reasons.
1. The sheet is a native `dialog` that `showModal()` opens. From 1100 px the same element is a list in the page. One markup cannot be both, and two copies of its 397 links make the page 154 KB larger.
2. A sheet makes the page behind it dead and holds the focus. The menu does not, and Pedro's condition is that nothing acts differently.
3. The group heads are buttons with `aria-expanded`. A native `details` has another role in the tree.

## What the library has already and the site draws by hand

Taken where the proof stayed equal: `core`, `button`. Not taken, with the reason:
- `disclosure`: the answers, sources and briefs are native `details` already. The part adds an event before the change, and nobody here listens to it.
- `pager`: its end keeps the focus with `aria-disabled`. The arrows of the top bar are `disabled`: another tree and another look. A repair for a later row.
- `sheet`: see above. `tabs`, `choice`, `switch`, `slider`, `field`, `toast`: the site has none.

## For the one who brings them into the toolkit

1. `lib/*.js` to `ui/lib/`, `lib/parts/*` to `ui/lib/parts/`. With that done on a clone of 9514fb4, `node ui/guide-check.mjs` gives 0 faults (10 guides), the 28 tests of `lib-guides` pass, and the loose type check finds nothing.
2. `status.since` in each guide is the commit of the clone that was read. Write the commit in which they come in.
3. `lib.css` needs the rule that the drawer has in its contract: `:where(html:has(> body > [data-part="drawer"][data-open])) { overflow: hidden; }`.
4. `reader` needs `contents` and `button` beside it. `take.py` does not bring a part that another one needs: name all three.
5. Each look must draw them, and the counts of the parts in the README and in the tests of the board change.
6. Then here: `take.py button drawer reader contents continue wide copy theme --into kit/lib`, and `kit/parts/` goes.

## The proof

In `kit/`: `npm run front` (the site against the one of 9daef92), `npm run front -- plant` (31 planted faults), `npm run parts` (each part alone, also in a shadow root). What is meant to differ is in `kit/front/known.json`, with the faults of today.
