---
id: 77-the-frame-test-of-verify-py-is-red-by-chance-on
type: code
size: S
state: ready
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when: the frame test passes in ten runs in a row on a cloud machine, a page that is really slow still makes it red, and the limits of 22 and 32 ms are unchanged
claim:
---

# The frame test of verify.py is red by chance on a busy machine

`kit/tests/frames.spec.ts` measures the machine: the median frame of four pages at 1280 x 800, with the processor slowed 4 times, for 5 seconds each. `kit/verify.py` runs it alone after the other tests, in a full run only, and one red stops the whole record (`kit/verify-hashes.json`).

Seen on 2 January 2027, on a cloud machine with 4 cores, the built site the same byte for byte in all four runs. Median frame of `#greece`, limit 22 ms:

| Run | Result | `#greece` |
|---|---|---|
| full `verify.py`, item 34 | green | 17.1 ms |
| full `verify.py`, item 19 | **red** | **38.8 ms** |
| the frame test alone, right after it | green | 16.7 ms |
| the frame test alone, again | green | 17.0 ms |

A way to look at first: measure a page that is over its limit again, and call it red only when it is over each time. Do not make the limits wider.

Until a full run passes, `kit/verify-hashes.json` holds the record of item 34, so the next `verify.py` is a full run.
