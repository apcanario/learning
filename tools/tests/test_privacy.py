"""site_check.privacy_faults finds each planted fault (PV-9): python3 -m unittest discover -s tools/tests"""
import pathlib, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kit'))
import privacy, site_check


def site(**change):
    """A small site that is right; change: {file: (old, new)}."""
    foot = f'<footer class="foot"><a href="{privacy.FILE}">Privacy</a></footer>'
    files = {'index.html': f'<title>A</title>\n{privacy.MARK}\n<main><section>x</section>\n{foot}\n</main><script>fetch(src).then(f)</script>',
             'c/unit.html': f'{privacy.MARK}\n<header>x <a href="https://example.org/">a source</a></header>',
             'fonts/fonts.css': "@font-face{src:url(a.woff2) format('woff2')}",
             privacy.FILE: privacy.page('A', 'a{color:red}', 'fonts/fonts.css', '')}
    for name, (old, new) in change.items():
        name = {'shell': 'index.html', 'unit': 'c/unit.html', 'css': 'fonts/fonts.css', 'page': privacy.FILE}[name]
        assert old in files[name]
        files[name] = files[name].replace(old, new, 1)
    return files


class Privacy(unittest.TestCase):
    def test_a_site_that_is_right_has_no_fault(self):
        self.assertEqual(site_check.privacy_faults(site()), [])

    def test_each_planted_fault_is_found(self):
        M = privacy.MARK
        for change in (
            {'shell': (M, M + '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=A">')},
            {'shell': (M, M + '<style>@import url("https://fonts.googleapis.com/css2");</style>')},
            {'shell': ('fetch(src)', "fetch('https://example.org/count')")},
            {'shell': ('fetch(src)', "navigator.sendBeacon('/x')")},
            {'shell': ('<footer class="foot">', '<footer>')},
            {'unit': (M, '')},
            {'unit': ('x <a', '<img alt="" src="//example.org/p.png"> <a')},
            {'unit': ('x <a', '<form action="/x"></form> <a')},
            {'css': ('url(a', 'url(https://example.org/a')},
            {'page': ('Nothing.', 'Almost nothing.')},
            {'page': (M, '')},
        ):
            with self.subTest(change):
                self.assertTrue(site_check.privacy_faults(site(**change)))


if __name__ == '__main__':
    unittest.main()
