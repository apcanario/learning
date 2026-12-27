"""kit/thin.py reads the findings of a fresh check in both forms, and a form it does not know is an error (LE-9, backlog 18)."""
import json, pathlib, re, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kit'))
import thin

THIN = ROOT / 'kit' / 'thin.py'

TWO = '''[error] [accuracy] §1, first line; Current: "In 410 BC"; Problem: the source says 401; Fix: "In 401 BC"; Basis: https://a.example
[should-fix] [figure] §2 table. Current: "a [b | c] d"; Problem: no source; Fix: ""; Basis: none
[minor] [unsure list] Unsure list, item 4; Current: "x"; Problem: "y; Fix" is meant; Fix: "z"; Basis: grammar
'''
TALLY = '\nVerdict: XX1 · fix · 1 error, 1 should-fix, 1 minor\n'
ONE = re.sub(r'(?m)^\[([\w-]+)\] \[([^\]]+)\]', r'[\1 | \2]', TWO)


class Fixes(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.dir = pathlib.Path(d.name)

    def run_thin(self, *args):
        return subprocess.run([sys.executable, str(THIN), *map(str, args)], capture_output=True, text=True)

    def fixes(self, text):
        report, out = self.dir / 'report.md', self.dir / 'fixes.json'
        report.write_text(text, encoding='utf-8')
        out.unlink(missing_ok=True)
        r = self.run_thin('fixes', report, out)
        return r, json.loads(out.read_text(encoding='utf-8')) if out.exists() else None

    def stats(self, text):
        (self.dir / 'report.md').write_text(text, encoding='utf-8')
        (self.dir / 'stats.json').unlink(missing_ok=True)
        r = self.run_thin('stats', self.dir)
        f = self.dir / 'stats.json'
        return r, json.loads(f.read_text(encoding='utf-8'))['report'] if f.exists() else None

    def test_both_forms_give_the_same_findings(self):
        r, two = self.fixes(TWO + TALLY)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([(f['severity'], f['kind'], f['current'], f['fix']) for f in two],
                         [('error', 'accuracy', 'In 410 BC', 'In 401 BC'), ('should-fix', 'figure', 'a [b | c] d', ''),
                          ('minor', 'unsure list', 'x', 'z')])
        for name, text in (('one bracket', ONE), ('one bracket, the bar escaped', ONE.replace(' | ', ' \\| ', 1)),
                           ('numbered', ''.join(f'{n}. {ln}\n' for n, ln in enumerate(ONE.splitlines(), 1))),
                           ('a list', ''.join(f'- {ln}\n' for ln in TWO.splitlines()))):
            with self.subTest(name):
                r, got = self.fixes(text + TALLY)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertEqual(got, two)

    def test_prose_that_names_a_severity_is_no_finding(self):
        r, got = self.fixes(TWO + '3. compare, §6: the [error] text fix makes the figure trace (one error, no minor point).\n' + TALLY)
        self.assertEqual((r.returncode, len(got or [])), (0, 3), r.stderr)

    def test_both_forms_count_the_same_in_stats(self):
        want = dict(error=1, should_fix=1, minor=1, verdict='fix', model=None)
        for text in (TWO, ONE):
            r, got = self.stats(text + TALLY)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(got, want)

    UNKNOWN = {
        'a heading and labels': '### f1 · error\n\n- Where: §1\n- Current: "a"\n- Fix: "b"\n',
        'a table': '| error | accuracy | §1 | "a" | "b" |\n',
        'three parts': '[error | accuracy | §1] Current: "a"; Problem: p; Fix: "b"\n',
        'capitals': '**Error** (accuracy), §1: "a" should be "b"\n',
        'the severity at the end': '1. §1; Current: "a"; Problem: p; Fix: "b" (error)\n',
        'no label at all': 'The date in §1 is wrong: it is 401 BC, not 410 BC.\n',
        'nothing': '',
        'none in one part, prose in the next': 'No findings on the figures.\n\nThe date in §1 is wrong.\n',
        'none, and a verdict that says other': 'Findings: none\n\n- §1 gives the wrong date.\n\nVerdict: XX1 · rewrite\n',
        'none under one heading': '## Errors\n\nNo findings.\n\n## Should-fix\n\n- The date in §1 is 410 BC.\n\nVerdict: XX1 · keep\n',
        'counts of none, and a verdict that says other': '- The date in §1 is 410 BC.\n\nVerdict: XX1 · fix · 0 errors, 0 should-fix, 0 minor\n',
        'no Problem label': '[error] [accuracy] §1; Current: "a"; Fix: "b"\n',
    }

    def test_an_unknown_form_is_an_error(self):
        for name, text in self.UNKNOWN.items():
            for more in ('', TALLY.replace('1 should-fix, 1 minor', '0 should-fix, 0 minor')):
                with self.subTest(name, tally=bool(more)):
                    r, got = self.fixes('# Report\n\n' + text + more)
                    self.assertNotEqual(r.returncode, 0, r.stdout)
                    self.assertIsNone(got)
                    self.assertNotIn('0 findings', r.stdout)

    def test_one_unknown_line_among_known_ones_is_an_error(self):
        for line in ('[error / accuracy] §9; Current: "a"; Problem: p; Fix: "b"', '2. §9 [should-fix | figure] the total is wrong; it is 13.',
                     '[major] [accuracy] §9: wrong date', '- [major | accuracy] §9: wrong date'):
            with self.subTest(line):
                r, got = self.fixes(TWO + line + '\n')
                self.assertNotEqual(r.returncode, 0)
                self.assertIsNone(got)
                self.assertIn('§9', r.stderr)

    def test_fewer_findings_than_the_report_counts_is_an_error(self):
        for count in (TALLY.replace('1 error', '2 errors'), 'Verdict: fix (errors: 2, should-fix: 1, minor: 1)\n', '2 errors, 1 should-fix, 1 minor\n',
                      'Verdict: fix\n\nCounts: 1 error, 1 should-fix and 2 minor\n'):
            with self.subTest(count):
                r, got = self.fixes(TWO + 'And §9 says 12, the source 13.\n' + count)
                self.assertNotEqual(r.returncode, 0)
                self.assertIsNone(got)

    def test_findings_with_no_count_beside_them_give_a_warning(self):
        r, got = self.fixes(TWO)
        self.assertEqual((r.returncode, len(got)), (0, 3), r.stderr)
        self.assertIn('WARNING', r.stderr)
        self.assertNotIn('WARNING', self.fixes(TWO + TALLY)[0].stderr)

    def test_a_report_that_says_none_is_no_error(self):
        for text in ('Findings: none\n\nVerdict: XX1 · keep · 0 errors, 0 should-fix, 0 minor\n', 'No findings.\n\nVerdict: keep (errors: 0, should-fix: 0, minor: 0)\n'):
            r, got = self.fixes(text)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(got, [])

    def test_stats_of_an_unknown_form_is_an_error(self):
        r, got = self.stats(self.UNKNOWN['a heading and labels'] + TALLY)
        self.assertNotEqual(r.returncode, 0)
        self.assertIsNone(got)

    def test_save_report_of_an_unknown_form_writes_nothing(self):
        report = self.dir / 'report.md'
        report.write_text(self.UNKNOWN['a table'] + TALLY, encoding='utf-8')
        self.addCleanup(setattr, thin, 'ROOT', thin.ROOT)
        thin.ROOT = self.dir                              # audits/ of the temporary folder, never the real one
        saved = self.dir / 'audits' / 'egypt' / 'fresh-check-EG1.md'
        args = ['--row', 'W-EG1', '--report', str(report), '--model', 'm', '--chat', 'c', '--date', 'd']
        with self.assertRaises(SystemExit):
            thin.cmd_save_report(args)
        self.assertFalse(saved.exists())
        report.write_text(ONE + TALLY, encoding='utf-8')
        thin.cmd_save_report(args)
        self.assertIn('verdict: fix · 1 errors, 1 should-fix, 1 minor', saved.read_text(encoding='utf-8'))

    def test_an_unknown_form_stages_no_packet(self):
        report, unit, packet = self.dir / 'report.md', self.dir / 'unit.md', self.dir / 'packet'
        report.write_text(self.UNKNOWN['a table'], encoding='utf-8')
        unit.write_text('x', encoding='utf-8')
        r = self.run_thin('stage', 'applier', '--row', 'W-EG5', packet, '--unit', unit, '--report', report)
        self.assertNotEqual(r.returncode, 0)
        self.assertFalse(packet.exists())   # else the second try stops at "is not empty"


if __name__ == '__main__':
    unittest.main()
