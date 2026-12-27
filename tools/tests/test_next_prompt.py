"""kit/next_prompt.py: --save writes the source of the backlog (LE-7, backlog 54), and a printed prompt carries the record
rule's RULE line under its clone line (LE-7, backlog 35)."""
import pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'kit'))
import next_prompt as np

QUEUE = '''The Queue.

## Queue

| # | Spec | Model | Prompt to paste |
|---|---|---|---|
| W-A1 | A unit | Opus | old prompt
of two lines |
| W-A2 | A unit | Opus | runs in the chat of W-A1 |

## Proposed
'''


def board(repo, *args):
    return subprocess.run([sys.executable, '.agent/board.py', *args], cwd=repo, capture_output=True, text=True)


class Save(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.repo = pathlib.Path(d.name)
        for sub in ('.agent', 'backlog', 'docs'):
            (self.repo / sub).mkdir()
        shutil.copy2(ROOT / '.agent' / 'board.py', self.repo / '.agent' / 'board.py')
        self.source = self.repo / 'backlog' / 'README.md'
        self.view = self.repo / 'docs' / 'BACKLOG.md'
        self.source.write_text(QUEUE, encoding='utf-8')
        self.assertEqual(board(self.repo, 'view').returncode, 0)
        self.addCleanup(setattr, np, 'ROOT', np.ROOT)
        np.ROOT = self.repo

    def test_the_source_changes_and_the_view_is_made_from_it(self):
        np.save('W-A1', 'new prompt\n\nof three lines')
        self.assertIn('| W-A1 | A unit | Opus | new prompt\n\nof three lines |\n| W-A2 |', self.source.read_text(encoding='utf-8'))
        self.assertIn('| W-A1 | A unit | Opus | new prompt\n', self.view.read_text(encoding='utf-8'))
        r = board(self.repo, 'check')
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)   # what the check `gate` runs

    def test_a_row_inside_a_group_keeps_its_cell(self):
        np.save('W-A2', 'new prompt')
        self.assertEqual(self.source.read_text(encoding='utf-8'), QUEUE)

    def test_a_view_that_cannot_be_made_is_an_error(self):
        self.view.write_text('written by hand\n', encoding='utf-8')
        with self.assertRaises(SystemExit) as e:
            np.save('W-A1', 'new prompt')
        self.assertNotIn(e.exception.code, (0, None))
        self.assertEqual(self.source.read_text(encoding='utf-8'), QUEUE)


class Rule(unittest.TestCase):
    def printed(self, *args):
        r = subprocess.run([sys.executable, str(ROOT / 'kit' / 'next_prompt.py'), *args], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout.split('\n')

    def test_every_row_has_the_rule_under_the_clone_line(self):
        rs = np.rows()
        for cid in np.QUEUE:   # one row of each course: each course has a template of its own
            row = next(r for r in rs if r['c']['id'] == cid)
            lines = np.prompt(row, None).split('\n')
            with self.subTest(course=cid):
                self.assertEqual(lines[0], np.CLONE)
                self.assertTrue(lines[1].startswith('RULE: record everything'), lines[1][:80])
                self.assertEqual(sum(ln.startswith('RULE:') for ln in lines), 1)

    def test_the_command_of_the_item_and_a_bundle(self):
        for args in (('--course', 'egypt', '--row', 'W-EG5'), ('--course', 'egypt', '--row', 'W-EG5', '--bundle', '2')):
            lines = self.printed(*args)
            with self.subTest(args=args):
                self.assertEqual(lines[0], np.CLONE)
                self.assertTrue(lines[1].startswith('RULE: record everything'), lines[1][:80])
                self.assertEqual(sum(ln.startswith('RULE:') for ln in lines), 1)


if __name__ == '__main__':
    unittest.main()
