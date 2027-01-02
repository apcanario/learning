"""kit/land.py land (LE-8, backlog 55): where main refuses a direct push it pushes a branch and opens a pull request; where main
takes the push, it lands as before. Each test has an origin of its own in a temporary folder and a `gh` that only writes down
what it was asked: nothing leaves the machine."""
import json, os, pathlib, shutil, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
REFUSE = '''#!/bin/sh
while read old new ref; do
  if [ "$ref" = refs/heads/main ]; then
    echo "error: GH013: Repository rule violations found for refs/heads/main." >&2
    exit 1
  fi
done
'''
GH = '''#!%s
import json, os, pathlib, sys
d = pathlib.Path(os.environ['GH_DIR'])
a = sys.argv[1:]
with (d / 'calls').open('a') as f: f.write(json.dumps(a) + '\\n')
if (d / 'broken').exists(): sys.exit('gh: HTTP 403')
f = d / 'pull.json'
if 'POST' in a:
    p = json.loads(sys.stdin.read())
    p.update(number=7, html_url='https://github.example/owner/repo/pull/7')
    f.write_text(json.dumps(p)); print(json.dumps(p))
else:
    print(json.dumps([json.loads(f.read_text())] if f.exists() else []))
''' % sys.executable
OK = "print('OK')\n"
# a small kit/next_prompt.py: the prompt of the one row W-P1 is what kit/source.txt holds
PROMPTS = '''
import pathlib, re, subprocess, sys
text = 'the prompt from ' + pathlib.Path('kit/source.txt').read_text().strip()
if '--list' in sys.argv: sys.exit(print('W-P1 P1'))
if '--save' in sys.argv:
    p = pathlib.Path('backlog/README.md')
    p.write_text(re.sub(r'(?m)^(\\| W-P1 \\| a \\| b \\| ).*', lambda m: m[1] + text + ' |', p.read_text()))
    subprocess.run([sys.executable, '.agent/board.py', 'view'], check=True, capture_output=True)
print(text)
'''
LOG = '# Changelog\n\n| Date | Row |\n|---|---|\n| 1 Jan 2026 | the first row of the log |\n'
ITEM = '---\nid: %s\ntype: code\nsize: S\nstate: ready\nblocked_by: []\ndone_when: it is done\n---\n\n# %s\n'


