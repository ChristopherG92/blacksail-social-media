// voucher.js — engraved (guilloche) voucher artwork on canvas. Blacksail toolkit, W52. Original line work, deterministic.
export const V=[
 {n:1,two:['One month-end','without a “quick question”'],hs:'One shared report, updated daily.',gift:['One month-end','without a','“quick question”'],one:'One month-end without a “quick question”',to:'Anyone typing “quick question…”',how:'Keep one shared report, updated daily from day 1.',p:'#ffffff',ink:'#0A1124',wave:'#2EDBFF',acc:'#0A7EA2'},
 {n:2,two:['One refund that','arrives with a reference'],hs:'Order number on every refund.',gift:['One refund','that arrives with','a reference'],one:'One refund that arrives with a reference',to:'Customer support',how:'Add the original order number to every refund.',p:'#0E1B3E',ink:'#ffffff',wave:'#2EDBFF',acc:'#2EDBFF'},
 {n:3,two:['One payout that','matches first time'],hs:'Match payouts to orders, fees and refunds.',gift:['One payout','that matches','first time'],one:'One payout that matches first time',to:'Payment operations',how:'Match each payout to its orders, fees and refunds, daily.',p:'#E3FCEC',ink:'#0A1124',wave:'#25D873',acc:'#0A7F3F'},
 {n:4,two:['One forecast that','stays at version 1'],hs:'Agree the assumptions first.',gift:['One forecast','that stays at','version 1'],one:'One forecast that stays at version 1',to:'Whoever has “one small change”',how:'Agree the assumptions before anyone opens the model.',p:'#C9F5FF',ink:'#0A1124',wave:'#ffffff',acc:'#07698A'}];
const f=(g,w,px,ls=0)=>{g.font=`${w} ${px}px IW`;try{g.letterSpacing=ls+'px'}catch(e){}};
export function rosette(g,x,y,R,ink,{k=18,r0=.2,lw=1.1,layers=2,bg=null}={}){g.save();g.translate(x,y);if(bg){g.fillStyle=bg;g.beginPath();g.arc(0,0,R*1.04,0,7);g.fill()}g.strokeStyle=ink;g.lineWidth=lw;
  for(let L=0;L<layers;L++){const a=R*(1-.42*L),b=a*r0+a*.12*L;for(let j=0;j<4;j++){g.beginPath();for(let i=0;i<=720;i++){const t=i/720*Math.PI*2,m=(a+b)/2,s=(a-b)/2,rr=m+s*Math.sin(k*t+j*Math.PI/4);const X=Math.cos(t+.10*Math.cos(k*t+j))*rr,Y=Math.sin(t+.10*Math.cos(k*t+j))*rr;i?g.lineTo(X,Y):g.moveTo(X,Y)}g.stroke()}}
  g.beginPath();g.arc(0,0,R,0,7);g.lineWidth=lw*1.8;g.stroke();g.restore()}
export function band(g,x0,y0,x1,y1,wd,ink,lw=1.1){const L=Math.hypot(x1-x0,y1-y0),n=Math.max(2,Math.round(L/(wd*1.15)));g.save();g.translate(x0,y0);g.rotate(Math.atan2(y1-y0,x1-x0));g.strokeStyle=ink;g.lineWidth=lw;
  for(let j=0;j<7;j++)for(const s of[1,-1]){const am=wd*.5*(1-j*.13);g.beginPath();for(let x=0;x<=L;x+=2){const y=s*am*Math.sin(x/L*Math.PI*n+j*.16)*(1-.18*Math.cos(x/L*Math.PI*n*3));x?g.lineTo(x,y):g.moveTo(x,y)}g.stroke()}
  g.lineWidth=lw*2.2;for(const y of[-wd*.62,wd*.62]){g.beginPath();g.moveTo(0,y);g.lineTo(L,y);g.stroke()}g.restore()}
export function waves(g,x,y,w,h,ink,alpha,gap=11){g.save();g.beginPath();g.rect(x,y,w,h);g.clip();g.globalAlpha=alpha;g.strokeStyle=ink;g.lineWidth=1.3;for(let k=-6;k<h/gap+6;k++){g.beginPath();for(let i=0;i<=w;i+=5){const yy=y+k*gap+Math.sin(i/w*9+k*.21)*13+Math.sin(i/w*23-k*.13)*5;i?g.lineTo(x+i,yy):g.moveTo(x,yy)}g.stroke()}g.restore()}
export function paper(g,w,h,col,hole=9,step=25,edges='trbl'){g.save();g.fillStyle=col;g.fillRect(0,0,w,h);g.globalCompositeOperation='destination-out';const ds=(L)=>Math.round(L/step);
  const c=(x,y)=>{g.beginPath();g.arc(x,y,hole,0,7);g.fill()};const nx=ds(w),ny=ds(h);for(let i=0;i<=nx;i++){if(edges.includes('t'))c(i*w/nx,0);if(edges.includes('b'))c(i*w/nx,h)}for(let i=0;i<=ny;i++){if(edges.includes('l'))c(0,i*h/ny);if(edges.includes('r'))c(w,i*h/ny)}g.restore()}
