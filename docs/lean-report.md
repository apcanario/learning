# Lean report: learning

Measured 2026-12-22. Stack: TypeScript/JavaScript, Python. This report changes no code; the test gate proves each deletion.

Tools: knip 6.53.0, jscpd 5.4.3, size-limit 14.3.0, ruff 0.17.6 (F401, F811, F841), vulture 2.16, deptry 0.25.1 (only those that fit the stack).
Duplication threshold: the jscpd default, a clone of at least 5 lines and 50 tokens (mild mode, no percent limit).

## Left out of this measure

`python3 lean/report.py` of apcanario/toolkit at 3409c3a, with: `--exclude 'kit/academy/*'` and `'kit/editions/*'` (built pages), `'courses/*'` (course text), `'kit/verify.py'` (slices S1 to S6 of the C5 plan shrink it; it is not in the line count or the budget), `'*/node_modules/*'`. Also left out by the tool itself: `docs/`.

## Checked by hand (priority 20 or more)

| finding | verdict | why |
|---|---|---|
| duplicate block, `kit/viz.py` 2655-2677 and 2729-2751 | true | `_bars_wide` and `_bars_phone` hold the same checks of the block; the one caller runs both. Backlog P-LEAN2. |
| `handle_starttag`, `handle_endtag`, `kit/check.py` | false | Methods of `P(HTMLParser)`; `HTMLParser.feed` calls them. |
| nine `handle_*` and `unknown_decl`, `kit/nav_diff_check.py` | false | Methods of `Tokeniser(HTMLParser)`; `HTMLParser.feed` calls them. |
| `_box`, `kit/viz.py:2432` | true | No caller in the repo: the name occurs only where it is defined. Backlog P-LEAN1. |

## Findings

priority = (impact + risk) x (6 - effort). Each score is 1 to 5, set by rule for the kind of finding. Risk is the harm of keeping the code.

| what | where | lines | impact | risk | effort | priority |
|---|---|---:|---:|---:|---:|---:|
| duplicate block (copy of kit/viz.py:2655-2677) | kit/viz.py:2729-2751 | 23 | 3 | 4 | 3 | 21 |
| unused function 'handle_endtag' (60% sure) | kit/check.py:75 | 7 | 2 | 3 | 2 | 20 |
| unused function 'handle_starttag' (60% sure) | kit/check.py:70 | 5 | 2 | 3 | 2 | 20 |
| unused function '_box' (60% sure) | kit/viz.py:2432 | 4 | 2 | 3 | 2 | 20 |
| unused function 'handle_starttag' (60% sure) | kit/nav_diff_check.py:150 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_startendtag' (60% sure) | kit/nav_diff_check.py:151 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_endtag' (60% sure) | kit/nav_diff_check.py:152 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_data' (60% sure) | kit/nav_diff_check.py:153 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_entityref' (60% sure) | kit/nav_diff_check.py:154 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_charref' (60% sure) | kit/nav_diff_check.py:155 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_comment' (60% sure) | kit/nav_diff_check.py:156 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_decl' (60% sure) | kit/nav_diff_check.py:157 | 1 | 2 | 3 | 2 | 20 |
| unused function 'handle_pi' (60% sure) | kit/nav_diff_check.py:158 | 1 | 2 | 3 | 2 | 20 |
| unused function 'unknown_decl' (60% sure) | kit/nav_diff_check.py:159 | 1 | 2 | 3 | 2 | 20 |
| duplicate block (copy of kit/reviews/p109/changed.py:1-16) | kit/reviews/p84/changed.py:1-16 | 16 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/shots.py:11-25) | kit/reviews/p98/shots.py:11-25 | 15 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/viz.py:2703-2716) | kit/viz.py:2777-2790 | 14 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/apply_round1.py:41-50) | kit/reviews/p84/apply_round2.py:25-34 | 10 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/apply_round1.py:41-50) | kit/reviews/p84/apply_round3.py:15-24 | 10 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/apply_round1.py:41-50) | kit/reviews/p84/apply_round4.py:9-18 | 10 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/shots.py:2-11) | kit/reviews/p98/shots.py:2-11 | 10 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/viz.py:2694-2702) | kit/viz.py:2767-2775 | 9 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p84/shots.py:27-34) | kit/reviews/p98/shots.py:26-33 | 8 | 2 | 4 | 3 | 18 |
| duplicate block (copy of out/W-SCE7/rules/wrap.py:1-8) | out/W-SCE8/rules/wrap.py:1-8 | 8 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/check.py:159-164) | kit/check.py:191-196 | 6 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/next_prompt.py:94-99) | kit/next_prompt.py:108-113 | 6 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/p94_shots.py:37-44) | kit/p95_shots.py:30-37 | 6 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/reviews/p98/negative-test.py:2-7) | kit/reviews/p98/probe-bars.py:2-7 | 6 | 2 | 4 | 3 | 18 |
| duplicate block (copy of kit/tests/coming.spec.ts:19-24) | kit/tests/site-log.spec.ts:17-22 | 5 | 2 | 4 | 3 | 18 |
| unused variable 'NEW_IV' (60% sure) | kit/build.py:1433 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'external' (100% sure) | kit/build.py:685 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `last` is assigned to but never used | kit/epub.py:186 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'DOCS' (60% sure) | kit/howbuilt.py:32 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `titles` is assigned to but never used | kit/howbuilt.py:411 | 1 | 1 | 2 | 1 | 15 |
| unused attribute 'beats' (60% sure) | kit/land.py:279 | 1 | 1 | 2 | 1 | 15 |
| unused attribute 'beats' (60% sure) | kit/land.py:298 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'CLOSE' (60% sure) | kit/land.py:609 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'M_MID' (60% sure) | kit/land.py:61 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'stop_at_comma' (100% sure) | kit/land.py:612 | 1 | 1 | 2 | 1 | 15 |
| unused attribute 'depth_tags' (60% sure) | kit/nav_diff_check.py:122 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `tot` is assigned to but never used | kit/p96_uses.py:265 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'page_' (60% sure) | kit/reviews/p84/stage.py:57 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'SITE_JSON' (60% sure) | kit/site_check.py:24 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'lib_' (60% sure) | kit/site_check.py:369 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `sp` is assigned to but never used | kit/thin.py:467 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `rows_used` is assigned to but never used | kit/viz.py:2526 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `plates` is assigned to but never used | kit/viz.py:2981 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'k0' (60% sure) | kit/viz.py:3383 | 1 | 1 | 2 | 1 | 15 |
| unused variable: Local variable `n` is assigned to but never used | out/DEC-C/p_dec11_template.py:113 | 1 | 1 | 2 | 1 | 15 |
| unused variable 'tp' (60% sure) | out/S-NAV2/step-D-probe2.py:41 | 1 | 1 | 2 | 1 | 15 |
| unused export `settle` (drop `export` only) | kit/tests/lib/site.ts:35 | 0 | 1 | 2 | 1 | 15 |
| unused import: `re` imported but unused | audits/personal-brand/f-pb/tools/apply.py:6 | 1 | 1 | 1 | 1 | 10 |
| unused import: `importlib.util` imported but unused | kit/build.py:18 | 1 | 1 | 1 | 1 | 10 |
| unused import: `json` imported but unused | kit/epub.py:17 | 1 | 1 | 1 | 1 | 10 |
| unused import: `shutil` imported but unused | kit/epub.py:17 | 1 | 1 | 1 | 1 | 10 |
| unused import: `viz_examples` imported but unused | kit/expected.py:6 | 1 | 1 | 1 | 1 | 10 |
| unused import: `site_check.SITE` imported but unused | kit/expected.py:8 | 1 | 1 | 1 | 1 | 10 |
| unused import: `importlib.util` imported but unused | kit/index_check.py:25 | 1 | 1 | 1 | 1 | 10 |
| unused import: `shutil` imported but unused | kit/nav_diff_check.py:81 | 1 | 1 | 1 | 1 | 10 |
| unused import: `importlib.util` imported but unused | kit/next_prompt.py:38 | 1 | 1 | 1 | 1 | 10 |
| unused import: `html` imported but unused | kit/p71_compare.py:7 | 1 | 1 | 1 | 1 | 10 |
| unused import: `json` imported but unused | kit/reviews/p97/shots.py:3 | 1 | 1 | 1 | 1 | 10 |
| unused import: `re` imported but unused | kit/reviews/p97/shots.py:3 | 1 | 1 | 1 | 1 | 10 |
| unused import: `importlib.util` imported but unused | kit/thin.py:64 | 1 | 1 | 1 | 1 | 10 |
| unused import: `tomllib` imported but unused | out/HK-1/p_dec20_probe.py:8 | 1 | 1 | 1 | 1 | 10 |
| unused import: `difflib` imported but unused | out/HK-1/p_dec21_prove.py:1 | 1 | 1 | 1 | 1 | 10 |
| unused import: `filecmp` imported but unused | out/HK-1/p_dec21_prove.py:1 | 1 | 1 | 1 | 1 | 10 |
| unused import: `re` imported but unused | out/W-SCE7/rules/extract.py:1 | 1 | 1 | 1 | 1 | 10 |

