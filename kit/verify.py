"""The one command that checks the built site, academy/ (run after build.py).

python3 verify.py [--edition NAME] [--full] [--shots DIR] [--page ID ...]
python3 verify.py [--edition NAME] --layout-shots DIR   (only the shot layouts, no check, nothing recorded)

It runs no check of its own (restructure C5). In order:
  1. site_check.py, the checks that need no browser (`python3 check.py --site` runs them alone in seconds);
  2. the Playwright tests of kit/tests/ (first `npm ci` in kit/, once; a machine without Node or the packages is told so
     and the run fails: no check is ever left out in silence), and, in a full run, the frame and load tests alone on the
     machine;
  3. with --shots DIR, the screenshots (shots.py; no check);
  4. index_check and the rot check; then, only after a pass, the record kit/verify-hashes.json and ALL CHECKS PASSED.
What the checks hold the site to: docs/checks.md.

S-DEC4 (20 Nov 2026), verify by scope (verify_scope.py): the default run checks only the pages whose sources changed
since the edition's last passed run, recorded in kit/verify-hashes.json, plus the home, What's new, the Changelog and
the Backlog, and runs every edition-wide check. A change to kit/*.py, kit/tests/, kit/shell.js, kit/shell.css,
design/theme.css, design/tokens.css, kit/fonts/, catalog.toml or the edition's or its brand's file runs everything, as do
a first run with no record and --full. The first line says which mode and why.
"""
import sys, json, shutil, subprocess, time, os
import site_check   # the checks that need no browser (restructure C5), and the edition's config
from site_check import EDITION, COURSES, R, SITE, sub_pages
import expected   # the values the tests hold the pages against; importing it also drops an empty Coming next page from OMIT
import verify_scope

ED = site_check.EDITIONS[EDITION]
SCOPE = verify_scope.Scope(SITE, EDITION, ED['brand'], COURSES, sub_pages, full='--full' in sys.argv)
print(SCOPE.mode, flush=True)

# restructure C5 (slice S0): the checks that moved to kit/tests/ (Playwright for Node, pinned in kit/package.json). This
# command stays the one to run; a machine without Node or the packages is told what to run, and the run fails: no check
# is ever left out in silence.
PW_CLI = R / 'node_modules' / '@playwright' / 'test' / 'cli.js'

def playwright_missing():
    """None when the Playwright tests can run here, else one line saying what to run."""
    node = shutil.which('node')
    if not node: return 'Node is missing: install Node 22 LTS (https://nodejs.org), then run `npm ci` in kit/'
    want = json.loads((R / 'package.json').read_text(encoding='utf-8'))['devDependencies']['@playwright/test']
    have = R / 'node_modules' / '@playwright' / 'test' / 'package.json'
    if not have.exists() or json.loads(have.read_text(encoding='utf-8'))['version'] != want:
        return f'the Node packages are missing or not the pinned ones (@playwright/test {want}): run `npm ci` in kit/'
    probe = ("const p = process.env.CHROMIUM_PATH; require('@playwright/test').chromium.launch(p ? {executablePath: p} : {})"
             ".then(b => b.close())")
    if subprocess.run([node, '-e', probe], cwd=R, capture_output=True).returncode:
        return 'the Chromium of the Node packages does not start: run `npx playwright install chromium` in kit/ (or set CHROMIUM_PATH)'

def run_playwright(fails):
    sys.stdout.flush()   # site_check's lines stay above the Node process's when the output is a pipe
    verify_scope.write_routes(SCOPE, expected.expected())
    t0 = time.time()
    env = {**os.environ, 'PYTHON': sys.executable}
    env.pop('FRAMES', None)
    r = subprocess.run([shutil.which('node'), str(PW_CLI), 'test'], cwd=R, env=env)
    print(f'playwright (kit/tests/): {time.time() - t0:.0f} s', flush=True)
    if r.returncode: fails.append('playwright: the tests of kit/tests/ did not pass (their output is above)')
    if SCOPE.full:   # S-NAV2 step D: the frame rate, alone on the machine, after the others (C5 S4: tests/frames.spec.ts)
        t0 = time.time()
        r = subprocess.run([shutil.which('node'), str(PW_CLI), 'test', '--project=frames'], cwd=R, env={**env, 'FRAMES': '1'})
        print(f'playwright, frames alone: {time.time() - t0:.0f} s', flush=True)
        if r.returncode: fails.append('playwright: the frame test of kit/tests/frames.spec.ts did not pass (its output is above)')

def shots():
    """shots.py with this command's own arguments (--shots, --page, --layout-shots, --edition)."""
    return subprocess.run([sys.executable, str(R / 'shots.py'), *sys.argv[1:]], cwd=os.getcwd()).returncode

def main():
    if '--layout-shots' in sys.argv:   # S-NAV2 step E: the shot layouts alone
        return shots()
    missing = playwright_missing()
    if missing:
        print(f'FAIL {missing}')
        return 1
    fails = []
    site_check.check_built(fails)   # no browser
    run_playwright(fails)
    if '--shots' in sys.argv:
        sys.stdout.flush()
        if shots(): fails.append('shots.py did not end (its output is above)')
    site_check.check_repo(fails)
    if fails: print(f'{SCOPE.mode}\nverify-hashes.json: not written (a failed run marks no page as checked)')
    else:   # S-DEC4: only a passed run records the pages' sources as checked
        SCOPE.save(); print(f'{SCOPE.mode}\nverify-hashes.json: edition {EDITION} recorded, {len(SCOPE.pages_now)} pages')
    print('\n'.join('FAIL ' + f for f in fails) if fails else 'ALL CHECKS PASSED')
    return 1 if fails else 0

if __name__ == '__main__':
    sys.exit(main())
