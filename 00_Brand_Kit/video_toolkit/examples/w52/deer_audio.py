from sound_v3 import *
D=11.9;b=buf(D)
r=rumble(1.95,30);r*=np.linspace(1,.45,len(r));add(b,r,0,.42)
for k in range(9): add(b,clack(700+40*(k%3),.12,k),.05+.21*k+.004*k*k,.13)      # wheels over the paving joints
add(b,creak(.35,150,110,2),1.85,.3);add(b,thud(.8,3),1.96,.5)
for k in range(5): add(b,clack(2100,.1,20+k),2.15+.24*k,.09*(1-.15*k))               # tag ticks
for k,t in enumerate((2.6,2.95,3.3,3.65)): add(b,clack(1300-140*k,.14,30+k),t,.5);add(b,tone(330*2**(-k*2/12),.5,.004,.2),t,.16)
add(b,pad([65.4,98,155.6],6.0,.5),3.4,.9)
add(b,creak(1.2,130,300,6),4.5,.62);add(b,tone(77.8,1.8,.02,.8),5.3,.4);add(b,tone(155.6,1.6,.02,.7,(1,.4,.3,.2)),5.35,.14)
add(b,tone(392,.5,.003,.18),7.02,.2);add(b,tone(523.3,.7,.003,.3),7.2,.22)
add(b,creak(.5,220,140,8),7.55,.25);add(b,thud(1.5,12),8.1,.95);add(b,clack(1500,.2,50),8.16,.4)
add(b,pad([130.8,196,261.6,329.6],3.4,.4),8.3,.55);add(b,whoosh(.5),9.65,.33);add(b,chime(1046.5),10.15,.24);add(b,chime(1318.5),10.3,.16)
wav('deer.wav',b)
