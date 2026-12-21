from sound_v3 import *
D=12.6;b=buf(D);N=dict(C3=130.8,E3=164.8,G3=196,A3=220,C4=261.6,D4=293.7,E4=329.6,G4=392,A4=440,C5=523.3,E5=659.3,G5=784)
add(b,chime(N['C5']),.02,.2);add(b,chime(N['E5']),.14,.16);add(b,chime(N['G5']),.26,.14)
# light waltz-ish pluck bed, original
seq=['C4','E4','G4','A3','C4','E4','D4','G4','A4','G3','D4','G4']
t=.5;i=0
while t<10.2: add(b,tone(N[seq[i%12]],.5,.003,.16,(1,.35,.12)),t,.17 if i%3 else .24); (i%3==0) and add(b,bass(N[['C3','A3','D4','G3'][(i//3)%4]]/ (2 if (i//3)%4!=0 else 1),.28),t,.18); t+=.2083*1.0; i+=1
for T in(2.75,5.25,7.75):
    add(b,tear(.42,int(T*10)),T+.1,.62);add(b,whoosh(.55),T+.35,.32);add(b,thud(.45,7),T+.42,.22);add(b,chime(N['E5']),T+.62,.10)
add(b,whoosh(.5),10.2,.35)
for k,n in enumerate(('C5','E5','G5')): add(b,tone(N[n],.6,.003,.25),10.88+k*.16,.22)
add(b,chime(1046.5),11.36,.26);add(b,pad([N['C3'],N['G3'],N['E4']],2.1,.4),10.4,.45)
wav('vreel.wav',b)
