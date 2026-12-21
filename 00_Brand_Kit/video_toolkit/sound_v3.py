"""sound_v3.py - extra original sounds on top of sound_v2 (thud, clack, creak, rumble, tear). W52, 21 Dec 2026. numpy + scipy, no samples."""
import numpy as np
from sound_v2 import *
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR); from scipy.signal import lfilter; return lfilter([1-a],[1,-a],x)
def thud(size=1.0,seed=0):
    n=int(.55*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed).standard_normal(n)
    f=(58-10*size)+95*np.exp(-t*38); body=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.13)
    slap=lp(r,2600)*np.exp(-t/.018)*3.2; paper=lp(r,900)*np.exp(-t/.07)*2.2
    return (np.tanh(1.5*(body*1.1*size+slap*.55+paper*.5))*.8).astype(np.float32)
def clack(f=1900,d=.16,seed=4):
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed).standard_normal(n)
    return ((np.sin(2*np.pi*f*t)*.5+np.sin(2*np.pi*f*1.51*t)*.3)*np.exp(-t/.014)+lp(r,5000)*np.exp(-t/.006)*1.2).astype(np.float32)*.6
def creak(d=.9,f0=170,f1=330,seed=6):
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed); f=f0+(f1-f0)*(t/d)**1.4+18*np.sin(2*np.pi*3.1*t)
    ph=np.cumsum(f)/SR; imp=(np.modf(ph)[0]<.09).astype(float)*(.6+.4*r.random(n))
    from scipy.signal import lfilter
    y=np.zeros(n)
    for fc,q,g in((620,.985,1),(1180,.98,.7),(2300,.97,.35)):
        w=2*np.pi*fc/SR; y+=g*lfilter([1-q],[1,-2*q*np.cos(w),q*q],imp-imp.mean())
    e=np.sin(np.pi*np.minimum(1,t/d))**.6*(.55+.45*np.sin(2*np.pi*5*t)**2); y=y*e; return (y/np.abs(y).max()*.7).astype(np.float32)
def rumble(d,f=26,seed=9):
    n=int(d*SR); t=np.arange(n)/SR; r=np.random.default_rng(seed).standard_normal(n); y=lp(lp(r,240),240)*(1+.6*np.sin(2*np.pi*f/4*t)); 
    fade=np.minimum(1,np.minimum(t/.05,(d-t)/.25)); return (y/np.abs(y).max()*.8*fade).astype(np.float32)
def tear(d=.45,seed=11):
    n=int(d*SR); t=np.arange(n)/SR; g=np.random.default_rng(seed); r=g.standard_normal(n); hp=r-lp(r,1500)
    gate=np.repeat(g.random(n//160+1),160)[:n]**1.6; e=np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05); y=hp*gate*e; return (y/np.abs(y).max()*.75).astype(np.float32)
