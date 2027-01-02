"""Gera src/video.html (1080x1920) a partir do ep. 8. Supremo contra Supremo."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';import * as TR from './treta.js';import * as SU from './supremo.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep15-supremo: Supremo contra Supremo.")
bl("const CAM=","const cam=","""const BRA=[2540,2790,.72],PRN=[2575,3060,2.6],BSB2=[2642,2830,1.3],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(3),...PRN],[P(3,'flávio'),...BSB2],[P(5),...BRA],[P(7),...BSB2],[P(9),...BRA],[P(11),...BSB2],[P(13),...PRN],[P(15),...BSB2],[P(17),...BRA],[P(20),...BSB2]];
const FO=[];
const ZO=[[0,P(0,'e outro'),'car',1],[P(0,'e outro'),N(0),'car',0],[P(2),P(2,'e quem'),'car',3],[P(2,'e quem'),N(2),'car',2],[P(4),N(4),'car',2],[P(8),N(8),'car',1],[P(10),N(10),'car',0],[P(12),N(12),'car',2],[P(16),N(16),'car',3],[P(19),N(19),'car',0],[P(21),N(21),'car',3],[P(22),P(22,'comenta'),'car',1],[P(22,'comenta'),F[22].b+.35,'car',0]];
const TI=[[0,P(0,'e outro'),'UM MINISTRO *MANDOU*'],[P(0,'e outro'),N(0),'OUTRO MANDOU *DESFAZER!*'],[P(1),N(1),'NO *MESMO DIA*'],[P(2),P(2,'e quem'),'SUPREMO X *SUPREMO?!*'],[P(2,'e quem'),N(2),'QUEM É *O JUIZ?!*'],[P(3),P(3,'flávio'),'ELEITO *SENADOR*'],[P(3,'flávio'),N(3),'DINO *SEGUROU*'],[P(4),N(4),'UÉ, *POR QUÊ?*'],[P(5),P(5,'a maioria'),'ELE *PODIA* CONCORRER?'],[P(5,'a maioria'),N(5),'MAIORIA DIZ *QUE NÃO*'],[P(7),N(7),'FUX *DERRUBOU*'],[P(8),N(8),'BOTÃO DE *DESFAZER!*'],[P(9),P(9,'e o fux'),'A TURMA *APOIOU DINO*'],[P(9,'e o fux'),N(9),'FUX *DE NOVO!*'],[P(10),N(10),'TÔ *PERDIDO!*'],[P(11),P(11,'fux diz'),'O QUE DIZ *DINO*'],[P(11,'fux diz'),N(11),'O QUE DIZ *FUX*'],[P(12),N(12),'E QUEM *GANHOU?*'],[P(13),N(13),'POR ENQUANTO, *VALE*'],[P(15),N(15),'A *REGRA NOVA*'],[P(16),N(16),'PRECISA DE *REGRA?!*'],[P(17),N(17),'JÁ TINHAM *TENTADO*'],[P(19),N(19),'LÁ EM CASA *É IGUAL!*'],[P(20),N(20),'E QUEM *DECIDE?*'],[P(21),N(21),'*A VÓ*'],[P(22),P(22,'comenta'),'*PODE* ISSO?'],[P(22,'comenta'),F[22].b+.35,'*COMENTA* AÍ!']];
const ET=[['16 DE DEZEMBRO DE 2026',540,1125,P(1)+.3,N(1),.8],['PARANÁ',540,1125,P(3,'pelo')-.2,P(3,'flávio'),.85],['TSE: 4 VOTOS CONTRA, SEM RESULTADO',540,1125,P(5,'a maioria')+.3,N(5),.76],['17 DE DEZEMBRO DE 2026',540,1125,P(9)+.3,N(9),.8],['ARGUMENTO EM RESUMO',540,1125,P(11)+.4,N(11),.8],['ATÉ A JUSTIÇA ELEITORAL DECIDIR',540,1125,P(13)+.3,N(13),.8],['PROPOSTA DE 28/12, NÃO VOTADA',540,1125,P(15)+.5,N(15),.8],['JULGAMENTO PARADO',540,1125,P(17,'e parado')-.1,N(17),.85]];

