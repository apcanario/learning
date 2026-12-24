# The figures: what a shared core would hold

A map only. Nothing moved. Read on 24 December 2026: `kit/viz.py` here (9daef92, 3,804 lines), `tools/viz.py` (1,688 lines) and `tools/topo.py` (743 lines) of apcanario/portfolio (c4f70db).

## The kinds

| Here (`KINDS`, `HOME_KINDS`) | In the built site | In the portfolio |
|---|---|---|
| timeline | 225 | timeline: a list of dates, its own drawing |
| flow | 188 | flow, with branches |
| matrix, also with numbers (heat) | 150 | none |
| compare | 97 | compare: bars, or a ruled table |
| tree, decision | 65, 65 | decision, yes and no only |
| range | 61 | none |
| bars, line, scatter | 32, 5, 4 | none |
| objects | 24 | none |
| states, swimlanes, wireflow | 14, 10, 6 | states, system |
| sitemap | 9 | sitemap |
| contours, relief (the ground of a page) | each home, tile, section end and unit | `topo.py`: the ground of the home and of a case |
| none | | loop |

955 figures here are JSON in the text of a unit, checked by `VIZ_KEYS`. In the portfolio a figure is a file of its own, with a caption and a source that must be there.

## What they have in common

The portfolio's file began as a copy of ours on 27 November 2026 (its own first lines say so). Both have gone on since then. "Like" is the share of equal words of the code, with no comments.

| Piece | Here | There | Like | The same thing? |
|---|---|---|---|---|
| **Contours: levels to lines** | `_ct_march` 51 lines | `_march` 70 | 0.85 | **Yes, measured: 800 levels of 200 random grounds, 1,385 lines, each point equal** |
| **Fewer points on a line** | `_ct_rdp`, `_ct_simplify` 20 | `_rdp`, `_simplify` 35 | 0.5 | **Yes, measured: 1,385 of 1,385 lines equal.** One calls itself, one has a stack |
| A path as text | `_ct_d` 11, whole units | `_path_d` 14, tenths | 0.35 | the same idea, another rounding: the bytes differ |
| The width of a word | `_tw` 8, two faces by table, one mono; a brand can bring its own | `tw` 4, one mono; wide letters and emoji counted | 0.2 | no: each has what the other lacks |
| Wrap | `_wrap` 21 | `wrap` 21 | 0.26 | the same rule (space, then hyphen, then letter), other results at a hyphen |
| Lines that are equally long | `_balanced` 14 | `balanced` 10 | 0.4 | the same idea |
| Text, plate, arrow, line | `_text`, `_plate`, `_arrow`, `_line` 29 | `text`, `plate`, `arrow`, `wire` 26 | 0.5 to 0.8 | nearly; class names differ, one has no round corners |
| The SVG shell | `_svg` 47: scroll frame, phone drawings, a label column that stays | `svg` 4 | 0.04 | no: ours holds the frame, the other only the tag |
| A phone drawing beside the wide one | 328 and 258 units | 328 and 288 units | | the same rule, in each kind by hand |
| Tree of pages | `_sitemap_body` 119 | `tree_body` 96 | 0.70 | a common parent, gone apart |
| Rows of boxes with moves | `_gridflow` 166 | `states_grid` 140 | 0.66 | a common parent, gone apart |
| Lanes, flow, timeline, bars | 166, 36, 213, 34 | 303, 56, 35, 37 | under 0.25 | no: other data and other drawings |
| The ground itself | `_ct_field` 115, `relief` and its helpers | `_field` 21, `home_terrain` and its layouts | under 0.1 | no: other shapes, and labels there that must not meet |

## What a shared core would hold

1. `contours`: levels to lines, fewer points, the path with a given rounding. About 90 lines, pure, no name of a site.
2. `measure`: a face as a table or as one width, wide letters, wrap, balanced lines. About 90 lines. It must give each side its results of today to the last tenth, or each figure moves.
3. `marks`: text, plate, arrow, line, with the class names given by the site. About 60 lines.

What stays with each site: the kinds, the keys and their check, the shell, the ground, all sizes and tones.

## The verdict

**Take the contours, leave the rest.** The contours are one algorithm in two copies that give the same points, and a third use (a look of the library) could draw with them. `measure` is worth it only on the day when a third site draws figures: today it would move 80 lines and put 955 figures and all diagrams of the portfolio at risk for no gain that a reader sees. The kinds have gone apart for good reasons, other data and other faces.

Size: contours S (one session; the proof is that both sites build the same bytes). `measure` and `marks` M together (one or two sessions; the proof is the same, and the first difference at a hyphen will show). All kinds in one engine L, and not worth it.

Not looked at: how fast each one is; the figures of other apps.
