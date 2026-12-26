---
id: 43-g-r-scp
type: code
size:
state: inbox
blocked_by: []
touches:
needs_pedro:
place:
model:
done_when:
claim:
---

# G-R-SCP · the reliefs of Supply Chain Planning

Not work now: the course still has units to write.

*Proposed (S-SCP0 step I; `new-course` step 5b; `docs/public-courses.md` rule 10).* The reliefs of Supply Chain Planning for Product Teams, once its units name their objects. S-SCP0 could not register ten outlines at setup: P95's rule (`kit/p95_library.py`: an outline serves a course only where a text of that course names it) and `verify.py`'s `check_reliefs` (every outline of a `reliefs = true` course needs a naming text; at least ten outlines a course) count only the vault's unit files and `[[pack.readings]]` notes, and the course has no unit filed, so `reliefs = true` would fail verify and `p95_library.py` would stop on its assertion; the Execution course does not set it either. Candidates, each with the unit expected to discuss it (briefs and case register, 22 Nov 2026): a wall calendar (the library's `calendar`, already in it; SCP10's season plan calendar, SCP11's cycle calendar, the supplier calendars of SCP7 and SCP9); a shop shelf (SCP7's shelf space, SCP10, DD-SCP2's empty shelves); a pallet and a delivery lorry (SCP7: pack and pallet sizes, a full truck); a cardboard case (SCP7: store replenishment by carton, Corvane); a factory (SCP8's echelons, SCP9: Pellward's one plant); a kettle, a toaster and a blender (Pellward's products, SCP9 and SCP11); a clothes hanger (Corvane's season, SCP10); a milk crate (Ostrel Foods' chilled items, SCP6 and SCP7); a shipping container (long supplier lead times, SCP8 or SCP10). Register `supply-chain-planning-scp` (`reliefs = true` in `courses/supply-chain-planning/course.toml`; the outline tools derive `TEXTS`, `NAMES` and `TONE`/`NAME` from it, no kit edit), add the outlines the filed texts name under P95's rules (`kit/p95_library.py`, `kit/relief.py --probe`), each not yet shown marked in `SPARE` with its unit, and map every page's relief or none from the `Object:` lines kept in the changelog rows (`file-unit` §4b). ⚠ Until then the course's pages show no relief, as for SP and SCE; the course does not start with ten outlines as `new-course` step 5b asks. **Kept (S-SCP0b, 23 Nov 2026, step I re-tried on the owner's request and stopped):** no sanctioned route exists today. (1) `kit/p95_library.py` `main()` asserts `no text of <course> names it` for every outline of every served course, SPARE or not, and `verify.py` `check_reliefs` fails an outline whose `texts` lack the course and a course with fewer than ten; `TEXTS` for `supply-chain-planning-scp` is the vault's `SCP*-`/`DD-SCP*-` unit files (none filed) plus `[[pack.readings]]` notes (the course has none). `SPARE` exempts an outline only from being in use, never from a naming text. (2) Registering `notes/case-facts.md` as a `[[pack.readings]]` page is not sanctioned (the only precedent, Brand + AI's `read-audience-growth`, is research written for the reader, not a design note), and it names only six of the twelve candidates (kettle, toaster, blender, shelf, plant, carton; not hanger, pallet, container, lorry, calendar, crate); `briefs.md` is not a text and names five. (3) Every outline row is an edit to `L`/`SPARE` in `kit/p95_library.py`, a kit .py file, which this run's constraint forbids and `new-course`'s description ("no existing file under kit/ is edited") contradicts against its own step 5b. Smallest owner decision that unblocks setup-time outlines: either waive `new-course` step 5b's ten-at-setup for SCP (as SP and SCE already run) and keep this row until ten filed units name ten objects, or rule that a course's `briefs.md` counts as a naming text for an outline marked `SPARE` for that course (a P95 change to `TEXTS` and `check_reliefs`; even then the briefs name five candidates, so it unblocks only part).

Why: `kit/next_prompt.py` already names row G-R-SCP on the course's last row; reliefs wait, as for PB, BW, SP and SCE

Place: After W-DD-SCP2 (or once ten filed units name ten objects); Opus 5.6, effort medium
