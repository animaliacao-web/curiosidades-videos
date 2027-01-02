"""Prepara src/fotos e src/fotos.json. Uso: fotos.py <pasta dos downloads>"""
import json,sys
from PIL import Image
D=sys.argv[1]+'/';W='via Wikimedia Commons'
# chave: arquivo, corte (0-1), tarja, sub, credito, altura do zoom em %
T={'capitolio':('capitolio',(.08,.02,.92,1),'Congresso dos EUA','Capitólio, Washington','Martin Falbisoner / CC BY-SA 3.0',58),
'chip':('chip',(.14,.04,.98,.98),'Nvidia H100','Placa de inteligência artificial','Geekerwan / CC BY 3.0',45),
'trump':('trump',(0,.02,1,.8),'Donald Trump','Presidente dos Estados Unidos','Daniel Torok, Casa Branca / domínio público',55),
'terras':('terras',(0,.06,1,1),'Terras raras','Óxidos usados na indústria','Peggy Greb, USDA / domínio público',60),
'caca':('caca',(0,0,1,.95),'Caça F-35','Usa ímãs de terras raras','Força Aérea dos EUA / domínio público',45)}
R={}
for k,(a,c,n,s,cr,cy) in T.items():
    i=Image.open(D+a+'.jpg').convert('RGB');w,h=i.size;i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)));i.save(f'src/fotos/{k}.jpg',quality=91);R[k]=dict(w=i.width,h=i.height,nome=n,sub=s,cred=f'Foto: {cr}, {W}',cy=cy)
json.dump(R,open('src/fotos.json','w'),ensure_ascii=False,indent=0);print({k:(v['w'],v['h']) for k,v in R.items()})
