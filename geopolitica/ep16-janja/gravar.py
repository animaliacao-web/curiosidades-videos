"""Grava as falas do ep. 10 no Google Gemini, um pedido por personagem. Uso: gravar.py car|pom|cri <saida.wav>"""
import base64,json,os,re,sys,urllib.request,urllib.error
q,saida=sys.argv[1:3]
VOZ=dict(car='pt-br-training-9',pom='pt-br-csagent-9',cri='pt-br-tutor-8')
BASE=dict(car='Cachorro general de desenho animado, bobo e exagerado, voz jovem e engraçada, ritmo rápido',pom='Conversa natural e rápida, tom médio, seco e sarcástico, sem drama',cri='Juiz velho e ranzinza de desenho animado, furioso, gritando a sentença')
C=[]
for n,e,f in re.findall(r'^(CARAMELO|POMBO|CARIMBO): (?:\[(.*?)\] )?(.*)$',open('roteiro.md').read().split('## Checagem')[0],re.M):
    if dict(CARAMELO='car',POMBO='pom',CARIMBO='cri')[n]==q:C.append(dict(type='text',text=f.strip()+' <long pause>',annotations=[dict(type='speech_metadata',style=BASE[q]+('; '+e if e else ''))]))
c=dict(model='gemini-3.8-flash-tts',input=[dict(type='user_input',content=C)],response_format=dict(type='audio'),generation_config=dict(speech_config=[dict(voice=VOZ[q])]))
k=os.environ['GEMINI_API_KEY'].strip()
try:j=json.load(urllib.request.urlopen(urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',json.dumps(c).encode(),{'x-goog-api-key':k,'Content-Type':'application/json'}),timeout=280))
except urllib.error.HTTPError as e:raise SystemExit(f'{q} HTTP {e.code}: '+e.read().decode()[:500].replace(k,'[oculta]'))
d=[x['data'] for s in j.get('steps',[]) for x in s.get('content',[]) if x.get('type')=='audio' and x.get('data')]
if not d:raise SystemExit(q+' sem audio')
for i,x in enumerate(d):open(saida if not i else saida.replace('.wav',f'-{i}.wav'),'wb').write(base64.b64decode(x))
print(q,len(C),'falas,',len(d),'audio(s)')
