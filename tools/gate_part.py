"""One part of the gate (.agent/gate.toml starts it, the part is in GATE_PART).

  GATE_PART=fast python3 tools/gate_part.py      the checks with no browser, on the committed site: index_check, rot_check,
                                                 private_terms, check.py --site (it needs requirements.txt), and the
                                                 tests of the tools of kit/ (tools/tests/, 15 s)
  GATE_PART=<name> python3 tools/gate_part.py    kit/tests/<name>.spec.ts on every page of the committed site
  GATE_PART=build python3 tools/gate_part.py     a fresh build is the committed site (nightly run only: 4 minutes)

On GitHub (CI is set) a missing package is a failure, and the npm packages and Chromium are installed here: kit/ has its
own package.json. On a machine: `npm ci` and `npx playwright install chromium` in kit/, once.

One Playwright run for the gate run (C5 S6, on GitHub only): the first browser part asks gate.py for its plan (the same
command with `plan` for `run`) and runs the files of every planned part at once, so the tests share the workers and each
part's last test no longer holds the others. The later parts of that gate run report their own file from the result
(.gate/batch.json). A part with no result there runs alone, as before: a wrong plan costs time, never a check.
"""
import importlib.util, json, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KIT = ROOT / 'kit'
CI = bool(os.environ.get('CI'))
HOME_PARTS = ('home', 'motion', 'topo', 'swell')
NOT_BROWSER = ('fast', 'build')
BATCH = ROOT / '.gate' / 'batch.json'


def run(*cmd, cwd=ROOT):
    print('$ ' + ' '.join(cmd), flush=True)
    return subprocess.run([shutil.which(cmd[0]) or cmd[0], *cmd[1:]], cwd=cwd).returncode == 0


def need(*cmd, cwd=ROOT):
    if not run(*cmd, cwd=cwd):
        sys.exit(f'FAILED: {" ".join(cmd)}')


def markdown():
    if importlib.util.find_spec('markdown'):
        return True
    if CI:
        sys.exit('FAILED: the Python package markdown is missing (requirements.txt)')
    return False


def fast():
    good = [run(sys.executable, f'kit/{name}.py') for name in ('index_check', 'rot_check', 'private_terms')]
    good.append(run(sys.executable, '-m', 'unittest', 'discover', '-s', 'tools/tests'))
    if shutil.which('node'):   # design/tokens.css is what design/tokens.json gives
        good.append(run('node', 'tools/tokens.mjs', 'design/tokens.json', 'design/tokens.css'))
    elif CI:
        sys.exit('node is missing: design/tokens.css cannot be held to design/tokens.json')
    if markdown():
        good.append(run(sys.executable, 'kit/check.py', '--site'))
    else:
        print('note: kit/check.py --site did not run: pip install -r requirements.txt', flush=True)
    sys.exit(0 if all(good) else 1)


def build():
    markdown()
    need(sys.executable, 'build.py', cwd=KIT)
    # what ships; not the size table that the build writes into kit/README.md
    changed = subprocess.run(['git', 'status', '--porcelain', '--', 'kit/academy', 'kit/bibliography', 'courses'], cwd=ROOT, capture_output=True,
                             text=True, check=True).stdout
    if changed:
        sys.exit('FAILED: the committed site is not what kit/build.py builds:\n' + changed)


def routes(home, wait=True):
    """kit/.verify-routes.json. On GitHub the parts of one run share one checkout, which no part changes: the first part
    writes the file with everything in it, the next ones read it (C5 S5: the home's values take 11 s from the sources).
    On a machine each run writes its own, without those values where it does not read them. wait=False: the process that
    writes it, for the caller to wait for."""
    f = KIT / '.verify-routes.json'
    if CI and f.is_file():
        r = json.loads(f.read_text(encoding='utf-8'))
        if r['mode'] == 'full' and r['expect']['home']:
            return print('$ kit/.verify-routes.json: written by an earlier part of this run', flush=True)
    cmd = [sys.executable, 'kit/verify_scope.py', '--routes', '--full', *([] if CI or home else ['--no-home'])]
    if wait:
        return need(*cmd)
    print('$ ' + ' '.join(cmd) + '  (beside the install)', flush=True)
    return subprocess.Popen(cmd, cwd=ROOT)


def spec(part):
    return KIT / 'tests' / f'{part}.spec.ts'


def gate_run():
    """(an id of the gate.py process that started this part, a call that gives its plan's parts); (None, None) where that
    cannot be known: off Linux, or a part started by hand. The plan is asked for only when there is no result yet."""
    try:
        proc = pathlib.Path(f'/proc/{os.getppid()}')
        argv = [a.decode() for a in (proc / 'cmdline').read_bytes().split(b'\0') if a]
        born = (proc / 'stat').read_text().rsplit(')', 1)[1].split()[19]   # the process's start time, in clock ticks
        at = next(i for i, a in enumerate(argv) if pathlib.Path(a).name == 'gate.py')
        args = ['plan' if a == 'run' else a for a in argv[at + 1:]]
        if 'plan' not in args:
            return None, None
    except (OSError, ValueError, IndexError, StopIteration):
        return None, None

    def planned():
        try:
            out = subprocess.run([sys.executable, argv[at], *args], cwd=proc / 'cwd', capture_output=True, text=True, check=True).stdout
            return json.loads(out)['parts']
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError):
            return []

    return f'{os.getppid()}:{born}', planned


