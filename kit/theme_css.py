#!/usr/bin/env python3
"""The stylesheet the site uses: design/theme.css with design/tokens.css at its line `/* @tokens */`.

design/tokens.css is generated from design/tokens.json and committed, so the build needs no Node:
    node tools/tokens.mjs design/tokens.json design/tokens.css --write
kit/shell.css is the joined file. build.py writes it; `python3 kit/theme_css.py` writes it alone.
rot_check.py holds the committed file to the join."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MARK = '/* @tokens */\n'


def joined():
    theme = (ROOT / 'design' / 'theme.css').read_text(encoding='utf-8')
    assert theme.count(MARK) == 1, f'design/theme.css must hold the line {MARK.strip()} once'
    return theme.replace(MARK, (ROOT / 'design' / 'tokens.css').read_text(encoding='utf-8'))


def write():
    css = joined()
    (ROOT / 'kit' / 'shell.css').write_bytes(css.encode('utf-8'))
    return css


if __name__ == '__main__':
    write()
