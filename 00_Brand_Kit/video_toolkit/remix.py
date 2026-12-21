"""remix.py (toolkit, W52): remaster a finished cut without touching the video. numpy look-ahead limiter, then checks the encoded AAC and
trims until true peak <= -1.0 dBTP. Use when ffmpeg's alimiter lets hard transients through (thumps measured +0.2 to +1.7 dBTP)."""
import subprocess,os,sys,re,numpy as np,wave
from scipy.ndimage import minimum_filter1d,uniform_filter1d
from html_reel_v2 import loudness
def _i(l): return float(re.search(r'I: (-?[\d.]+) LUFS',l)[1]),float(re.search(r'Peak: (-?[\d.]+) dBFS',l)[1])
def _limit(x,lim,n=384):
    p=np.abs(x).max(1);g=np.minimum(1,lim/np.maximum(p,1e-9));g=uniform_filter1d(minimum_filter1d(g,2*n+1),n);return x*g[:,None]
def _wav(p,x):
    o=wave.open(p,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(48000);o.writeframes((np.clip(x,-1,1)*32767).astype(np.int16).tobytes());o.close()
def remix(videos,wavf,target=-14.2,tp=-1.0):
    w=wave.open(wavf);x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768;gain=1.;lim=.80;t=wavf.replace('.wav','_m.wav');a=t.replace('.wav','.m4a')
    for k in range(9):
        _wav(t,_limit(x*gain,lim));subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t,'-c:a','aac','-b:a','160k',a],check=True);I,P=_i(loudness(a))
        if P>tp: lim*=10**((tp-P-.15)/20)
        elif I<target-.4 and gain<5: gain*=10**(min(3,target-I)/20)
        else: break
    for v in videos:
        o=v.replace('.mp4','.rm.mp4');subprocess.run(['ffmpeg','-y','-loglevel','error','-i',v,'-i',a,'-map','0:v','-map','1:a','-c','copy','-shortest','-movflags','+faststart',o],check=True);os.replace(o,v)
    return _i(loudness(videos[0]))
if __name__=='__main__': print(sys.argv[2],remix(sys.argv[2:],sys.argv[1]))
