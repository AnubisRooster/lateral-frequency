import re,html,os
os.chdir('/home/claude/lateral-frequency')
D={
'nolo':"Nolo Evanescere: 14 songs by Lateral Frequency with lyrics and English translation. A Latin album about identity and purpose, and what refuses to vanish.",
'iliad':"Iliad: 27 songs by Lateral Frequency setting Homer's Iliad to music, book by book. Full lyrics and listening links.",
'messias':"Messias Ex Machina: a 24-track Latin song cycle by Lateral Frequency in trip hop and progressive metal, inspired by Handel's Messiah. Lyrics with English translation.",
'synthetic':"Synthetic Revelation: 14 songs by Lateral Frequency inspired by Philip K. Dick, on reality as a flimsy construct and how it teaches us to know God. Full lyrics.",
'nothing':"Nothing: 12 songs by Lateral Frequency drawn from Stoic philosophy and Latin texts, put into English. Full lyrics and listening links.",
'electric':"Electric Dreams: 14 songs by Lateral Frequency set to the novels of Philip K. Dick. Full lyrics and listening links.",
'cost':"Cost of Living: 12 songs by Lateral Frequency on travel and the struggles every nation shares, with some Scottish Gaelic. Full lyrics and translations.",
'transformations':"Transformations: 18 reworked songs by Lateral Frequency, moving from life to death, strife to peace, struggle to acceptance. Lyrics and listening links.",
'broken':"Lateral Brokenness: 13 songs by Lateral Frequency about carrying pain and overcoming it through honest work on yourself. Full lyrics and listening links.",
'festina':"Festina Lente: 14 songs by Lateral Frequency following a life from birth to facing death. Make haste slowly. Lyrics and English translations.",
'missa':"Missa Solemnis: 12 tracks by Lateral Frequency setting the Latin mass with choirs, duets and progressive metal. Lyrics with English translation.",
'requiem':"Requiem: 14 songs by Lateral Frequency inspired by Mozart's Requiem, on rest, judgment and the mercy of God. Full lyrics and listening links.",
'echoes':"Echoes: Arcane Symphony: 20 songs by Lateral Frequency on Carl Jung's shadow work, the psyche and spiritual growth. Full lyrics and listening links.",
}
REL={'nolo':['festina','broken','requiem'],'iliad':['nothing','messias','echoes'],'messias':['missa','requiem','nolo'],
'synthetic':['electric','echoes','nothing'],'nothing':['iliad','cost','broken'],'electric':['synthetic','echoes','nothing'],
'cost':['nothing','festina','broken'],'transformations':['requiem','nolo','echoes'],'broken':['echoes','requiem','nolo'],
'festina':['nolo','requiem','cost'],'missa':['messias','requiem','transformations'],'requiem':['missa','messias','festina'],'echoes':['broken','electric','synthetic']}
NAME={'nolo':'Nolo Evanescere','iliad':'Iliad','messias':'Messias Ex Machina','synthetic':'Synthetic Revelation','nothing':'Nothing','electric':'Electric Dreams','cost':'Cost of Living','transformations':'Transformations','broken':'Lateral Brokenness','festina':'Festina Lente','missa':'Missa Solemnis','requiem':'Requiem','echoes':'Echoes: Arcane Symphony','art-of-becoming':'The Art of Becoming'}
for a,d in D.items():
    t=open(a+'.html').read()
    e=html.escape(d,quote=True)
    t=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m.group(1)+e,t,1)
    t=re.sub(r'(<meta property="og:description" content=")[^"]*',lambda m:m.group(1)+e,t,1)
    if 'class="rel"' not in t:
        links=''.join('<a href="%s.html">%s</a>'%(r,html.escape(NAME[r])) for r in REL[a])
        blk='<p class="rel band" style="text-align:center;margin:28px 0 8px">If you like this album, try: '+links.replace('</a><a','</a> · <a')+'</p>'
        t=t.replace('<footer>',blk+'<footer>',1)
    open(a+'.html','w').write(t)
print('ok')
