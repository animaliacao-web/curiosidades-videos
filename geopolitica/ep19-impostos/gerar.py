"""Gera src/video.html (1080x1920) a partir do ep. 8. O imposto de tudo."""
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
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: O imposto de tudo.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...SPA],[P(6),...BRA],[P(8),...BSB2],[P(12),...SPA],[P(15),...BRA],[P(17),...BSB2],[P(19),...BRA]];
const FO=[];
const ZO=[[0,P(0,'de quase'),'car',1],[P(0,'de quase'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),P(5,'é imposto'),'car',3],[P(5,'é imposto'),N(5),'car',0],[P(7),N(7),'car',2],[P(9),N(9),'car',3],[P(11),N(11),'car',1],[P(13),N(13),'car',0],[P(16),N(16),'car',3],[P(18),N(18),'car',2],[P(19),P(19,'cada'),'car',1],[P(19,'cada'),N(19),'car',0],[P(21),P(21,'comenta'),'car',1],[P(21,'comenta'),F[21].b+.35,'car',0]];
const TI=[[0,P(0,'de quase'),'VÃO MUDAR O *IMPOSTO*'],[P(0,'de quase'),N(0),'DE QUASE *TUDO!*'],[P(1),P(1,'o supremo'),'ERA EM *JANEIRO*'],[P(1,'o supremo'),N(1),'FICOU PRA *MARÇO*'],[P(2),N(2),'MEU *OSSO!*'],[P(4),N(4),'HOJE SÃO *CINCO*'],[P(5),P(5,'é imposto'),'*CINCO?!*'],[P(5,'é imposto'),N(5),'TIME DE *FUTSAL?*'],[P(6),P(6,'e cria'),'CINCO VIRAM *DOIS*'],[P(6,'e cria'),N(6),'E MAIS UM *EXTRA*'],[P(7),N(7),'TIPO *SEGUNDA-FEIRA?*'],[P(8),N(8),'CIGARRO E *BEBIDA*'],[P(9),N(9),'MINHA *CERVEJINHA!*'],[P(11),N(11),'MAIS *BARATO?*'],[P(12),P(12,'o imposto novo'),'NINGUÉM *SABE*'],[P(12,'o imposto novo'),N(12),'ENTRA UM, *SAI OUTRO*'],[P(13),N(13),'QUEM FEZ A *CONTA?!*'],[P(15),N(15),'PARTE *VOLTA*'],[P(16),N(16),'IMPOSTO QUE *VOLTA?!*'],[P(17),N(17),'SÓ ACABA EM *2033*'],[P(18),N(18),'JÁ VIREI *MÚMIA!*'],[P(19),P(19,'cada'),'O *MEU* IMPOSTO!'],[P(19,'cada'),N(19),'UMA *SALSICHA* CADA!'],[P(21),P(21,'comenta'),'MAIS CARO OU *BARATO?*'],[P(21,'comenta'),F[21].b+.35,'*COMENTA* AÍ!']];
const ET=[['ACORDO AINDA VAI AO PLENÁRIO DO STF',540,1125,P(1,'o supremo'),N(1),.74],['OS CINCO IMPOSTOS DE HOJE',540,1125,P(4)+.4,N(4),.8],['TROCA AOS POUCOS, ATÉ 2033',540,1125,P(6)+.4,N(6),.8],['ENTRAM NO IMPOSTO SELETIVO',540,1125,P(8)+.3,N(8),.8],['RENDA DE ATÉ MEIO SALÁRIO POR PESSOA',540,1125,P(15)+.4,N(15),.72]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'o supremo')-.1;o+=t<c?I(GR.folhinha('2027','JAN'),540,760,1.4,P(1),c):I(GR.folhinha('2027','MAR'),540,760,1.4,c,N(1))}
  if(em(P(4),N(4)))o+=I(ND.cinco(Math.max(1,Math.min(5,Math.ceil((t-P(4))/.35)))),540,770,1.05,P(4),N(4));
  if(em(P(6),N(6))){o+=I(ND.dois,540,780,1.25,P(6),N(6))+I(ND.extra,540,900,1.05,P(6,'e cria'),N(6))}
  if(em(P(8),N(8)))o+=I(ND.cigarro,320,830,1.15,P(8),N(8))+I(ND.copo,790,790,1.35,P(8,'bebida')-.15,N(8));
  if(em(P(12),N(12))){const c=P(12,'o imposto novo')-.1;o+=t<c?placa('?',540,780,330,P(12),c):I(ND.sobe(1),330,770,1,c,N(12))+I(JJ.nome('NOVO ENTRA',420),310,1020,.9,c,N(12))+I(ND.sobe(0),760,770,1,P(12,'mas o velho'),N(12))+I(JJ.nome('VELHO SAI',400),770,1020,.9,P(12,'mas o velho'),N(12))}
  if(em(P(15),N(15)))o+=I(JG.gente(1),290,820,1.15,P(15),N(15))+I(ND.volta,740,780,1.15,P(15,'vai receber'),N(15));
  if(em(P(17),N(17)))o+=I(GR.folhinha('SÓ EM','2033'),540,760,1.4,P(17),N(17));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(ND.sacola,540,1650,1,.1);
  else if(t<N(2))v=J(obj.osso,540,1640,1.4,P(2,'dá tempo'));
  else if(t<N(5))v=J(obj.bola,540,1640,1,P(5,'é imposto'));
  else if(t<N(7))v=J(GR.folhinha('DIA','SEG'),540,1640,.9,P(7,'tipo'));
  else if(t<N(9))v=J(ND.copo,540,1640,1.1,P(9,'mexeram'));
  else if(t<N(11))v=J(ND.sacola,540,1650,1,P(11));
  else if(t<N(13))v=J(EK.lupa,540,1600,1.3,P(13));
  else if(t<N(16))v=J(ND.volta,540,1640,.9,P(16));
  else if(t<N(18))v=J(GR.folhinha('ANO','2033'),540,1640,.9,P(18));
  else if(t<N(19))v=J(ND.salsicha,540,1650,1.3,P(19,'cada'));
  else if(t<P(21,'comenta'))v=J(JJ.nome('CARO',320),290,1640,1.4,P(21,'mais caro'))+J(JJ.nome('BARATO',380),790,1640,1.3,P(21,'mais barato'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(10,'mas na')&&t<N(10))ti+=etq(['SÓ OS ITENS DA LISTA OFICIAL',540,1420,P(10,'mas na'),N(10),.8],t);
 if(cri&&t>P(14,'quem')&&t<N(14))ti+=etq(['DADOS DE 31/12/2026',540,1420,P(14,'quem'),N(14),.85],t);""")
open('src/video.html','w').write(t)
