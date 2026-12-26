"""Corta as gravacoes em uma fala por arquivo e grava voz/falas.json. Uso: cortar.py <pasta com car.wav pom.wav cri.wav>"""
import json,re,sys,wave,numpy as np
D=sys.argv[1]+'/';BL=dict(zip(('car','pom','cri'),re.findall(r'```\n(.*?)\n```',open('falas-para-gravar.md').read(),re.S)));O={}
# pausa (numero de ordem) em que cada fala termina; None = pausas longas, em ordem
FIM=dict(car=[i for i in range(19) if i not in(17,18)],pom=[0,2,4,6,9,12,15,19,20,23,24,27],cri=[1,3,4,5])
for q in FIM:
    w=wave.open(D+q+'.wav');r=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);h=r//100
    d=20*np.log10(np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])/32768+1e-6);g=[];s=None
    for i,v in enumerate(list(d)+[0]):
        if v<-42:s=i if s is None else s
        else:
            if s is not None and i-s>=35:g.append((s/100,i/100))
            s=None
    ini=0;L=[]
    fim=[g[i] for i in FIM[q]]
    T=[re.sub(r'\[\w+\]\s*','',f).strip() for f in BL[q].split('[long pause]')];assert len(T)==len(fim)+1,(q,len(T),len(fim),len(g))
    u=len(d)/100
    if g[-1][1]>u-.05:u=g[-1][0]
    for t,(a,b) in zip(T,fim+[(u,u)]):L.append(dict(t=t,a=round(max(0,ini-.06),2),b=round(a+.14,2)));ini=b
    O[q]=L
json.dump(O,open('voz/falas.json','w'),ensure_ascii=False,indent=0)
