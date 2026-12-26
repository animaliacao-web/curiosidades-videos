"""falas.txt + voz/*.mp3 -> src/roteiro.json (tempos) e som.wav (vozes, efeitos e trilha). Uso: montar.py <ffmpeg> <saida.wav>"""
import json,subprocess,sys,os,glob
import numpy as np
D=os.path.dirname(os.path.abspath(__file__));FF,OUT=sys.argv[1:3];SR=48000
def le(f): return np.frombuffer(subprocess.run([FF,'-v','error','-i',f'{D}/voz/{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
V={os.path.basename(k)[:-4]:le(os.path.basename(k)[:-4]) for k in sorted(glob.glob(f'{D}/voz/*.mp3'))}
GAN={}
for q in('car','pom','cri'):
    x=np.concatenate([v for k,v in V.items() if k.startswith(q)]);b=x[:len(x)//2400*2400].reshape(-1,2400);r=np.sqrt((b**2).mean(1));GAN[q]=.13/np.sqrt((r[r>r.max()*.12]**2).mean())
falas=[];t=.55;vozes=[]
for l in open(f'{D}/falas.txt'):
    if not l.strip() or l[0]=='#': continue
    arq,modo,pausa,txt,tempos=[x.strip() for x in l.split('|')]
    ws=txt.replace(' / ',' ').split();ts=[float(x) for x in tempos.split()];assert len(ts)==len(ws)+1,(txt,len(ts),len(ws))
    t+=float(pausa);ini=max(0,ts[0]-.03);fim=ts[-1]+.03;i=0;blocos=[]
    for ch in txt.split(' / '):
        n=len(ch.split());blocos.append([{'w':w,'s':round(t+ts[i+k]-ini,3),'e':round(t+min(ts[i+k+1],ts[i+k]+.7)-ini,3)} for k,w in enumerate(ch.split())]);i+=n
    x=V[arq][int(ini*SR):int(fim*SR)].copy()*GAN[arq[:3]];f=int(.012*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    d=fim-ini;vozes.append((t,x,arq[:3]));env=[]
    for k in range(int(d*30)+1):
        s=x[int(k/30*SR):int((k+1)/30*SR)];env.append(round(float(min(1,np.sqrt((s**2).mean())*4.5)) if len(s) else 0,2))
    falas.append({'q':arq[:3],'m':modo,'a':round(t,3),'f':round(t+d,3),'blocos':blocos,'env':env});t+=d
fim=round(t+.9,2)
for i,f in enumerate(falas): f['b']=round(falas[i+1]['a']-(.3 if falas[i+1]['q']=='cri' else .06),3) if i+1<len(falas) else fim
json.dump({'fim':fim,'falas':falas},open(f'{D}/src/roteiro.json','w'),ensure_ascii=False)
N=int(fim*SR);voz=np.zeros(N);fx=np.zeros(N);g=np.random.default_rng(5)
def put(o,x,t,v):
    i=max(0,int(t*SR));x=x[:max(0,N-i)];o[i:i+len(x)]+=x*v
T=lambda d:np.arange(int(d*SR))/SR
def tom(a,b,d,h=(1,)):
    t=T(d);p=2*np.pi*np.cumsum(np.linspace(a,b,len(t)))/SR;return sum(c*np.sin(p*(i+1)) for i,c in enumerate(h))*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.03)
def vento(d):
    x=np.convolve(g.standard_normal(int(d*SR)),np.ones(24)/24,'same');return x*np.sin(np.pi*T(d)/d)**2
def bum(t,v): put(fx,tom(130,38,.55,(1,.3))*np.exp(-T(.55)*7),t,v);put(fx,vento(.12),t,v*.8)
for tt,x,q in vozes: put(voz,x,tt,1)
for i,f in enumerate(falas):
    if f['q']=='cri': put(fx,tom(900,250,.28),f['a']-.3,.07);bum(f['a']-.03,.55)
    else:
        put(fx,tom(500,900,.06),f['a']-.04,.05)
        if i: put(fx,vento(.2),f['a']-.14,.22)
# trilha: baixo dedilhado "de fininho", some quando o Carimbo cai
bt=60/104;mus=np.zeros(N);seq=[45,None,48,None,52,51,48,None,43,None,47,None,50,47,45,None]
def dedo(m,d=.32): f=440*2**((m-69)/12);t=T(d);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.25*np.sin(6*np.pi*f*t))*np.exp(-t*11)*np.minimum(1,t/.004)
k=0
while k*bt/2<fim-.4:
    s=seq[k%16]
    if s: put(mus,dedo(s),k*bt/2,.075)
    if k%4==2: put(mus,vento(.05),k*bt/2,.10)
    if k%8==4: put(mus,dedo(s+24 if s else 69,.2),k*bt/2,.018)
    k+=1
for f in falas:
    if f['q']=='cri': a,b=int((f['a']-.3)*SR),int(min(fim,f['f']+.1)*SR);mus[a:b]*=.05
o=voz+fx+mus;o=np.tanh(o*1.15);o*=.89/abs(o).max()
subprocess.run([FF,'-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-15:TP=-1.5:LRA=9','-ar',str(SR),OUT],input=o.astype(np.float32).tobytes(),check=True)
print('duracao',fim,'falas',len(falas));print(' '.join(f"{i}:{f['a']:.1f}" for i,f in enumerate(falas)))
