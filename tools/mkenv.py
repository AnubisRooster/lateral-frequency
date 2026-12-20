import sys,subprocess,numpy as np
k=sys.argv[1]
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',k+'.vocals.wav','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32)
h=4410;n=len(a)//h
r=np.sqrt((a[:n*h].reshape(n,h)**2).mean(1)).astype(np.float32)
np.save(f'env_{k}.npy',r);print(k,len(r),r.max())
