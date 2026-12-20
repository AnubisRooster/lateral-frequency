"""Adds the Lux in Tenebris pages to a repo checkout: copies draft pages and images, adds the Albums menu entry on
every page, a home page card, and sitemap entries. Run lux_pages.py first. Usage: python3 publish_lux.py REPO_DIR"""
import pathlib, re, shutil, sys
repo = pathlib.Path(sys.argv[1]); draft = pathlib.Path('/home/claude/lux/site_draft')
assert (repo / 'index.html').exists() and (repo / 'CNAME').exists(), 'not a site checkout'
new = [p.name for p in draft.glob('*.html')]

for p in draft.glob('*.html'): shutil.copy(p, repo / p.name)
for p in (draft / 'img').glob('*.jpg'): shutil.copy(p, repo / 'img' / p.name)

# menu entry on every other page (top of the Albums panel, before The Art of Becoming)
ENTRY = '<a href="lux-in-tenebris.html">Lux in Tenebris</a>'
n = 0
for f in repo.glob('*.html'):
    if f.name in new: continue
    t = f.read_text()
    if ENTRY in t or '<div class="panel two">' not in t: continue
    t = t.replace('<div class="panel two">', '<div class="panel two">' + ENTRY, 1)
    f.write_text(t); n += 1
print('menu entry added on', n, 'pages')

# home page card
idx = (repo / 'index.html').read_text()
card = ('<a class="card" href="lux-in-tenebris.html"><img src="img/lux-in-tenebris-card.jpg" alt="Lux in Tenebris cover" width="480" height="480" loading="lazy">'
        '<strong>Lux in Tenebris</strong><span>Album · Latin · 2026</span></a>')
if 'lux-in-tenebris.html' not in idx.split('<div class="grid">', 1)[1]:
    idx = idx.replace('<div class="grid">', '<div class="grid">' + card, 1)
    (repo / 'index.html').write_text(idx)

# sitemap
sm = (repo / 'sitemap.xml').read_text()
add = ''.join(f'<url><loc>https://lateralfrequency.com/{n}</loc></url>' for n in sorted(new) if n not in sm)
(repo / 'sitemap.xml').write_text(sm.replace('</urlset>', add + '</urlset>'))
print('published', sorted(new))