def outcomes(report, code, parts):
    """{part: (passed, tests, seconds)} from Playwright's JSON report. A part passes when a test of its file ran, none
    failed, the run has no error of its own, and a run that ended badly has a failed test to show for it."""
    seen = {}

    def walk(suite):
        for s in suite.get('specs', []):
            got = seen.setdefault(s['file'], [True, 0, 0.0])
            got[0] = got[0] and s['ok']
            got[1] += sum(t.get('status') != 'skipped' for t in s['tests'])   # the tests that ran
            got[2] += sum(r.get('duration', 0) for t in s['tests'] for r in t['results']) / 1000
            # a test the run never reached (stopped early) is no pass
            got[0] = got[0] and all(t['results'] for t in s['tests'])
        for s in suite.get('suites', []):
            walk(s)

    for s in report.get('suites', []):
        walk(s)
    unexplained = bool(report.get('errors')) or (code != 0 and all(g[0] for g in seen.values()))
    out = {}
    for p in parts:
        ok, tests, secs = seen.get(f'{p}.spec.ts', [False, 0, 0.0])
        out[p] = (bool(ok and tests and not unexplained), tests, round(secs, 1))
    return out


def batch(part):
    """This part's result from the one run of its gate run, which this call starts if it is the first; None: run alone."""
    if not CI:   # on a machine a file can change while the gate runs: each part reads it as it stands when the part runs
        return None
    run_id, planned = gate_run()
    if not run_id:
        return None
    try:
        kept = json.loads(BATCH.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        kept = {}
    if kept.get('run') == run_id:
        return kept['parts'].get(part)
    parts = [p for p in planned() if p not in NOT_BROWSER and spec(p).is_file()]
    if part not in parts or len(parts) < 2:
        return None
    ready(*parts)
    BATCH.parent.mkdir(exist_ok=True)   # .gate/ is ignored by git: no later part and no plan sees these two files
    report = BATCH.parent / 'report.json'
    report.unlink(missing_ok=True)
    cmd = ['npx', 'playwright', 'test', *(f'tests/{p}.spec.ts' for p in parts), '--trace', 'off', '--reporter=list,json']
    print(f'one run for {len(parts)} parts: {" ".join(parts)}\n$ ' + ' '.join(cmd), flush=True)
    code = subprocess.run([shutil.which('npx') or 'npx', *cmd[1:]], cwd=KIT,
                          env={**os.environ, 'PLAYWRIGHT_JSON_OUTPUT_NAME': str(report)}).returncode
    if not report.is_file():
        sys.exit(f'FAILED: the one run wrote no report (exit {code})')
    got = outcomes(json.loads(report.read_text(encoding='utf-8')), code, parts)
    report.unlink()
    for p, (ok, tests, secs) in got.items():
        print(f'batch: {p}: {"pass" if ok else "FAIL"}, {tests} tests, {secs} s of test time', flush=True)
    BATCH.write_text(json.dumps({'run': run_id, 'parts': {p: g[0] for p, g in got.items()}}), encoding='utf-8')
    return got[part][0]


def ready(*parts):
    """The packages, Chromium and the routes file of the parts to run. On GitHub the routes file is written while the
    packages install (they share nothing)."""
    for p in parts:
        if not spec(p).is_file():
            sys.exit(f'FAILED: no kit/tests/{p}.spec.ts')
    home = any(p in HOME_PARTS for p in parts)
    if (KIT / 'node_modules' / '@playwright' / 'test').is_dir():
        return routes(home)
    if not CI:
        sys.exit('FAILED: run `npm ci` and `npx playwright install chromium` in kit/, once')
    other = routes(home, wait=False)
    need('npm', 'ci', cwd=KIT)
    # no --with-deps: the runner has the libraries, and apt took 5 of the 11 minutes of the first run (22 Dec 2026)
    need('npx', 'playwright', 'install', '--only-shell', 'chromium', cwd=KIT)
    if other and other.wait():
        sys.exit('FAILED: kit/verify_scope.py --routes')


def browser(part):
    if not spec(part).is_file():
        sys.exit(f'FAILED: no kit/tests/{part}.spec.ts')
    ok = batch(part)
    if ok is not None:
        print(f'kit/tests/{part}.spec.ts: {"passed" if ok else "FAILED"} in the one run of this gate (its output is with the first browser part)', flush=True)
        sys.exit(0 if ok else 1)
    ready(part)
    need('npx', 'playwright', 'test', f'tests/{part}.spec.ts', '--trace', 'off', cwd=KIT)


part = os.environ.get('GATE_PART', '')
{'fast': fast, 'build': build}.get(part, lambda: browser(part))()
