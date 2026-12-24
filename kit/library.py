"""The behaviour library in the site (row LEARN-1): what a part does is the library's, what it looks like is design/theme.css.

python3 kit/library.py     says each file that is not a plain copy; exit 1 when there is one

  kit/lib/    taken from apcanario/toolkit with its ui/take.py; lock.json names the commit and the sha256 of each file.
              Again, or a newer one: python3 <toolkit>/ui/take.py --into kit/lib
  kit/parts/  the parts that came out of this site and are not in the toolkit yet: a plain copy of docs/plans/learn-1/lib/*.js.
              When the toolkit has them, take them with take.py and delete this folder.

No file here is edited by hand. bundle() makes one classic script of them for build.py, because the page is one file: each module
is a function of its own, and shell.js gets what they export as `parts`. It reads only the form in which the library writes its
imports and exports, and stops the build at any other.
"""
import hashlib, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent
LIB, OWN, FROM = R / 'lib', R / 'parts', R.parent / 'docs' / 'plans' / 'learn-1' / 'lib'
IMPORT = re.compile(r"^import (?:\{ ([\w, ]+) \} from )?'\./(\w+)\.js';$", re.M)
EXPORT = re.compile(r'^export (function|const) (\w+)', re.M)


def check():
    """What is wrong with the copies, a line for each file."""
    bad = []
    lock = json.loads((LIB / 'lock.json').read_text(encoding='utf-8'))
    if not re.fullmatch(r'[0-9a-f]{40}', lock['commit']) or not lock['files']:
        bad.append('kit/lib/lock.json: it does not name one whole commit and a file')
    for name, want in lock['files'].items():
        f = LIB / name
        if not f.is_file():
            bad.append(f'kit/lib/{name}: missing')
        elif hashlib.sha256(f.read_bytes()).hexdigest() != want:
            bad.append(f'kit/lib/{name}: edited by hand. Change it in {lock["repo"]} and take it again')
    bad += [f'kit/lib/{p.name}: not in the lock' for p in sorted(LIB.iterdir()) if p.name not in {*lock['files'], 'lock.json'}]
    ours, theirs = ({p.name: p.read_bytes() for p in d.glob("*") if p.is_file()} for d in (OWN, FROM))
    for name in sorted({*ours, *theirs}):
        if ours.get(name) != theirs.get(name):
            bad.append(f'kit/parts/{name}: not a plain copy of docs/plans/learn-1/lib/{name}')
    return bad


def bundle():
    """An expression: all that the modules export, in one object. Each module comes after the ones that it imports."""
    files = {p.stem: p for d in (LIB, OWN) for p in sorted(d.glob('*.js'))}
    twice = {p.name for p in LIB.glob('*.js')} & {p.name for p in OWN.glob('*.js')}
    assert not twice, f'kit/library.py: in kit/lib/ and in kit/parts/: {twice}. Delete the one of kit/parts/'
    done, out, names = [], [], {}

    def add(name):
        if name in done:
            return
        src = files[name].read_text(encoding='utf-8')
        for wanted, needs in IMPORT.findall(src):
            add(needs)
            lost = [w for w in re.split(r',\s*', wanted.strip()) if w and names.get(w) != needs]
            assert not lost, f'kit/library.py: {name}.js imports {lost}, which {needs}.js does not export (or it renames them: not read here)'
        done.append(name)
        given = [n for _, n in EXPORT.findall(src)]
        for n in given:
            assert n not in names, f'kit/library.py: {name}.js and {names[n]}.js both export {n}'
            names[n] = name
        src = IMPORT.sub(lambda m: f"const {{ {m.group(1)} }} = M['{m.group(2)}'];" if m.group(1) else '', src)
        src = EXPORT.sub(r'\1 \2', src)
        left = re.search(r'^\s*(import|export)\b.*', src, re.M)
        assert not left, f'kit/library.py: {files[name].name}: a form of import or export that is not read here: {left.group(0)}'
        assert '</script' not in src, f'{files[name].name}: it would end the script of the page'
        out.append(f"M['{name}'] = (() => {{\n{src.strip()}\nreturn {{ {', '.join(given)} }};\n}})();")

    for name in files:
        add(name)
    return "(() => { 'use strict'; const M = {};\n" + '\n'.join(out) + '\nreturn Object.assign({}, ...Object.values(M)); })()'


if __name__ == '__main__':
    found = check()
    print('\n'.join(found) or 'kit/lib and kit/parts: each file is a plain copy')
    sys.exit(1 if found else 0)
