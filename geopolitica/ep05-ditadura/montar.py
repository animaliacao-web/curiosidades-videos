"""Monta a voz do video inteiro e a linha do tempo. Uso: montar.py <saida.wav> <tempo.json>"""
import json,subprocess,sys,re
import numpy as np
from concurrent.futures import ThreadPoolExecutor
exec(open('juntar.py').read().split("K={")[0].replace('cap=int(sys.argv[1]);','').split('import json,subprocess,sys\n')[1])
R4={'NEGADO!':0,'FATO! FATO! FATO!':1,'NÃO!':2,'Fato.':3}
K={q:iter([(n,x) for n in sorted(V) if n.startswith(q.lower()) for x in V[n]]) for q in('CAR','POM')}
F=[];c=0
for l in open('falas-20min.txt'):
    l=l.strip()
    if l[0]=='#': c+=1;tit=re.sub(r'^# CAPÍTULO \d+: ?','',l);continue
    q,t=l.split(': ',1)
    n,(a,b)=('cri5',V['cri5'][0]) if t=='PRÓXIMO!' else ('cri4',V['cri4'][R4[t]]) if q=='CRI' and t in R4 else ('cri1',V['cri1'][GRITO[t]]) if q=='CRI' else next(K[q])
    F.append(dict(cap=c,tit=tit,q=q.lower(),t=t,n=n,x=[a,b]))
for f in F:
    if f['t'].startswith('E sabe qual'): f['n'],f['x']='ajuste1',[.05,6.1]  # sem 'passou vinte minutos'
assert all(next(k,None) is None for k in K.values()),'sobrou audio'
def le(f):
    a,b=f['x'];g=-22 if f['t']=='Fato.' else -16
    af=f'atrim={max(0,a-.05):.3f}:{b+.1:.3f},asetpts=N/SR/TB,aresample={SR},loudnorm=I={g}:TP=-2,aresample={SR}'
    return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f"voz/{f['n']}.mp3",'-af',af,'-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16)
A=list(ThreadPoolExecutor(4).map(le,F));o=[];T=.35;ant=0
def sil(s): global T;o.append(np.zeros(int(s*SR),np.int16))
sil(T);caps=[]
for i,(f,x) in enumerate(zip(F,A)):
    if f['cap']!=ant:
        if ant: sil(.5);T+=.5
        if f['cap']>1: caps.append([f['cap'],round(T,3),f['tit']]);sil(2.4);T+=2.4
        ant=f['cap']
    d=len(x)/SR;f['a']=round(T+.05,3);f['b']=round(T+d-.08,3);o.append(x);T+=d
    g=.75 if f['cap']==7 else .4 if f['q']=='cri' else .22;sil(g);T+=g
    m=np.sqrt(np.array([np.mean(x[k:k+SR//30].astype(float)**2) for k in range(0,len(x),SR//30)]))/32768
    f['env']=[round(float(min(1,v*4)),2) for v in m];del f['x'],f['n'],f['tit']
sil(3);T+=3
subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-',sys.argv[1]],input=np.concatenate(o).tobytes(),check=True)
json.dump(dict(dur=round(T,3),caps=caps,falas=F),open(sys.argv[2],'w'),ensure_ascii=False);print(len(F),'falas',round(T,1),'s',caps)
