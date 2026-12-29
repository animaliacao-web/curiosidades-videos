"""Gera src/video.html (1080x1920) a partir do ep. 8. A Justica chamou Lula e Janja."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';import * as JJ from './justica.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: A Justica chamou Lula e Janja.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],SPA=[2640,2985,1.7],BSB2=[2642,2830,1.3],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...SPA],[P(4),...BSB2],[P(6),...BRA],[P(8),...SPA],[P(10),...BRA],[P(12),...BSB2],[P(14),...BRA],[P(17),...BSB2],[P(19),...BRA]];
const FO=[];
const ZO=[[0,P(0,'o lula'),'car',1],[P(0,'o lula'),N(0),'car',0],[P(2),N(2),'car',3],[P(5),N(5),'car',2],[P(7),N(7),'car',1],[P(9),N(9),'car',2],[P(13),N(13),'car',0],[P(16),N(16),'car',2],[P(18),N(18),'car',0],[P(20),P(20,'três'),'car',2],[P(20,'três'),N(20),'car',0],[P(22),P(22,'comenta'),'car',1],[P(22,'comenta'),F[22].b+.35,'car',0]];
const TI=[[0,P(0,'o lula'),'A JUSTIÇA *CHAMOU*'],[P(0,'o lula'),N(0),'LULA E *JANJA!*'],[P(1),N(1),'PRA SE *DEFENDER*'],[P(2),N(2),'VÃO SER *PRESOS?!*'],[P(4),P(4,'o gabinete'),'UM *DECRETO*'],[P(4,'o gabinete'),N(4),'APOIO À *PRIMEIRA-DAMA*'],[P(5),N(5),'CARREGAR *A MALA?*'],[P(6),N(6),'INTERESSE *PÚBLICO*'],[P(7),N(7),'E O MEU *OSSO?!*'],[P(8),N(8),'QUEM *ENTROU* NA JUSTIÇA'],[P(9),N(9),'RECLAMARAM *DE QUÊ?*'],[P(10),N(10),'O QUE *ELES* DIZEM'],[P(12),P(12,'e que o decreto'),'O QUE DIZ O *GOVERNO*'],[P(12,'e que o decreto'),N(12),'GASTO *NÃO SUBIU*'],[P(13),N(13),'ALGUÉM *CONFERIU?*'],[P(14),P(14,'arquivou'),'TRIBUNAL DE *CONTAS*'],[P(14,'arquivou'),N(14),'*ARQUIVOU*'],[P(16),N(16),'O QUE *ELA FAZ?*'],[P(17),P(17,'sem mandar'),'*REPRESENTA* O PRESIDENTE'],[P(17,'sem mandar'),N(17),'SEM *MANDAR*'],[P(18),N(18),'*IGUAL* A MIM!'],[P(19),N(19),'VOCÊ *NÃO TRABALHA*'],[P(20),P(20,'três'),'VOU ASSINAR *UM DECRETO!*'],[P(20,'três'),N(20),'COÇAR *MINHA BARRIGA!*'],[P(22),P(22,'comenta'),'SIM OU *NÃO?*'],[P(22,'comenta'),F[22].b+.35,'*COMENTA* AÍ!']];
const ET=[['JUSTIÇA FEDERAL DE SÃO PAULO',540,1125,P(1)+.4,N(1),.8],['DECRETO 12.604, DE AGOSTO DE 2025',540,1125,P(4)+.4,P(4,'o gabinete'),.76],['TEXTO DO DECRETO, EM RESUMO',540,1125,P(6)+.3,N(6),.8],['AÇÃO DE OUTUBRO DE 2025',540,1125,P(8)+.4,N(8),.8],['ARGUMENTO DE QUEM ENTROU',540,1125,P(10)+.4,N(10),.8],['RESPOSTA DO GOVERNO',540,1125,P(12)+.4,N(12),.8],['TCU, ABRIL E JULHO DE 2026',540,1125,P(14)+.4,N(14),.8],['ORIENTAÇÃO DA AGU, EM RESUMO',540,1125,P(17)+.4,N(17),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(JJ.doc('JUSTIÇA',['APRESENTAR','A DEFESA'],AZ),540,760,1.35,P(1),N(1));
  if(em(P(4),N(4))){const c=P(4,'o gabinete');o+=t<c?I(JJ.pres,270,820,1.15,P(4),c)+I(JJ.doc('DECRETO',['Nº 12.604']),760,740,.85,P(4,'assinou'),c):I(JJ.dama,540,800,1.4,c,N(4))+I(JJ.nome('PRIMEIRA-DAMA',520),540,1035,.85,P(4,'primeira-dama')-.2,N(4))}
  if(em(P(6),N(6)))o+=I(JJ.doc('DECRETO',['APOIO EM ATIVIDADE','DE INTERESSE','PÚBLICO']).replaceAll('font-size="80"','font-size="72"'),540,760,1.35,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'lucas')-.1;o+=I(JJ.autor(0),290,800,1.2,P(8),N(8))+I(JJ.autor(1),790,800,1.2,P(8)+.15,N(8))+I(JJ.nome('PAVANATO',400),290,1050,.8,c,N(8))+I(JJ.nome('HOLIDAY',400),790,1050,.8,P(8,'fernando'),N(8))}
  if(em(P(10),N(10)))o+=I(JJ.doc('ELES DIZEM',['SEM BASE NA','CONSTITUIÇÃO','E NA LEI'],AZ),540,760,1.35,P(10),N(10));
  if(em(P(12),N(12))){const c=P(12,'e que o decreto');o+=t<c?I(JJ.zero,540,740,1.4,P(12),c):I(JJ.doc('GOVERNO',['“NÃO HOUVE','AUMENTO DE','DESPESAS”']),540,760,1.35,c,N(12))}
  if(em(P(14),N(14)))o+=I(JJ.pasta('VIAGENS','E EQUIPE'),540,760,1.45,P(14),N(14))+I(JJ.carimbada('ARQUIVADO'),540,840,1.15,P(14,'arquivou'),N(14));
  if(em(P(17),N(17))){const c=P(17,'sem mandar');o+=I(JJ.dama,540,700,1.25,P(17),N(17))+I(JJ.palanque,540,930,.95,P(17),N(17))+(t>c?I(JJ.nome('CARGO: NENHUM',560),540,500,.95,c,N(17)):'')}
  if(em(P(19),N(19)))o+=I(obj.osso,540,640,1.6,P(19),N(19))+placa('TRABALHO: 0',540,880,140,P(19)+.15,N(19));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<P(0,'o lula'))v=J(obj.martelo,540,1640,1.2,.1);
  else if(t<N(0))v=J(JJ.pres,290,1640,.95,P(0,'o lula'))+J(JJ.dama,790,1640,.95,P(0,'a janja')-.1);
  else if(t<N(2))v=J(NT.grade,540,1640,1.05,P(2,'vão'));
  else if(t<N(5))v=J(JG.maleta,540,1640,1.5,P(5,'tipo'));
  else if(t<N(7))v=J(obj.osso,540,1640,1.4,P(7,'carregando')-.2);
  else if(t<N(9))v=J(JJ.autor(0),290,1640,.95,P(9))+J(JJ.autor(1),790,1640,.95,P(9)+.1);
  else if(t<N(13))v=J(EK.lupa,540,1600,1.3,P(13));
  else if(t<N(16))v=J(JJ.dama,540,1640,1,P(16));
  else if(t<N(18))v=J(JJ.zero,540,1640,1.05,P(18));
  else if(t<P(20,'três'))v=J(JJ.doc('DECRETO',['DO CARAMELO']),540,1650,.7,P(20,'vou'));
  else if(t<N(20))v=ate(3).map(i=>J(JG.gente(2),220+i*320,1640,.9,P(20,'três')+i*.12)+J(JG.capacete,220+i*320,1640,.9,P(20,'três')+i*.12)).join('');
  else if(t<P(22,'comenta'))v=J(JJ.nome('SIM',300),290,1640,1.4,P(22,'sim'))+J(JJ.nome('NÃO',300),790,1640,1.4,P(22,'não'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(3,'não')&&t<N(3))ti+=etq(['AINDA NÃO HÁ JULGAMENTO',540,1420,P(3,'não'),N(3),.85],t);
 if(cri&&t>P(15,'essa')&&t<N(15))ti+=etq(['AÇÃO POPULAR AINDA EM ANDAMENTO',540,1420,P(15,'essa'),N(15),.76],t);""")
open('src/video.html','w').write(t)
