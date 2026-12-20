import subprocess,numpy as np,onnxruntime as ort,json
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','vocals.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
so=ort.SessionOptions();so.intra_op_num_threads=2;so.enable_cpu_mem_arena=False
S=ort.InferenceSession('models/fa.onnx',so,providers=['CPUExecutionProvider'])
step,pad=15*16000,2*16000
E=[]
for i in range(0,len(a),step):
    a0=max(0,i-pad);seg=a[a0:i+step+pad]
    z=(seg-seg.mean())/(seg.std()+1e-7)
    lg=S.run(None,{S.get_inputs()[0].name:z[None].astype(np.float32)})[0][0]
    f=len(seg)/len(lg)
    s=int(round((i-a0)/f)); n=int(round(min(step,len(a)-i)/f))
    E.append(lg[s:s+n]); print(i//16000,end=' ',flush=True)
E=np.concatenate(E)
E=E-E.max(1,keepdims=True);E=E-np.log(np.exp(E).sum(1,keepdims=True))
np.save('emis.npy',E)
dt=len(a)/16000/len(E); print('\nframes',len(E),'dt',dt)
V={4:'a',20:'b',23:'c',16:'d',6:'e',27:'f',17:'g',18:'h',5:'i',25:'j',14:'k',15:'l',13:'m',7:'n',8:'o',21:'p',29:'q',12:'r',11:'s',10:'t',9:'u',24:'v',22:'w',30:'x',19:'y',26:'z',28:"'"}
ids=E.argmax(1);prev=None;line='';start=None;last=0
for k,c in enumerate(ids):
    if c!=prev and c in V:
        t=k*dt
        if start is None: start=t
        elif t-last>1.0: print(f'{start:6.1f}-{last:6.1f} {line}');line='';start=t
        elif t-last>.25: line+=' '
        line+=V[c];last=t
    elif c in V: last=k*dt
    prev=c
print(f'{start:6.1f}-{last:6.1f} {line}')
