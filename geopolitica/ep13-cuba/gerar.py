"""Gera src/video.html (1080x1920) a partir do ep. 8. O ataque dos EUA a Cuba."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';import * as CB from './cuba.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 13: os EUA bombardearam Cuba (opiniao).")
bl("const CAM=","const cam=","""const CUB=[2000,2098,2.7],CAR=[1960,2010,1.6],AME=[1700,1860,.56];
const CAM=[[0,...AME],[P(1),...CAR],[P(1,'o alvo'),1960,2075,3.4],[P(3),...CUB],[P(5),...AME],[P(7),...CAR],[P(8),...AME],[P(10),...AME],[P(12),1880,1990,1.15],[P(12,'depois'),...CUB],[P(14),...AME],[P(15),...CUB],[P(18),...CUB]];
const FO=[];
const ZO=[[0,N(0),'car',1],[P(2),N(2),'car',2],[P(4),N(4),'car',1],[P(6),N(6),'car',3],[P(9),N(9),'car',2],[P(13),P(13,'que ex'),'car',0],[P(13,'que ex'),N(13),'car',1],[P(16),N(16),'car',3],[P(19),P(19,'hoje'),'car',2],[P(19,'hoje'),N(19),'car',0],[P(21),P(21,'comenta'),'car',1],[P(21,'comenta'),F[21].b+.35,'car',0]];
const TI=[[0,N(0),'*BOMBARDEARAM* CUBA!'],[P(1),P(1,'trinta'),'HOJE DE *MADRUGADA*'],[P(1,'trinta'),P(1,'o alvo'),'*32 BOMBAS*'],[P(1,'o alvo'),N(1),'ESTALEIRO EM *HAVANA*'],[P(2),N(2),'ATACOU *QUEM?!*'],[P(3),N(3),'*NINGUÉM*'],[P(4),N(4),'ENTÃO *POR QUÊ?!*'],[P(5),P(5,'o trump'),'DRONES E *MÍSSEIS*'],[P(5,'o trump'),P(5,'mas ning'),'TRUMP *POSTOU FOTOS*'],[P(5,'mas ning'),N(5),'*NINGUÉM* CONFIRMOU'],[P(6),N(6),'JÁ VI *ESSE FILME!*'],[P(7),P(7,'juraram'),'*IRAQUE,* 2003'],[P(7,'juraram'),P(7,'nunca'),'JURARAM QUE *TINHA ARMA*'],[P(7,'nunca'),N(7),'*NUNCA* ACHARAM'],[P(8),N(8),'O QUE DIZ A *LEI*'],[P(9),N(9),'E O *CONGRESSO?*'],[P(10),P(10,'até'),'*NÃO* VOTOU'],[P(10,'até'),N(10),'ATÉ *REPUBLICANO* RECLAMOU'],[P(12),P(12,'depois'),'1961: *INVASÃO*'],[P(12,'depois'),N(12),'EMBARGO: *+60 ANOS*'],[P(13),P(13,'que ex'),'60 ANOS DE *CASTIGO?!*'],[P(13,'que ex'),N(13),'QUE EX *RANCOROSO!*'],[P(14),N(14),'O MUNDO *VOTOU*'],[P(15),P(15,'especialistas'),'APERTARAM O *PETRÓLEO*'],[P(15,'especialistas'),N(15),'*96 MIL* CIRURGIAS NA FILA'],[P(16),N(16),'QUEM PAGA É O *POVO!*'],[P(18),P(18,'quem decide'),'ISSO *NÃO* DÁ DIREITO'],[P(18,'quem decide'),N(18),'QUEM DECIDE É *O POVO*'],[P(19),P(19,'hoje'),'E SE *A MODA PEGA?*'],[P(19,'hoje'),N(19),'AMANHÃ É *MEU QUINTAL!*'],[P(21),P(21,'comenta'),'DEFESA OU *COVARDIA?*'],[P(21,'comenta'),F[21].b+.35,'*COMENTA* AÍ!']];
const ET=[['NÚMERO DADO POR TRUMP',540,1125,P(1,'trinta')+.3,P(1,'o alvo'),.8],['28 DE DEZEMBRO DE 2026',540,1125,P(1)+.2,P(1,'trinta'),.8],['VERSÃO DO GOVERNO AMERICANO',540,1125,P(5)+.3,P(5,'o trump'),.8],['CARTA DA ONU, RESUMIDA',540,1125,P(8)+.4,N(8),.8],['TRUMP DIZ QUE AVISOU ANTES',540,1125,P(10)+.3,N(10),.8],['BAÍA DOS PORCOS, 1961',540,1125,P(12,'em mil')+.4,P(12,'depois'),.8],['ASSEMBLEIA DA ONU, 28/10/2026',540,1125,P(14)+.4,N(14),.78],['DADO DE MAIO DE 2026',540,1125,P(15,'especialistas')+.4,N(15),.8]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
r("4800-540/z","7200-540/z");r("2700-750/z","4050-750/z")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('US',t,-9,'#2f62a8',z,999,.55)+area('CU',t,-9,'#c4123a',z,999,.95,.5)+[...(z<1?[['EUA',1690,1700,120]]:[]),['BRASIL',2560,2700,120],['MÉXICO',1540,2030,44]].map(n=>nome(...n)).join('')+(z>1?nome('CUBA',2030,2160,34):nome('CUBA',2030,2190,56))}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b,mx=(x,y)=>[(x-CC[0])*CC[2]+540,(y-CC[1])*CC[2]+700],CC=cam(t);
  if(em(P(1),N(1))){const a=P(1,'trinta'),b=P(1,'o alvo');if(t<b){o+=ate(3).map(i=>{const k=(t-P(1)-i*.18)/2.1;return k<0||k>1.6?'':D1(0,250+i*290-k*60,lp(-150,1000,k),.95,`<g transform="rotate(176)">${CB.caca}</g>`)}).join('');if(t>a)o+=placa('32 BOMBAS',540,560,150,a,b)+ate(12).map(i=>{const y=((i*197+(t-a)*1000)%700)+640;return y<1060?D1(0,80+i*241%940,y,.5,CB.bomba):''}).join('')}
   else o+=I(CB.estaleiro,540,770,1.5,b,N(1))}
  if(em(P(5),N(5))){const c=P(5,'o trump');o+=t<c?I(CB.beua,540,560,1,P(5),c)+I(CB.drone,290,900,1,P(5,'drones'),c)+I(obj.missil||CB.bomba,790,900,1,P(5,'mísseis'),c):`<g transform="translate(540 760)"><rect x="-330" y="-240" width="660" height="480" rx="20" fill="#fff3cf" stroke="#2b0412" stroke-width="12"/><text y="-120" font-size="110" fill="#1f5fb0">FOTOS</text><text y="150" font-size="250" fill="#c4123a">?</text></g>`+D1(0,540+Math.sin(t*3)*230,800+Math.cos(t*4)*80,1.3,EK.lupa)}
  if(em(P(7),N(7))){const c=P(7,'juraram'),d=P(7,'nunca');o+=t<c?I(CB.claquete,540,750,1.6,P(7),c):I(CB.doc('RELATÓRIO','TEM ARMA!','?'),310,760,1.05,c,N(7),-4)+(t<d?D1(0,720+Math.sin(t*4)*120,740+Math.cos(t*5)*70,1.4,EK.lupa):placa('ACHARAM: 0',650,900,140,d,N(7)))}
  if(em(P(8),N(8))){const a=P(8,'pra se'),b=P(8,'ou com');o+=I(CB.carta(t>a,t>b),540,790,1.25,P(8),N(8))}
  if(em(P(10),N(10))){const c=P(10,'até');o+=I(CB.capitolio,540,790,1.35,P(10)-.5,N(10))+(t<c?placa('0 VOTAÇÃO',540,1010,110,P(10),c):I(NT.terno('#a02a2a'),300,900,.95,c,N(10))+I(NT.naogostei,560,700,1,c+.4,N(10))+I(NT.naogostei,800,760,1,c+.6,N(10)))}
  if(em(P(12),N(12))){const a=P(12,'em mil'),b=P(12,'depois');if(t<b){const[x0,y0]=mx(1830,1900),[x1,y1]=mx(1960,2085);o+=seta(x0,y0-120,x1,y1,-.2,a,b,t,'#1f5fb0',1.1)+placa('1961',800,560,150,a+.3,b)}else o+=I(CB.corrente,540,700,1.35,b,N(12),8)+I(CB.corrente,540,700,1.35,b+.15,N(12),-8)+I(obj.cadeado||EK.lupa,540,720,1.3,b+.35,N(12))}
  if(em(P(14),N(14))){const a=P(14,'cento'),b=P(14,'só');o+=D1(0,320,1060,1.15,NT.placar('ACABAR',t>a?'130':'?','#1e9b45',Math.max(250,500*io((t-a)/.6))))+D1(0,760,1060,1.15,NT.placar('MANTER',t>b?'17':'?','#c4123a',250))}
  if(em(P(15),N(15))){const c=P(15,'especialistas');o+=t<c?I(CB.barril,540,740,1.5,P(15),c)+I(CB.xis,540,740,1.5,P(15,'apertaram'),c):I(CB.hosp(Math.sin(t*9)>.2),540,890,1.05,c,N(15))+placa('+ DE 96 MIL',540,570,120,P(15,'mais de'),N(15))}
  if(em(P(18),N(18))){const c=P(18,'quem decide');o+=t<c?I(CB.bomba,540,760,2,P(18),c)+I(CB.xis,540,760,1.9,P(18,'não dá'),c):I(CB.bcuba(),540,540,1.05,c,N(18))+ate(4).map(i=>D1(0,170+i*247,930-Math.abs(Math.sin(t*5+i))*26,.85*(pop((t-c-i*.1)/.25)||.01),JG.gente(i))).join('')}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(CB.bomba,170,1610,1.2,.1)+J(CB.bcuba(),540,1640,1.15,P(0,'cuba')-.3)+J(CB.bomba,910,1610,1.2,.2);
  else if(t<N(2))v=J(CB.bcuba(),540,1640,1.25,P(2));
  else if(t<N(4))v=J(CB.bomba,540,1630,1.7,P(4,'jogaram'));
  else if(t<N(6))v=J(CB.claquete,540,1640,1.15,P(6,'filme')-.3);
  else if(t<N(9))v=J(CB.capitolio,540,1640,1.15,P(9));
  else if(t<P(13,'que ex'))v=J(CB.corrente,540,1620,1.25,P(13));
  else if(t<N(13))v=J(obj.partido||CB.xis,540,1640,1.4,P(13,'que ex'));
  else if(t<N(16))v=ate(3).map(i=>J(JG.gente(i),220+i*320,1640,.9,P(16,'quem')+i*.1)).join('');
  else if(t>=P(19)&&t<P(19,'hoje'))v=J(CB.caca,540,1640,1.3,P(19));
  else if(t>=P(19,'hoje')&&t<N(19))v=t<P(19,'amanhã')?J(CB.bcuba(),540,1640,1.2,P(19,'hoje')):J(EK.lupa,800,1640,1,999)+J(NT.arvore(1,0),540,1660,.95,P(19,'amanhã'))+J(CB.xis,1300,0,.1,999);
  else if(t>=P(21)&&t<P(21,'comenta'))v=J(CB.beua,280,1640,1,P(21,'foi defesa'))+J(CB.bcuba(),800,1640,1,P(21,'foi covardia')-.1);
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(11,'e o brasil')&&t<N(11))ti+=etq(['NOTA DO GOVERNO BRASILEIRO',540,1420,P(11,'e o brasil'),N(11),.85],t);
 if(cri&&t>P(17,'os estados')&&t<N(17))ti+=etq(['O OUTRO LADO',540,1420,P(17,'os estados'),N(17),.95],t);""")
open('src/video.html','w').write(t)
