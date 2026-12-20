import numpy as np,json,re,sys
from songs import SONGS
name,emis=sys.argv[1],sys.argv[2]
E=np.load(emis).astype(np.float32); import subprocess; dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',name+'.mp3'],capture_output=True,text=True).stdout); dt=dur/len(E)
V=dict(zip("abcdefghijklmnopqrstuvwxyz'",[4,20,23,16,6,27,17,18,5,25,14,15,13,7,8,21,29,12,11,10,9,24,22,30,19,26,28]))
lines=[(sec,la,en) for sec,L in SONGS[name] for la,en in L]
toks=[];owner=[]
for li,(_,la,_) in enumerate(lines):
    for ch in re.sub('[^a-z]','',la.lower()): toks.append(V[ch]); owner.append(li)
S=[0]
for t in toks: S+=[t,0]
r=np.load(f'env_{name}.npy');thr=max(r.max()*0.06,0.004)
on=r>thr
from numpy.lib.stride_tricks import sliding_window_view as sw
onw=np.pad(on,3).astype(np.uint8);onw=sw(onw,7).max(1).astype(bool)   # +-0.3 s tolerance
silent=np.zeros(len(E),bool)
for i in range(len(E)):
    j=min(int(i*dt*10),len(onw)-1); silent[i]=not onw[j]
E=E.copy(); E[silent,1:]=-30.0; E[silent,0]=0.0
S=np.array(S);T,N=len(E),len(S)
same=np.zeros(N,bool);same[2:]=S[2:]!=S[:-2]; same&=(S!=0)
NEG=np.float32(-1e18)
D=np.full(N,NEG,np.float32);D[0]=E[0,0];D[1]=E[0,S[1]]
B=np.zeros((T,N),np.int8)
for t in range(1,T):
    c0=D; c1=np.full(N,NEG,np.float32);c1[1:]=D[:-1]; c2=np.full(N,NEG,np.float32);c2[2:]=np.where(same[2:],D[:-2],NEG)
    st=np.stack([c0,c1,c2]);k=st.argmax(0);D=st[k,np.arange(N)]+E[t,S]; B[t]=k
n=N-1 if D[N-1]>D[N-2] else N-2
path=[0]*T
for t in range(T-1,-1,-1): path[t]=n;n-=int(B[t,n])
res=[[None,None,[]] for _ in lines]
for t,n in enumerate(path):
    if n%2:
        li=owner[n//2];tm=t*dt
        if res[li][0] is None: res[li][0]=tm
        res[li][1]=tm; res[li][2].append(E[t,S[n]])
def trim(x,y):
    i=int(x*10); end=i; gap=0
    while i<=int(y*10)+1 and i<len(on):
        if on[i]: end=i; gap=0
        else:
            gap+=1
            if gap>6: break
        i+=1
    return x, max(min(y,end/10+0.1), x+0.8)
out=[]
for (x,y,z),(sec,la,en) in zip(res,lines):
    x,y=trim(x,y) if y-x>0.3 else (x,y)
    out.append([round(x,2),round(y,2),round(float(np.exp(np.mean(z))),2),sec,la,en]); print(out[-1])
json.dump(out,open(f'timing_{name}.json','w'))
