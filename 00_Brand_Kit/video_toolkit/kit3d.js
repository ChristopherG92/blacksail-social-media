// kit3d.js — Blacksail three.js helpers (toolkit, W52, 21 Dec 2026). Deterministic: no Math.random, no clocks.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
export const C={navy:'#0A1124',navy2:'#0F1F45',cyan:'#2EDBFF',green:'#40FF8C',amber:'#FFB020',white:'#FFFFFF',mint:'#DDF9EA'};
export function rng(seed=1){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^(s>>>15),1|s);t=(t+Math.imul(t^(t>>>7),61|t))^t;return((t^(t>>>14))>>>0)/4294967296}}
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const lerp=(a,b,t)=>a+(b-a)*t;
export const seg=(t,a,b)=>clamp((t-a)/(b-a));
export const eo=x=>1-Math.pow(1-clamp(x),3), ei=x=>Math.pow(clamp(x),3), eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
export const back=x=>{x=clamp(x);const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
export function makeRenderer(w,h,{exposure=1,bg=null,pr=1}={}){
  const r=new THREE.WebGLRenderer({antialias:true,alpha:bg===null,preserveDrawingBuffer:true});
  r.setPixelRatio(pr); r.setSize(w,h); r.shadowMap.enabled=true; r.shadowMap.type=THREE.VSMShadowMap;
  r.toneMapping=THREE.NeutralToneMapping; r.toneMappingExposure=exposure; r.outputColorSpace=THREE.SRGBColorSpace; return r}
export function roomEnv(r,scene,intensity=.6){const p=new THREE.PMREMGenerator(r);scene.environment=p.fromScene(new RoomEnvironment(),.04).texture;scene.environmentIntensity=intensity}
export function canvasTex(w,h,draw,{srgb=true,repeat=false}={}){const c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);
  const t=new THREE.CanvasTexture(c);if(srgb)t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;if(repeat)t.wrapS=t.wrapT=THREE.RepeatWrapping;return t}
export function woodTex({base=[196,146,92],planks=5,seed=3,vertical=false,size=1024}={}){
  const mk=(bump)=>canvasTex(size,size,(g,w,h)=>{const R=rng(seed);if(vertical){g.translate(w,0);g.rotate(Math.PI/2)}
    const ph=h/planks;for(let p=0;p<planks;p++){const j=(R()-.5)*34;const b=bump?[168,168,168]:base.map(v=>v+j*(.9));
      g.fillStyle=`rgb(${b})`;g.fillRect(0,p*ph,w,ph+1);
      for(let i=0;i<95;i++){const y=p*ph+R()*ph,a=.05+R()*.16,dk=R()>.3;const am=3+R()*9,ph0=R()*6.28,fr=.5+R()*1.6;
        g.strokeStyle=bump?`rgba(${dk?70:210},${dk?70:210},${dk?70:210},${a})`:(dk?`rgba(92,54,22,${a})`:`rgba(255,220,170,${a*.8})`);g.lineWidth=.8+R()*2.6;g.beginPath();
        for(let x=0;x<=w;x+=32){const yy=y+Math.sin(x/w*6.283*Math.round(fr*2)+ph0)*am;x?g.lineTo(x,yy):g.moveTo(x,yy)}g.stroke()}
      if(R()>.35){const kx=w*(.1+R()*.8),ky=p*ph+ph*(.3+R()*.4);for(let k=5;k>0;k--){g.strokeStyle=bump?`rgba(60,60,60,.3)`:`rgba(80,44,16,.34)`;g.lineWidth=2;g.beginPath();g.ellipse(kx,ky,k*7,k*3.4,0,0,7);g.stroke()}}
      g.fillStyle=bump?'#1a1a1a':'rgba(46,24,8,.86)';g.fillRect(0,p*ph-2.5,w,5)}},{srgb:!bump,repeat:true});
  return{map:mk(false),bump:mk(true)}}
export function roundedRect(w,h,r,cx=0,cy=0){const s=new THREE.Shape(),x=cx-w/2,y=cy-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.absarc(x+w-r,y+r,r,-Math.PI/2,0);s.lineTo(x+w,y+h-r);s.absarc(x+w-r,y+h-r,r,0,Math.PI/2);s.lineTo(x+r,y+h);s.absarc(x+r,y+h-r,r,Math.PI/2,Math.PI);s.lineTo(x,y+r);s.absarc(x+r,y+r,r,Math.PI,Math.PI*1.5);return s}
export function shadowAll(o,c=true,r=true){o.traverse(m=>{if(m.isMesh){m.castShadow=c;m.receiveShadow=r}});return o}
