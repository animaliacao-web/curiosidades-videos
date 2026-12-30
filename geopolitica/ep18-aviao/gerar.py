"""Gera src/video.html (1080x1920) a partir do ep. 8. Xingou o Lula no aviao."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';import * as JJ from './justica.js';import * as AV from './aviao.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: Xingou o Lula no aviao.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],MGA=[2690,2940,1.7],CNF=[2720,2941,2.2],MG2=[2690,2930,1.25],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...MGA],[P(4),...CNF],[P(6),...MG2],[P(8),...MGA],[P(11),...CNF],[P(13),...MG2],[P(15),...MGA],[P(17),...BRA],[P(20),...MG2]];
const FO=[];
const ZO=[[0,P(0,'e foi'),'car',1],[P(0,'e foi'),N(0),'car',0],[P(2),N(2),'car',3],[P(5),N(5),'car',2],[P(7),N(7),'car',1],[P(9),N(9),'car',2],[P(12),N(12),'car',0],[P(14),N(14),'car',2],[P(16),N(16),'car',3],[P(19),N(19),'car',0],[P(21),N(21),'car',1],[P(23),P(23,'comenta'),'car',1],[P(23,'comenta'),F[23].b+.35,'car',0]];
const TI=[[0,P(0,'e foi'),'XINGOU O *LULA*'],[P(0,'e foi'),N(0),'SAIU *À FORÇA!*'],[P(1),N(1),'CONFINS, *MINAS*'],[P(2),N(2),'É *PROIBIDO?!*'],[P(4),P(4,'o passageiro'),'VOO PRA *IPATINGA*'],[P(4,'o passageiro'),N(4),'FEZ *TUMULTO*'],[P(5),N(5),'SÓ O *LULA?*'],[P(6),N(6),'A *TRIPULAÇÃO* TAMBÉM'],[P(7),N(7),'E O *BISCOITO?!*'],[P(8),P(8,'disse'),'NÃO QUIS *DESCER*'],[P(8,'disse'),N(8),'E *RECLAMOU*'],[P(9),N(9),'UÉ, *PODE?*'],[P(11),N(11),'A *PF* TIROU ELE'],[P(12),N(12),'FOI *POLÍTICA?*'],[P(13),N(13),'A *AZUL* RESPONDE'],[P(14),N(14),'E OS *OUTROS?*'],[P(15),N(15),'VOO *SEGUINTE*'],[P(16),N(16),'POSSO *CRITICAR?*'],[P(17),N(17),'PODE! *É DIREITO*'],[P(19),N(19),'EU TAMBÉM *FUI EXPULSO!*'],[P(20),N(20),'*POR QUÊ?*'],[P(21),N(21),'MORDI O *PILOTO!*'],[P(23),P(23,'comenta'),'CERTO OU *EXAGERO?*'],[P(23,'comenta'),F[23].b+.35,'*COMENTA* AÍ!']];
const ET=[['27 DE DEZEMBRO DE 2026',540,1125,P(1)+.3,N(1),.8],['SEGUNDO A IMPRENSA',540,1125,P(8)+.4,N(8),.8],['ANTES DA DECOLAGEM',540,1125,P(11)+.3,N(11),.8],['RESPOSTA DA EMPRESA, EM RESUMO',540,1125,P(13)+.3,N(13),.8],['SEGUNDO A EMPRESA',540,1125,P(15)+.2,N(15),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+area('MG',t,P(1)-.1,'#ffc400',z,N(1),.9)+(t>P(1)&&t<N(1)?nome('MINAS',2690,2935,40):'')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(AV.aviao,540,900,1.05,P(1,'em confins')-.1,N(1));
  if(em(P(4),N(4))){const c=P(4,'o passageiro')-.1;o+=t<c?I(AV.aviao,540,760,1.3,P(4),c):I(AV.passageiro,330,820,1.5,c,N(4))+I(AV.copo,790,800,1.25,P(4,'sinais'),N(4))}
  if(em(P(6),N(6)))o+=I(AV.pf.replace('>PF<','>✈<'),540,820,1.5,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'disse')-.1;o+=t<c?I(AV.porta,760,740,1.3,P(8),c)+I(AV.passageiro,320,820,1.4,P(8)+.1,c):I(AV.copo,540,760,1.7,c,N(8))}
  if(em(P(11),N(11)))o+=I(AV.pf,250,820,1.1,P(11),N(11))+I(AV.passageiro,540,820,1.1,P(11,'tirou'),N(11))+I(AV.pf,830,820,1.1,P(11)+.15,N(11));
  if(em(P(13),N(13)))o+=I(JJ.doc('A AZUL DIZ',['FOI PELO','COMPORTA-','MENTO']),540,760,1.35,P(13),N(13));
  if(em(P(15),N(15)))o+=I(AV.aviao,540,640,1.15,P(15),N(15))+I(AV.seta,540,940,.9,P(15,'pro voo'),N(15));
  if(em(P(17),N(17)))o+=I(JJ.doc('CRITICAR',['POLÍTICO','É DIREITO']),540,760,1.35,P(17),N(17));
  if(em(P(20),N(20)))o+=placa('POR QUÊ?',540,760,170,P(20),N(20));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(AV.aviao,540,1640,1.05,.1)+(t>P(0,'e foi')?J(AV.passageiro,540,1640,.95,P(0,'e foi')):'');
  else if(t<N(2))v=J(NT.grade,540,1640,1.05,P(2,'proibido'));
  else if(t<N(5))v=J(JJ.pres,540,1640,1,P(5));
  else if(t<N(7))v=J(AV.biscoito,540,1640,1.2,P(7,'biscoito')-.3);
  else if(t<N(9))v=J(AV.copo,540,1640,1.1,P(9));
  else if(t<N(12))v=J(EK.lupa,540,1600,1.3,P(12));
  else if(t<N(14))v=[0,1,2].map(i=>J(JG.gente(i),220+i*320,1640,.95,P(14)+i*.1)).join('');
  else if(t<N(16))v=J(JJ.pres,540,1640,1,P(16));
  else if(t<N(19))v=J(AV.aviao,540,1640,1.05,P(19));
  else if(t<N(21))v=J(AV.pf.replace('>PF<','>✈<'),540,1640,1,P(21,'o piloto')-.2);
  else if(t<P(23,'comenta'))v=J(JJ.nome('CERTO',340),290,1640,1.3,P(23,'certo'))+J(JJ.nome('EXAGERO',400),790,1640,1.25,P(23,'exagero'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""""")
open('src/video.html','w').write(t)
