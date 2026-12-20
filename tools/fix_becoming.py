import os,re,glob,html
os.chdir('/home/claude/lateral-frequency')
NEWT='Meet Me In The Air'
# ---- tracks: old file -> (new num, new slug, name)
old=sorted(glob.glob('becoming-*.html'))
tracks=[]
for f in old:
    m=re.match(r'becoming-(\d+)-(.+)\.html',f); tracks.append((int(m.group(1)),m.group(2),f))
keep=[t for t in tracks if t[0]!=5]
newlist=[]  # (newnum,newslug,oldfile,oldnum,oldslug)
for i,(n,slug,f) in enumerate(keep,1):
    ns='meet-me-in-the-air' if slug=='be-still' else slug
    newlist.append((i,ns,f,n,slug))
def fn(num,slug): return f'becoming-{num:02d}-{slug}.html'
urlmap={}  # old filename -> new filename
for (i,ns,f,n,slug) in newlist: urlmap[f]=fn(i,ns)
# read all page contents first
content={f:open(f).read() for (_,_,f,_,_) in newlist}
def name_of(t):
    return re.search(r'<h1[^>]*>(.*?)</h1>',t).group(1)
names={f:(NEWT if name_of(content[f])=='Be Still' else name_of(content[f])) for f in content}
order=[(i,ns,f) for (i,ns,f,_,_) in newlist]
for idx,(i,ns,f) in enumerate(order):
    t=content[f]
    newf=urlmap[f]
    # global old->new link replacements (all becoming links)
    for o,nw in urlmap.items(): t=t.replace(o,nw)
    t=t.replace('becoming-05-giving.html','art-of-becoming.html') if False else t
    t=t.replace('Track %d<'%int(re.match(r'becoming-(\d+)',f).group(1)),'Track %d<'%i)
    t=re.sub(r'"position": \d+','"position": %d'%i,t,1)
    if names[f]==NEWT:
        t=t.replace('Be Still',NEWT)
    # prev/next
    prev=('art-of-becoming.html','The Art of Becoming') if idx==0 else (urlmap[order[idx-1][2]],names[order[idx-1][2]])
    nxt=('art-of-becoming.html','The Art of Becoming') if idx==len(order)-1 else (urlmap[order[idx+1][2]],names[order[idx+1][2]])
    pn='<div class="pn"><a href="%s">← %s</a><a href="%s">%s →</a></div>'%(prev[0],prev[1],nxt[0],nxt[1])
    t=re.sub(r'<div class="pn">.*?</div>',lambda m:pn,t,1)
    # nav: add Poems
    t=t.replace('<a href="about.html">About</a></div></nav>','<a href="poems.html">Poems</a><a href="about.html">About</a></div></nav>')
    open(newf+'.tmp','w').write(t)
# write: remove old files then rename tmp
for (_,_,f) in order: pass
for f in glob.glob('becoming-*.html'): os.remove(f)
for f in glob.glob('becoming-*.html.tmp'): os.rename(f,f[:-4])
# ---- album page
a=open('art-of-becoming.html').read()
# JSON-LD track list
tl=[]
for i,(num,ns,f) in enumerate(order,1):
    tl.append('{"@type": "MusicRecording", "name": "%s", "url": "https://lateralfrequency.com/%s", "position": %d}'%(names[f],urlmap[f],i))
a=re.sub(r'"track": \[.*?\]\}</script>',lambda m:'"track": ['+', '.join(tl)+']}</script>',a,1,flags=re.S)
a=a.replace('"numTracks": 13','"numTracks": 12')
a=a.replace('thirteen songs','twelve songs').replace('Thirteen songs','Twelve songs').replace('Album · 13 songs','Album · 12 songs')
a=a.replace('children, giving, pain,','children, pain,')
# list
sub={'Going Home':'The Coming of the Ship','Crown Me, Love':'On Love','Sky Between Us':'On Marriage','Little Arrow':'On Children','Broken Shell':'On Pain','Joy and Sorrow':'On Joy and Sorrow','Crime and Punishment':'On Crime and Punishment','Freedom':'On Freedom','Time':'On Time',NEWT:'On Prayer','Death':'On Death','Farewell':'The Farewell'}
li=''.join('<li><a href="%s">%s</a> <span style="color:#a39c8c;font-size:16px">· %s</span></li>'%(urlmap[f],names[f],sub[names[f]]) for (_,_,f) in order)
a=re.sub(r'<ol>.*?</ol>',lambda m:'<ol>'+li+'</ol>',a,1,flags=re.S)
a=a.replace('<a href="about.html">About</a></div></nav>','<a href="poems.html">Poems</a><a href="about.html">About</a></div></nav>')
open('art-of-becoming.html','w').write(a)
# ---- sitemap
s=open('sitemap.xml').read()
s=s.replace('<url><loc>https://lateralfrequency.com/becoming-05-giving.html</loc></url>','')
for o,nw in urlmap.items(): s=s.replace(o,nw)
if 'poems.html' not in s:
    s=s.replace('</urlset>','<url><loc>https://lateralfrequency.com/poems.html</loc></url><url><loc>https://lateralfrequency.com/poem-01-dont.html</loc></url></urlset>')
open('sitemap.xml','w').write(s)
print(urlmap); print(names)
