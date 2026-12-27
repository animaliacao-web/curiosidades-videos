import base64,json,os,sys,urllib.request
k=os.environ['GEMINI_API_KEY'].strip()
b=base64.b64encode(open(sys.argv[1],'rb').read()).decode()
for m in ['gemini-3.6-flash','gemini-3.5-flash']:
    try:
        r=urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',json.dumps(dict(contents=[dict(parts=[dict(inline_data=dict(mime_type='audio/mp3',data=b)),dict(text='Transcreva fielmente este áudio em português, uma fala por linha, inclusive palavrões. Não corrija nada. No fim, diga se alguma palavra saiu cortada ou estranha.')])])).encode(),{'x-goog-api-key':k,'Content-Type':'application/json'})
        print(json.load(urllib.request.urlopen(r,timeout=100))['candidates'][0]['content']['parts'][0]['text']);break
    except Exception as e:print(m,str(e)[:100])
