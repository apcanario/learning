"""The length limit of the History courses Egypt, Persia, Norse and Celts (row S-HIST1, 17 Dec 2026;
docs/syllabus-review-HIST-1.md decision D1; kit/AGENT-SPEC.md, "Length limit of the four History courses").

  python3 kit/length_check.py <unit.md> [more files]      one line per file; exit 1 if any file is over the limit
  python3 kit/length_check.py --course egypt              every filed module of that course
  python3 kit/length_check.py --limit 5000 <unit.md>      another limit (for a test)

THE RULE. A module has at most 5,000 reading words. Reading words are every word from the first `## ` heading to the
line `## Self-test`: prose, lists, dispute boxes, tables, headings, citations and grade tags. Not counted: the front
matter, the title, fenced blocks (```viz and ```tree: the build draws them), `## Self-test` and everything after it
(Carry forward, Sources, the unsure list), and whatever stands on the course's reference page
(courses/<id>/notes/reference.md) or in a records file (courses/<id>/notes/records-<code>.md).

Over the limit is a FAIL (exit 1): the writer cuts before hand-in, the chat runs this after the writer and again after
the applier, and a module that is still over is not filed. The limit holds for these four courses only; Greece, Rome
and every other course keep the length rule of docs/method.md §4 and kit/check.py, which this script does not touch.

Notes, which never fail a file, name the forms of the rule that keep a module short: a dispute box over 90 words, a
grade tag over 4 words, a table over 600 words (a reference table: it belongs on the reference page), a front-matter
`intro` over 80 words. Standard library only; reads files, writes nothing.
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT = 5000
COURSES = {'egypt': 'EG', 'persia': 'PE', 'norse': 'NS', 'celts': 'CE'}   # the four courses the limit holds for
GRADE = r'(?:attested|later tradition|consensus|contested|scientific|announced|conjecture|unsourced)'
TAG = re.compile(r'\*?[\[(]' + GRADE + r'[^\]\)]{0,200}[\])]\*?')


def wc(s):
    return len(s.split())


def measure(text):
    """(reading words, notes, parts) of one module's Markdown."""
    lines = text.split('\n')
    notes = []
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if m:
        intro = re.search(r'^intro:\s*(.*)$', m.group(1), re.M)
        if intro and wc(intro.group(1)) > 80:
            notes.append(f'front-matter intro is {wc(intro.group(1))} words (80 at most; known gaps go to the unsure list or the records file)')
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith('## '))
    except StopIteration:
        return 0, ['no `## ` section found'], {}
    end = next((i for i, l in enumerate(lines) if re.match(r'## Self-test\s*$', l)), None)
    if end is None:
        notes.append('no `## Self-test` heading: counted to the end of the file')
        end = len(lines)
    n = prose = tables = disputes = 0
    fenced = False
    table = 0
    for i in range(start, end):
        l = lines[i]
        if l.lstrip().startswith('```'):
            fenced = not fenced
            continue
        if fenced:
            continue
        w = wc(l)
        n += w
        if l.startswith('|'):
            tables += w
            table += w
            continue
        if table > 600:
            notes.append(f'a table of {table} words ends at line {i} (over 600: a reference table belongs on the reference page)')
        table = 0
        if l.startswith('**Where sources disagree.**'):
            disputes += w
            if w > 90:
                notes.append(f'line {i + 1}: dispute box of {w} words (90 at most)')
        else:
            prose += w
        long_tags = [t for t in TAG.findall(l) if wc(t) > 4]
        if long_tags:
            notes.append(f'line {i + 1}: {len(long_tags)} grade tag{"s" if len(long_tags) > 1 else ""} over 4 words')
    if table > 600:
        notes.append(f'a table of {table} words ends before the Self-test (over 600: a reference table belongs on the reference page)')
    return n, notes, dict(prose=prose, tables=tables, disputes=disputes)


def main(argv):
    limit = LIMIT
    if '--limit' in argv:
        i = argv.index('--limit')
        limit = int(argv[i + 1])
        argv = argv[:i] + argv[i + 2:]
    files = []
    if '--course' in argv:
        i = argv.index('--course')
        cid = argv[i + 1]
        if cid not in COURSES:
            raise SystemExit(f'{cid}: the limit holds for {", ".join(COURSES)} only')
        pre = COURSES[cid]
        files = sorted((ROOT / 'courses' / cid).glob('*.md'), key=lambda p: p.name)
        files = [p for p in files if re.match(r'(?:DD-)?' + pre + r'\d+-', p.name)]
        argv = argv[:i] + argv[i + 2:]
    files += [pathlib.Path(a) for a in argv]
    if not files:
        raise SystemExit(__doc__)
    quiet = False
    fail = False
    for p in files:
        n, notes, parts = measure(p.read_text(encoding='utf-8'))
        over = n > limit
        fail |= over
        tail = f' (over by {n - limit:,})' if over else ''
        print(f'{"FAIL" if over else "OK"} {p.name}: {n:,} reading words, limit {limit:,}{tail}; '
              f'prose {parts.get("prose", 0):,}, dispute boxes {parts.get("disputes", 0):,}, tables {parts.get("tables", 0):,}')
        if not quiet:
            for x in notes[:12]:
                print('  note', x)
            if len(notes) > 12:
                print(f'  note {len(notes) - 12} more of the same kinds')
    return 1 if fail else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
