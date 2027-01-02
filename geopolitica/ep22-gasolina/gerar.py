"""Gera src/video.html (1080x1920) a partir do ep. 8. O imposto da gasolina subiu."""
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
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep16-janja: O imposto da gasolina subiu.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...SPA],[P(4),...BSB2],[P(6),...BRA],[P(8),...NE],[P(11),...SPA],[P(13),...BSB2],[P(14),...BRA],[P(17),...SPA],[P(19),...BRA]];
const FO=[];
const ZO=[[0,P(0,'feliz'),'car',1],[P(0,'feliz'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),N(5),'car',0],[P(7),N(7),'car',3],[P(9),N(9),'car',1],[P(12),N(12),'car',3],[P(15),N(15),'car',2],[P(17),P(17,'movido'),'car',1],[P(17,'movido'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'feliz'),'A *GASOLINA*'],[P(0,'feliz'),N(0),'O *IMPOSTO* SUBIU!'],[P(1),P(1,'e em fev'),'*10 CENTAVOS* POR LITRO'],[P(1,'e em fev'),N(1),'E TEM *OUTRO!*'],[P(2),N(2),'TÔ DE *RESSACA!*'],[P(4),P(4,'agora'),'O *DESCONTO* ERA'],[P(4,'agora'),N(4),'O DESCONTO *CAIU*'],[P(5),N(5),'AINDA TEM *DESCONTO?*'],[P(6),N(6),'SÓ ATÉ *JANEIRO*'],[P(7),N(7),'IGUAL *IOGURTE?!*'],[P(8),P(8,'mais sete'),'SOBE O *ICMS*'],[P(8,'mais sete'),N(8),'*+ 7 CENTAVOS*'],[P(9),N(9),'NEM UMA *BALA!*'],[P(11),P(11,'só o icms'),'*R$ 6,44* O LITRO'],[P(11,'só o icms'),N(11),'QUASE *UM QUARTO*'],[P(12),N(12),'1 EM CADA *4?!*'],[P(13),N(13),'E FALTAM *OUTROS*'],[P(14),P(14,'o posto'),'NINGUÉM *SABE*'],[P(14,'o posto'),N(14),'O *POSTO* DECIDE'],[P(15),N(15),'REPASSAR *NADA?!*'],[P(17),P(17,'movido'),'MINHA *INVENÇÃO!*'],[P(17,'movido'),N(17),'A *SALSICHA!*'],[P(19),P(19,'comenta'),'QUANTO TÁ O *LITRO?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['GASOLINA PURA, ANTES DA MISTURA',540,1125,P(1)+.4,P(1,'e em fev'),.78],['IMPOSTO FEDERAL (PIS E COFINS)',540,1125,P(4)+.4,N(4),.8],['DE R$ 1,57 PARA R$ 1,64',540,1125,P(8,'mais sete'),N(8),.85],['MÉDIA DO BRASIL, 20 A 26/12 (ANP)',540,1125,P(11)+.4,N(11),.76],['O REPASSE NÃO É AUTOMÁTICO',540,1125,P(14)+.4,N(14),.8]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'e em fev')-.1;o+=t<c?I(ND.posto,300,780,1.1,P(1),c)+I(JJ.nome('+ R$ 0,10',380),760,760,1.25,P(1)+.15,c):I(GR.folhinha('FEVEREIRO','01'),540,760,1.4,c,N(1))}
  if(em(P(4),N(4))){const c=P(4,'agora')-.1;o+=I(JJ.doc('ANTES',['R$ 0,89'],'#1e9b45'),t<c?540:290,760,t<c?1.3:.78,P(4),N(4));if(t>=c)o+=I(JJ.doc('AGORA',['R$ 0,79'],AZ),790,760,.78,c,N(4))}
  if(em(P(6),N(6)))o+=I(GR.folhinha('JANEIRO','31'),540,760,1.4,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'mais sete')-.1;o+=t<c?I(GR.folhinha('FEVEREIRO','01'),300,770,1.1,P(8),c)+I(ND.sigla('ICMS','#7a3fa8'),760,770,1.2,P(8,'sobe'),c):I(ND.posto,300,780,1.1,c,N(8))+I(JJ.nome('+ R$ 0,07',380),760,760,1.25,c+.1,N(8))}
  if(em(P(11),N(11))){const c=P(11,'só o icms')-.1;o+=t<c?I(ND.posto,540,760,1.4,P(11),c):I(ND.litros(1),540,780,1.05,c,N(11))}
  if(em(P(13),N(13)))o+=I(ND.sigla('PIS','#1f5fb0'),320,680,1.25,P(13),N(13))+I(ND.sigla('COFINS','#c4123a').replace('font-size="104"','font-size="84"'),760,680,1.25,P(13)+.15,N(13))+I(ND.sigla('ICMS','#7a3fa8'),540,900,1.25,P(13)+.3,N(13));
  if(em(P(14),N(14))){const c=P(14,'o posto')-.1;o+=t<c?placa('?',540,780,330,P(14),c):I(JJ.nome('TUDO',300),540,620,1.5,P(14,'tudo')-.15,N(14))+I(JJ.nome('UM POUCO',440),540,790,1.5,P(14,'só um')-.15,N(14))+I(JJ.nome('NADA',300),540,960,1.5,P(14,'ou nada')-.15,N(14))}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(ND.posto,540,1640,.95,.1);
  else if(t<N(2))v=J(GR.folhinha('JANEIRO','01'),540,1640,.9,P(2));
  else if(t<N(5))v=J(JJ.nome('DESCONTO',420),540,1640,1.4,P(5,'então'));
  else if(t<N(7))v=J(ND.iogurte,540,1630,1,P(7,'igual')-.3);
  else if(t<N(9))v=J(ND.bala,540,1640,1.1,P(9,'isso'));
  else if(t<N(12))v=J(ND.litros(1),540,1640,.95,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15,'existe'));
  else if(t<N(17))v=J(ND.carsal,540,1650,1.2,P(17,'movido')-.2);
  else if(t<P(19,'comenta'))v=J(ND.posto,540,1640,.95,P(19));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);",""" if(cri&&t>P(10,'num')&&t<N(10))ti+=etq(['50 LITROS x R$ 0,07 = R$ 3,50',540,1420,P(10,'num'),N(10),.82],t);""")
open('src/video.html','w').write(t)