""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+area('PR',t,P(3)-.2,'#ffc400',z,N(3),.9)+nome('BRASIL',2560,2700,t>=P(1)&&(CAM.findLast(c=>t>=c[0])||[0,0,0,1])[3]>1?0:130)+(t>P(3)&&t<P(3,'flávio')?nome('PARANÁ',2570,3055,44):'')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  const dupla=(a,b,y=800)=>I(SU.juiz(0),290,y,1.15,a,b)+I(SU.nome('DINO'),290,y+290,.85,a,b)+I(SU.juiz(3),790,y,1.15,a,b)+I(SU.nome('FUX'),790,y+290,.85,a,b);
  if(em(P(1),N(1))){const c=P(1,'sobre');o+=t<c?I(SU.templo,540,780,1.15,P(1),c):I(SU.diploma(),540,760,1.25,c,N(1))}
  if(em(P(3,'flávio'),N(3)))o+=I(SU.juiz(0),250,800,1.15,P(3,'flávio'),N(3))+I(SU.nome('DINO'),250,1050,.8,P(3,'flávio'),N(3))+I(SU.diploma(t>P(3,'segurar')?'x':''),730,740,.95,P(3,'flávio')+.1,N(3));
  if(em(P(5),N(5))){const c=P(5,'a maioria');o+=t<c?I(obj.urna,540,740,1.6,P(5),c):I(SU.dedo('4 VOTOS'),540,740,1.15,c,N(5))}
  if(em(P(7),N(7)))o+=I(SU.juiz(3),250,800,1.15,P(7),N(7))+I(SU.nome('FUX'),250,1050,.8,P(7),N(7))+I(SU.diploma(t>P(7,'derrubou')?'ok':'x'),730,740,.95,P(7),N(7));
  if(em(P(9),N(9))){const c=P(9,'e o fux');o+=t<c?ate(3).map(i=>I(SU.juiz(i),220+i*320,i==1?860:900,.95,P(9)+i*.12,c)).join('')+I(SU.diploma('x'),540,560,.72,P(9,'ficou'),c):I(SU.juiz(3),250,800,1.15,c,N(9))+I(SU.nome('FUX'),250,1050,.8,c,N(9))+I(SU.diploma('ok'),730,740,.95,c+.2,N(9))}
  if(em(P(11),N(11))){const c=P(11,'fux diz');o+=t<c?I(SU.doc('DINO',['ESPERAR O FIM','DO JULGAMENTO'],AZ),540,760,1.35,P(11),c):I(SU.doc('FUX',['DIPLOMA É COM','A JUSTIÇA ELEITORAL'],VD).replaceAll('font-size="80"','font-size="70"'),540,760,1.35,c,N(11))}
  if(em(P(13),N(13)))o+=I(SU.diploma('ok'),540,760,1.35,P(13),N(13));
  if(em(P(15),N(15))){const c=P(15,'ministro sozinho');o+=t<c?I(SU.juiz(1),540,780,1.35,P(15),c)+I(SU.nome('FACHIN',340),540,1040,.8,P(15),c):I(SU.doc('REGRA',['SOZINHO, NÃO','DERRUBA COLEGA'],AZ),540,760,1.35,c,N(15))}
  if(em(P(17),N(17))){const c=P(17,'tá dois');o+=t<c?I(SU.juiz(2),540,780,1.35,P(17),c)+I(SU.nome('GILMAR',340),540,1040,.8,P(17),c):I(SU.dedo('2 X 1'),540,740,1.5,c,N(17))}
  if(em(P(20),N(20)))o+=I(SU.dedo('?'),540,740,1.7,P(20),N(20));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<P(0,'e outro'))v=J(SU.juiz(0),540,1640,.95,.1);
  else if(t<N(0))v=J(SU.juiz(0),290,1640,.95,.1)+J(SU.juiz(3),790,1640,.95,P(0,'e outro'));
  else if(t<N(2))v=J(SU.ringue,540,1680,.85,P(2))+J(SU.juiz(0),340,1580,.75,P(2)+.1)+J(SU.juiz(3),740,1580,.75,P(2)+.2);
  else if(t<N(4))v=J(SU.diploma('x'),540,1640,.85,P(4));
  else if(t<N(8))v=J(SU.botao(t>P(8,'apertou')+.2?1:0),540,1600,1.15,P(8));
  else if(t<N(10))v=J(TR.caixa,290,1640,1,P(10,'mais')-.2)+J(TR.caixa,790,1640,1,P(10,'mais'));
  else if(t<N(12))v=J(SU.dedo('? X ?'),540,1640,1,P(12));
  else if(t<N(16))v=J(SU.templo,540,1640,.9,P(16));
  else if(t<N(19))v=J(JG.gente(3),290,1640,.95,P(19,'minha'))+J(JG.gente(1),790,1640,.95,P(19,'meu'));
  else if(t<N(21))v=J(SU.vo,540,1650,1.1,P(21));
  else if(t<P(22,'comenta'))v=J(SU.juiz(0),290,1640,.95,P(22,'um ministro'))+J(SU.juiz(3),790,1640,.95,P(22,'do outro')-.2);
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(6,'um ministro')&&t<N(6))ti+=etq(['PEDIDO DE VISTA DE ANDRÉ MENDONÇA',540,1420,P(6,'um ministro'),N(6),.74],t);
 if(cri&&t>P(14,'mas')&&t<N(14))ti+=etq(['QUEM JULGA É O TSE',540,1420,P(14,'mas'),N(14),.9],t);""")
open('src/video.html','w').write(t)