class Land(unittest.TestCase):
    refuses = True

    def setUp(self):
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.tmp = pathlib.Path(d.name)
        (self.tmp / 'bin').mkdir()
        (self.tmp / 'gh').mkdir()
        gh = self.tmp / 'bin' / 'gh'
        gh.write_text(GH)
        gh.chmod(0o755)
        who = {f'GIT_{x}_{k}': v for x in ('AUTHOR', 'COMMITTER') for k, v in (('NAME', 'Test'), ('EMAIL', 'test@example.com'))}
        self.env = {**os.environ, **who, 'PATH': f'{self.tmp / "bin"}{os.pathsep}{os.environ["PATH"]}', 'GH_DIR': str(self.tmp / 'gh'),
                    'LAND_TEST': '1', 'GIT_CONFIG_GLOBAL': os.devnull, 'GIT_CONFIG_SYSTEM': os.devnull}
        self.origin = self.tmp / 'owner' / 'repo.git'
        self.sh('git', 'init', '-q', '--bare', '-b', 'main', self.origin, cwd=self.tmp)
        self.repo = self.clone('mine')
        for f in ('kit/land.py', '.agent/board.py'):
            self.write(f, (ROOT / f).read_text(encoding='utf-8'))
        self.write('.gitignore', (ROOT / '.gitignore').read_text(encoding='utf-8'))
        self.write('kit/rot_check.py', OK)
        self.write('kit/private_terms.py', OK)
        self.write('docs/CHANGELOG.md', LOG)
        self.write('backlog/README.md', '| Row | Spec |\n|---|---|\n| W-A1 | the first unit |\n| W-A2 | the second unit |\n\n'
                   '| Row | Spec | Model | Prompt |\n|---|---|---|---|\n| W-P1 | a | b | the prompt from one |\n')
        self.write('kit/next_prompt.py', PROMPTS)
        self.write('kit/source.txt', 'one\n')
        self.write('backlog/01-one.md', ITEM % ('01-one', 'One'))
        self.view()
        self.commit('the first commit')
        self.git('push', '-q', 'origin', 'HEAD:main')
        self.other = self.clone('other')
        if self.refuses:
            self.refuse()
        self.assertEqual(self.land('start', 'R-1').returncode, 0)
        self.git('checkout', '-q', '-b', 'sprint/R-1', 'origin/main')

    # -- helpers
    def sh(self, *cmd, cwd=None, check=True):
        r = subprocess.run([str(c) for c in cmd], cwd=cwd or self.repo, env=self.env, capture_output=True, text=True)
        if check and r.returncode:
            self.fail(f'{cmd}: {r.stdout}{r.stderr}')
        return r

    def git(self, *args, cwd=None):
        return self.sh('git', *args, cwd=cwd).stdout.strip()

    def clone(self, name):
        self.sh('git', 'clone', '-q', self.origin, self.tmp / name, cwd=self.tmp)
        return self.tmp / name

    def write(self, path, text, cwd=None):
        f = (cwd or self.repo) / path
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding='utf-8')

    def view(self, cwd=None):
        self.sh(sys.executable, '.agent/board.py', 'view', cwd=cwd)

    def commit(self, msg, cwd=None):
        self.git('add', '-A', cwd=cwd)
        self.git('commit', '-q', '-m', msg, cwd=cwd)
        return self.git('rev-parse', 'HEAD', cwd=cwd)

    def refuse(self, on=True):
        hook = self.origin / 'hooks' / 'pre-receive'
        hook.unlink(missing_ok=True)
        if on:
            hook.write_text(REFUSE)
            hook.chmod(0o755)

    def log_row(self, text, cwd=None):
        f = (cwd or self.repo) / 'docs' / 'CHANGELOG.md'
        self.write('docs/CHANGELOG.md', f.read_text(encoding='utf-8').replace('|---|---|\n', f'|---|---|\n| 2 Jan 2026 | {text} |\n'), cwd)

    def upstream(self, change, msg='a change of another chat'):
        """Another chat's change arrives on main (as a merged pull request does)."""
        self.git('fetch', '-q', 'origin', cwd=self.other)
        self.git('reset', '-q', '--hard', 'origin/main', cwd=self.other)
        change(self.other)
        sha = self.commit(msg, self.other)
        self.refuse(False)
        self.git('push', '-q', 'origin', 'HEAD:main', cwd=self.other)
        self.refuse(self.refuses)
        return sha

    def both_change_the_records(self, push=None):
        """The log, the Queue and the items of the board, changed here and on main in the same places; (my commit, theirs)."""
        def change(d, name, unit):
            self.log_row(f'the work of {name}', d)
            self.write(f'backlog/02-{unit}.md', ITEM % (f'02-{unit}', name), d)
            self.write('backlog/README.md', (d / 'backlog/README.md').read_text().replace(f'the {unit} unit', f'the {unit} unit, {name}'), d)
            self.view(d)
        change(self.repo, 'R-1', 'first')
        mine = self.commit('R-1: the work')
        if push:
            self.git('push', '-q', 'origin', f'HEAD:{push}')
        return mine, self.upstream(lambda d: change(d, 'another chat', 'second'))

    def both_are_in(self, ref):
        log, queue = self.at(ref, 'docs/CHANGELOG.md'), self.at(ref, 'backlog/README.md')
        for name, unit in (('R-1', 'first'), ('another chat', 'second')):
            self.assertIn(f'| the work of {name} |', log)
            self.assertIn(f'the {unit} unit, {name}', queue)
        r = self.sh(sys.executable, '.agent/board.py', 'check', check=False)   # docs/BACKLOG.md is what backlog/ gives
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.clean()

    def land(self, *args):
        return self.sh(sys.executable, 'kit/land.py', *args, check=False)

    def do_land(self, *more):
        r = self.land('land', 'R-1', '--wait-minutes', '0.02', '--poll-seconds', '0.2', *more)
        return r.returncode, r.stdout + r.stderr

    def tip(self, ref):
        return self.sh('git', '--git-dir', self.origin, 'rev-parse', '-q', '--verify', f'refs/heads/{ref}', check=False).stdout.strip()

    def at(self, ref, path):
        return self.sh('git', '--git-dir', self.origin, 'show', f'refs/heads/{ref}:{path}').stdout

    def pull(self):
        f = self.tmp / 'gh' / 'pull.json'
        return json.loads(f.read_text()) if f.exists() else None

    def posts(self):
        f = self.tmp / 'gh' / 'calls'
        return sum('"POST"' in ln for ln in f.read_text().splitlines()) if f.exists() else 0

    def clean(self):
        self.assertEqual(self.git('status', '--porcelain'), '')


