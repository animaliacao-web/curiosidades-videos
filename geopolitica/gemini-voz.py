"""Voz pelo Google Gemini. Uso: gemini-voz.py <saida.wav> <voz> <estilo> <texto> [modelo]. A chave vem de GEMINI_API_KEY e nunca e exibida.
Sem repeticao automatica: cada pedido conta no limite diario gratuito (10 por modelo, 3 por minuto, visto em dez/2026)."""
import base64,json,os,sys,urllib.request,urllib.error
def falar(saida,voz,estilo,texto,modelo='gemini-3.8-flash-lite-tts'):
    c=dict(model=modelo,input=[dict(type='user_input',content=[dict(type='text',text=texto,annotations=[dict(type='speech_metadata',style=estilo)])])],response_format=dict(type='audio'),generation_config=dict(speech_config=[dict(voice=voz)]))
    r=urllib.request.Request('https://generativelanguage.googleapis.com/v1beta/interactions',json.dumps(c).encode(),{'x-goog-api-key':os.environ['GEMINI_API_KEY'].strip(),'Content-Type':'application/json'})
    try:j=json.load(urllib.request.urlopen(r,timeout=280))
    except urllib.error.HTTPError as e:raise SystemExit(f'HTTP {e.code}: '+e.read().decode()[:600].replace(os.environ['GEMINI_API_KEY'].strip(),'[oculta]'))
    d=[x['data'] for s in j.get('steps',[]) for x in s.get('content',[]) if x.get('type')=='audio' and x.get('data')]
    if len(d)!=1:raise SystemExit('sem audio valido: '+str(list(j))[:300])
    open(saida,'wb').write(base64.b64decode(d[0]));print('ok',saida,flush=True)
if __name__=='__main__':falar(*sys.argv[1:])
