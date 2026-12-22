# Token report: theme.css

## Where the values are

- `design/tokens.json` holds every `:root` custom property. `design/tokens.css` is made from it and is committed:
  `node tools/tokens.mjs design/tokens.json design/tokens.css --write`
- `kit/theme_css.py` puts it at the line `/* @tokens */` of `design/theme.css`; the result is `kit/shell.css`. The build needs no Node.
- The sets: `dark` (`:root`, the default), `light` (system setting), `light-toggle` (`data-theme="light"`) and the three widths.
  `light` and `light-toggle` must stay identical.
- Custom properties of one component (`--c`, `--d`, `--hw`, `--hs`, `--stick-m`) are not tokens. They stay in `theme.css`.
- No `@pairs` comment is in the theme, so `tokens/contrast.py` has nothing to check. `kit/contrast.py` checks the pairs.

## Names (restructure step G4, 22 Dec 2026)

The CSS name does not change: brands, courses and pages use it. The semantic name is recorded in `tokens.json`, at `$extensions.com.apcanario.toolkit.name`.
Adjusted: a name taken from the property that reads the token most and not from its role, a type as the first word (the fonts), and a token with no proposal.

| CSS name | Proposed | Recorded | Decision |
|---|---|---|---|
| `--bg` | color.background.bg | color.background.bg | accepted |
| `--card` | color.background.card | color.background.card | accepted |
| `--line` | color.border.line | color.border.line | accepted |
| `--line-2` | color.border.line-2 | color.border.line-2 | accepted |
| `--fg` | color.text.fg | color.text.fg | accepted |
| `--muted` | color.text.muted | color.text.muted | accepted |
| `--dim` | color.text.dim | color.text.dim | accepted |
| `--red` | color.text.red | color.accent.red | adjusted |
| `--orange` | color.text.orange | color.accent.orange | adjusted |
| `--teal` | color.text.teal | color.accent.teal | adjusted |
| `--blue` | color.text.blue | color.accent.blue | adjusted |
| `--purple` | - | color.accent.purple | adjusted |
| `--gold` | color.border.gold | color.accent.gold | adjusted |
| `--on-accent` | color.text.on-accent | color.text.on-accent | accepted |
| `--topo-r` | number.opacity.topo-r | number.opacity.topo-r | accepted |
| `--topo-rh` | number.stroke-opacity.topo-rh | number.stroke-opacity.topo-rh | accepted |
| `--relief-h` | dimension.width.relief-h | dimension.height.relief-h | adjusted |
| `--topo-a` | number.opacity.topo-a | number.opacity.topo-a | accepted |
| `--topo-p` | number.opacity.topo-p | number.opacity.topo-p | accepted |
| `--topo-s` | number.opacity.topo-s | number.opacity.topo-s | accepted |
| `--topo-grow` | number.transform.topo-grow | number.scale.topo-grow | adjusted |
| `--topo-breath` | duration.animation.topo-breath | duration.animation.topo-breath | accepted |
| `--bar-bg` | color.background.bar-bg | color.background.bar-bg | accepted |
| `--hover` | color.background.hover | color.background.hover | accepted |
| `--scrim` | color.background.scrim | color.background.scrim | accepted |
| `--shadow` | color.box-shadow.shadow | color.shadow.shadow | adjusted |
| `--code` | color.background.code | color.background.code | accepted |
| `--sans` | string.font.sans | font.family.sans | adjusted |
| `--mono` | fontFamily.font.mono | font.family.mono | adjusted |
| `--serif` | fontFamily.font.serif | font.family.serif | adjusted |
| `--bar` | dimension.scroll-margin-top.bar | dimension.height.bar | adjusted |
| `--viz-1` | - | color.series.viz-1 | adjusted |
| `--viz-2` | - | color.series.viz-2 | adjusted |
| `--viz-3` | - | color.series.viz-3 | adjusted |
| `--viz-4` | - | color.series.viz-4 | adjusted |
| `--viz-5` | - | color.series.viz-5 | adjusted |
| `--viz-6` | - | color.series.viz-6 | adjusted |
| `--stepbar` | dimension.scroll-margin-top.stepbar | dimension.height.stepbar | adjusted |
| `--side` | dimension.space.side | dimension.width.side | adjusted |
| `--toc` | string.space.toc | dimension.width.toc | adjusted |

