"""voz + efeitos + trilha. Uso: som.py <voz.wav> <tempo.json> <saida.wav> <sons.json>"""
import json,sys,subprocess
import numpy as np
SR=44100;voz=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
J=json.load(open(sys.argv[2]));F=J['falas'];N=len(voz);fx=np.zeros(N);mus=np.zeros(N);g=np.random.default_rng(5)
def put(o,x,t,v):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
T=lambda d:np.arange(int(d*SR))/SR
def tom(a,b,d,h=(1,)):
    t=T(d);p=2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR;return sum(c*np.sin(p*(i+1)) for i,c in enumerate(h))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def vento(d): x=np.convolve(g.standard_normal(int(d*SR)),np.ones(24)/24,'same');return x*np.sin(np.pi*T(d)/d)**2
def dedo(m,d=.32): f=440*2**((m-69)/12);t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*11)*np.minimum(1,t/.004)
bum=tom(130,38,.55,(1,.3))*np.exp(-T(.55)*7);S=json.load(open(sys.argv[4]));cl=np.random.default_rng(3).standard_normal(int(.05*SR))*np.exp(-T(.05)*90)
for i,f in enumerate(F):
    if f['q']=='cri':put(fx,bum,f['a']-.02,.55);put(fx,vento(.12),f['a'],.4)
    if i and f['cap']!=F[i-1]['cap']:put(fx,vento(.5),f['a']-.6,.5);put(fx,bum,f['a']-.25,.4)
for t,_ in S['foto']:put(fx,cl,t,.30);put(fx,cl,t+.075,.22)
for t in S['obj']:put(fx,tom(420,880,.07),t,.10)
for t in S['corte']:put(fx,vento(.34),t-.05,.42)
for t in S['zoom']:put(fx,vento(.18),t-.2,.35);put(fx,tom(90,55,.14),t-.08,.35)
put(fx,bum,F[-1]['b']+.4,.6)
# trilha: marcha (caixa e bumbo) com baixo dedilhado; muda de tom a cada parte
SEQ=[45,None,45,52,None,45,48,None,43,None,43,50,None,43,47,None];TR=[0,2,-2,3,-3,0];L=[(c,min(f['a'] for f in F if f['cap']==c)) for c in range(1,7)]
def caixa(d=.09):return g.standard_normal(int(d*SR))*np.exp(-T(d)*45)
for j,(c,t0) in enumerate(L):
    t1=L[j+1][1]-.5 if j<5 else F[-1]['b']+2.6;bt=60/116;k=0;t=0 if not j else t0-.3;esc=c==5
    while t<t1:
        m=SEQ[k%16]
        if m:put(mus,dedo(m+TR[j],.3),t,.035 if esc else .06)
        if not esc:
            if k%4==0:put(mus,tom(90,45,.14)*np.exp(-T(.14)*14),t,.10)
            if k%4==2 or k%16 in(13,15):put(mus,caixa(),t,.030)
            if k%16 in(6,14):put(mus,dedo(69+TR[j]+[0,3][k%16//8],.4),t,.016)
        elif k%8==0:put(mus,dedo(33+TR[j],1.2),t,.07)
        t+=bt/2;k+=1
for f in F:
    if f['q']=='cri':a,b=int((f['a']-.1)*SR),int((f['b']+.1)*SR);mus[a:b]*=.15
fim=int(1.2*SR);mus[-fim:]*=np.linspace(1,0,fim)
o=np.tanh((voz*.9+fx*.55+mus*.8)*1.05)
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar','48000',sys.argv[3]],input=o.astype(np.float32).tobytes(),check=True);print(N/SR)
