"""kit/build.py new_fit (P-HK8, backlog 19): What's new's interval is found in a bounded number of drawings. build.py builds the
site when it is imported, so the function is read out of it and given a stand-in for the drawing: a layer's size by its interval."""
import ast, pathlib, unittest

SRC = (pathlib.Path(__file__).resolve().parents[2] / 'kit' / 'build.py').read_text(encoding='utf-8')
NEW_FIT = next(ast.get_source_segment(SRC, n) for n in ast.parse(SRC).body if isinstance(n, ast.FunctionDef) and n.name == 'new_fit')
WINDOW = next(n.value.value for n in ast.parse(SRC).body if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', '') == 'NEW_SCAN_WINDOW') if 'NEW_SCAN_WINDOW =' in SRC else 0
FLOOR, BUDGET = 11000, 1000
MOST = 2 * (WINDOW // 100 + 1) + 12   # drawings: the window, a bisection, the window below the fit


def run(top, size):
    """new_fit on a largest day of `top` words, with size(interval) bytes a layer (None: ct_fit finds no spread)."""
    asked = []
    def hero_layer(days, tones, iv, topo):
        asked.append(iv)
        if size(iv) is None:
            raise SystemExit('no spread')
        return 'x' * size(iv)
    env = dict(NEW_INTERVAL=FLOOR, NEW_BUDGET=BUDGET, NEW_TOPO=None, NEW_SCAN_WINDOW=WINDOW, hero_layer=hero_layer, sep_bytes=len,
               new_interval=lambda t: FLOOR if t >= 10 * FLOOR else max(1, int(t) // 10))
    exec(NEW_FIT, env)
    try:
        return env['new_fit']([('a day', top)], [1])[0], asked
    except SystemExit:
        return None, asked


class NewFit(unittest.TestCase):
    def test_the_floor_where_it_fits(self):
        self.assertEqual(run(900_000, lambda iv: 900), (FLOOR, [FLOOR]))

    def test_an_edition_at_its_own_scale(self):
        self.assertEqual(run(50_000, lambda iv: 5000), (5000, [5000]))

    def test_the_first_fit_in_the_window_as_the_full_scan(self):
        # a fit at 12,300, then none again: the size is not strictly falling
        got, asked = run(900_000, lambda iv: 900 if iv == 12_300 or iv > 40_000 else None if iv == 11_500 else 1100)
        self.assertEqual(got, 12_300)
        self.assertEqual(asked, list(range(FLOOR, 12_301, 100)))

    def test_the_top_of_the_window_is_scanned_too(self):
        self.assertEqual(run(900_000, lambda iv: 900 if iv == FLOOR + 6000 or iv > 40_000 else 1100)[0], FLOOR + 6000)

    def test_far_above_the_window_in_few_drawings(self):
        got, asked = run(900_000, lambda iv: 900 if iv >= 70_000 else 1100)
        self.assertEqual(got, 70_000)
        self.assertLessEqual(len(asked), MOST)   # one by one: 591

    def test_no_fit_stops_the_build_in_few_drawings(self):
        got, asked = run(900_000, lambda iv: 1100)
        self.assertIsNone(got)
        self.assertLessEqual(len(asked), MOST)   # one by one: 791

    def test_a_fit_below_a_largest_interval_that_is_none(self):
        self.assertEqual(run(900_000, lambda iv: 900 if 89_500 <= iv < 90_000 else None)[0], 89_500)

    def test_a_small_range_is_scanned_whole(self):
        self.assertEqual(run(120_000, lambda iv: 900 if iv == 12_000 else 1100)[0], 12_000)


if __name__ == '__main__':
    unittest.main()
