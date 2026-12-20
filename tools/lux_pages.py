"""Builds the Lux in Tenebris pages into site_draft/ (NOT the live repo).
Templates (head, nav, footer) are read from the current repo pages so the draft matches the live site.
Usage: python3 lux_pages.py [repo_dir]
"""
import html, json, os, re, sys, pathlib
LIVE=set(filter(None,os.environ.get('LIVE','').split(',')))  # song keys whose YouTube video is public
sys.path.insert(0, '/home/claude/lux')
from songs import SONGS
from PIL import Image

REPO = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/lateral-frequency')
OUT = pathlib.Path('/home/claude/lux/site_draft'); (OUT / 'img').mkdir(parents=True, exist_ok=True)
BASE = 'https://lateralfrequency.com/'
e = lambda s: html.escape(s, quote=True)

tpl = (REPO / 'becoming-01-going-home.html').read_text()
HEAD = tpl.split('<body>')[0]
FOOT = tpl[tpl.find('</article>') + len('</article>'):]
NAV = re.search(r'<nav class="bar".*?</nav>', tpl, re.S).group(0)
NAV = NAV.replace(' aria-current="page"', '').replace(' class=on', '')
NAV_ALBUM = NAV.replace('<div class="panel two">', '<div class="panel two"><a href="lux-in-tenebris.html" aria-current="page">Lux in Tenebris</a>', 1)
NAV_ALBUM = NAV_ALBUM.replace('<details name="menu">', '<details name="menu" class=on>', 1)
SOCIAL = tpl[tpl.find('<div style="text-align:center"><p class="band"'):tpl.find('<div class="pn">')]
SOCIAL = SOCIAL.replace('Coming soon. Follow Lateral Frequency to hear it first',
                        'Follow Lateral Frequency to hear it first')
FOOTER = tpl[tpl.find('<footer>'):]

ALBUM = 'Lux in Tenebris'
ALBUM_URL = BASE + 'lux-in-tenebris.html'
IMG = 'img/lux-in-tenebris.jpg'

def head(title, desc, url, jsonld):
    h = HEAD
    h = re.sub(r'<title>.*?</title>', f'<title>{e(title)}</title>', h)
    h = re.sub(r'<meta name="description" content=".*?">', f'<meta name="description" content="{e(desc)}">', h)
    h = re.sub(r'<link rel="canonical" href=".*?">', f'<link rel="canonical" href="{url}">', h)
    h = re.sub(r'<meta property="og:title" content=".*?">', f'<meta property="og:title" content="{e(title)}">', h)
    h = re.sub(r'<meta property="og:description" content=".*?">', f'<meta property="og:description" content="{e(desc)}">', h)
    h = re.sub(r'<meta property="og:url" content=".*?">', f'<meta property="og:url" content="{url}">', h)
    h = re.sub(r'<meta property="og:image" content=".*?">', f'<meta property="og:image" content="{BASE}{IMG}">', h)
    h = re.sub(r'<script type="application/ld\+json">.*?</script>',
               lambda m: '<script type="application/ld+json">' + json.dumps(jsonld) + '</script>', h, flags=re.S)
    return h

BAND = {"@type": "MusicGroup", "@id": BASE + "#band", "name": "Lateral Frequency", "url": BASE}
TAGMAP = {'Pre': 'Pre-Chorus', 'Final': 'Final Chorus'}

# track order follows the Gospel narrative; titles for the rest of Part 1 as planned
SONG_META = [
    dict(key='principio', slug='lux-01-in-principio', title='In Principio', eng='In the Beginning', dur='4:04', yt='xvALqZI3nbo',
         ref='John 1:1-5, 14, with the call of Matthew 3:2 and 4:16',
         bg=('Before the stars, before time, the Word was already there. The song opens the cycle with the prologue of John’s Gospel, '
             'the light that shines in the darkness and the Word made flesh. The chorus draws on the prophecy of Matthew 4, '
             '“the people in darkness have seen a great light.”')),
    dict(key='magnificat', title='Magnificat', eng='My Soul Magnifies', dur='3:42', yt='rH8iCx29SD4',
         ref='Luke 1:46-52',
         bg=('A young woman in Nazareth is told she will bear the Son of the Most High. After a moment of wonder, she says yes, '
             'and answers with a song. The words are Mary’s own canticle from Luke’s Gospel: the lowly lifted up, the mighty cast down.')),
    dict(key='vidimus', title='Vidimus Stellam', eng='We Have Seen His Star', dur='3:48', yt='45TfMk1n31g',
         ref='Matthew 2',
         bg=('Wise men followed a light across the desert to find a king. The song retells the journey of the Magi from Matthew’s Gospel: '
             'the question put to Herod, the star that went before them, the gifts of gold, frankincense and myrrh, and the road home by another way.')),
]
PART1 = ["In Principio", "Magnificat", "Vidimus Stellam", "In His Quae Patris Mei Sunt", "Quodcumque Dixerit Vobis", "Aqua Viva", "Beati",
         "Lux Mundi", "Pater Noster", "Considerate Lilia", "Domine Salva Nos", "Talitha Cumi", "Quis Est Meus Proximus", "Pater Peccavi",
         "Mortuus Erat et Revixit", "Fili David Miserere Mei"]
for i, m in enumerate(SONG_META, 1):
    m['n'] = i
    m['slug'] = f"lux-{i:02d}-" + re.sub(r'[^a-z0-9]+', '-', m['title'].lower()).strip('-')
slug_of = {m['title']: m['slug'] for m in SONG_META}

