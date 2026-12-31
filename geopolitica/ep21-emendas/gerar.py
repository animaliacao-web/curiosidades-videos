"""Gera src/video.html (1080x1920) a partir do ep. 8. Quem manda em 68 bilhoes."""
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
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: Quem manda em 68 bilhoes.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...NE],[P(6),...BRA],[P(8),...BSB2],[P(11),...BRA],[P(13),...BSB2],[P(14),...NE],[P(17),...BRA]];
const FO=[];
const ZO=[[0,P(0,'pros políticos'),'car',1],[P(0,'pros políticos'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',3],[P(15),N(15),'car',2],[P(17),P(17,'um bilhão'),'car',1],[P(17,'um bilhão'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'pros políticos'),'QUASE *R$ 69 BILHÕES*'],[P(0,'pros políticos'),N(0),'ELES ESCOLHEM *ONDE!*'],[P(1),N(1),'*R$ 68,7* BILHÕES'],[P(2),N(2),'QUANTA *SALSICHA?*'],[P(4),P(4,'aponta'),'O NOME É *EMENDA*'],[P(4,'aponta'),N(4),'ELE *APONTA* A OBRA'],[P(5),N(5),'UM *VALE-PRESENTE?*'],[P(6),N(6),'*VOCÊ* PAGA'],[P(7),N(7),'EU NEM *TRABALHO!*'],[P(8),P(8,'e o lula'),'O CONGRESSO *AUMENTOU*'],[P(8,'e o lula'),N(8),'QUASE UM *ASSALTO*'],[P(9),N(9),'CHAMA A *POLÍCIA!*'],[P(11),P(11,'o presidente'),'R$ 45 BI *OBRIGATÓRIOS*'],[P(11,'o presidente'),N(11),'NÃO DÁ PRA *NEGAR*'],[P(12),N(12),'QUEM *MANDA?!*'],[P(13),N(13),'OS *DOIS*'],[P(14),P(14,'quem critica'),'QUEM *DEFENDE*'],[P(14,'quem critica'),N(14),'QUEM *CRITICA*'],[P(15),N(15),'QUEM TÁ *CERTO?*'],[P(17),P(17,'um bilhão'),'EMENDA DO *CARAMELO!*'],[P(17,'um bilhão'),N(17),'1 BILHÃO PRA *POSTE!*'],[P(19),P(19,'comenta'),'QUEM DEVIA *ESCOLHER?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['ORÇAMENTO DE 2027. FALTA A SANÇÃO',540,1125,P(1)+.4,N(1),.76],['EXEMPLO DE COMO FUNCIONA',540,1125,P(4)+.4,N(4),.8],['FRASE DO LULA, EM DEZEMBRO',540,1125,P(8,'e o lula')+.2,N(8),.8],['CERCA DE R$ 44,7 BILHÕES',540,1125,P(11)+.6,N(11),.8],['OS DOIS LADOS',540,1125,P(14)+.4,N(14),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(ND.congresso,540,700,1.2,P(1),N(1))+I(JJ.nome('APROVADO',420),540,1010,1.1,P(1,'o congresso'),N(1));
  if(em(P(4),N(4))){const c=P(4,'aponta')-.1;o+=t<c?I(JJ.autor(0),540,800,1.45,P(4),c):I(ND.obra,310,800,1.1,c,N(4))+I(ND.alvo,770,770,1.1,P(4,'uma cidade')-.1,N(4))}
  if(em(P(6),N(6)))o+=I(ND.presente,330,790,1.2,P(6),N(6))+I(JJ.doc('CONTA',['PAGA POR','VOCÊ'],AZ),770,780,.78,P(6,'só que'),N(6));
  if(em(P(8),N(8))){const c=P(8,'e o lula')-.1;o+=t<c?I(ND.congresso,400,820,.9,P(8),c)+I(ND.sobe(1),890,770,1,P(8,'o congresso'),c):I(JJ.pres,250,840,1.1,c,N(8))+I(JJ.doc('LULA',['“QUASE UM','ASSALTO”'],AZ),720,740,.95,c+.1,N(8))}
  if(em(P(11),N(11))){const c=P(11,'o presidente')-.1;o+=t<c?I(GR.monte(15),540,760,1.05,P(11),c):I(JJ.pres,540,800,1.4,c,N(11))+I(JJ.nome('TEM QUE PAGAR',560),540,1040,.9,c+.1,N(11))}
  if(em(P(13),N(13)))o+=I(JJ.pres,230,840,1.05,P(13),N(13))+I(ND.vs,470,800,1,P(13)+.1,N(13))+I(ND.congresso,790,830,.72,P(13)+.1,N(13));
  if(em(P(14),N(14))){const c=P(14,'quem critica')-.1;o+=t<c?I(JJ.doc('A FAVOR',['ELE CONHECE','A CIDADE'],'#1e9b45'),540,760,1.35,P(14),c):I(JJ.doc('CONTRA',['FALTA','TRANSPARÊNCIA'],AZ),540,760,1.35,c,N(14))}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(GR.monte(15),540,1650,.8,.1);
  else if(t<N(2))v=J(ND.salsicha,540,1650,1.3,P(2,'dá pra'));
  else if(t<N(5))v=J(ND.presente,540,1650,1,P(5,'tipo'));
  else if(t<N(7))v=J(JJ.nome('TRABALHO: 0',560),540,1640,1.3,P(7,'mas eu'));
  else if(t<N(9))v=J(GR.distintivo,540,1640,1.1,P(9,'alguém'));
  else if(t<N(12))v=J(GR.monte(6),540,1600,1,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15));
  else if(t<N(17))v=J(ND.poste,540,1630,.95,P(17,'um bilhão'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('PRESIDENTE',480),280,1640,1.1,P(19,'o presidente'))+J(JJ.nome('CONGRESSO',460),800,1640,1.1,P(19,'o congresso'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(3,'esse')&&t<N(3))ti+=etq(['É DINHEIRO PRA OBRA E SERVIÇO',540,1420,P(3,'esse'),N(3),.8],t);
 if(cri&&t>P(16,'mas')&&t<N(16))ti+=etq(['O STF COBRA MAIS TRANSPARÊNCIA',540,1420,P(16,'mas'),N(16),.78],t);""")
open('src/video.html','w').write(t)