## Brand overrides (`brands/*.toml`)

Added by hand from the brand files; the extractor does not read them. `kit/build.py` appends them to the theme: `[tokens]` as `:root`, `[tokens_light]` for the light theme. They are not in `tokens.json`.

### `academy` (editions: academy, greece)

Overrides no token: the theme as it is.

### `workbench` (editions: marketing-ai)

| Table | Name | Brand value | Theme value |
|---|---|---|---|
| `[tokens]` | `--serif` | `"Source Serif 4",Georgia,"Times New Roman",serif` | `"Gentium Book Plus",Georgia,"Times New Roman",serif` |
| `[tokens]` | `--bg` | `#0d1117` | `#0a0a0c` |
| `[tokens]` | `--card` | `#161b22` | `#131316` |
| `[tokens]` | `--line` | `#21262d` | `#1e1e24` |
| `[tokens]` | `--line-2` | `#30363d` | `#2a2a32` |
| `[tokens]` | `--fg` | `#e6edf3` | `#ececf1` |
| `[tokens]` | `--muted` | `#9da7b3` | `#9a9aa6` |
| `[tokens]` | `--dim` | `#6e7681` | `#6b6b78` |
| `[tokens]` | `--red` | `#ff7b72` | `#ff6b6b` |
| `[tokens]` | `--orange` | `#f0883e` | `#f4a261` |
| `[tokens]` | `--teal` | `#3fb9a8` | `#2a9d8f` |
| `[tokens]` | `--blue` | `#58a6ff` | `#457b9d` |
| `[tokens]` | `--purple` | `#bc8cff` | `#9b5de5` |
| `[tokens]` | `--gold` | `#e3b341` | `#e9c46a` |
| `[tokens]` | `--bar-bg` | `rgba(13,17,23,.94)` | `rgba(10,10,12,.94)` |
| `[tokens]` | `--code` | `#11161d` | `#0e0e11` |
| `[tokens_light]` | `--bg` | `#f6f8fa` | `#e8e4dc` |
| `[tokens_light]` | `--card` | `#fbfcfd` | `#f0ede6` |
| `[tokens_light]` | `--line` | `#d0d7de` | `#d7d1c5` |
| `[tokens_light]` | `--line-2` | `#afb8c1` | `#c4bdae` |
| `[tokens_light]` | `--fg` | `#1f2328` | `#1b1915` |
| `[tokens_light]` | `--muted` | `#4d5560` | `#4a463f` |
| `[tokens_light]` | `--dim` | `#5c636c` | `#5e5950` |
| `[tokens_light]` | `--red` | `#c21c26` | `#bd0000` |
| `[tokens_light]` | `--orange` | `#a54200` | `#9c4500` |
| `[tokens_light]` | `--teal` | `#0b6e62` | `#006b5e` |
| `[tokens_light]` | `--blue` | `#0a5bc4` | `#0062a0` |
| `[tokens_light]` | `--purple` | `#7340d0` | `#7400fe` |
| `[tokens_light]` | `--gold` | `#7d5600` | `#7c5800` |
| `[tokens_light]` | `--on-accent` | `#f7f8f9` | `#f5f2eb` |
| `[tokens_light]` | `--bar-bg` | `rgba(246,248,250,.94)` | `rgba(232,228,220,.94)` |
| `[tokens_light]` | `--code` | `#eef1f4` | `#e4dfd5` |

## Hard-coded values that match no token

81 distinct values. None equals a token value, so G4 replaced none. The line numbers are those of `theme.css` before G4.

