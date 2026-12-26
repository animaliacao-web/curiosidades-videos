"""Prepara src/fotos e src/fotos.json. Uso: fotos.py <pasta dos downloads>"""
import json,sys
from PIL import Image
D=sys.argv[1]+'/';W='via Wikimedia Commons'
# chave: arquivo, corte (0-1), tarja, sub, credito, altura do zoom em %
T={'congresso':('congresso',(0,0,1,1),'Congresso Nacional','Brasília','P - A - S / CC BY-SA 2.0',45),
'tropa':('s1',(.1,.2,.98,.98),'Exército Brasileiro','Dia do Exército, Brasília, abril de 2022','MCTI / CC BY 2.0',62),
'tanque':('tanque',(0,.05,1,1),'Leopard 1 do Exército','Dia do Exército, Brasília, abril de 2022','MCTI / CC BY 2.0',62),
'tanque2':('s2',(.08,.15,.86,.78),'Leopard 1','6ª Divisão de Exército, fevereiro de 2020','Vice-Presidência da República / CC BY 2.0',50),
'gripen':('gripen',(0,0,1,1),'F-39 Gripen da FAB','Setembro de 2020','Anderson Soares, FAB / CC BY-SA 4.0',58),
'pastel':('pastel',(0,.03,.98,.97),'','','Avelludo / CC BY-SA 4.0',46),
'const':('const',(0,0,1,1),'Constituição de 1988','Ulysses Guimarães, outubro de 1988','Arquivo ABr / CC BY 3.0 BR',30),
'amazonia':('amazonia',(0,0,1,1),'Floresta Amazônica','Vista aérea, 2009','lubasi / CC BY-SA 2.0',50)}
R={}
for k,(a,c,n,s,cr,cy) in T.items():
    i=Image.open(D+a+'.jpg').convert('RGB');w,h=i.size;i=i.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)));i.save(f'src/fotos/{k}.jpg',quality=91);R[k]=dict(w=i.width,h=i.height,nome=n,sub=s,cred=f'Foto: {cr}, {W}',cy=cy)
i=Image.open('../ep05-ditadura/src/fotos/constit.jpg');i.save('src/fotos/constit.jpg',quality=91);R['constit']=dict(w=i.width,h=i.height,nome='Constituição de 1988',sub='Página de assinaturas',cred='Documento: Arquivo Nacional / domínio público',cy=30)
json.dump(R,open('src/fotos.json','w'),ensure_ascii=False,indent=0);print({k:(v['w'],v['h']) for k,v in R.items()})
