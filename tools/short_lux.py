import cv2,numpy as np,subprocess,sys,os,json
from PIL import Image,ImageDraw,ImageFont
G='/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-'
F=lambda s,b=True:ImageFont.truetype(G+('Bold' if b else 'Regular')+'.ttf',s)
key,mp3,A,B,top1,top2,tag,outname=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5],sys.argv[6],sys.argv[7],sys.argv[8]
W,H,FPS=720,1280,30
GOLD=(236,200,115,255);CREAM=(246,240,226,255)
art=cv2.imread('lux_art.jpg')
bg=cv2.resize(art,(H,H),interpolation=cv2.INTER_CUBIC)[:,(H-W)//2:(H+W)//2]
bg=(cv2.GaussianBlur(bg,(0,0),18)*0.5).astype(np.uint8)
def layer(items):
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    for y,t,f,col in items:
        d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=col,stroke_width=3,stroke_fill=(0,0,0,235))
    a=np.array(im);return a[:,:,2::-1].copy(),a[:,:,3].copy()
top=layer([(46,top1,F(68),CREAM),(138,top2,F(50,False),GOLD)])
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
    items=[];y=968
    for l in wrapc(la,F(54),660): items.append((y,l,F(54),CREAM));y+=64
    y+=10
    for l in wrapc(en,F(34,False),660): items.append((y,l,F(34,False),GOLD));y+=44
    cache.append(layer(items))
end=layer([(1210,tag,F(30,False),GOLD)])
def put(f,lay,op=1.0):
    rgb,al=lay
    m=(al.astype(np.uint16)*int(op*256))>>8
    ys=np.flatnonzero(m.any(1))
    if not len(ys): return
    r=slice(ys[0],ys[-1]+1); a=m[r][:,:,None]
    f[r]=((f[r].astype(np.uint16)*(255-a)+rgb[r].astype(np.uint16)*a)//255).astype(np.uint8)
def frame(i):
    t=A+i/FPS; p=(t-A)/(B-A)
    z=(W/art.shape[1])*(1.0+0.07*p)
    cx,cy=art.shape[1]/2,art.shape[0]*0.42
    M=np.float32([[z,0,W/2-z*cx],[0,z,W/2-z*cy]])
    sq=cv2.warpAffine(art,M,(W,W),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    # slow pulse of light with the music
    sq=cv2.convertScaleAbs(sq,alpha=1.0+0.06*np.sin(p*30),beta=0)
    f=bg.copy(); f[278:278+W]=sq
    put(f,top)
    k=[j for j,l in enumerate(LINES) if t>=l[0]-0.15]
    if k: put(f,cache[k[-1]],min(1,(t-LINES[k[-1]][0]+0.15)/0.2))
    if t>=A+(B-A)-4: put(f,end,min(1,(t-(B-4))/0.6))
    return f
n=int((B-A)*FPS)
if len(sys.argv)>9 and sys.argv[9]=='stills':
    ts=[A+0.2,A+6,A+14,B-1]
    cv2.imwrite(f'stills_{key}.jpg',np.hstack([cv2.resize(frame(int((t-A)*FPS)),(360,640)) for t in ts]));sys.exit()
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-ss',str(A),'-t',str(n/FPS),'-i',mp3,
  '-map','0:v','-map','1:a','-af','afade=t=in:d=0.15,afade=t=out:st=%.2f:d=1.2'%(n/FPS-1.2),'-c:v','libx264','-preset','medium','-b:v','850k','-maxrate','1300k','-bufsize','2600k',
  '-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','out.tmp.mp4'],stdin=subprocess.PIPE)
for i in range(n): p.stdin.write(frame(i).tobytes())
p.stdin.close(); assert p.wait()==0
os.replace('out.tmp.mp4',outname)
print('done',outname)
