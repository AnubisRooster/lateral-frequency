import subprocess,numpy as np,json
from numpy.fft import rfft,irfft
def pcm(f,ss=None,t=None,sr=8000):
    c=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss else [])+(['-t',str(t)] if t else [])+['-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
S={'magnificat':'Magnificat Short v2.mp4','principio':'In Principio Short v2.mp4','vidimus':'Vidimus Stellam Short v2.mp4','aquaviva':'Aqua Viva Short.mp4','beati':'Beati Short.mp4','luxmundi':'Lux Mundi Short.mp4','paternoster':'Pater Noster Short.mp4'}
for k,s in S.items():
    a=pcm(s); full=pcm(k+'.mp3')
    a=a-a.mean(); full=full-full.mean()
    n=len(full)+len(a); X=rfft(full,n); Y=rfft(a,n)
    c=irfft(X*np.conj(Y),n)[:len(full)-len(a)]
    i=int(np.argmax(c)); A=i/8000
    # refine at 48k
    sr=48000; seg=pcm(k+'.mp3',max(A-0.1,0),len(a)/8000+0.3,sr); b=pcm(s,None,None,sr)
    b=b[:sr*5]; seg=seg-seg.mean(); b=b-b.mean()
    n2=len(seg)+len(b); cc=irfft(rfft(seg,n2)*np.conj(rfft(b,n2)),n2)[:len(seg)-len(b)]
    A2=max(A-0.1,0)+int(np.argmax(cc))/sr
    D=dur(s)
    print(k,'A8k',round(A,3),'A48k',round(A2,3),'dur',round(D,2),flush=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-ss',f'{A2:.4f}','-t',f'{D:.3f}','-i',f'wav/{k}.wav','-map','0:v','-map','1:a','-c:v','copy','-af',f'afade=t=in:d=0.15,afade=t=out:st={D-1.2:.2f}:d=1.2','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-shortest',f'hq/{s}'],check=True)
