"""Prepara src/fotos/*.jpg e src/fotos.json. Uso: fotos.py <pasta com os downloads>"""
import sys,json,os
from PIL import Image,ImageFilter,ImageOps
Image.MAX_IMAGE_PIXELS=None
D=sys.argv[1];O='src/fotos'
AN='Arquivo Nacional';GB='Governo do Brasil';DP=' / domínio público'
# chave: (nome na tarja, cargo, credito)
T={'getulio':('Getúlio Vargas','Presidente, 1930–45 e 1951–54',GB+DP),'jk':('Juscelino Kubitschek','Presidente, 1956–1961',GB+DP),'janio':('Jânio Quadros','Presidente em 1961',GB+DP),'jango':('João Goulart','Presidente, 1961–1964',GB+DP),
'brizola':('Leonel Brizola','Governador do Rio Grande do Sul',''),'legalidade':('Campanha da Legalidade','Porto Alegre, 1961',''),'castelo':('Castelo Branco','Presidente, 1964–1967',GB+DP),'costa':('Costa e Silva','Presidente, 1967–1969',GB+DP),'medici':('Emílio Médici','Presidente, 1969–1974',GB+DP),'geisel':('Ernesto Geisel','Presidente, 1974–1979',GB+DP),'figueiredo':('João Figueiredo','Presidente, 1979–1985',GB+DP),
'herzog':('Vladimir Herzog','Jornalista, 1937–1975','Comissão da Verdade de SP / CC BY 4.0'),'tancredo':('Tancredo Neves','Eleito em janeiro de 1985',''),'sarney':('José Sarney','Presidente, 1985–1990',''),
'tanques':('Brasília, abril de 1964','Tanque em frente ao Congresso Nacional','Arquivo Público do DF, via Agência Senado'+DP),'ai5-1':('','',AN+DP),'dou64':('','','Diário Oficial, 9 de abril de 1964'+DP)}
EX={'tanques':dict(fy=.95,cy=560),'ai5-1':dict(y=.139,m=[.23,.127,.64,.022])}
if os.path.exists('fotos-extra.json'):
    j=json.load(open('fotos-extra.json'));T.update({k:tuple(v) for k,v in j['T'].items()});EX.update(j['EX'])
R={}
for k,(n,s,c) in T.items():
    p=next((x for x in(f'{D}/t-{k}',f'{D}/{k}.jpg') if os.path.exists(x)),None)
    if not p: print('falta',k);continue
    i=ImageOps.exif_transpose(Image.open(p)).convert('RGB');w,h=i.size
    if w<900: i=i.resize((900,round(h*900/w)),Image.LANCZOS)
    i.thumbnail((2000,2600));i.save(f'{O}/{k}.jpg',quality=90)
    b=ImageOps.fit(i,(480,270)).filter(ImageFilter.GaussianBlur(9)).point(lambda v:v*.55);b.save(f'{O}/{k}-b.jpg',quality=80)
    R[k]=dict(w=i.width,h=i.height,nome=n,sub=s,cred=('Foto: ' if n else 'Documento: ')+c,**EX.get(k,{}))
json.dump(R,open('src/fotos.json','w'),ensure_ascii=False,indent=0);print(len(R),'prontas')
