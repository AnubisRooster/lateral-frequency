import sherpa_onnx,subprocess,numpy as np,wave,sys
src,outw=sys.argv[1],sys.argv[2]
sr=44100
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',src,'-ac','2','-ar',str(sr),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).T.copy()
cfg=sherpa_onnx.OfflineSourceSeparationConfig(model=sherpa_onnx.OfflineSourceSeparationModelConfig(uvr=sherpa_onnx.OfflineSourceSeparationUvrModelConfig(model='/home/claude/foundation/models/uvr.onnx'),num_threads=2))
S=sherpa_onnx.OfflineSourceSeparation(cfg)
step,pad=5*sr,sr
out=[]
for i in range(0,x.shape[1],step):
    a0=max(0,i-pad); seg=np.ascontiguousarray(x[:,a0:i+step+pad])
    o=S.process(sample_rate=sr,samples=seg)
    v=np.array(o.stems[0].data)
    out.append(v[:,i-a0:i-a0+min(step,x.shape[1]-i)]); print(i//sr,flush=True)
v=np.concatenate(out,1)
with wave.open(outw,'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr)
    w.writeframes((np.clip(v.T,-1,1)*32767).astype(np.int16).tobytes())
print('done',v.shape)
