"""Gera src/video.html (1080x1920) a partir do ep. 8. O cachorro no carro oficial."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';import * as JJ from './justica.js';import * as CA from './cao.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: O cachorro no carro oficial.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],MGA=[2690,2940,1.7],DIV=[2702,2952,2.2],MG2=[2690,2930,1.25],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...MGA],[P(4),...DIV],[P(6),...MG2],[P(8),...MGA],[P(11),...DIV],[P(13),...MG2],[P(15),...MGA],[P(17),...BRA]];
const FO=[];
const ZO=[[0,P(0,'de carro'),'car',1],[P(0,'de carro'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',3],[P(16),N(16),'car',1],[P(18),P(18,'todo'),'car',2],[P(18,'todo'),N(18),'car',0],[P(20),P(20,'comenta'),'car',1],[P(20,'comenta'),F[20].b+.35,'car',0]];
const TI=[[0,P(0,'de carro'),'O *CACHORRO* ANDOU'],[P(0,'de carro'),N(0),'DE CARRO *OFICIAL!*'],[P(1),N(1),'DIVINÓPOLIS, *MINAS*'],[P(2),N(2),'POLÍTICO *DECENTE!*'],[P(4),P(4,'entrando'),'O *VEREADOR*'],[P(4,'entrando'),N(4),'FOI *FILMADO*'],[P(5),N(5),'DE QUAL *PARTIDO?*'],[P(6),N(6),'ESTAVA *DOENTE*'],[P(7),N(7),'COITADO DO *COLEGA!*'],[P(8),P(8,'na pressa'),'FOI PRO *VETERINÁRIO*'],[P(8,'na pressa'),N(8),'“NÃO *LEMBREI*”'.replace(/[“”]/g,'')],[P(9),N(9),'EU *ENTENDO!*'],[P(11),N(11),'COBROU *EXPLICAÇÃO*'],[P(12),N(12),'PRENDER O *CACHORRO?!*'],[P(13),N(13),'SEM CARRO *30 DIAS?*'],[P(15),P(15,'mas diz'),'PODE TER *ERRADO*'],[P(15,'mas diz'),N(15),'MAS NEGA *CRIME*'],[P(16),N(16),'ATÉ UM *TANQUE!*'],[P(17),N(17),'SEM *CARTEIRA*'],[P(18),P(18,'todo'),'*LEI* NOVA!'],[P(18,'todo'),N(18),'CARRO PRA *TODO CÃO!*'],[P(20),P(20,'comenta'),'CERTO OU *ERRADO?*'],[P(20,'comenta'),F[20].b+.35,'*COMENTA* AÍ!']];
const ET=[['28 DE DEZEMBRO DE 2026',540,1125,P(4)+.4,N(4),.8],['VERSÃO DO VEREADOR',540,1125,P(8)+.4,N(8),.8],['CÂMARA DE DIVINÓPOLIS',540,1125,P(11)+.3,N(11),.8],['PUNIÇÃO POSSÍVEL, NÃO APLICADA',540,1125,P(13)+.4,N(13),.8],['VERSÃO DO VEREADOR',540,1125,P(15)+.4,N(15),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+area('MG',t,P(1)-.1,'#ffc400',z,N(1),.9)+(t>P(1)&&t<N(1)?nome('MINAS',2690,2935,40):'')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(CA.carro(),540,900,1.05,P(1,'no carro')-.1,N(1));
  if(em(P(4),N(4))){const c=P(4,'entrando')-.1;o+=t<c?I(JJ.autor(0),540,800,1.5,P(4),c)+I(JJ.nome('WASHINGTON MOREIRA',760),540,1050,.8,P(4,'washington'),c):I(CA.carro(1),540,800,1.35,c,N(4))}
  if(em(P(6),N(6)))o+=I(CA.cao(1),540,760,1.6,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'na pressa')-.1;o+=t<c?I(CA.vet,640,720,1.25,P(8),c)+I(CA.cao(1),230,880,.95,P(8,'levou'),c):I(JJ.autor(0),270,820,1.15,c,N(8))+I(JJ.doc('DE QUEM É',['O CARRO?'],AZ),740,740,.95,c+.15,N(8))}
  if(em(P(11),N(11)))o+=I(JJ.doc('OFÍCIO',['EXPLIQUE O','USO DO CARRO'],AZ),540,760,1.35,P(11),N(11));
  if(em(P(13),N(13)))o+=I(CA.carro(),540,790,1.25,P(13),N(13))+I(CA.proibido,540,760,1.25,P(13,'pode ficar'),N(13));
  if(em(P(15),N(15))){const c=P(15,'mas diz');o+=t<c?I(JJ.doc('ELE DIZ',['PODE TER','ERRADO']),540,760,1.35,P(15),c):I(JJ.doc('ELE DIZ',['NÃO FOI','CRIME']),540,760,1.35,c,N(15))}
  if(em(P(17),N(17)))o+=placa('CARTEIRA: NÃO',540,760,120,P(17)+.1,N(17));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=t<P(0,'de carro')?J(CA.cao(),540,1620,1.1,.1):J(CA.carro(),540,1660,1.05,P(0,'de carro'));
  else if(t<N(2))v=J(CA.carro(),540,1660,1.05,P(2));
  else if(t<N(5))v=J(CA.cao(1),540,1620,1.1,P(5));
  else if(t<N(7))v=J(CA.cao(1),540,1620,1.1,P(7));
  else if(t<N(9))v=J(JJ.nome('NOME: ???',480),540,1640,1.4,P(9,'esqueço'));
  else if(t<N(12))v=J(CA.cao(1),540,1620,1.05,P(12))+J(NT.grade,540,1640,1.05,P(12,'prender'));
  else if(t<N(16))v=J(CA.tanque,540,1640,1.5,P(16,'até')-.1);
  else if(t<N(18))v=t<P(18,'todo')?J(JJ.doc('LEI',['DO CARAMELO']),540,1650,.7,P(18,'lei')):J(CA.carro(),540,1660,1.05,P(18,'todo'));
  else if(t<P(20,'comenta'))v=J(JJ.nome('CERTO',340),290,1640,1.3,P(20,'certo'))+J(JJ.nome('ERRADO',380),790,1640,1.3,P(20,'errado'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(10,'a regra')&&t<N(10))ti+=etq(['PORTARIA DA CÂMARA, DE 2019',540,1420,P(10,'a regra'),N(10),.8],t);
 if(cri&&t>P(14,'ainda')&&t<N(14))ti+=etq(['DADOS DE 30/12/2026',540,1420,P(14,'ainda'),N(14),.85],t);""")
open('src/video.html','w').write(t)
