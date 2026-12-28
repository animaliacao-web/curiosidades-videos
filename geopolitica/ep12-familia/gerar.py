"""Gera src/video.html (1080x1920) a partir do ep. 8. Parentes no secretariado."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as FM from './familia.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 12: o governador e a familia.")
bl("const CAM=","const cam=","""const SE=[3302,1105,3],PR=[2690,1720,1.9],MG=[2950,1440,1.25],BRA=[2700,1300,.6];
const CAM=[[0,...SE],[P(1),...SE],[P(3),...BRA],[P(3,'no paraná'),...PR],[P(5),...BRA],[P(6),...MG],[P(11),...BRA],[P(15),2841,1341,1]];
const FO=[];
const ZO=[[0,P(0,'o pai')+0,'car',1],[P(0,'o pai'),N(0),'car',0],[P(2),P(2,'isso'),'car',3],[P(2,'isso'),N(2),'car',0],[P(4),P(4,'e o cach'),'car',1],[P(4,'e o cach'),N(4),'car',2],[P(7),N(7),'car',2],[P(10),N(10),'car',1],[P(12),N(12),'car',3],[P(16),N(16),'car',2],[P(18),P(18,'minha mãe'),'car',0],[P(18,'minha mãe'),N(18),'car',2],[P(20),P(20,'comenta'),'car',0],[P(20,'comenta'),F[20].b+.35,'car',1]];
const TI=[[0,P(0,'o pai'),'BOTOU A *FAMÍLIA!*'],[P(0,'o pai'),N(0),'PAI, ESPOSA *E PRIMO!*'],[P(1),P(1,'o pai'),'FOI EM *SERGIPE*'],[P(1,'o pai'),N(1),'O *TIME* DA CASA'],[P(2),P(2,'isso'),'*GOVERNO...*'],[P(2,'isso'),N(2),'OU *ALMOÇO* DE DOMINGO?'],[P(3),P(3,'no paraná'),'*NÃO* É SÓ LÁ'],[P(3,'no paraná'),N(3),'MORO: *A ESPOSA*'],[P(4),P(4,'e o cach'),'E O *CACHORRO?!*'],[P(4,'e o cach'),N(4),'NINGUÉM *CHAMA?!*'],[P(5),N(5),'SEM *CURRÍCULO*'],[P(6),P(6,'pra uma'),'CLEITINHO: *O GÊMEO*'],[P(6,'pra uma'),N(6),'PRA *FISCALIZAR* O GOVERNO'],[P(7),N(7),'*QUAL* É O GOVERNADOR?!'],[P(8),P(8,'disse'),'O IRMÃO *RECUSOU*'],[P(8,'disse'),N(8),'VAI SER *DEPUTADO*'],[P(10),N(10),'MAS *PODE?!*'],[P(11),P(11,'chama'),'CARGO COMUM: *NÃO*'],[P(11,'chama'),N(11),'ISSO É *NEPOTISMO*'],[P(12),N(12),'*PRENDE* TODO MUNDO!'],[P(13),P(13,'hoje'),'CARGO *POLÍTICO*'],[P(13,'hoje'),N(13),'*NÃO* É ILEGAL'],[P(15),P(15,'até'),'O *SUPREMO* DE NOVO'],[P(15,'até'),N(15),'POR ENQUANTO: *5 A 3*'],[P(16),N(16),'QUEM FEZ *OS GOLS?!*'],[P(17),P(17,'moro'),'FALTAM *2 VOTOS*'],[P(17,'moro'),P(17,'o governo'),'O QUE *MORO* DIZ'],[P(17,'o governo'),N(17),'SERGIPE *NÃO RESPONDEU*'],[P(18),P(18,'minha mãe'),'*MEU* GOVERNO!'],[P(18,'minha mãe'),N(18),'SÓ GENTE *DE CASA!*'],[P(20),P(20,'comenta'),'E *VOCÊ,* CHAMAVA?'],[P(20,'comenta'),F[20].b+.35,'*COMENTA* AÍ!']];
const ET=[['GOVERNO 2027-2030',540,1125,P(1,'o pai')+.3,N(1),.8],['GOVERNO QUE COMEÇA EM 2027',540,1125,P(3,'sergio')+.3,N(3),.8],['GOVERNADOR ELEITO DE MINAS',540,1125,P(6)+.4,P(6,'pra uma'),.8],['SÚMULA 13 DO STF, DE 2008',540,1125,P(11,'o supremo')+.3,N(11),.8],['MINISTRO E SECRETÁRIO',540,1125,P(13)+.5,P(13,'hoje'),.8],['PLACAR PARCIAL, DEZEMBRO DE 2026',540,1125,P(15,'até')+.4,N(15),.75]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  const eS=(k,a,b)=>t>=a-.3&&t<b?area(k,t,a-.4,'#c4123a',z,999,.88,.5):'';
  h+=area('BR',t,-9,'#e8b51c',z,999,.5)+NM.map(n=>nome(...n)).join('')+eS('eSE',P(1),N(1))+eS('ePR',P(3,'no paraná'),N(3))+eS('eMG',P(6),N(8))}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const a=P(1,'o pai'),b=P(1,'a esposa'),c=P(1,'e o primo');o+=t<a?'':I(FM.pai,200,740,1.05,a,N(1))+I(FM.crach('PAI','CASA CIVIL'),200,1020,1,a+.1,N(1))+I(FM.mulher(1),540,740,1.05,b,N(1))+I(FM.crach('ESPOSA','ASSIST. SOCIAL'),540,1020,1,b+.1,N(1))+I(FM.primo,880,740,1.05,c,N(1))+I(FM.crach('PRIMO','SAÚDE'),880,1020,1,c+.1,N(1))}
  if(em(P(3,'no paraná'),N(3))){const a=P(3,'no paraná'),b=P(3,'a esposa');o+=I(FM.gov,300,740,1.15,a,N(3))+I(FM.crach('MORO','GOVERNADOR'),300,1030,1.05,a+.1,N(3))+I(FM.mulher(0),780,740,1.15,b,N(3))+I(FM.crach('ESPOSA','ÁREA SOCIAL'),780,1030,1.05,b+.1,N(3))}
  if(em(P(5),N(5)))o+=I(FM.curr,540,760,1.25,P(5),N(5),-3);
  if(em(P(6),N(6))){const b=P(6,'o irmão'),c=P(6,'pra uma');o+=t<c?I(FM.gov,300,760,1.2,P(6),c)+I(FM.crach('CLEITINHO','GOVERNADOR'),300,1040,1.05,P(6)+.1,c)+I(NT.terno('#2b3350'),780,760,1.2,b,c)+I(FM.crach('IRMÃO','GÊMEO'),780,1040,1.05,b+.1,c):I(FM.pasta(['SECRETARIA','ANTICORRUPÇÃO']),540,760,1.4,c,N(6))}
  if(em(P(8),N(8))){const c=P(8,'disse'),k=cl((t-c)/1.4);o+=t<c?I(NT.terno('#2b3350'),300,790,1.25,P(8),c)+I(NT.balao('CONVITE','NÃO, VALEU','#c4123a'),600,500,.95,P(8,'o irmão'),c):I(NT.arvore&&obj.brasilia,700,640,1.25,c,N(8))+D1(0,lp(150,480,k),880+Math.abs(Math.sin(t*9))*-16,1,NT.terno('#2b3350'))+D1(0,lp(150,480,k)+130,980,.5,JG.maleta)}
  if(em(P(11),N(11))){const c=P(11,'chama');o+=t<c?I(JG.gente(0),310,760,1.2,P(11),c)+I(FM.crach('PARENTE','CARGO COMUM'),310,1040,1.05,P(11)+.1,c)+I(GR.contra,310,760,1.3,P(11,'não.'),c)+placa('2008',770,740,190,P(11,'desde'),c):placa('NEPOTISMO',540,620,150,c,N(11))+placa('= CARGO PRA PARENTE',540,860,90,c+.25,N(11),'#fff')}
  if(em(P(13),N(13))){const c=P(13,'hoje');o+=I(NT.terno('#4a5a48'),t<c?540:270,760,1.2,P(13),N(13))+I(FM.crach('SECRETÁRIO','CARGO POLÍTICO'),t<c?540:270,1040,1.05,P(13)+.1,N(13))+placa('SÓ SER',740,620,110,c,N(13),'#fff')+placa('PARENTE',740,800,110,c+.1,N(13))+placa('HOJE PODE',740,980,120,P(13,'não torna'),N(13),'#3fdc7a')}
  if(em(P(15),N(15))){const c=P(15,'até');o+=t<c?I(NT.martelo,540,760,1.6,P(15),c):I(FM.placa5(Math.min(5,Math.floor((t-c)/.12)),Math.min(3,Math.floor((t-c)/.2))),540,760,1.08,c,N(15))}
  if(em(P(17),N(17))){const c=P(17,'moro'),d=P(17,'o governo');o+=t<c?I(FM.placa5(5,3),540,720,1,P(17)-1,c)+placa('FALTAM 2',540,1010,110,P(17,'faltam'),c):t<d?I(FM.mulher(0),300,790,1.2,c,d)+I(NT.balao('SEGUNDO MORO','TEM EXPERIÊNCIA','#1f5fb0'),600,500,.98,c+.3,d):I(obj.celular||EK.lupa,540,730,1.7,d,N(17))+placa('SEM RESPOSTA',540,1020,110,d+.4,N(17),'#fff')}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<P(0,'o pai'))v=J(FM.gov,540,1650,1.1,P(0,'o gov'));
  else if(t<N(0))v=J(FM.pai,200,1650,.95,P(0,'o pai'))+J(FM.mulher(1),540,1650,.95,P(0,'a esposa'))+J(FM.primo,880,1650,.95,P(0,'e o primo'));
  else if(t<P(2,'isso'))v='';
  else if(t<N(2))v=J(FM.mesa,540,1650,1.15,P(2,'isso'));
  else if(t<N(4))v=J(obj.osso||GR.racao,540,1640,1.4,P(4,'e o cach'));
  else if(t<N(7))v=J(NT.terno('#2b3350'),310,1650,1.05,P(7))+J(NT.terno('#2b3350'),770,1650,1.05,P(7)+.12)+giz('?',540,1720,260,P(7,'quem'),999,'#ffc400');
  else if(t<N(10))v=J(FM.pai,310,1650,1.05,P(10,'parente')-.2)+J(FM.mulher(1),770,1650,1.05,P(10,'parente'));
  else if(t<N(12))v=[FM.pai,FM.mulher(1),FM.primo].map((c,i)=>J(c,220+i*320,1650,.9,P(12)+i*.1)).join('')+D1(0,540,1650,1.5,NT.grade);
  else if(t<N(16))v=J(FM.trave,540,1660,1.35,P(16));
  else if(t>=P(18,'minha mãe')&&t<N(18))v=J(GR.racao,190,1650,.9,P(18,'na ração'))+J(obj.osso||EK.lupa,540,1650,.8,P(18,'no osso'))+J(FM.sofa,875,1660,.85,P(18,'no sofá'));
  else if(t>=P(18)&&t<N(18))v=J(obj.palacio||FM.gov,540,1640,1.1,P(18,'meu gov'));
  else if(t>=P(20)&&t<P(20,'comenta'))v=J(FM.gov,540,1650,1.05,P(20,'se fosse'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
 if(cri&&t>P(9,'essa')&&t<N(9))$('#ov').innerHTML=icon(FM.obra,540,1660,1.05,t,P(9,'essa')+.2,N(9));
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(14,'mas se')&&t<N(14))ti+=etq(['CADA CASO PODE IR PRA JUSTIÇA',540,1420,P(14,'mas se'),N(14),.85],t);""")
open('src/video.html','w').write(t)
