# LEARN-2: the reading parts come from the shared library

`kit/lib/` has `core`, `button`, `drawer`, `reader`, `contents`, `continue`, `wide`, `copy` and `theme` of apcanario/toolkit at 82ddcaf, taken with its `ui/take.py`. `kit/lib/lock.json` has the commit and the sha256 of each file. `kit/parts/`, the copy of the site, is gone.

- **Behaviour:** the library's. No file of `kit/lib/` is edited here: `kit/library.py` finds an edit and stops the build.
- **Look:** Academy's own, `design/theme.css`. The library's layout files (`drawer.css`, `reader.css`, `wide.css`, `copy.css`) come with the parts, and the page links none of them.
- **Here stays** (`kit/shell.js`): the pages, addresses, history, the stored data, the words, and the three things that the library lacks (below).

Of 337 built files one is different: `index.html`.

## What a person can see or feel

Three differences came with the library. Each one repairs a fault, so each one is in.

| What a person does | Old | New | Picture |
|---|---|---|---|
| "Whole unit" in the list of sections, with a key | the list closes and the focus is on nothing: no frame shows, and a screen reader has no place | the focus is on the bar that opens the list, and its frame shows. The next Tab goes where it went before. Space opens the list there; before, it scrolled the page | `1-whole-unit.jpg` |
| a press on the menu button behind the open menu, with a keyboard (under 1100 px) | the button says "expanded", and the menu stays open | the menu closes | `2-menu-button.jpg` |
| a copy that the browser refuses | "selected, copy manually" stays on the button | after 8 seconds the button has its own words again. On a phone it is on one line then, so what is below it moves up by 54 px | `3-copy-refused.jpg` |

Not in a picture: when the clipboard gives no answer (a question of the browser that stays open), a second tap on the copy button does nothing. Before, it tried again.

Two differences stay out:

| What a person does | Academy, old and new | The library alone | Picture |
|---|---|---|---|
| back to the first section, where its heading is under the fold | the top of the page, with the title of the unit | the heading of the section | `4-first-section.jpg` |

| "Whole unit" with a finger or a mouse, then Space | the page scrolls | the list opens | none |

The first is 102 of 270 units on a phone of 360 x 740, and 6 on a laptop of 1366 x 768.

## The changes for the library

Until the library has them, `kit/shell.js` has its own part: a click listener after `parts.mount()` for 1 and 2, and a `checkVisibility()` for browsers without it for 3. Changes 1 and 2 were tried on a copy of the site without that listener: the cases of `npm run front` for them give the same result.

1. **`data-top`.** `ui/lib/reader.js`, in `head()`, after the line with `.scrollTo(0, 0);`:

   ```js
     // what stands over the first step is the head of this text: its top is the place
     if (el.hasAttribute('data-top')) return;
   ```

   `ui/lib/parts/reader.json`, in `takes`:

   ```json
   "data-top": "the first step begins at the top of the page, also when its heading is under the fold: for a text whose own title stands over the steps"
   ```
2. **The focus moves for a key only.** `ui/lib/reader.js`:

   ```js
   let hand = false; // the last press was a finger or a mouse: Space scrolls the page then, and does not open the list
   // in turnWhole()
     if (!hand && lost(el)) named(el, 'menu')?.querySelector('summary')?.focus({ preventScroll: true });
   // in on: { }
       pointerdown() { hand = true; },
       keydown() { hand = false; },
   ```
3. **A browser with no `checkVisibility()`** (Safari has it since 17.4). `drawer.js` and `reader.js` stop with an error there: the menu does not give the focus back, and "Whole unit" off stays far from its section. In `ui/lib/core.js`, for both to import:

   ```js
   export const isSeen = el => el.checkVisibility?.({ visibilityProperty: true }) ?? (el.getClientRects().length > 0 && getComputedStyle(el).visibility === 'visible');
   ```
4. **A clipboard that never answers** (not done here either). `ui/lib/copy.js`, after `waits.add(button);`: `setTimeout(() => waits.delete(button), HELD);`

Cases for its tests: a block of 900 px over the first step in a window of 740 px, step 2 and back to 1, with `data-top` (scroll 0) and without; a click on the button of the whole, then Space (the page scrolls, the list is closed); both files with `Element.prototype.checkVisibility` deleted.

Then here: `take.py --into kit/lib`, `p.setAttribute('data-top','')` in `initSteps` before `part(p,'reader')`, and the listener and the `checkVisibility()` of `kit/shell.js` go.

## What the library has and this row did not take

They need a new word in the markup, and they change what a screen reader or a keyboard finds. **Taken by backlog 67 (LEARN-3, 25 Dec 2026)**, in `dress()` and `initSteps()` of `kit/shell.js`:
- `said` in the copy box: a screen reader hears "copied" and "selected, copy manually".
- `tabindex="-1"` on the heading of a section: the focus goes there when the link that was used goes away.
- a name on a wide figure or table: then the keyboard can stop there and scroll it. The name is of words that stand there: the title of the figure or the first sentence of its caption, the first row with words of a table.

`design/theme.css` gives the two new stops the ring that the site has. The fade of a wide frame goes while the ring is on it.

For the library, not done: a frame that fits the screen keeps its name and has no role, and ARIA allows no name on an element with no role. `kit/lib/wide.js` can give the name and the role together, only while there is more (the app writes the name in `data-name`, for example), and take both away again.

## The proof

In `kit/`:
- `npm run front`: the old site (0063c99, the same site as `main` at e72eb61) beside the new one. Each kind of page in 6 sizes, 360 px and 1366 px too, dark and light; what a reader does step by step; each address; no script. What was meant stood in `front/known.json`, line by line (at 0d4cac5); a line that is not seen fails the run too. Since the merge the base is 0d4cac5 and the list is empty: to compare with the site before, `git archive 0063c99 kit/academy` into a folder, then `npm run front -- --old <folder>/kit/academy` and `npm run kept -- <folder>/kit/academy`.
- `npm run front -- plant`: 37 planted faults.
- `npm run kept`: the old site is read for a while (groups of the menu, two sections, the last unit, the mode), then the new one comes at the same address in the same browser, and the other way round. The stored data, the places, the menu, the mode and the continue button stay. It also runs the site in a browser with no `checkVisibility()`.
- `npm run parts`: each part alone, from `kit/lib/`.
- A fresh reviewer read the change and walked both sites at random: 1,456 steps in 8 sizes, 0 differences. What it found by reading (Space, `checkVisibility()`, the clipboard, a list `meant` that was too wide) is repaired or named here.

Not tried: WebKit and Firefox, a real phone, a person with a screen reader.
