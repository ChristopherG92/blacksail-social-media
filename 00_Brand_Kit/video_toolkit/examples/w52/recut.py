from html_reel_v3 import render, deliver
import subprocess, numpy as np, wave
from sound_v3 import *
SRC='/home/claude/blacksail-social-media/media/2026-W43/w43_reel_exception02_1080x1920.mp4'
def main():
    render('recut.html',3.3,'rc_intro.mp4',workers=1)
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=ImageFont.truetype('fonts/Inter-Bold.otf',25);x=64
    for ch in 'ILLUSTRATIVE DATA': d.text((x,186),ch,font=f,fill=(147,166,207,255));x+=d.textlength(ch,font=f)+3.4
    im.save('ill.png'); S0=4.15; L=12.85
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(S0),'-t',str(L),'-i',SRC,'-i','ill.png','-filter_complex',"[0:v][1:v]overlay=enable='lt(t,10.6)',fps=30,format=yuv420p[v]",'-map','[v]','-an','-c:v','libx264','-crf','13','-preset','veryfast','rc_body.mp4'],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i','rc_intro.mp4','-i','rc_body.mp4','-filter_complex','[0:v]settb=1/30,fps=30[a];[1:v]settb=1/30,fps=30[b];[a][b]xfade=transition=fade:duration=0.35:offset=2.95,format=yuv420p[v]','-map','[v]','-c:v','libx264','-crf','13','-preset','veryfast','recut_master.mp4'],check=True)
    raw=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(S0),'-t',str(L),'-i',SRC,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32).copy(); n=int(.3*SR); a[:n]*=np.linspace(0,1,n); a[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))
    b=buf(15.8); add(b,thud(.7,1),.0,.35); add(b,clack(1500,.15,2),.02,.35); add(b,thud(1.5,2),.62,.75); add(b,clack(1200,.15,3),.63,.4); add(b,tone(155.6,1.2,.01,.5),.64,.2); add(b,whoosh(.6),2.2,.3); add(b,a,2.95,.9)
    wav('recut.wav',b)
    deliver('recut_master.mp4','recut.wav','out','w52_recut',3300)
    from remix import remix
    print('recut',remix(['out/w52_recut_'+x+'.mp4' for x in('1080x1920','1080x1350','1080x1080')],'recut.wav'),flush=True)
if __name__=='__main__': main()
