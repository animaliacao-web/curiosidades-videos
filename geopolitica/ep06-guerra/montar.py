"""Junta as falas na ordem do roteiro. Uso: montar.py <saida.wav> <tempo.json>"""
import json,re,subprocess,sys,numpy as np
SR=44100;V=json.load(open('voz/falas.json'));K={q:iter(V[q]) for q in V};N=dict(CARAMELO='car',POMBO='pom',CARIMBO='cri');F=[];cap=0;C=[]
for l in open('roteiro.md').read().split('## Checagem')[0].splitlines():
    c=re.match(r'\*\*(\d)\. (.*?)\*\*',l)
    if c:cap=int(c[1]);C.append(c[2])
    m=re.match(r'(CARAMELO|POMBO|CARIMBO): (?:\[.*?\] )?(.*)',l)
    if m:
        q=N[m[1]];x=next(K[q]);assert x['t']==m[2].strip(),(x['t'],m[2]);F.append(dict(cap=cap,q=q,t=x['t'],x=x))
assert all(next(k,None) is None for k in K.values())
assert len(C)==6
o=[np.zeros(int(.35*SR),np.int16)];T=.35
for i,f in enumerate(F):
    x=f.pop('x');a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"voz/{f['q']}.mp3",'-af',f"atrim={x['a']}:{x['b']},asetpts=N/SR/TB,aresample={SR},loudnorm=I=-16:TP=-2,aresample={SR}",'-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)
    d=len(a)/SR;f['a']=round(T+.05,3);f['b']=round(T+d-.12,3);m=np.sqrt([np.mean(a[k:k+SR//30].astype(float)**2) for k in range(0,len(a),SR//30)])/32768;f['env']=[round(float(min(1,v*4)),2) for v in m]
    g=.8 if i+1<len(F) and F[i+1]['cap']!=f['cap'] else .12;o+=[a,np.zeros(int(g*SR),np.int16)];T+=d+g
o.append(np.zeros(3*SR,np.int16));T+=3
subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-',sys.argv[1]],input=np.concatenate(o).tobytes(),check=True)
json.dump(dict(dur=round(T,3),caps=C,falas=F),open(sys.argv[2],'w'),ensure_ascii=False);print(len(F),'falas',round(T,1),'s, partes',cap)
