"""The privacy page, privacy.html, and the mark that reserves the text and data mining rights (row PV-9, 27 Dec 2026).

The words are Pedro's (approved on 27 December 2026): no word changes here without a new yes from Pedro, and then DATE changes too.
build.py calls page() and puts MARK in the head of the shell and as the first line of every fetched file; site_check.py
(check_privacy) holds the built site to what the page says: it asks no other server for anything and it has no form.

The page is a whole document, not a panel of the shell: it opens at its own address, with no script. It is built only for an
edition that GitHub serves (`deploy_remote`), because it says so."""
import html, re

FILE = 'privacy.html'
MARK = '<meta name="tdm-reservation" content="1">'
TITLE = 'Privacy'
DATE = 'Last updated 27 December 2026'
WORDS = (
    ('What I collect', 'Nothing. There is no account, and no ads, analytics or tracking. I will never gather your data. I will never use this '
                       'site, or anything that you do on it, to train AI or large language models. This holds for everything that I publish.'),
    ('What the host sees', "The site is on GitHub. Like any host, GitHub gets the address of your connection when you open a page. I don't get it."),
    ('Changes', 'That promise does not change. If another part of this page changes, the new text comes to this address with a new date.'),
    ('Copyright', 'All rights reserved. You may not use my work, or any part of it, to train, test or improve AI or machine learning models, '
                  'and you may not mine it for text and data. This reserves my rights under Article 4(3) of Directive (EU) 2019/790. Parts that '
                  'come with their own licence keep it.'),
)


def has(edition):
    """Is the page part of this edition? edition: a value of courses.EDITIONS."""
    return edition.get('deploy_remote', '').startswith('https://github.com/')


def page(site_name, css, fonts_href, theme_script):
    """The whole document. css: the theme, without its comments; theme_script: the shell's own line that puts the stored theme on the page."""
    esc = lambda s: html.escape(s, quote=False)
    name = esc(site_name)
    css = re.sub(r'\n\s*\n+', '\n', re.sub(r'/\*.*?\*/', '', css, flags=re.S)).strip()
    text = '\n'.join(f'      <h2>{esc(h)}</h2>\n      <p>{esc(p)}</p>' for h, p in WORDS)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{TITLE}</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{MARK}
<link rel="stylesheet" href="{fonts_href}">
<style>{css}</style>
{theme_script}
</head>
<body class="solo">
<header class="top">
  <div class="top-in">
    <a class="ib" href="index.html" aria-label="{name} home"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 11l9-7 9 7"/><path d="M5 10v10h5v-6h4v6h5V10"/></svg></a>
    <div class="cur"><span class="cur-u">{name.upper()}</span><span class="cur-t">{TITLE}</span></div>
  </div>
</header>
<main>
  <section class="panel">
    <header class="hero">
      <nav class="crumbs" aria-label="You are here"><a href="index.html">{name}</a><span class="sep" aria-hidden="true">›</span><span aria-current="page">{TITLE}</span></nav>
      <h1>{TITLE}</h1>
      <p class="lede">{DATE}</p>
    </header>
    <div class="report">
{text}
    </div>
  </section>
</main>
</body>
</html>
'''
