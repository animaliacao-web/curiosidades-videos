"""Corta cada gravacao nas falas do roteiro (programacao dinamica: pausas longas + duracao proporcional ao texto). Uso: cortar.py <pasta>"""
import json,re,sys,wave,numpy as np
D=sys.argv[1]+'/';N=dict(CARAMELO='car',POMBO='pom',CARIMBO='cri');T=dict(car=[],pom=[],cri=[]);O={}
for l in open('roteiro.md').read().split('## Checagem')[0].splitlines():
    m=re.match(r'(CARAMELO|POMBO|CARIMBO): (?:\[.*?\] )?(.*)',l)
    if m:T[N[m[1]]].append(m[2].strip())
for q in T:
    w=wave.open(D+q+'.wav');r=w.getframerate();x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float);h=r//100
    d=20*np.log10(np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)])/32768+1e-6);S=[];s=None
    for i,v in enumerate(list(d)+[-99]):   # trechos com voz
        if v>=-42:s=i if s is None else s
        elif s is not None:
            if S and s-S[-1][1]<18:S[-1][1]=i
            elif i-s>4:S.append([s,i])
            s=None
    n=len(T[q]);k=len(S);ca=[len(t)+4*len(re.findall(r'[.!?,:]',t)) for t in T[q]];voz=sum(b-a for a,b in S);u=voz/sum(ca);I=1e9;C=np.full((n+1,k+1),I);B=np.zeros((n+1,k+1),int);C[0,0]=0
    for i in range(1,n+1):
        for j in range(i,k+1):
            for a in range(i-1,j):
                if C[i-1,a]>=I:continue
                du=sum(y-z for z,y in S[a:j]);dentro=sum(max(0,S[m+1][0]-S[m][1]-45)/100 for m in range(a,j-1));fora=min(1.2,(S[j][0]-S[j-1][1])/100) if j<k else 0
                c=C[i-1,a]+2.2*np.log(du/(ca[i-1]*u))**2+3*dentro-1.5*fora
                if c<C[i,j]:C[i,j]=c;B[i,j]=a
    j=k;L=[]
    for i in range(n,0,-1):a=B[i,j];L.append(dict(t=T[q][i-1],a=round(max(0,S[a][0]/100-.07),2),b=round(S[j-1][1]/100+.14,2)));j=a
    O[q]=L[::-1];print(q,k,'trechos');[print('  %.2f %.2f %.1f'%(z['a'],z['b'],len(z['t'])/(z['b']-z['a'])),z['t'][:60]) for z in O[q]]
json.dump(O,open('voz/falas.json','w'),ensure_ascii=False,indent=0)
