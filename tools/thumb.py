import sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
t,e,out=sys.argv[1:4]
W,H=1280,720
G='/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-'
art=cv2.imread('lux_art.jpg')
bgi=cv2.resize(art,(1280,1280))[250:970,:]   # star near centre-left area
bgi=(bgi*0.85).astype(np.uint8)
im=Image.fromarray(cv2.cvtColor(bgi,cv2.COLOR_BGR2RGB));d=ImageDraw.Draw(im)
def fit(txt,size,bold):
    f=ImageFont.truetype(G+('Bold' if bold else 'Regular')+'.ttf',size)
    while d.textlength(txt,font=f)>1160: size-=4; f=ImageFont.truetype(G+('Bold' if bold else 'Regular')+'.ttf',size)
    return f
f1=fit(t.upper(),170,True); f2=fit(e,64,False); f3=ImageFont.truetype(G+'Regular.ttf',40)
def tx(y,s,f,c): d.text((W/2,y),s,font=f,fill=c,anchor='ma',stroke_width=5,stroke_fill=(0,0,0))
tx(70,t.upper(),f1,(246,240,226)); tx(300,e,f2,(236,200,115))
tx(610,'LATIN SACRED  ·  LYRICS + TRANSLATION',f3,(236,200,115))
im.save(out,quality=92)
