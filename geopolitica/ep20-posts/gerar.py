"""Gera src/video.html (1080x1920) a partir do ep. 8. Pagam pra ler o Trump antes."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';import * as JJ from './justica.js';import * as ND from './novo.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: Pagam pra ler o Trump antes.")
bl("const CAM=","const cam=","""const USA=[1700,1740,.8],NYC=[2100,1680,1.7],WAS=[2040,1720,1.4],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...USA],[P(1),...NYC],[P(4),...USA],[P(6),...WAS],[P(8),...USA],[P(11),...NYC],[P(13),...WAS],[P(14),...USA],[P(16),...NYC],[P(17),...USA]];
const FO=[];
const ZO=[[0,P(0,'pra ler'),'car',1],[P(0,'pra ler'),N(0),'car',0],[P(2),N(2),'car',3],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',1],[P(15),N(15),'car',2],[P(17),P(17,'e você'),'car',1],[P(17,'e você'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'pra ler'),'US$ 100 MIL *POR MÊS*'],[P(0,'pra ler'),N(0),'PRA LER O *TRUMP ANTES!*'],[P(1),P(1,'provavelmente'),'UM *JUIZ* FALOU'],[P(1,'provavelmente'),N(1),'E A *CONSTITUIÇÃO?*'],[P(2),N(2),'E A CONTA DE *LUZ?*'],[P(4),P(4,'vende'),'A *EMPRESA* DA REDE'],[P(4,'vende'),N(4),'VENDE *RAPIDEZ*'],[P(5),N(5),'UMA *SEMANA?*'],[P(6),N(6),'*17* SEGUNDOS'],[P(7),N(7),'QUAL É MEU *NOME?*'],[P(8),P(8,'quem lê'),'UM POST *MEXE* EM TUDO'],[P(8,'quem lê'),N(8),'NEGOCIA *PRIMEIRO*'],[P(9),N(9),'É TIPO *VER A PROVA!*'],[P(11),P(11,'e o juiz'),'JORNALISTAS *PROCESSARAM*'],[P(11,'e o juiz'),N(11),'ACESSO *PRIVILEGIADO*'],[P(12),N(12),'FECHOU A *LOJINHA?*'],[P(13),N(13),'*AINDA* NÃO'],[P(14),P(14,'e o lado'),'“É *COMUM*”'.replace(/[“”]/g,'')],[P(14,'e o lado'),N(14),'E VAI *RECORRER*'],[P(15),N(15),'EU QUERO *VENDER!*'],[P(16),N(16),'VENDER *O QUÊ?*'],[P(17),P(17,'e você'),'MEU *LATIDO!*'],[P(17,'e você'),N(17),'ANTES DO *VIZINHO!*'],[P(19),P(19,'comenta'),'NEGÓCIO OU *SACANAGEM?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['DECISÃO DE 29/12/2026, EM NOVA YORK',540,1125,P(1)+.4,N(1),.74],['SERVIÇO: TRUTH API',540,1125,P(4)+.4,N(4),.8],['OUTRAS FONTES DÃO NÚMERO MENOR',540,1125,P(6)+.4,N(6),.78],['THE INTERCEPT E FREEDOM OF THE PRESS',540,1125,P(11)+.4,N(11),.72],['O SERVIÇO CONTINUA NO AR',540,1125,P(13)+.3,N(13),.8],['VERSÃO DA EMPRESA',540,1125,P(14)+.4,N(14),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('US',t,-9,'#2f62a8',z,999,.55)+(z<1?nome('EUA',1690,1700,120):'')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(obj.martelo,540,720,1.5,P(1),P(1,'provavelmente'))+I(JJ.doc('JUIZ',['PROVAVELMENTE','FERE A','CONSTITUIÇÃO'],AZ),540,760,1.35,P(1,'provavelmente'),N(1));
  if(em(P(4),N(4)))o+=I(ND.fone('POST','NOVO'),320,790,1,P(4),N(4))+I(ND.cron('+').replace('SEGUNDOS','RÁPIDO'),770,780,.95,P(4,'mais rápido')-.1,N(4));
  if(em(P(6),N(6)))o+=I(ND.cron('17'),540,790,1.35,P(6),N(6));
  if(em(P(8),N(8)))o+=I(ND.fone('POST','NOVO'),230,790,.85,P(8),N(8))+I(ND.grafico,745,780,.86,P(8,'o dólar')-.1,N(8));
  if(em(P(11),N(11))){const c=P(11,'e o juiz')-.1;o+=t<c?I(JG.gente(1),320,820,1.3,P(11),c)+I(obj.microfone,770,790,1.2,P(11)+.2,c):I(JJ.doc('JUIZ',['ACESSO','PRIVILEGIADO'],AZ),540,760,1.35,c,N(11))}
  if(em(P(13),N(13)))o+=I(GR.folhinha('JANEIRO','15'),540,760,1.4,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'e o lado')-.1;o+=t<c?I(JJ.doc('EMPRESA',['É COMUM','NO MERCADO']),540,760,1.35,P(14),c):I(JJ.doc('RECURSO',['VAMOS','RECORRER']),540,760,1.35,c,N(14))}
  if(em(P(16),N(16)))o+=placa('O QUÊ?',540,760,190,P(16),N(16));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(ND.fone('POST','NOVO'),540,1650,.72,P(0,'pra ler'));
  else if(t<N(2))v=J(JJ.doc('CONTA',['DE LUZ']),540,1650,.75,P(2,'eu não'));
  else if(t<N(5))v=J(GR.folhinha('UMA','SEM.'),540,1640,.9,P(5,'uma semana')-.1);
  else if(t<N(7))v=J(JJ.nome('NOME: ???',480),540,1640,1.4,P(7,'lembrar'));
  else if(t<N(9))v=J(JJ.doc('PROVA',['RESPOSTA: B']),540,1650,.75,P(9,'é tipo'));
  else if(t<N(12))v=J(JG.loja('POSTS'),540,1640,1.2,P(12));
  else if(t<N(15))v=J(GR.maco,540,1640,1.3,P(15,'então'));
  else if(t<N(17))v=J(ND.latido,540,1640,1,P(17));
  else if(t<P(19,'comenta'))v=J(JJ.nome('NEGÓCIO',400),290,1640,1.2,P(19,'negócio'))+J(JJ.nome('SACANAGEM',460),790,1640,1.1,P(19,'sacanagem'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(3,'a decisão')&&t<N(3))ti+=etq(['O PREÇO CHEGA A US$ 100 MIL',540,1420,P(3,'a decisão'),N(3),.8],t);""")
open('src/video.html','w').write(t)
