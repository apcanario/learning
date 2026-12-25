---
id: 23-p-nav7
type: code
size: S
state: done
blocked_by: [22-p-nav11]
touches:
needs_pedro: Does the left-edge swipe still leave the artifact, and what does the readout show?
place:
model:
done_when: the readout from the phone is in this file, and one of the three choices is made
claim:
closed: 2026-12-25
---

# P-NAV7 · the edge swipe leaves the artifact

*Query check done (S-HAND1, 13 Dec 2026, in the desktop app's browser): claude.ai drops the query. The artifact opened at `…/artifact/WwmQpUSqAUJvrcmLczppEH?debug`; the frame's address was `https://f27e8dc3-….frame.claudeusercontent.com/_f/1797151028-6a3d/` with no query, and no readout showed. So the readout cannot run in the artifact until P-NAV11 is built; the swipe on the phone stays with Pedro.* *Carried (Pedro, 22 Nov 2026 10:00; S-NAV2 Fix 2 built the readout).* The left-edge swipe works on Pages but leaves the artifact https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH on his phone. S-NAV2 step B put a history readout behind `?debug` in `kit/shell.js` (history length, whether `pushState` threw, which branch `go()` took, each `popstate`, kept across a reload; `out/S-NAV2/step-B.md`). Waiting for Pedro's `?debug` readout from the artifact (Home › Area › Course › Unit, then swipe back), and for a check that claude.ai passes `?debug` from the artifact's address into the frame (the readout turns on from the frame's own `location.search` only; step B could not test it; if the frame drops the query, see P-NAV11). Then choose: `go()` also writes the location hash if `pushState` is refused in the frame; say so if the frame keeps entries but the swipe pops the wrong ones; or accept that the artifact is a preview and Pages is the site. Pages must keep working as now; the shell stays one build for both.

⚠ A fix by hash routes changes `go()` and every in-page link in both artifacts (an expected-differences proof and a publish)

Closed 25 Dec 2026 by a decision of the restructure run (row LEARN-4), not in Pedro's words: the copy on claude.ai is a preview, and the public Academy (https://apcanario.github.io/academy/) is the site that counts. This is the third of the three choices above. The edge swipe works on the public site, and no change of `go()` is made for the preview.
