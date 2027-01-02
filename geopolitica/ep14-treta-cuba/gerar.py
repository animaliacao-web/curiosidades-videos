"""Gera src/video.html (1080x1920) a partir do ep. 8. A briga politica no Brasil sobre Cuba."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 14: a briga no Brasil sobre o ataque a Cuba.")
bl("const CAM=","const cam=","""const CUB=[2000,2098,2.7],BRA=[2540,2790,.72],LAT=[2180,2560,.42],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(3),...BRA],[P(5),2640,2740,1.1],[P(5,'e vai'),2500,2500,.5],[P(7),...BRA],[P(9),...CUB],[P(11),...LAT],[P(13),...CUB],[P(16),...LAT]];
const FO=[];
const ZO=[[0,P(0,'e a briga'),'car',1],[P(0,'e a briga'),N(0),'car',0],[P(2),N(2),'car',2],[P(4),N(4),'car',1],[P(6),P(6,'manda'),'car',3],[P(6,'manda'),N(6),'car',0],[P(8),N(8),'car',2],[P(10),P(10,'e eu'),'car',1],[P(10,'e eu'),N(10),'car',0],[P(15),N(15),'car',3],[P(17),P(17,'já sei'),'car',2],[P(17,'já sei'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'e a briga'),'*BOMBARDEARAM* CUBA!'],[P(0,'e a briga'),N(0),'E A BRIGA É *NO BRASIL!*'],[P(1),P(1,'caiu postagem'),'AQUI *NÃO CAIU* BOMBA'],[P(1,'caiu postagem'),N(1),'CAIU *POSTAGEM*'],[P(2),N(2),'QUEM *ATIROU* PRIMEIRO?!'],[P(3),N(3),'QUEM *CONDENOU*'],[P(4),N(4),'E O *LULA?*'],[P(5),P(5,'e vai'),'REUNIÃO DE *EMERGÊNCIA*'],[P(5,'e vai'),N(5),'CARTA PRA *ONU*'],[P(6),P(6,'manda'),'UMA *CARTA?!*'],[P(6,'manda'),N(6),'MANDA POR *SEDEX!*'],[P(7),N(7),'QUEM *COMEMOROU*'],[P(8),N(8),'E O *NIKOLAS?*'],[P(9),N(9),'*IRONIZOU*'],[P(10),P(10,'e eu'),'O EXÉRCITO *SOU EU!*'],[P(10,'e eu'),N(10),'NEM ATÉ A *PADARIA!*'],[P(11),N(11),'O QUE DIZ O *GOVERNO*'],[P(13),N(13),'O QUE DIZ A *DIREITA*'],[P(15),N(15),'QUEM TÁ *CERTO?!*'],[P(16),N(16),'CABEM *AS DUAS*'],[P(17),P(17,'já sei'),'NA MINHA *NÃO CABE!*'],[P(17,'já sei'),N(17),'NO GRUPO DA *FAMÍLIA!*'],[P(19),P(19,'comenta'),'TÁ COM *QUEM?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['EDINHO SILVA, PRESIDENTE DO PT',540,1125,P(3,'e o pres')+.3,N(3),.8],['ANUNCIADA POR CELSO AMORIM',540,1125,P(5,'e vai')+.3,N(5),.8],['EDUARDO BOLSONARO, EM RESUMO',540,1125,P(7,'eduardo')+.3,N(7),.8],['POST DE NIKOLAS FERREIRA',540,1125,P(9)+.4,N(9),.8],['MINISTRO JOSÉ GUIMARÃES, EM RESUMO',540,1125,P(11)+.4,N(11),.76]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=(t>P(11)-.3&&t<N(11)?area('LA',t,P(11,'atacar cuba'),'#1e9b45',z,N(11),.75):'')+area('BR',t,-9,'#2f8f3c',z,999,.62)+area('US',t,-9,'#2f62a8',z,999,.55)+area('CU',t,-9,'#c4123a',z,999,.95,.5)+[...(z<1?[['EUA',1690,1700,120]]:[]),['BRASIL',2560,2760,t>P(11)&&t<N(11)||t>P(16)?170:130],['MÉXICO',1540,2030,44]].map(n=>nome(...n)).join('')+(z>1?nome('CUBA',2030,2160,34):nome('CUBA',2030,2190,56))}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'caiu postagem');o+=t<c?I(CB.bomba,540,700,1.6,P(1),c)+I(CB.xis,540,700,1.6,P(1,'não'),c):ate(11).map(i=>{const y=lp(-150,1000,cl((t-c-i*.05)/.5))-(i%4)*200;return y<-100?'':D1(0,170+(i*263)%760,y,1.05,TR.mini(i%2?AZ:VD))}).join('')}
  if(em(P(3),N(3))){const c=P(3,'e o pres');o+=t<c?I(CB.doc('NOTA','CONDENA','!'),540,740,1.4,P(3),c):I(TR.post(AZ,['O ATAQUE','“É CRIMINOSO”'],108),540,740,1.12,c,N(3))}
  if(em(P(5),N(5))){const c=P(5,'e vai');if(t<c)o+=I(TR.mesa,540,820,1.1,P(5),c);else{const k=io((t-c-.3)/1.3);o+=I(CB.onu,800,540,1.05,c,N(5))+D1(0,lp(260,700,k),lp(960,700,k)-Math.sin(k*Math.PI)*120,lp(1,.62,k),TR.carta)}}
  if(em(P(7),N(7))){const c=P(7,'eduardo');o+=t<c?ate(4).map(i=>D1(0,160+i*253,850-Math.abs(Math.sin(t*7+i))*70,1.05*(pop((t-P(7)-i*.1)/.25)||.01),JG.gente(i))).join('')+ate(26).map(i=>`<rect x="${(i*167)%1040}" y="${330+(i*131+(t-P(7))*420)%720}" width="24" height="34" fill="${['#ffc400','#1e9b45','#1f5fb0','#fff'][i%4]}" stroke="#2b0412" stroke-width="5" transform="rotate(${i*40+t*160} ${(i*167)%1040+12} ${347+(i*131+(t-P(7))*420)%720})"/>`).join(''):I(TR.post(VD,['CAMINHO PRA','LIBERDADE'],112),540,740,1.12,c,N(7))}
  if(em(P(9),N(9)))o+=I(TR.post(VD,['“EXÉRCITO DO LULA','VAI DEIXAR CUBA','NA MÃO?”'],84),540,740,1.16,P(9)+.1,N(9));
  if(em(P(11),N(11)))o+=placa('“SOBERANIA”',540,640,120,P(11,'soberania'),N(11));
  if(em(P(13),N(13))){const c=P(13,'e que o');o+=I(CB.bcuba(),540,t<c?720:520,t<c?1.5:1,P(13),N(13))+(t<c?I(TR.cadeado,540,740,1.25,P(13,'ditadura'),c):ate(4).map(i=>D1(0,170+i*247,930-Math.abs(Math.sin(t*5+i))*26,.85*(pop((t-c-i*.1)/.25)||.01),JG.gente(i))).join(''))}
  if(em(P(16),N(16))){const b=P(16,'e achar');o+=I(TR.cabeca,540,790,.95,P(16),N(16))+placa('CUBA É DITADURA',540,410,92,P(16,'cuba'),N(16))+placa('A BOMBA FOI ERRADA',540,1030,92,b,N(16),'#fff')}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<P(0,'e a briga'))v=J(CB.bomba,170,1610,1.2,.1)+J(CB.bcuba(),540,1640,1.15,P(0,'cuba')-.3)+J(CB.bomba,910,1610,1.2,.2);
  else if(t<N(0))v=J(TR.mini(AZ),260,1640,1.5,P(0,'e a briga'))+J(TR.mini(VD),820,1640,1.5,P(0,'e a briga')+.15);
  else if(t<N(2))v=J(TR.mini(AZ),260,1640,1.5,P(2))+J(TR.mini(VD),820,1640,1.5,P(2)+.15);
  else if(t<N(4))v=J(TR.mesa,540,1660,.8,P(4));
  else if(t<P(6,'manda'))v=J(TR.carta,290,1640,.95,P(6))+J(CB.caca,810,1640,1.1,P(6,'contra'));
  else if(t<N(6))v=J(TR.caixa,540,1640,1.15,P(6,'manda'));
  else if(t<N(8))v=J(TR.mini(VD),540,1640,1.7,P(8));
  else if(t>=P(10,'e eu')&&t<N(10))v=J(TR.pao,540,1640,1.3,P(10,'e eu'));
  else if(t>=P(15)&&t<N(15))v=J(TR.mini(AZ),260,1640,1.5,P(15))+J(TR.mini(VD),820,1640,1.5,P(15)+.15);
  else if(t>=P(17,'já sei')&&t<N(17))v=J(TR.cel(1+Math.floor((t-P(17,'já sei'))/.6)),540,1640,.82,P(17,'já sei'));
  else if(t>=P(19)&&t<P(19,'comenta'))v=J(TR.mini(AZ),260,1640,1.5,P(19,'quem condenou'))+J(TR.mini(VD),820,1640,1.5,P(19,'quem comemorou'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(12,'a cons')&&t<N(12))ti+=etq(['CONSTITUIÇÃO, ARTIGO 4º',540,1420,P(12,'a cons'),N(12),.9],t);
 if(cri&&t>P(14,'cuba')&&t<N(14))ti+=etq(['PARTIDO ÚNICO NA CONSTITUIÇÃO CUBANA',540,1420,P(14,'cuba'),N(14),.72],t);""")
open('src/video.html','w').write(t)