class MainRefuses(Land):
    def test_it_pushes_the_branch_and_opens_a_pull_request(self):
        main = self.tip('main')
        self.log_row('the work of R-1')
        mine = self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        self.assertEqual(self.tip('main'), main)
        self.assertEqual(self.tip('sprint/R-1'), self.git('rev-parse', 'HEAD'))
        self.git('merge-base', '--is-ancestor', mine, 'HEAD')
        p = self.pull()
        self.assertEqual((p['head'], p['base'], p['title']), ('sprint/R-1', 'main', 'R-1: the work'))
        self.assertFalse(p.get('draft'))
        self.assertIn(p['html_url'], out)
        self.assertIn('## land R-1', self.at('sprint/R-1', 'out/R-1/landing-report.md'))
        self.clean()

    def test_the_portfolio_case_starts_no_build_check(self):
        self.write('portfolio/case.md', 'a new line of the case\n')
        self.commit('R-1: the case')
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        self.assertNotIn('build check:', out)
        self.write('kit/source.txt', 'two\n')   # the same run with a path that the build reads
        self.commit('R-1: the kit')
        code, out = self.do_land()
        self.assertIn('build check:', out)

    def test_a_second_run_opens_no_second_one(self):
        self.log_row('the work of R-1')
        self.commit('R-1: the work')
        self.do_land()
        tip = self.tip('sprint/R-1')
        code, out = self.do_land()
        self.assertEqual((code, self.posts(), self.tip('sprint/R-1')), (4, 1, tip), out)
        self.log_row('more work of R-1')
        self.commit('R-1: more work')
        code, out = self.do_land()
        self.assertEqual((code, self.posts()), (4, 1), out)
        self.git('merge-base', '--is-ancestor', tip, 'HEAD')
        self.assertEqual(self.tip('sprint/R-1'), self.git('rev-parse', 'HEAD'))

    def test_a_pushed_branch_takes_in_main_by_a_merge(self):
        mine, up = self.both_change_the_records(push='sprint/R-1')
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        for sha in (mine, up):   # no commit that was pushed is written again
            self.git('merge-base', '--is-ancestor', sha, 'HEAD')
        self.both_are_in('sprint/R-1')

    def test_a_prompt_that_both_sides_saved_is_made_again(self):
        def save(d, text):
            f = d / 'backlog' / 'README.md'
            f.write_text(f.read_text().replace('the prompt from one', text))
            self.view(d)
        save(self.repo, 'my prompt')
        self.commit('R-1: the work')

        def theirs(d):
            self.write('kit/source.txt', 'two\n', d)
            save(d, 'the prompt from two')
        self.upstream(theirs)
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        self.assertIn('| W-P1 | a | b | the prompt from two |', self.at('sprint/R-1', 'backlog/README.md'))
        self.assertIn('regenerated W-P1', out)
        self.assertIn('my prompt', self.at('sprint/R-1', 'out/R-1/land-notes.md'))
        self.assertEqual(self.sh(sys.executable, '.agent/board.py', 'check', check=False).returncode, 0)
        self.clean()

    def test_a_title_and_a_text_that_github_takes(self):
        self.log_row('the work of R-1')
        self.commit('R-1: ' + 'a long subject ' * 30)
        self.upstream(lambda d: [self.git('commit', '-q', '--allow-empty', '-m', f'{n} ' + 'y' * 900, cwd=d) for n in range(80)]
                      + [self.log_row('the work of another chat', d)])
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        self.assertLessEqual(len(self.pull()['title']), 256)
        self.assertLessEqual(len(self.pull()['body']), 65536)
        self.assertIn('out/R-1/landing-report.md', self.pull()['body'])

    def test_a_conflict_it_may_not_resolve_pushes_nothing(self):
        self.write('kit/x.py', 'a = 1\n')
        mine = self.commit('R-1: the work')
        self.upstream(lambda d: self.write('kit/x.py', 'a = 2\n', d))
        code, out = self.do_land('--no-build', '--no-verify')
        self.assertEqual(code, 2, out)
        self.assertIn('kit/x.py', out)
        self.assertEqual((self.tip('sprint/R-1'), self.posts()), ('', 0))
        self.assertEqual((self.git('rev-parse', 'HEAD'), self.git('rev-parse', '--abbrev-ref', 'HEAD')), (mine, 'sprint/R-1'))
        self.clean()

    def test_a_check_that_fails_pushes_nothing(self):
        self.write('kit/rot_check.py', "raise SystemExit('rot found')\n")
        self.upstream(lambda d: self.write('kit/rot_check.py', "raise SystemExit('rot found')\n", d))
        self.git('checkout', '-q', '--', '.')
        self.log_row('the work of R-1')
        mine = self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual(code, 2, out)
        self.assertIn('rot found', out)
        self.assertEqual((self.tip('sprint/R-1'), self.posts(), self.git('rev-parse', 'HEAD')), ('', 0, mine))

    def test_commits_on_main_go_to_a_branch_of_the_row(self):
        self.git('checkout', '-q', 'main')
        self.log_row('the work of R-1')
        mine = self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual(code, 4, out)
        self.assertEqual(self.pull()['head'], 'R-1')
        self.assertEqual(self.git('rev-parse', '--abbrev-ref', 'HEAD'), 'R-1')
        self.git('merge-base', '--is-ancestor', mine, 'R-1')
        self.assertEqual(self.git('rev-parse', 'main'), self.tip('main'))   # `git pull --ff-only` works after the merge

    def test_a_branch_with_work_of_another_clone_is_not_overwritten(self):
        self.git('checkout', '-q', '-b', 'sprint/R-1', cwd=self.other)
        self.write('docs/other.md', 'work of another clone\n', self.other)
        theirs = self.commit('the same branch, another clone', self.other)
        self.git('push', '-q', 'origin', 'HEAD', cwd=self.other)
        self.log_row('the work of R-1')
        self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual((code, self.tip('sprint/R-1'), self.posts()), (2, theirs, 0), out)

    def test_without_gh_the_branch_is_there_and_the_answer_says_what_to_do(self):
        (self.tmp / 'gh' / 'broken').touch()
        self.log_row('the work of R-1')
        self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual(code, 2, out)
        self.assertEqual(self.tip('sprint/R-1'), self.git('rev-parse', 'HEAD'))
        self.assertIn('owner/repo/compare/main...sprint/R-1', out)
        (self.tmp / 'gh' / 'broken').unlink()   # the next run only opens the pull request
        code, out = self.do_land()
        self.assertEqual((code, self.posts()), (4, 1), out)


class MainTakesThePush(Land):
    refuses = False

    def test_it_lands_on_main_as_before(self):
        self.log_row('the work of R-1')
        self.commit('R-1: the work')
        code, out = self.do_land()
        self.assertEqual(code, 0, out)
        self.assertIn('| the work of R-1 |', self.at('main', 'docs/CHANGELOG.md'))
        self.assertEqual((self.tip('sprint/R-1'), self.posts()), ('', 0))
        self.no_lock()
        self.clean()

    def test_it_takes_in_the_records_of_another_chat(self):
        self.both_change_the_records()
        code, out = self.do_land()
        self.assertEqual(code, 0, out)
        self.both_are_in('main')
        self.no_lock()

    def no_lock(self):
        self.assertNotIn('landing.lock', self.sh('git', '--git-dir', self.origin, 'ls-tree', '-r', '--name-only', 'main').stdout)


if __name__ == '__main__':
    unittest.main()