| Type | Value | Count | Properties | Lines |
|---|---|---|---|---|
| color | `rgba(0,0,0,.35)` | 1 | box-shadow | 1216 |
| dimension | `12px` | 85 | padding, font-size, scroll-margin-top, margin-bottom, left, margin, border-radius, gap, grid-template-columns, padding-left, padding-right, right, column-gap, padding-bottom, box-shadow | 226, 235, 238, 254, 264, 271, 272, 285 … |
| dimension | `10px` | 79 | border-radius, font-size, gap, padding, margin, padding-top, top, margin-top, column-gap, width, height, scroll-margin-top | 189, 205, 218, 218, 226, 226, 230, 234 … |
| dimension | `8px` | 69 | padding-left, padding-right, padding, border-radius, margin-bottom, padding-bottom, margin, gap, margin-top, margin-left, margin-right, row-gap, width, height, column-gap, left, right, bottom | 187, 187, 213, 216, 216, 216, 218, 226 … |
| dimension | `1px` | 64 | border, border-bottom, border-right, border-top, vertical-align, border-left, width, height, box-shadow, transform, gap, padding-top | 183, 187, 211, 213, 230, 231, 266, 271 … |
| dimension | `16px` | 56 | font-size, backdrop-filter, -webkit-backdrop-filter, padding, flex, width, height, padding-left, padding-right, margin, padding-bottom, top, gap | 179, 187, 187, 213, 216, 222, 222, 222 … |
| dimension | `14px` | 50 | font-size, padding, margin, gap, margin-bottom, right | 220, 226, 234, 268, 274, 275, 277, 277 … |
| dimension | `2px` | 42 | outline, outline-offset, padding, gap, border-left, margin-top, padding-top, border-radius, row-gap, margin-bottom, padding-bottom, border-bottom, box-shadow | 192, 192, 205, 225, 226, 235, 238, 277 … |
| dimension | `4px` | 40 | border-radius, padding, gap, padding-left, margin, margin-top, height, margin-bottom, border-left-width, border-left | 183, 183, 187, 188, 193, 225, 266, 277 … |
| dimension | `6px` | 39 | margin-bottom, padding, padding-bottom, gap, border-radius, margin, margin-top, padding-left, margin-right, width, box-shadow | 217, 218, 231, 234, 235, 235, 269, 271 … |
| dimension | `11px` | 27 | font-size | 219, 221, 230, 283, 303, 308, 378, 392 … |
| dimension | `44px` | 25 | flex, height, min-height, padding, right, font-size | 189, 189, 218, 226, 271, 296, 306, 326 … |
| dimension | `22px` | 21 | width, height, padding-block, scroll-margin-top, margin-bottom, margin, padding-left, font-size, min-height | 191, 191, 248, 251, 263, 273, 275, 317 … |
| dimension | `10.5px` | 18 | font-size | 194, 234, 347, 381, 413, 438, 624, 653 … |
| dimension | `36px` | 18 | padding-left, -webkit-mask-image, mask-image, width | 405, 686, 686, 688, 688, 689, 689, 689 … |
| dimension | `3px` | 17 | border-left, margin-top, padding-top, min-width, border-radius, margin-right, box-shadow, height, border-top | 290, 299, 334, 361, 363, 380, 390, 428 … |
| dimension | `18px` | 13 | margin, width, height, padding-left, padding, font-size, margin-bottom, column-gap | 314, 458, 464, 524, 524, 816, 1074, 1081 … |
| dimension | `24px` | 11 | gap, font-size, width, right, left, max-height, box-shadow | 256, 414, 794, 855, 872, 882, 990, 1018 … |
| dimension | `11.5px` | 10 | font-size | 227, 236, 318, 327, 779, 780, 796, 838 … |
| dimension | `13.5px` | 10 | font-size | 235, 352, 367, 389, 426, 507, 742, 781 … |
| dimension | `20px` | 10 | padding-left, font-size, margin, padding | 321, 432, 567, 739, 759, 807, 1074, 1133 … |
| dimension | `30px` | 9 | margin-top, margin, font-size | 301, 303, 419, 1085, 1093, 1134, 1135, 1142 … |
| dimension | `12.5px` | 8 | font-size | 285, 287, 329, 434, 437, 465, 512, 620 |
| dimension | `13px` | 8 | font-size | 214, 300, 302, 320, 323, 377, 1004, 1007 |
| dimension | `14.5px` | 7 | font-size | 195, 326, 415, 433, 769, 856, 1113 |
| dimension | `34px` | 6 | margin, font-size, margin-top | 272, 354, 407, 921, 1066, 1131 |
| dimension | `40px` | 6 | box-shadow, min-height, padding, width, margin-top | 211, 235, 299, 528, 1018, 1178 |
| dimension | `28px` | 5 | font-size, margin-top, padding | 268, 305, 453, 458, 1065 |
| dimension | `15px` | 4 | font-size | 290, 435, 761, 1184 |
| dimension | `26px` | 4 | margin-bottom, margin, font-size | 311, 319, 424, 1139 |
| dimension | `32px` | 4 | font-size, flex | 312, 410, 1064, 1125 |
| dimension | `5px` | 4 | padding, margin-bottom, padding-left | 271, 276, 791, 796 |
| dimension | `-16px` | 3 | margin | 1106, 1125, 1133 |
| dimension | `16.5px` | 3 | font-size | 273, 755, 1139 |
| dimension | `370px` | 3 | min-height | 904, 953, 962 |
| dimension | `52px` | 3 | min-height, font-size | 397, 1063, 1180 |
| dimension | `560px` | 3 | min-width, max-width | 618, 830, 1216 |
| dimension | `9px` | 3 | padding, font-size | 271, 770, 992 |
| dimension | `-1px` | 2 | margin-left, transform | 1022, 1042 |
| dimension | `-28px` | 2 | margin-right | 527, 528 |
| dimension | `-2px` | 2 | box-shadow | 991, 993 |
| dimension | `-6px` | 2 | margin, top | 324, 385 |
| dimension | `-8px` | 2 | margin-top, margin | 259, 1210 |
| dimension | `17px` | 2 | font-size | 1068, 1103 |
| dimension | `21px` | 2 | font-size | 272, 357 |
| dimension | `62px` | 2 | width | 794, 794 |
| dimension | `64px` | 2 | flex, min-width | 410, 1219 |
| dimension | `700px` | 2 | max-width | 188, 248 |
| dimension | `-10px` | 1 | margin | 845 |
| dimension | `-12px` | 1 | margin-bottom | 258 |
| dimension | `-22px` | 1 | top | 593 |
| dimension | `-4px` | 1 | margin | 785 |
| dimension | `104px` | 1 | width | 778 |
| dimension | `1080px` | 1 | max-width | 959 |
| dimension | `108px` | 1 | width | 777 |
| dimension | `118px` | 1 | grid-template-columns | 836 |
| dimension | `1200px` | 1 | max-width | 982 |
| dimension | `320px` | 1 | flex | 853 |
| dimension | `360px` | 1 | width | 211 |
| dimension | `48px` | 1 | min-height | 1108 |
| dimension | `520px` | 1 | max-height | 1116 |
| dimension | `60px` | 1 | padding-block | 248 |
| dimension | `74px` | 1 | width | 794 |
| dimension | `760px` | 1 | max-width | 876 |
| dimension | `84px` | 1 | width | 776 |
| dimension | `860px` | 1 | max-width | 981 |
| dimension | `88px` | 1 | grid-template-columns | 836 |
| dimension | `9.5px` | 1 | font-size | 654 |
| dimension | `96px` | 1 | padding | 453 |
| dimension | `999px` | 1 | border-radius | 334 |
| duration | `.15s` | 8 | transition | 222, 560, 1038, 1038, 1038, 1038, 1038, 1114 |
| duration | `3s` | 2 | animation-duration, animation-delay | 482, 482 |
| duration | `.22s` | 1 | transition | 240 |
| duration | `.25s` | 1 | transition | 1127 |
| duration | `.2s` | 1 | transition | 241 |
| duration | `.4s` | 1 | animation-delay | 482 |
| fontWeight | `600` | 17 | font-weight | 195, 220, 278, 348, 391, 432, 458, 634 … |
| fontWeight | `400` | 5 | font-weight | 317, 425, 435, 1137, 1187 |
| fontWeight | `700` | 5 | font-weight | 825, 831, 1112, 1138, 1217 |
| fontWeight | `500` | 1 | font-weight | 352 |
| shadow | `0 6px 24px rgba(0,0,0,.35)` | 1 | box-shadow | 1216 |
