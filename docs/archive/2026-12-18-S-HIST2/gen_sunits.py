import re, pathlib, tomllib, sys
R = pathlib.Path('/home/claude/learning')
for cid in ('egypt', 'persia', 'norse', 'celts'):
    syl = (R / 'docs' / f'{cid}-syllabus.md').read_text(encoding='utf-8')
    sec4 = re.search(r'(?ms)^## 4 · .*?(?=^## 5 )', syl).group(0)
    units, section = [], None
    for ln in sec4.splitlines():
        m = re.match(r'### (.+)$', ln)
        if m: section = m.group(1).strip(); continue
        if not ln.startswith('|') or ln.startswith('|---') or ln.startswith('| Unit |'): continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if cells[0]:
            n, name = cells[0].split(' · ', 1)
            units.append([n, name, section, []])
        units[-1][3].append(cells[1])
    p = R / 'courses' / cid / 'course.toml'
    t = p.read_text(encoding='utf-8')
    codes = [u['code'] for u in tomllib.loads(t)['pack']['courses'][0]['units']]
    assert [c for u in units for c in u[3]] == codes, cid
    q = lambda s: "'" + s + "'" if "'" not in s else '"' + s.replace('"', '\\"') + '"'
    block = (f'# S-HIST2 (18 Dec 2026): the syllabus units, from docs/{cid}-syllabus.md section 4, word for word: number, name, the\n'
             f'# section they stand under there (Core, Deep dives) and their modules; each deep dive is one unit. kit/pack.py reads\n'
             f'# them (its docstring: [[pack.courses.syllabus_units]]); with them Academy groups this course\'s modules by unit, in the\n'
             f'# form Greece and Rome have. The module codes, the files and the briefs do not change.\n')
    for n, name, sec, mods in units:
        block += f'[[pack.courses.syllabus_units]]\nn = {q(n)}\nname = {q(name)}\nsection = {q(sec)}\nmodules = [{", ".join(q(m) for m in mods)}]\n'
    assert t.count('\n[[pack.courses.units]]\n') == len(codes)
    i = t.index('\n[[pack.courses.units]]\n') + 1
    assert 'syllabus_units' not in t
    p.write_text(t[:i] + block + t[i:], encoding='utf-8')
    d = tomllib.loads(p.read_text(encoding='utf-8'))['pack']['courses'][0]
    assert [u['code'] for u in d['units']] == codes and len(d['syllabus_units']) == len(units)
    print(cid, len(units), 'units', len(codes), 'modules')
    for n, name, sec, mods in units:
        print(f'  {n} | {name} | {mods[0]} to {mods[-1]} | {len(mods)}')