## Totals

- Lines of code (non-blank, TypeScript/JavaScript, Python): 16850
- Lines flagged: 222
- Duplicate blocks: 16
- Unused dependencies: 0
- Full test run: not available (no .gate/ledger.json)

## Likely false positives

Not counted above. Check each one before any deletion.

- unused file at `kit/shell.js`: `.agent/profile.toml` names `shell.js`.
- unused file at `kit/tests/lib/fig.js`: `kit/tests/figures.spec.ts` names `fig.js`.
- unused file at `kit/tests/lib/ready.js`: `kit/tests/lib/site.ts` names `ready.js`.
- unused method 'log_message' (60% sure) at `kit/reviews/p97/probe.py:8`: its class has a base class, so the method may override one the base calls.
- unused method 'log_message' (60% sure) at `kit/reviews/p98/negative-test.py:7`: its class has a base class, so the method may override one the base calls.
- unused method 'log_message' (60% sure) at `kit/reviews/p98/probe-bars.py:7`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_data' (60% sure) at `kit/p71_convert.py:53`: its class has a base class, so the method may override one the base calls.
- unused method 'log_message' (60% sure) at `kit/p94_shots.py:26`: its class has a base class, so the method may override one the base calls.
- unused method 'log_message' (60% sure) at `kit/p95_shots.py:38`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_starttag' (60% sure) at `kit/p71_compare.py:19`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_endtag' (60% sure) at `kit/p71_compare.py:23`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_data' (60% sure) at `kit/p71_compare.py:27`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_starttag' (60% sure) at `kit/p71_convert.py:41`: its class has a base class, so the method may override one the base calls.
- unused method 'handle_endtag' (60% sure) at `kit/p71_convert.py:47`: its class has a base class, so the method may override one the base calls.

## Proposed budgets

Today's value plus 5 %, for `.agent/profile.toml`. A budget stops growth; cutting comes later.

```toml
[budget]
code_lines = 17693
# full_minutes: not proposed, no full-run time
```

## Notes

- Not counted: `docs/`, build output, vendored and minified files; lines in HTML, CSS and other languages.
- size-limit: not applicable, the repository builds no bundle (no bundler and no size-limit config).
- deptry: not applicable, no pyproject.toml or requirements.txt at the root.
