"""Junta as falas do ElevenLabs na ordem do roteiro. Uso: juntar.py <capitulo> <saida.mp3> (cortes em voz/cortes.json)"""
import json,subprocess,sys
V=json.load(open('voz/cortes.json'));cap=int(sys.argv[1]);SR=44100
GRITO={'EU CARIMBO!':0,'EU TENHO UM CARIMBO PRA ISSO TAMBÉM!':1,'DEMITIDO!':2,'FATO!':3,'DISCUTÍVEL!':4,'GOLPE! FATO!':5,'PEDIDO NEGADO!':6,'APROVADO!':7,'MUITO BEM!':8,'SILÊNCIO NO TRIBUNAL!':9}
K={q:iter([(n,x) for n in sorted(V) if n.startswith(q.lower()) for x in V[n]]) for q in('CAR','POM')}
c=0;o=b''
for l in open('falas-20min.txt'):
    l=l.strip()
    if l[0]=='#': c+=1;continue
    if c>cap: break
    q,t=l.split(': ',1)
    if q=='CRI':
        if c!=cap: continue
        if t not in GRITO: print('FALTA GRAVAR',t);continue
        n,(a,b)='cri1',V['cri1'][GRITO[t]]
    else: n,(a,b)=next(K[q])
    if c<cap: continue
    af=f'atrim={max(0,a-.05):.3f}:{b+.1:.3f},asetpts=N/SR/TB,aresample={SR},loudnorm=I=-16:TP=-2,aresample={SR}'
    x=subprocess.run(['ffmpeg','-v','error','-i',f'voz/{n}.mp3','-af',af,'-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
    print(q,round(len(x)/2/SR,1),t[:45]);o+=x+bytes(int(.22*SR)*2)
subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',sys.argv[2]],input=o,check=True);print('total',round(len(o)/2/SR,1))