def song_page(m, prev, nxt):
    url = BASE + m['slug'] + '.html'
    title = f"{m['title']} lyrics and English translation — Lateral Frequency"
    desc = f"Latin lyrics and English translation of “{m['title']}” ({m['eng']}) from {ALBUM}, a sacred choral cycle in Latin by Lateral Frequency."
    ld = {"@context": "https://schema.org", "@type": "MusicRecording", "name": m['title'], "url": url, "position": m['n'],
          "inLanguage": "la", "byArtist": BAND,
          "inAlbum": {"@type": "MusicAlbum", "name": ALBUM, "url": ALBUM_URL, "byArtist": {"@id": BASE + "#band"}}}
    body = ''
    for tag, pairs in SONGS[m['key']]:
        la = '<br>'.join(e(a) for a, _ in pairs); en = '<br>'.join(e(b) for _, b in pairs)
        body += (f'<p class="tag">{e(TAGMAP.get(tag, tag))}</p><div class="s" style="text-align:left">'
                 f'<p lang="la">{la}</p><p class="en">{en}</p></div>')
    PREM={'principio':'December 25, 2026','magnificat':'December 17, 2026','vidimus':'January 6, 2027'}
    if m['key'] in LIVE:
        vid = (f'<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{m["yt"]}" title="{e(m["title"])} on YouTube" loading="lazy" '
               'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe></div>')
    else:
        vid = f'<p class="band" style="text-align:center">The video premieres on YouTube on {PREM[m["key"]]}.</p>'
    bg = ('<p class="tag">Background</p><p style="color:#a39c8c;font-style:italic;font-size:18px;line-height:1.65;margin:0 0 26px">'
          f'{e(m["bg"])}</p>')
    pn = '<div class="pn">' + f'<a href="{prev[0]}">← {e(prev[1])}</a>' + (f'<a href="{nxt[0]}">{e(nxt[1])} →</a>' if nxt else '<span></span>') + '</div>'
    return (head(title, desc, url, ld) + '<body><main>' + NAV_ALBUM +
            f'<p class="band" style="text-align:center"><a href="lux-in-tenebris.html">{ALBUM}</a></p>'
            f'<article><p class="n">Track {m["n"]}</p><h1 style="text-align:center">{e(m["title"])}</h1>'
            f'<p class="sub">{e(m["eng"])} · {e(m["ref"])} · {m["dur"]}</p>{vid}{bg}{body}</article>' + SOCIAL + pn + FOOTER)

def album_page():
    desc = ("Lux in Tenebris, a sacred choral cycle in Latin by Lateral Frequency on the life of Jesus, "
            "sung in Latin from the Vulgate with English translation.")
    ld = {"@context": "https://schema.org", "@type": "MusicAlbum", "name": ALBUM + ": Part 1", "url": ALBUM_URL, "byArtist": BAND,
          "image": BASE + IMG, "inLanguage": "la",
          "track": [{"@type": "MusicRecording", "name": m['title'], "url": BASE + m['slug'] + '.html', "position": m['n']} for m in SONG_META]}
    a = (REPO / 'art-of-becoming.html').read_text()
    btns = re.search(r'<p style="display:flex[^>]*>.*?</p>', a, re.S).group(0)
    lis = ''.join(f'<li><a href="{slug_of[t]}.html">{e(t)}</a></li>' if t in slug_of else f'<li>{e(t)}</li>' for t in PART1)
    intro = ('A sacred choral cycle in Latin on the life of Jesus, drawn from the Gospels in the Latin Vulgate and sung with English translation. '
             'Part 1 opens with the Word before time, then follows the Gospel story: Mary’s song, the Magi, the Sermon on the Mount, the Our Father, '
             'a storm stilled, a girl raised, a prodigal son and a man called back from the dead.')
    pn_tail = a[a.find('</ol>'):]
    return (head(f"{ALBUM}: Part 1 — Lateral Frequency", desc, ALBUM_URL, ld) + '<body><main>' + NAV_ALBUM +
            f'<header><img src="{IMG}" alt="{ALBUM} cover" width="700" height="700" style="width:min(100%,440px);height:auto;border-radius:6px;box-shadow:0 12px 40px #000">'
            f'<p class="band">Lateral Frequency</p><h1>{ALBUM}</h1><p class="band">Part 1 · {len(PART1)} songs</p><p class="band">In Latin, with English translation</p>'
            f'<p class="intro" style="max-width:34em;margin:22px auto 0;font-size:19px;line-height:1.7">{e(intro)}</p>'
            f'<p class="band" style="margin-top:20px">Follow Lateral Frequency to hear it first</p>{btns}</header><ol>{lis}</ol>'
            f'<p class="band" style="text-align:center;margin-top:18px">Lyrics and translations are added to this page as each song is released.</p>' + FOOTER)

pages = {}
for i, m in enumerate(SONG_META):
    prev = ('lux-in-tenebris.html', ALBUM) if i == 0 else (SONG_META[i - 1]['slug'] + '.html', SONG_META[i - 1]['title'])
    nxt = (SONG_META[i + 1]['slug'] + '.html', SONG_META[i + 1]['title']) if i + 1 < len(SONG_META) else None
    pages[m['slug'] + '.html'] = song_page(m, prev, nxt)
pages['lux-in-tenebris.html'] = album_page()
for f, t in pages.items():
    (OUT / f).write_text(t)

for src, dst, size in (('/home/claude/lux/lux_cover.jpg', 'img/lux-in-tenebris.jpg', 700), ('/home/claude/lux/lux_cover.jpg', 'img/lux-in-tenebris-card.jpg', 480)):
    Image.open(src).convert('RGB').resize((size, size), Image.LANCZOS).save(OUT / dst, 'JPEG', quality=84)
print('wrote', sorted(pages), 'to', OUT)
