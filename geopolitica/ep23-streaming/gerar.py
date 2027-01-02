"""Gera src/video.html (1080x1920) a partir do ep. 8. A lei do streaming."""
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
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: A lei do streaming.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...BRA],[P(6),...SPA],[P(8),...NE],[P(11),...BSB2],[P(13),...BSB2],[P(14),...BRA],[P(17),...SPA],[P(19),...BRA]];
const FO=[];
const ZO=[[0,P(0,'que mexe'),'car',1],[P(0,'que mexe'),N(0),'car',0],[P(2),N(2),'car',1],[P(5),N(5),'car',2],[P(7),N(7),'car',0],[P(9),N(9),'car',3],[P(12),N(12),'car',3],[P(15),N(15),'car',2],[P(17),P(17,'três'),'car',1],[P(17,'três'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'que mexe'),'TEM *LEI NOVA!*'],[P(0,'que mexe'),N(0),'MEXE NA *NETFLIX!*'],[P(1),P(1,'dez'),'A LEI DO *STREAMING*'],[P(1,'dez'),N(1),'*10%* BRASILEIRO'],[P(2),N(2),'VAI TER FILME *MEU?!*'],[P(4),P(4,'e sobe'),'COMEÇA COM *2%*'],[P(4,'e sobe'),N(4),'CHEGA A *10%*'],[P(5),N(5),'TIPO *DIETA?*'],[P(6),N(6),'METADE *INDEPENDENTE*'],[P(7),N(7),'*INDEPENDENTE* IGUAL EU!'],[P(8),P(8,'vai pra'),'PAGAM ATÉ *3%*'],[P(8,'vai pra'),N(8),'VIRA *FILME E SÉRIE*'],[P(9),N(9),'E A *MENSALIDADE?*'],[P(11),P(11,'o lula'),'TINHA UMA *SAÍDA*'],[P(11,'o lula'),N(11),'O LULA *VETOU*'],[P(12),N(12),'FECHOU A *PORTINHA?!*'],[P(13),N(13),'PODE *ABRIR* DE NOVO'],[P(14),P(14,'as plat'),'QUEM *DEFENDE*'],[P(14,'as plat'),N(14),'QUEM *CRITICA*'],[P(15),N(15),'QUEM TÁ *CERTO?*'],[P(17),P(17,'três'),'*CARAMELO,* O FILME!'],[P(17,'três'),N(17),'*3 HORAS* DE MOTO!'],[P(19),P(19,'comenta'),'COTA: BOA OU *RUIM?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['LEI 15.616, DE DEZEMBRO DE 2026',540,1125,P(1)+.4,N(1),.78],['CADA QUADRADINHO = 2% DO CATÁLOGO',540,1125,P(4)+.4,N(4),.74],['YOUTUBE E TIKTOK: ATÉ 0,8%',540,1125,P(8)+.4,N(8),.8],['O QUE O CONGRESSO TINHA APROVADO',540,1125,P(11)+.4,P(11,'o lula'),.76],['DEPUTADOS E SENADORES AINDA VOTAM',540,1125,P(13)+.3,N(13),.76],['OS DOIS LADOS',540,1125,P(14)+.4,N(14),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'dez')-.1;o+=t<c?I(JJ.doc('LEI DO',['STREAMING']),540,760,1.35,P(1),c):I(ND.tv('10%','BRASIL'),540,770,1.3,c,N(1))}
  if(em(P(4),N(4))){const c=P(4,'e sobe')-.1,n=t<c?1:Math.min(5,1+Math.ceil((t-c)/.45));o+=I(ND.cat(n),540,720,1.15,P(4),N(4))+I(JJ.nome(t<c?'2027: 2%':n<5?'SOBE TODO ANO':'2032: 10%',t<c||n>4?420:560),540,1040,1,P(4)+.1,N(4))}
  if(em(P(6),N(6)))o+=I(ND.filme,540,760,1.5,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'vai pra')-.1;o+=t<c?I(GR.maco,310,760,1.7,P(8),c)+I(JJ.nome('ATÉ 3%',340),790,760,1.25,P(8,'até três')-.1,c):I(GR.maco,270,780,1.3,c,N(8))+I(ND.filme,760,760,1.2,c+.15,N(8))}
  if(em(P(11),N(11))){const c=P(11,'o lula')-.1;o+=t<c?I(ND.portinha(0),290,780,1.05,P(11),c)+I(JJ.nome('+ DE 700',380),760,690,1.25,P(11,'quem')-.1,c)+I(JJ.nome('SEM COTA',380),760,860,1.25,P(11,'escapava')-.1,c):I(JJ.pres,290,840,1.15,c,N(11))+I(ND.portinha(1),760,770,1.05,c+.1,N(11))}
  if(em(P(13),N(13)))o+=I(ND.congresso,540,760,1.3,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'as plat')-.1;o+=t<c?I(JJ.doc('A FAVOR',['FORTALECE O','CINEMA DAQUI'],'#1e9b45'),540,760,1.35,P(14),c):I(JJ.doc('CONTRA',['O VETO TIRA','O EQUILÍBRIO'],AZ),540,760,1.35,c,N(14))}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(ND.tv('LEI','NOVA'),540,1640,.9,.1);
  else if(t<N(2))v=J(ND.filme,540,1640,1.1,P(2,'vai ter'));
  else if(t<N(5))v=J(GR.folhinha('SÓ NA','SEG'),540,1640,.9,P(5,'tipo'));
  else if(t<N(7))v=J(ND.aluguel,540,1630,1.05,P(7,'moro')-.2);
  else if(t<N(9))v=J(JJ.doc('CONTA',['R$ ???']),540,1650,.75,P(9,'e a minha'));
  else if(t<N(12))v=J(ND.portinha(1),540,1620,.85,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15));
  else if(t<N(17))v=J(ND.tv('CARAMELO','O FILME'),540,1640,.9,P(17,'caramelo'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('BOA',280),290,1640,1.5,P(19,'boa'))+J(JJ.nome('RUIM',300),790,1640,1.5,P(19,'ruim'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(3,'a lei')&&t<N(3))ti+=etq(['A PARTIR DO FIM DE 2027',540,1420,P(3,'a lei'),N(3),.85],t);
 if(cri&&t>P(10,'quem')&&t<N(10))ti+=etq(['NADA CONFIRMADO SOBRE AUMENTO',540,1420,P(10,'quem'),N(10),.8],t);""")
open('src/video.html','w').write(t)
