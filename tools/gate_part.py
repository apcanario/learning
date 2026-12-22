"""One part of the gate (.agent/gate.toml starts it, the part is in GATE_PART).

  GATE_PART=fast python3 tools/gate_part.py      the checks with no browser, on the committed site: index_check, rot_check,
                                                 private_terms, check.py --site (it needs requirements.txt)
  GATE_PART=<name> python3 tools/gate_part.py    kit/tests/<name>.spec.ts on every page of the committed site
  GATE_PART=build python3 tools/gate_part.py     a fresh build is the committed site (nightly run only: 4 minutes)

On GitHub (CI is set) a missing package is a failure, and the npm packages and Chromium are installed here: kit/ has its
own package.json. On a machine: `npm ci` and `npx playwright install chromium` in kit/, once.
"""
import importlib.util, json, os, pathlib, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KIT = ROOT / 'kit'
CI = bool(os.environ.get('CI'))
HOME_PARTS = ('home', 'motion', 'topo', 'swell')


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


def routes(part):
    """kit/.verify-routes.json. On GitHub the parts of one run share one checkout, which no part changes: the first part
    writes the file with everything in it, the next ones read it (C5 S5: the home's values take 11 s from the sources).
    On a machine each part writes its own, without those values where it does not read them."""
    f = KIT / '.verify-routes.json'
    if CI and f.is_file():
        r = json.loads(f.read_text(encoding='utf-8'))
        if r['mode'] == 'full' and r['expect']['home']:
            return print('$ kit/.verify-routes.json: written by an earlier part of this run', flush=True)
    need(sys.executable, 'kit/verify_scope.py', '--routes', '--full', *([] if CI or part in HOME_PARTS else ['--no-home']))


def browser(part):
    if not (KIT / 'tests' / f'{part}.spec.ts').is_file():
        sys.exit(f'FAILED: no kit/tests/{part}.spec.ts')
    if not (KIT / 'node_modules' / '@playwright' / 'test').is_dir():
        if not CI:
            sys.exit('FAILED: run `npm ci` and `npx playwright install chromium` in kit/, once')
        need('npm', 'ci', cwd=KIT)
        # no --with-deps: the runner has the libraries, and apt took 5 of the 11 minutes of the first run (22 Dec 2026)
        need('npx', 'playwright', 'install', '--only-shell', 'chromium', cwd=KIT)
    routes(part)
    need('npx', 'playwright', 'test', f'tests/{part}.spec.ts', '--trace', 'off', cwd=KIT)


part = os.environ.get('GATE_PART', '')
{'fast': fast, 'build': build}.get(part, lambda: browser(part))()
