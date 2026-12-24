// Copy: a text and a button that puts it on the clipboard. The button says that it did, and then its own words again. Where the browser refuses, the text is selected, so that a person can copy it.
// It comes from the prompts of github.com/apcanario/learning at 9daef92: kit/shell.js:347 to :353.
//   import './copy.js'; import { mount } from './core.js'; mount(document);
import { define, isOff, named, partOf, send, write } from './core.js';

const PART = 'copy', SAID = 1600; // ms that the button says it
const own = new WeakMap(); // button -> its words at rest

function say(button, state, words) {
  if (!own.has(button)) own.set(button, button.textContent);
  if (state) button.dataset.state = state; else delete button.dataset.state;
  write(button, words ?? own.get(button));
}

define(PART, {
  on: {
    click(e) {
      const el = partOf(e, PART), button = el && e.target.closest('[data-el="button"]'), from = button && named(el, 'text');
      if (!from || isOff(button) || button.dataset.state === 'copied') return;
      const text = from.value ?? from.textContent, [done, refused] = (el.dataset.words ?? 'Copied|Selected: copy it by hand').split('|');
      if (!send(el, { text })) return;
      const ok = () => { say(button, 'copied', done); setTimeout(() => say(button), SAID); };
      const no = () => {
        if (from.select) from.select(); else getSelection().selectAllChildren(from);
        say(button, 'refused', refused);
      };
      if (navigator.clipboard?.writeText) navigator.clipboard.writeText(text).then(ok, no); else no();
    },
  },
});
