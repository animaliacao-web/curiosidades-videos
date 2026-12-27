"""Gera src/video.html (1080x1920) a partir do ep. 8. Mapa do Brasil com os seis estados acendendo."""
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as GR from './grana.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 10: o aumento de salario dos governadores.")
bl("const CAM=","const cam=","""const CB=[2790,1340,.62],CRN=[3130,1080,1.15],CPR=[2690,1720,1.15],CRJ=[2980,1600,1.15];
// sigla, nome, percentual, ponto no mapa, desvio da etiqueta, entrada
const UF=[['RN','89,5%',3338,896,-200,-10,P(5)],['RJ','64,6%',3067,1636,60,70,P(12,'rio de')],['PE','59%',3272,1010,-160,95,P(12,'pernam')],['SC','37,3%',2727,1875,110,-5,P(12,'santa')],['MS','18%',2540,1556,-60,-10,P(14)],['PR','3%',2679,1750,-150,25,P(14,'e paran')]];
const CAM=[[0,...CB],[P(5),...CRN],[P(12),...CB],[P(16),...CPR],[P(18),...CB],[P(22),...CRN],[P(24),...CRJ]];
const FO=[];
const ZO=[[0,P(0,'tô rico'),'car',0],[P(0,'tô rico'),N(0),'car',2],[P(2),N(2),'car',3],[P(4),N(4),'car',1],[P(6),N(6),'car',1],[P(8),N(8),'car',2],[P(11),N(11),'car',0],[P(13),N(13),'car',1],[P(15),N(15),'car',2],[P(17),N(17),'car',0],[P(19),N(19),'car',2],[P(23),N(23),'car',3],[P(25),N(25),'car',0],[P(28),N(28),'car',0],[P(30),P(30,'comenta'),'car',2],[P(30,'comenta'),F[30].b+.35,'car',1]];
const TI=[[0,P(0,'cento'),'SALÁRIO MÍNIMO *SUBIU!*'],[P(0,'cento'),P(0,'tô rico'),'*+ R$ 122*'],[P(0,'tô rico'),N(0),'*TÔ RICO!*'],[P(1),N(1),'PRO *GOVERNADOR...*'],[P(2),N(2),'*20 MIL?!*'],[P(3),N(3),'SÓ DE *AUMENTO*'],[P(4),N(4),'*QUAL* GOVERNADOR?!'],[P(5),N(5),'RIO GRANDE *DO NORTE*'],[P(6),N(6),'QUASE *DOBROU!*'],[P(7),P(7,'a assem'),'QUASE *90%*'],[P(7,'a assem'),N(7),'APROVADO POR *UNANIMIDADE*'],[P(8),N(8),'É *DOENÇA?*'],[P(9),N(9),'TODO MUNDO *VOTA IGUAL*'],[P(11),N(11),'FOI *SÓ LÁ?*'],[P(12),N(12),'*6 ESTADOS*'],[P(13),N(13),'*TEM MAIS?!*'],[P(14),N(14),'*6 ESTADOS*'],[P(15),N(15),'COITADO DO *PARANÁ!*'],[P(16),N(16),'COITADO *NADA*'],[P(17),N(17),'E O *MEU?*'],[P(18),P(18,'vai'),'O SEU: *7,5%*'],[P(18,'vai'),N(18),'VAI PRA *R$ 1.743*'],[P(19),N(19),'*QUANTOS MEUS?*'],[P(20),N(20),'1 DELE = QUASE *24* SEUS'],[P(21),N(21),'*24 CARAMELOS!*'],[P(22),P(22,'no rio'),'O *OUTRO LADO*'],[P(22,'no rio'),P(22,'dizem'),'PARADO DESDE *2015*'],[P(22,'dizem'),N(22),'*DIZEM:* É INFLAÇÃO'],[P(23),N(23),'11 ANOS *SEM AUMENTO?*'],[P(24),N(24),'NO RIO: *ABRE MÃO*'],[P(25),N(25),'*DE GRAÇA?*'],[P(26),N(26),'SALÁRIO DE *POLICIAL*'],[P(28),N(28),'*+90%* DE RAÇÃO!'],[P(30),P(30,'o aumento'),'E NO *SEU ESTADO?*'],[P(30,'o aumento'),P(30,'comenta'),'*JUSTO* OU *SACANAGEM?*'],[P(30,'comenta'),F[30].b+.35,'*COMENTA* AÍ!']];
const ET=[['VALOR APROVADO PELA ASSEMBLEIA',540,1120,P(1)+.4,N(1),.75],['POR MÊS',540,1120,P(3,'por mês'),N(3),.95],['VALOR APROVADO PELA ASSEMBLEIA',540,1120,P(5)+.4,N(5),.75],['AUMENTOS APROVADOS EM DEZEMBRO DE 2026',540,1150,P(12)+.3,N(12),.62],['AUMENTOS APROVADOS EM DEZEMBRO DE 2026',540,1150,P(14)+.1,N(14),.62],['SALÁRIO MÍNIMO DE 2027',540,1120,P(18)+.3,N(18),.8],['R$ 41.544 ÷ R$ 1.743 = 23,8',540,1130,P(20)+.4,N(20),.8],['JUSTIFICATIVA DO PROJETO NO RN',540,1120,P(22,'no rio'),N(22),.75],['FOI O QUE ELE ANUNCIOU',540,1120,P(24)+.4,N(24),.8],['FOI O QUE ELE ANUNCIOU',540,1120,P(26)+.2,N(26),.8]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#e8b51c',z,999,.62)+NM.map(n=>nome(...n)).join('')+UF.map((u,i)=>area('e'+u[0],t,u[6],i?'#e2304f':'#c4123a',z,999,.95,.35)).join('')}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
t=t[:i]+r"""
 const placa=(s,x,y,f,a,b,c='#ffc400')=>{if(t<a||t>=b)return'';const w=larg(s,f,'A')+70;return`<g transform="translate(${x} ${y}) scale(${pop((t-a)/.22)})"><rect x="${-w/2}" y="${-f*.72}" width="${w}" height="${f*1.44}" rx="22" fill="#140a06" stroke="${c}" stroke-width="10"/><text y="${f*.36}" font-size="${f}" fill="${c}">${s}</text></g>`},rs=n=>'R$ '+String(Math.round(n)).replace(/(\d)(\d{3})$/,'$1.$2');
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  // moedinha esmagada pela montanha de dinheiro
  if(em(P(1),N(1))){const a=P(1,'aprov'),k=cl((t-a)/.28);o+=D1(0,540,1000,k<1?1.1:0.01,EK.moeda('+122'))+(t>=a?D1(0,540,lp(-300,790,k*k)+(k==1?Math.sin((t-a)*60)*12*Math.exp(-(t-a-.28)*8):0),1.05,GR.monte(21)):'')+placa('+ R$ 19.629',540,560,130,a+.4,N(1))}
  if(em(P(3),N(3)))o+=D1(0,540,850,1.05,GR.monte(21))+placa('+ R$ 19.629',540,560,130,P(3)-1,N(3))+I(GR.folhinha('TODO','MÊS'),850,900,.7,P(3,'por mês'),N(3),8);
  // Rio Grande do Norte: de 21 mil pra 41 mil
  if(em(P(5),N(5))){const a=P(5,'de vinte'),b=P(5,'pra quarenta');o+=I(GR.gov,250,800,1.1,P(5)+.2,N(5))+(t<b?placa('R$ 21.914',690,620,110,a,N(5),'#fff'):placa(rs(lp(21914,41544,io((t-b)/.9))),690,620,130,b,N(5)))+(t>b?D1(0,730,930,.62,GR.monte(Math.ceil(21*io((t-b)/.9)))):'')}
  {const a=P(7,'a assem');if(em(P(7),N(7)))o+=t<a?placa('+ 89,5%',540,720,230,P(7),a):ate(10).map(i=>I(JG.gente(i),130+i%5*205,650+Math.floor(i/5)*320,.6,a+i*.04,N(7))+I(GR.sim,130+i%5*205+62,650+Math.floor(i/5)*320-95,.72,a+.6+i*.07,N(7))).join('')}
  if(em(P(9),N(9)))o+=ate(10).map(i=>I(JG.gente(i),130+i%5*205,650+Math.floor(i/5)*320,.6,P(9)-1,N(9))+I(GR.sim,130+i%5*205+62,650+Math.floor(i/5)*320-95+Math.sin(t*12)*14,.72,P(9)-1,N(9))).join('');
  // etiquetas dos estados, presas ao mapa
  if(em(P(12),N(12))||em(P(14),N(14)))o+=UF.map(([s,p,px,py,dx,dy,a])=>{if(t<a)return'';const X1=px*z+X+dx,Y1=py*z+Y+dy;return`<g transform="translate(${X1} ${Y1}) scale(${pop((t-Math.max(a,P(12)))/.25)*(t<a+.7&&s!='RN'?1.5:1.2)})"><rect x="-122" y="-34" width="244" height="68" rx="16" fill="#140a06" stroke="#ffc400" stroke-width="6"/><text y="19" font-size="50" fill="#fff">${s} <tspan fill="#ffc400">+${p}</tspan></text></g>`}).join('');
  if(em(P(16),N(16)))o+=I(GR.gov,250,800,1.1,P(16),N(16))+placa('JÁ ERA',690,620,90,P(16,'lá já'),N(16),'#fff')+placa('R$ 33.763',690,800,140,P(16,'trinta'),N(16));
  // o salario minimo
  if(em(P(18),N(18))){const b=P(18,'vai');o+=I(EK.moeda('R$'),240,800,2,P(18),N(18))+(t<b?placa('+ 7,5%',690,780,170,P(18),b):placa(rs(lp(1621,1743,io((t-b)/.7))),690,780,170,b,N(18)))}
  if(em(P(20),N(20)))o+=I(GR.gov,250,760,1.15,P(20),N(20))+`<text x="500" y="800" font-size="190" fill="#fff" stroke="#2a1204" stroke-width="26" paint-order="stroke">=</text>`+ate(24).map(i=>I(EK.moeda(i==23?'0,8':'1'),640+i%4*108,470+Math.floor(i/4)*108,.78,P(20)+.4+i*.045,N(20))).join('');
  if(em(P(21),N(21)))o+=ate(24).map(i=>{const a=P(21)+i*.05;return t<a?'':D1(0,115+i%6*170,520+Math.floor(i/6)*190+(Math.abs(Math.sin(t*9+i))*-14),.36*pop((t-a)/.2),caramelo)}).join('');
  // o argumento
  if(em(P(22),N(22))){const a=P(22,'no rio'),c=P(22,'dizem'),y=Math.min(2026,2015+Math.floor(cl((t-a-.5)/2)*11));o+=t<a?I(GR.gov,540,760,1.4,P(22),a):t<c?I(GR.gov,250,800,1.05,a-1,c)+I(GR.folhinha('SALÁRIO PARADO'.slice(8),y),720,780,1.35,a,c):I(GR.gov,250,800,1.05,c-1,N(22))+I(JG.preco('PREÇO'),700,620,1.6,c+.1,N(22),-6)+I(JG.pao,620,880,1,c+.2,N(22))+I(JG.carro,840,960,.7,c+.3,N(22))}
  if(em(P(24),N(24)))o+=I(GR.gov,270,800,1.1,P(24),N(24))+placa('R$ 36.000',730,760,130,P(24)+.3,N(24))+I(GR.contra,730,760,1.3,P(24,'abrir'),N(24));
  if(em(P(26),N(26)))o+=I(GR.gov,270,800,1.1,P(26),N(26))+I(GR.distintivo,750,770,1.25,P(26,'vai'),N(26));
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';
  if(t<P(0,'tô rico'))v=icon(EK.moeda('+122'),540,1640,2.3,t,P(0,'cento'),99);
  else if(t<N(0))v=ate(14).map(i=>{const y=((i*263+t*900)%2000)-60;return D1(0,70+i*217%960,y,.7,EK.moeda('+122'))}).join('');
  if(t>=P(2)&&t<N(2))v=D1(0,540,1640,.95,GR.monte(21));
  if(t>=P(28)&&t<N(28))v=icon(GR.racao,540,1640,1.05,t,P(28,'vou'),N(28));
  if(t>=P(30)&&t<P(30,'comenta'))v=icon(GR.gov,290,1640,.95,t,P(30,'o aumento'),999)+D1(0,780,1690,t>P(30,'o aumento')?.6:.01,GR.monte(21));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","if(cri&&t>P(27,'e por')&&t<N(27))ti+=etq(['VOTAÇÕES: DEZEMBRO. ELEIÇÃO: OUTUBRO.',540,1420,P(27,'e por'),N(27),.8],t);")
open('src/video.html','w').write(t)
