import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
rng=np.random.default_rng(7)
S=1024
y,x=np.mgrid[0:S,0:S].astype(np.float32)
cx,cy=S/2,S*0.40
r=np.hypot(x-cx,y-cy)+1e-3
ang=np.arctan2(y-cy,x-cx)
# radiant rays from a single point of light in darkness
rays=0.5+0.5*np.sin(ang*23+np.sin(ang*5)*2.0)
rays=rays**3
glow=np.exp(-r/ (S*0.16))*1.0+np.exp(-r/(S*0.45))*0.35
core=np.exp(-(r/(S*0.035))**2)*2.2
v=glow*(0.35+0.65*rays*np.exp(-r/(S*0.5)))+core
v=np.clip(v,0,1.6)
base=np.zeros((S,S,3),np.float32)
gold=np.array([0.48,0.74,0.93]) # BGR warm gold
white=np.array([0.9,0.97,1.0])
col=v[...,None]*gold+np.clip(v-1,0,1)[...,None]*white
vign=np.clip(1.15-np.hypot(x-S/2,y-S/2)/(S*0.78),0,1)[...,None]
img=np.clip(col*vign,0,1)
# deep blue-black ground
ground=np.array([0.10,0.045,0.02])*(0.6+0.4*(y/S))[...,None]
img=np.clip(img+ground*(1-img),0,1)
img=(img*255).astype(np.uint8)
im=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
d=ImageDraw.Draw(im)
G='/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-'
f=ImageFont.truetype(G+'Bold.ttf',92); g=ImageFont.truetype(G+'Regular.ttf',34)
d.text((S/2,760),'LUX IN TENEBRIS',font=f,fill=(240,228,196),anchor='ma',stroke_width=3,stroke_fill=(0,0,0))
d.text((S/2,880),'Lateral Frequency',font=g,fill=(222,190,122),anchor='ma',stroke_width=2,stroke_fill=(0,0,0))
im.save('lux_cover.jpg',quality=93)
