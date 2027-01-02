"""Gera src/video.html (1080x1920) a partir do ep. 8. Trump, Taiwan e os chips."""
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
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: Trump, Taiwan e os chips.")
bl("const CAM=","const cam=","""const ASI=[5800,1900,.62],TWN=[6020,2050,3.2],CHN=[5780,1850,.8],EST=[5960,2010,1.7],CHP=[6020,2130,2],USA=[1700,1740,.8],WAS=[2040,1720,1.4],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...ASI],[P(1),...USA],[P(4),...TWN],[P(4,'mas a')-.3,...CHN],[P(6),...CHN],[P(8),...EST],[P(11),...CHP],[P(13),...EST],[P(14),...WAS],[P(17),...ASI]];
const FO=[];
const ZO=[[0,P(0,'fodeu'),'car',1],[P(0,'fodeu'),N(0),'car',0],[P(2),N(2),'car',3],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',3],[P(15),N(15),'car',0],[P(17),P(17,'sabor'),'car',1],[P(17,'sabor'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'fodeu'),'CHAMOU *TAIWAN*'],[P(0,'fodeu'),N(0),'DE *CHINA!*'],[P(1),P(1,'e botou'),'FOI NUM *POST*'],[P(1,'e botou'),N(1),'*(ENTRE PARÊNTESES)*'],[P(2),N(2),'UM *PARÊNTESE?!*'],[P(4),P(4,'mas a')-.3,'A ILHA DE *TAIWAN*'],[P(4,'mas a')-.3,N(4),'A CHINA DIZ: *É MINHA*'],[P(5),N(5),'O *MEU* QUINTAL?!'],[P(6),N(6),'VIZINHO COM *BOMBA*'],[P(7),N(7),'FICA COM *TUDO!*'],[P(8),P(8,'e a china'),'A ILHA *RESPONDEU*'],[P(8,'e a china'),N(8),'E A *CHINA* TAMBÉM'],[P(9),N(9),'E OS *EUA?*'],[P(11),P(11,'porque em'),'POR QUE *IMPORTA?*'],[P(11,'porque em'),N(11),'A *MAIOR* DO MUNDO'],[P(12),N(12),'SEM *CELULAR?!*'],[P(13),N(13),'VOCÊ NEM *TEM*'],[P(14),P(14,'pra ele'),'A *LEI* DOS CHIPS'],[P(14,'pra ele'),N(14),'ELE É *CONTRA*'],[P(15),N(15),'POR *BATATINHA?!*'],[P(17),P(17,'sabor'),'CHIP *BRASILEIRO!*'],[P(17,'sabor'),N(17),'SABOR *CHURRASCO!*'],[P(19),P(19,'comenta'),'DEFENDER OU FICAR *FORA?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['POST DE 27/12/2026',540,1125,P(1)+.4,N(1),.85],['TEM GOVERNO, ELEIÇÃO E EXÉRCITO',540,1125,P(4)+1.2,P(4,'mas a')-.3,.78],['RESPOSTA DO GOVERNO DE TAIWAN',540,1125,P(8)+.3,P(8,'e a china'),.78],['TSMC: FAZ CHIP PARA OUTRAS MARCAS',540,1125,P(11,'porque em')+.3,N(11),.76],['CHIPS DE INTELIGÊNCIA ARTIFICIAL',540,1125,P(14)+.4,N(14),.78]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('CN',t,-9,'#c4123a',z,999,.55)+area('TW',t,-8.9,'#ffc400',z,999,.95)+area('US',t,-9,'#2f62a8',z,999,.55)+nome('CHINA',5620,1830,z<1?120:0)+nome('TAIWAN',z>2?6020:6130,z>2?2000:2110,z>2?30:z<1?70:0)+(z<1?nome('EUA',1690,1700,120):'')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'e botou')-.1;o+=I(TR.post(AZ,t<c?['CHIPS: FEITOS','NA CHINA']:['CHINA','(TAIWAN!)'],104),540,760,1.15,t<c?P(1):c,t<c?c:N(1))}
  if(em(P(6),N(6)))o+=I(CB.bomba,540,790,1.5,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'e a china')-.1;o+=t<c?I(ND.fala('TAIWAN É TAIWAN',VD),540,720,1.1,P(8),c):I(ND.fala('SÓ EXISTE UMA CHINA',AZ),540,720,1.1,c,N(8))}
  if(em(P(11),N(11))){const c=P(11,'porque em')-.1;o+=t<c?I(ND.chip,540,800,1.15,P(11),c):I(JG.fabrica,300,890,1.05,c,N(11))+I(ND.chip,790,870,.85,P(11,'chips por')-.1,N(11))}
  if(em(P(13),N(13)))o+=I(ND.fone('SEM','SINAL'),540,770,.95,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'pra ele')-.1;o+=t<c?I(JJ.doc('LEI',['LIMITA CHIP','PRA CHINA']),540,760,1.35,P(14),c):I(JJ.doc('ELE DIZ',['ESTRAGA A','RELAÇÃO'],AZ),540,760,1.35,c,N(14))}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(ND.fone('POST','NOVO'),540,1650,.72,.1);
  else if(t<N(2))v=J(JJ.nome('(       )',360),540,1640,1.6,P(2,'um'));
  else if(t<N(7))v=J(ND.cerca,540,1640,1.1,t<N(5)?P(5,'tipo'):P(7));
  else if(t<N(9))v=J(JJ.nome('EUA: ???',420),540,1640,1.5,P(9));
  else if(t<N(12))v=J(ND.fone('SEM','SINAL'),540,1650,.72,P(12));
  else if(t<N(15))v=J(ND.batata,540,1630,.95,P(15,'por causa')-.1);
  else if(t<N(17))v=J(ND.batata,540,1630,.95,P(17,'vou'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('DEFENDER',430),290,1640,1.15,P(19,'deviam'))+J(JJ.nome('FICAR FORA',460),790,1640,1.1,P(19,'ficar'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(10,'o governo')&&t<N(10))ti+=etq(['SEGUNDO O DEPARTAMENTO DE ESTADO',540,1420,P(10,'o governo'),N(10),.78],t);""")
open('src/video.html','w').write(t)
