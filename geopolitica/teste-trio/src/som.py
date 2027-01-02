"""Efeitos sinteticos: vozinha por personagem, pops, vento, batida. som.py <roteiro.json> <saida.wav>"""
import json,sys,wave
import numpy as np
r=json.load(open(sys.argv[1]));SR=48000;N=int(r['fim']*SR);o=np.zeros(N);g=np.random.default_rng(3)
def put(x,t,v):
    i=int(t*SR);x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
T=lambda d:np.arange(int(d*SR))/SR
def tom(f0,f1,d,h=(1,)):
    t=T(d);ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR;return sum(a*np.sin(ph*(i+1)) for i,a in enumerate(h))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def vento(d):
    x=g.standard_normal(int(d*SR));x=np.convolve(x,np.ones(24)/24,'same');return x*np.sin(np.pi*T(d)/d)**2
def bum(t,v): put(tom(130,38,.55,(1,.3))*np.exp(-T(.55)*7),t,v);put(vento(.12),t,v*.8)
V={'car':(330,(1,.5,.35,.2)),'pom':(165,(1,.25,.5,.1)),'cri':(230,(1,.8,.7,.6,.5))}
for k,f in enumerate(r['falas']):
    put(tom(500,900,.07),f['a'],.22)
    if k and f['m']!='queda': put(vento(.22),f['a']-.12,.5)
    ws=f['t'].split();tot=sum(len(w)+2 for w in ws);d=(f['b']-f['a'])*.66;c=f['a']+.08;b,h=V[f['q']]
    for w in ws:
        e=(len(w)+2)/tot*d;n=max(1,round(len(w)/2.6))
        for j in range(n):
            p=b*g.uniform(.88,1.16)*(1.25 if w[-1] in '?!' and j==n-1 else 1);put(tom(p,p*g.uniform(.92,1.1),e/n*.72,h),c+j*e/n,.13)
        if '#' in w: put(tom(1000,1000,.42),c,.3)
        c+=e
bum(2.4,.35);put(tom(700,160,.7,(1,.3)),12.9,.16);bum(13.5,.4);put(tom(900,250,.3),19.95,.14);bum(20.25,.95)
o=np.tanh(o*1.2);o*=.7/abs(o).max()
w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((o*32767).astype('<i2').tobytes())
