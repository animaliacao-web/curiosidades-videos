"""voz + efeitos + trilha. Uso: som.py <voz.wav> <tempo.json> <saida.wav>"""
import json,sys,subprocess
import numpy as np
SR=44100;voz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
J=json.load(open(sys.argv[2]));F=J['falas'];C=J['caps'];N=len(voz);fx=np.zeros(N);mus=np.zeros(N);g=np.random.default_rng(5)
def put(o,x,t,v):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
T=lambda d:np.arange(int(d*SR))/SR
def tom(a,b,d,h=(1,)):
    t=T(d);p=2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR;return sum(c*np.sin(p*(i+1)) for i,c in enumerate(h))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def vento(d): x=np.convolve(g.standard_normal(int(d*SR)),np.ones(24)/24,'same');return x*np.sin(np.pi*T(d)/d)**2
def dedo(m,d=.32): f=440*2**((m-69)/12);t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*11)*np.minimum(1,t/.004)
bum=tom(130,38,.55,(1,.3))*np.exp(-T(.55)*7);c7,c8=C[5][1],C[6][1]
for i,f in enumerate(F):
    if f['cap']==7: continue
    if f['q']=='cri': put(fx,bum,f['a']-.02,.5);put(fx,vento(.12),f['a'],.4)
    elif i: put(fx,vento(.2),f['a']-.16,.16)
for n,t,_ in C:
    if n!=7: put(fx,vento(.45),t-.1,.5);put(fx,bum,t+.22,.45);[put(fx,dedo(m+12,.5),t+.3+k*.11,.10) for k,m in enumerate((57,60,64,69))]
# sons de foto (clique de camera), papel, desenho e corte
import os
if len(sys.argv)>4:
    S=json.load(open(sys.argv[4]));cl=np.random.default_rng(3).standard_normal(int(.05*SR))*np.exp(-T(.05)*90)
    for t,k in S['foto']:
        if c7<=t<c8: continue
        if k=='F': put(fx,cl,t,.30);put(fx,cl,t+.075,.22)
        else: put(fx,vento(.28),t-.05,.5);put(fx,tom(90,60,.1),t+.2,.3)
    for t in S['obj']:
        if not c7<=t<c8: put(fx,tom(420,880,.07),t,.10)
    for t in S['corte']: put(fx,vento(.1),t-.04,.22)
# trilha: baixo dedilhado; tom, desenho e andamento mudam a cada capitulo; capitulo 7 fica sem trilha
SEQ=[[45,None,48,None,52,51,48,None,43,None,47,None,50,47,45,None],[45,45,None,52,None,50,48,None,41,41,None,48,None,47,43,None],[45,None,None,48,50,None,51,52,None,None,48,None,43,None,44,None],[45,None,52,None,57,None,52,None,41,None,48,None,43,None,50,None]]
L=[[1,0.,'']]+C
for j,(n,t0,_) in enumerate(L):
    t1=(L[j+1][1] if j+1<len(L) else N/SR)-.3
    if n==7: continue
    s=SEQ[j%4];tr=[0,-2,3,1,-4,0,0,-2,2,-3,0][j];bt=60/[104,96,112,100,108,98,1,102,92,104,110][j];k=0;t=t0+(1.1 if j else 0)
    while t<t1:
        m=s[k%16]
        if m: put(mus,dedo(m+tr),t,.06)
        if k%4==2: put(mus,vento(.05),t,.07)
        if k%8==4: put(mus,dedo((m or 45)+tr+24,.2),t,.014)
        if (k//64)%2 and k%16 in(0,6,12): put(mus,dedo(57+tr+[0,3,7][k%3],.5),t,.02)
        t+=bt/2;k+=1
for f in F:
    if f['q']=='cri' and f['cap']!=7: a,b=int((f['a']-.1)*SR),int((f['b']+.1)*SR);mus[a:b]*=.1
# capitulo 7: so um fundo grave bem baixo
a,b=int(c7*SR),int((c8-.3)*SR);t=np.arange(b-a)/SR;d=(np.sin(2*np.pi*55*t)+.6*np.sin(2*np.pi*82.4*t)+.3*np.sin(2*np.pi*110.3*t))*(.8+.2*np.sin(2*np.pi*.07*t));mus[a:b]+=d*.011*np.minimum(1,t/3)*np.minimum(1,(t[-1]-t)/2)
o=voz*.9+fx*.55+mus*.8;o=np.tanh(o*1.05)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000',sys.argv[3]],input=o.astype(np.float32).tobytes(),check=True);print(N/SR)
