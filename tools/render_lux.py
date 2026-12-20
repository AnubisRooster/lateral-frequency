import json,subprocess,sys,numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
key,title,en_title,mp3,dur=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],float(sys.argv[5]); mode=sys.argv[6]
W,H,FPS=1920,1080,30
G='/usr/share/fonts/truetype/google-fonts/'
def cardo(s,b=False): return ImageFont.truetype(G+'ofl/cardo/Cardo-'+('Bold' if b else 'Regular')+'.ttf',s)
def lora(s): return ImageFont.truetype(G+'Lora-Italic-Variable.ttf',s)
cover=Image.open('lux_cover.jpg').convert('RGB')
_c=cv2.copyMakeBorder(np.array(cover),120,0,0,0,cv2.BORDER_REPLICATE)
mid=Image.fromarray(_c).crop((0,60,1024,636)).resize((W,H),Image.LANCZOS)
def bg(dim,blur):
    a=cv2.GaussianBlur(np.array(mid),(0,0),blur)
    return Image.fromarray(np.clip(a*dim,0,255).astype(np.uint8))
lyricbg=bg(.62,6); cardbg=bg(.45,24)
GOLD=(222,190,122);FG=(245,240,228);MUT=(196,189,172)
def wrap(d,t,f,mw):
    out=['']
    for w in t.split():
        c=(out[-1]+' '+w).strip()
        if d.textlength(c,font=f)<=mw or not out[-1]: out[-1]=c
        else: out.append(w)
    return out
def balanced(d,t,f,mw):
    a=wrap(d,t,f,mw);w=mw
    while len(a)>1 and len(wrap(d,t,f,w-20))==len(a): w-=20
    return wrap(d,t,f,w)
def center(d,y,t,f,fill):
    d.text((W/2+2,y+3),t,font=f,fill=(0,0,0),anchor='ma'); d.text((W/2,y),t,font=f,fill=fill,anchor='ma')
def lyric(k):
    la,en=k
    im=lyricbg.copy();d=ImageDraw.Draw(im);f=cardo(96);g=lora(48)
    a=balanced(d,la,f,1600);b=balanced(d,en,g,1500)
    y=(H-len(a)*122-50-len(b)*66)/2
    for t in a: center(d,y,t,f,FG); y+=122
    y+=50
    for t in b: center(d,y,t,g,GOLD); y+=66
    center(d,H-78,'Lateral Frequency  ·  Lux in Tenebris  ·  '+title,cardo(30),MUT)
    return np.array(im)
def card(lines,size=730):
    im=cardbg.copy();d=ImageDraw.Draw(im)
    top=48 if len(lines)>1 else 80
    im.paste(cover.resize((size,size),Image.LANCZOS),((W-size)//2,top))
    y=top+size+28
    for t,s,c,it in lines:
        center(d,y,t,lora(s) if it else cardo(s),c); y+=int(s*1.35)
    return np.array(im)
TITLE=card([(title,84,FG,False),(en_title,40,GOLD,True)],700)
END=card([('Lyrics',34,MUT,False),('lateralfrequency.com',44,FG,False),('youtube.com/@latfreq',34,GOLD,False)],700)
T=json.load(open(f'timing_{key}.json'))   # [s,e,conf,section,la,en]
P=[(s,e,la,en) for s,e,_,_,la,en in T]
LEAD=.15
ev=[]
for i,(s,e,la,en) in enumerate(P):
    nxt=P[i+1][0]-LEAD if i+1<len(P) else 1e9
    ev.append((s-LEAD,nxt if nxt-e<5 else e+1.5,(la,en)))
DUR=dur
segs=[];t=0.0
for s,e,l in ev:
    if s-t>2.5: segs.append((t,'title'))
    elif s>t and segs: pass
    segs.append((max(s,t),l));t=e
segs=[x for x in segs if x[0]<DUR-11.5]
if t<DUR-14: segs.append((t,'title'))
segs.append((DUR-11.5,'end'))
segs=sorted(segs,key=lambda x:x[0])
pics={}
def pic(k):
    if k not in pics: pics[k]=TITLE if k=='title' else END if k=='end' else lyric(k)
    return pics[k]
if mode=='preview':
    ks=['title',P[0][2:],max(P,key=lambda p:len(p[2]+p[3]))[2:],'end']
    for i,k in enumerate(ks):
        k=tuple(k) if isinstance(k,list) else k
        cv2.imwrite(f'p_{key}{i}.jpg',cv2.cvtColor(pic(k),cv2.COLOR_RGB2BGR))
    for s,k in segs: print(f'{s:6.1f} {k}')
    sys.exit()
out=f'Lateral Frequency - {title} - lyric video.mp4'
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-i',mp3,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart','-shortest','part_'+key+'.mp4'],stdin=subprocess.PIPE)
N=int(DUR*FPS);j=0
black=np.zeros((H,W,3),np.uint8)
for n in range(N):
    t=n/FPS
    while j+1<len(segs) and t>=segs[j+1][0]: j+=1
    start,k=segs[j];frame=pic(k)
    before=pic(segs[j-1][1]) if j else black
    fade=.8 if k in('title','end') else .2
    a=(t-start)/fade
    if a<1: frame=cv2.addWeighted(frame,a,before,1-a,0)
    if t>DUR-2: frame=cv2.addWeighted(frame,max(0,(DUR-t)/2),black,0,0)
    p.stdin.write(frame.tobytes())
p.stdin.close()
assert p.wait()==0
os.rename('part_'+key+'.mp4',out)
print('done',out)