export function wrap(g,txt,mw){const o=[];let l='';for(const w of txt.split(' ')){const t=l?l+' '+w:w;if(g.measureText(t).width>mw&&l){o.push(l);l=w}else l=t}o.push(l);return o}
// large portrait/square voucher. S = scale of type (1 = 980 px wide)
export function drawVoucher(g,w,h,v,{edges='trbl',big=1,rows='both'}={}){const S=w/980,B=44*S,m=34*S;paper(g,w,h,v.p,9*S,25*S,edges);
  g.save();g.globalCompositeOperation='source-atop';waves(g,m+B,m+B,w-2*(m+B),h-2*(m+B),v.wave,v.n===4?.75:(v.n===2?.30:.42),12*S);
  const a=m+B/2;band(g,a+B,a,w-a-B,a,B,v.ink,1.25*S);band(g,a+B,h-a,w-a-B,h-a,B,v.ink,1.25*S);band(g,a,a+B,a,h-a-B,B,v.ink,1.25*S);band(g,w-a,a+B,w-a,h-a-B,B,v.ink,1.25*S);
  for(const[x,y]of[[a+8*S,a+8*S],[w-a-8*S,a+8*S],[a+8*S,h-a-8*S],[w-a-8*S,h-a-8*S]])rosette(g,x,y,50*S,v.ink,{k:16,lw:1.05*S,bg:v.p});
  const L=m+B+46*S,Rr=w-L;let y=m+B+66*S;g.fillStyle=v.ink;g.textAlign='left';g.textBaseline='alphabetic';f(g,800,30*S,5*S);g.fillText('GIFT VOUCHER',L,y);g.textAlign='right';f(g,800,30*S,3*S);g.fillStyle=v.acc;g.fillText(`No. ${v.n} of 4`,Rr,y);
  g.strokeStyle=v.ink;g.lineWidth=2.4*S;for(const d of[22,29]){g.beginPath();g.moveTo(L,y+d*S);g.lineTo(Rr,y+d*S);g.stroke()}
  g.textAlign='left';g.fillStyle=v.ink;let px=112*S*big;f(g,800,px,-5*S*big);while(Math.max(...v.gift.map(t=>g.measureText(t).width))>Rr-L){px-=2;f(g,800,px,-5*S*px/(112*S))}
  y+=52*S;for(const t of v.gift){y+=px*.985;g.fillText(t,L-3*S,y)}
  const foot=h-m-B-36*S;const sx=Rr-76*S,sy=foot-66*S;rosette(g,sx,sy,86*S,v.ink,{k:26,lw:1.1*S,layers:2,bg:v.p});rosette(g,sx,sy,36*S,v.acc,{k:12,lw:1.3*S,layers:1,bg:v.p});
  f(g,600,29*S,-.3*S);g.globalAlpha=.85;g.fillStyle=v.ink;g.fillText('No cash value. Priceless anyway.',L,foot-38*S);f(g,700,27*S,2*S);g.fillText(`Serial 000${v.n} / 2027`,L,foot);g.globalAlpha=1;
  const gy=y+ (foot-150*S-y)*.5; const T=46*S,rw=rows==='none'?[]:rows==='how'?[['TO REDEEM',v.how]]:[['PRESENT TO',v.to],['TO REDEEM',v.how]];f(g,700,T,-1.1*S);const hl=wrap(g,v.how,Rr-L);const tot=(rw.length>1?170*S:0)+(30+54*hl.length)*S;let yy=y+Math.max((rows==='how'?96:74)*S,(foot-100*S-y-tot)*.5+26*S);
  for(const[k,t]of rw){f(g,800,(rows==='how'?34:28)*S,4*S);g.fillStyle=v.acc;g.fillText(k,L,yy);f(g,700,T,-1.1*S);g.fillStyle=v.ink;for(const ln of wrap(g,t,Rr-L)){yy+=53*S;g.fillText(ln,L,yy)}yy+=66*S}
  g.restore()}
// landscape strip for the LinkedIn sheet
export function drawStrip(g,w,h,v,notext=false){const S=h/300;paper(g,w,h,v.p,8*S,24*S);g.save();g.globalCompositeOperation='source-atop';waves(g,0,0,w,h,v.wave,v.n===4?.7:(v.n===2?.26:.36),12*S);
  const st=232*S;band(g,20*S,24*S,w-20*S,24*S,20*S,v.ink,1*S);band(g,20*S,h-24*S,w-20*S,h-24*S,20*S,v.ink,1*S);
  rosette(g,st/2+8*S,h/2,88*S,v.ink,{k:24,lw:1.1*S,bg:v.p});g.fillStyle=v.p;g.beginPath();g.arc(st/2+8*S,h/2,47*S,0,7);g.fill();g.fillStyle=v.ink;g.textAlign='center';g.textBaseline='middle';f(g,800,72*S,-3*S);if(!notext)g.fillText(v.n,st/2+7*S,h/2+4*S);
  g.setLineDash([3*S,9*S]);g.lineCap='round';g.strokeStyle=v.ink;g.globalAlpha=.6;g.lineWidth=4*S;g.beginPath();g.moveTo(st,40*S);g.lineTo(st,h-40*S);g.stroke();g.setLineDash([]);g.globalAlpha=1;
  if(notext){g.restore();return}
  const x=st+34*S,mw=w-x-40*S;g.textAlign='left';g.textBaseline='alphabetic';let px=68*S;f(g,800,px,-3.2*S);while(Math.max(...v.two.map(t=>g.measureText(t).width))>mw){px-=1;f(g,800,px,-3.2*S*px/(68*S))}
  let y=101*S;for(const l of v.two){g.fillText(l,x,y);y+=px*.96}y+=7*S;f(g,700,39*S,-1*S);g.fillStyle=v.acc;const k='To redeem: ',kw=g.measureText(k).width;g.fillText(k,x,y);g.fillStyle=v.ink;let a=39;while(g.measureText(v.hs).width>mw-kw){a-=.5;f(g,700,a*S,-1*S)}g.fillText(v.hs,x+kw,y);g.restore()}
