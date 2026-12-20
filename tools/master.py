import subprocess,sys,re,numpy as np
U='/mnt/user-data/uploads/Downloads/'
M={'magnificat':'Magnificat','principio':'Introitus_ In Principio','vidimus':'Vidimus Stellam','aquaviva':'Aqua Viva','beati':'Beati','luxmundi':'Lux Mundi','paternoster':'Pater Noster'}
for k,n in M.items():
    src=U+n+'.wav'
    r=subprocess.run(['ffmpeg','-nostats','-i',src,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',r)[-1]); tp=float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',r)[-1])
    gain=min(-14-lufs,3.0)
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-af',f'volume={gain:.2f}dB,alimiter=limit=0.891:level=disabled:attack=5:release=60','-ar','48000','-c:a','pcm_s16le',f'wav/{k}.wav'],check=True)
    print(k,'lufs',lufs,'peak',tp,'gain',round(gain,2),flush=True)
