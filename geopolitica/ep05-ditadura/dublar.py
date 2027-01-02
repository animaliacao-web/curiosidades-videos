"""Dublagem gratis (Kokoro-82M, Apache 2.0, voz sintetica). Uso: dublar.py <pasta do modelo> <pasta de saida> <parte> <partes>"""
import sys,os,re,subprocess
import numpy as np,soundfile as sf,onnxruntime as ort
from kokoro_onnx import Kokoro
D=os.path.dirname(os.path.abspath(__file__));M,OUT=sys.argv[1:3];P,N=int(sys.argv[3]),int(sys.argv[4]);os.makedirs(OUT,exist_ok=True)
o=ort.SessionOptions();o.intra_op_num_threads=4//N
K=Kokoro.from_session(ort.InferenceSession(f'{M}/model.onnx',o,providers=['CPUExecutionProvider']),f'{M}/v.npz')
FALA=[('AI-5','á í cinco'),('ABC','á bê cê'),('Goulart','Gulár'),('Herzog','Rérzog'),('Geisel','Gáizel'),('Brother Sam','Bróder Sém'),('videogame','videogueime'),('fake','fêique'),('show','xôu'),('Riocentro','Rio Centro'),('marqueteiro','marketeiro')]
VOZ={'CAR':('pm_alex',1.0,1.17),'POM':('pm_santa',1.02,.90),'CRI':('pm_alex',.95,.80)}
c=0;F=[]
for l in open(f'{D}/falas-20min.txt'):
    l=l.strip()
    if l[0]=='#': c+=1
    else: F.append((c,l[:3],l[5:]))
for i,(c,q,t) in enumerate(F):
    f=f'{OUT}/{i:03d}-c{c:02d}-{q.lower()}.wav'
    if i%N!=P or os.path.exists(f): continue
    for a,b in FALA: t=t.replace(a,b)
    t=re.sub(r'\b[A-ZÀ-Ú]{2,}\b',lambda m:m[0].lower(),t)
    v,vel,tom=VOZ[q];serio=c==7
    x,r=K.create(t,voice=v,speed=vel*(.94 if serio else 1),lang='pt-br');sf.write(f+'.t.wav',x,r)
    af=f'asetrate={r}*{tom},aresample=48000,atempo={1/tom*(1.06 if q=="CAR" else 1):.4f}'
    if q=='CRI' and not serio: af+=',volume=9dB,asoftclip=type=tanh:threshold=0.6,highpass=f=120'
    af+=',silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-2,aresample=48000'
    subprocess.run(['ffmpeg','-y','-v','error','-i',f+'.t.wav','-af',af,'-ac','1',f],check=True);os.remove(f+'.t.wav');print(i,q,flush=True)
