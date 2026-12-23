import cv2,numpy as np,subprocess,sys,os,json,math
from PIL import Image,ImageDraw,ImageFont
G='/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-'
F=lambda s,b=True:ImageFont.truetype(G+('Bold' if b else 'Regular')+'.ttf',s)
# usage: short_lux2.py KEY AUDIO A B TOP1 TOP2 TAG OUT SONGTITLE SONGENG THEME [stills]
key,mp3,A,B,top1,top2,tag,outname,stitle,seng,theme=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7],sys.argv[8],sys.argv[9],sys.argv[10],sys.argv[11]
W,H,FPS=720,1280,30
SPL=2.2  # splash length in seconds
GOLD=(236,200,115,255);CREAM=(246,240,226,255)
PAL={'rose':((120,40,80),(20,10,30),(255,190,170)),   # BGR-free: RGB tuples (deep rose / aubergine / blush)
     'indigo':((40,60,160),(6,8,28),(190,205,255)),
     'teal':((20,110,120),(4,20,28),(170,240,235)),'amber':((140,80,20),(28,14,6),(255,215,150)),
     'sun':((150,120,30),(26,20,6),(255,235,160)),'violet':((90,40,140),(16,8,30),(215,185,255))}[theme]
rng=np.random.RandomState(7)
def rgb2bgr(c):return (c[2],c[1],c[0])
# ---- static background: radial glow + vignette + soft rays ----
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
cy0,cx0=H*0.40,W/2
r=np.sqrt(((xx-cx0)/W)**2+((yy-cy0)/H)**2)
glow=np.clip(1-r*1.3,0,1)**1.6
base=np.zeros((H,W,3),np.float32)
c1=np.array(rgb2bgr(PAL[0]),np.float32);c2=np.array(rgb2bgr(PAL[1]),np.float32)
for ch in range(3): base[:,:,ch]=c2[ch]+(c1[ch]-c2[ch])*glow
# faint cathedral arch lines
arch=np.zeros((H,W),np.uint8)
for k,(rad,th) in enumerate([(330,2),(290,1),(250,1)]):
    cv2.ellipse(arch,(W//2,int(H*0.40)+40),(rad,int(rad*1.45)),0,180,360,255,th,cv2.LINE_AA)
    cv2.line(arch,(W//2-rad,int(H*0.40)+40),(W//2-rad,H-120),255,th,cv2.LINE_AA)
    cv2.line(arch,(W//2+rad,int(H*0.40)+40),(W//2+rad,H-120),255,th,cv2.LINE_AA)
arch=cv2.GaussianBlur(arch,(0,0),1.2).astype(np.float32)/255*0.13
gold_b=np.array(rgb2bgr(GOLD[:3]),np.float32)
base=base+arch[:,:,None]*gold_b
vig=np.clip(1.15-1.4*r**1.4*2.0,0.25,1)[:,:,None]
bg=np.clip(base*vig,0,255).astype(np.uint8)
# god rays (rotating, drawn at quarter size)
RW,RH=W//4,H//4
def rays(ang):
    im=np.zeros((RH,RW),np.float32);cx,cy=RW/2,RH*0.40
    n=18
    for i in range(n):
        a=ang+i*2*math.pi/n;L=RH
        p=np.array([[cx,cy],[cx+L*math.cos(a-0.045),cy+L*math.sin(a-0.045)],[cx+L*math.cos(a+0.045),cy+L*math.sin(a+0.045)]],np.int32)
        cv2.fillConvexPoly(im,p,0.5+0.5*(i%2),cv2.LINE_AA)
    im=cv2.GaussianBlur(im,(0,0),2.0)
    return cv2.resize(im,(W,H),interpolation=cv2.INTER_LINEAR)
fade_r=np.clip(1-r*1.9,0,1)**1.5
ray_col=np.array(rgb2bgr(PAL[2]),np.float32)
# sparkles
NS=70
sp=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(0.3,1.0),rng.uniform(0,6.28),rng.uniform(6,14)) for _ in range(NS)]
# ---- art with gold frame ----
art=cv2.imread('lux_art.jpg')
AX,AY,AS=40,300,640   # framed art box
def frame_layer():
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rectangle([AX-10,AY-10,AX+AS+10,AY+AS+10],outline=GOLD,width=3)
    d.rectangle([AX-20,AY-20,AX+AS+20,AY+AS+20],outline=(236,200,115,120),width=1)
    for (x,y) in [(AX-10,AY-10),(AX+AS+10,AY-10),(AX-10,AY+AS+10),(AX+AS+10,AY+AS+10)]:
        d.ellipse([x-9,y-9,x+9,y+9],fill=(24,16,20,255),outline=GOLD,width=3)
    a=np.array(im);return a[:,:,2::-1].copy(),a[:,:,3].copy()
def layer(items,stroke=3):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    for y,t,f,col in items:
        d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col,stroke_width=stroke,stroke_fill=(0,0,0,235))
    a=np.array(im);return a[:,:,2::-1].copy(),a[:,:,3].copy()
def orn(y,w=300):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.line([(W/2-w,y),(W/2-24,y)],fill=GOLD,width=2);d.line([(W/2+24,y),(W/2+w,y)],fill=GOLD,width=2)
    d.polygon([(W/2,y-12),(W/2+12,y),(W/2,y+12),(W/2-12,y)],fill=GOLD)
    a=np.array(im);return a[:,:,2::-1].copy(),a[:,:,3].copy()
frame_l=frame_layer()
top=layer([(46,top1,F(68),CREAM),(138,top2,F(50,False),GOLD)])
# splash layers
fs=84
while ImageDraw.Draw(Image.new('RGBA',(10,10))).textlength(stitle,font=F(fs))>620: fs-=4
splash=layer([(430,'LUX IN TENEBRIS',F(32,False),GOLD),(500,stitle,F(fs),CREAM),(500+fs+30,seng,F(44,False),GOLD),(840,'sung in Latin',F(34,False),CREAM)])
orn1=orn(480);orn2=orn(500+fs+120)
T=[t for t in json.load(open(f'timing_{key}.json')) if t[0]>=A-0.5 and t[0]<B-1]
LINES=[(t[0],t[4],t[5]) for t in T]
def wrapc(t,f,mw):
    d=ImageDraw.Draw(Image.new('RGBA',(10,10)));o=['']
    for w in t.split():
        c=(o[-1]+' '+w).strip()
        if d.textlength(c,font=f)<=mw or not o[-1]:o[-1]=c
        else:o.append(w)
    return o
cache=[]
for _,la,en in LINES:
    items=[];y=1000
    for l in wrapc(la,F(54),640): items.append((y,l,F(54),CREAM));y+=64
    y+=10
    for l in wrapc(en,F(34,False),640): items.append((y,l,F(34,False),GOLD));y+=44
    cache.append(layer(items))
end=layer([(1215,tag,F(30,False),GOLD)])
def put(f,lay,op=1.0):
    rgb,al=lay
    m=(al.astype(np.uint16)*int(op*256))>>8
    ys=np.flatnonzero(m.any(1))
    if not len(ys): return
    r_=slice(ys[0],ys[-1]+1); a=m[r_][:,:,None]
    f[r_]=((f[r_].astype(np.uint16)*(255-a)+rgb[r_].astype(np.uint16)*a)//255).astype(np.uint8)
def frame(i):
    t=A+i/FPS;s=i/FPS;p=(t-A)/(B-A)
    f=bg.copy()
    # rays
    ry=rays(s*0.12)
    add=(ry*fade_r*1.0)[:,:,None]*ray_col
    f=np.clip(f.astype(np.float32)+add*(0.9+0.1*math.sin(s*2.1)),0,255).astype(np.uint8)
    # sparkles
    for (x,y,b,ph,sz) in sp:
        yy_=(y-s*18*b)%H
        a=0.5+0.5*math.sin(s*1.6*b+ph)
        c=tuple(int(v*a*b) for v in rgb2bgr(PAL[2]))
        cv2.circle(f,(int(x),int(yy_)),max(1,int(sz/8)),c,-1,cv2.LINE_AA)
    # art
    z=(AS/art.shape[1])*(1.0+0.07*p)
    cx,cy=art.shape[1]/2,art.shape[0]*0.42
    M=np.float32([[z,0,AS/2-z*cx],[0,z,AS/2-z*cy]])
    sq=cv2.warpAffine(art,M,(AS,AS),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    sq=cv2.convertScaleAbs(sq,alpha=1.0+0.06*math.sin(p*30),beta=0)
    f[AY:AY+AS,AX:AX+AS]=sq
    put(f,frame_l)
    if s>=SPL:
        put(f,top,min(1,(s-SPL)/0.4))
        k=[j for j,l in enumerate(LINES) if t>=l[0]-0.15]
        if k: put(f,cache[k[-1]],min(1,(t-LINES[k[-1]][0]+0.15)/0.2))
    if t>=B-4: put(f,end,min(1,(t-(B-4))/0.6))
    if s<SPL:
        # dark panel behind the splash text, then fade away
        k=1.0 if s<SPL-0.7 else max(0,(SPL-s)/0.7)
        ov=f.astype(np.uint16)
        shade=np.full_like(f,0)
        a=0.86*k
        f=cv2.addWeighted(f,1-a,shade,a,0)
        fi=min(1,s/0.45)*k
        put(f,splash,fi);put(f,orn1,fi);put(f,orn2,fi)
    return f
n=int((B-A)*FPS)
if len(sys.argv)>12 and sys.argv[12]=='stills':
    ts=[0.9,2.2,5,12]
    cv2.imwrite(f'stills2_{key}.jpg',np.hstack([cv2.resize(frame(int(t*FPS)),(360,640)) for t in ts]));sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(A),'-t',str(n/FPS),'-i',mp3,
  '-map','0:v','-map','1:a','-af','afade=t=in:d=0.15,afade=t=out:st=%.2f:d=1.2'%(n/FPS-1.2),'-c:v','libx264','-preset','veryfast','-b:v','1100k','-maxrate','1600k','-bufsize','3200k',
  '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','out2.tmp.mp4'],stdin=subprocess.PIPE)
for i in range(n): p.stdin.write(frame(i).tobytes())
p.stdin.close(); assert p.wait()==0
os.replace('out2.tmp.mp4',outname)
print('done',outname)
