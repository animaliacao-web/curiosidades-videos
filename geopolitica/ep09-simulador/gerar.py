"""Gera src/video.html (1080x1920) a partir do ep. 8. Mapa do Brasil como tela de videogame."""
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 9: simulador de Brasil, botao vermelho e botao dourado.")
bl("const CAM=","const cam=","""const V='#d0173c',O='#ffc400',G0='#6fa84f';
const MODO=[[-1,G0,''],[P(0,'e o brasil')-.05,V,'COMUNISTA'],[P(2,'agora')-.05,O,'100% CAPITALISTA'],[P(4),G0,'ESCOLHA UM BOTÃO'],[P(5),V,'COMUNISTA'],[P(21,'aperta')+.5,O,'100% CAPITALISTA'],[P(32,'qual'),G0,'DESLIGADO'],[P(35),'#e8801c','MISTURADO']];
const BUG=[[P(16),N(20)],[P(27),N(29)]];
const CAM=[[0,2640,1300,.62],[P(2,'agora'),2700,1300,.7],[P(4),2640,1300,.6],[P(5),2640,1300,.66],[P(14),2700,1300,.8],[P(17),2640,1300,.62],[P(22),2640,1300,.66],[P(24),2700,1300,.8],[P(28),2640,1300,.62],[P(30),2700,1300,.8],[P(33),2640,1300,.62],[P(35),2640,1300,.72]];
const FO=[];
const ZO=[[0,P(0,'e o brasil')-.05,'car',1],[P(2),P(2,'agora')-.05,'car',3],[P(6),P(6,'escola')-.4,'car',0],[P(8),N(8),'car',0],[P(10),N(10),'car',2],[P(13),N(13),'car',0],[P(15),N(15),'car',3],[P(18),N(18),'car',1],[P(21),P(21,'aperta'),'car',1],[P(23),P(23,'e o pão'),'car',0],[P(25),P(25,'cadê'),'car',0],[P(27),N(27),'car',3],[P(29),N(29),'car',1],[P(32),P(32,'qual'),'car',1],[P(34),N(34),'car',2],[P(37),P(37,'só quero'),'car',1],[P(37,'só quero'),P(37,'e você'),'car',3],[P(37,'e você'),P(37,'comenta'),'car',0],[P(37,'comenta'),F[37].b+.35,'car',1]];
const TI=[[0,P(0,'e o brasil')-.05,'*SOCORRO!*'],[P(0,'e o brasil'),N(1),'O BRASIL VIROU *COMUNISTA!*'],[P(2,'agora'),N(2),'AGORA VIROU *CAPITALISTA!*'],[P(4),N(4),'SIMULADOR DE *BRASIL*'],[P(5),P(5,'tudo'),'BRASIL *COMUNISTA*'],[P(5,'tudo'),N(5),'TUDO *DO ESTADO*'],[P(6,'escola')-.4,N(6),'TUDO *DE GRAÇA?*'],[P(7),P(7,'e emprego'),'ESSA É A *PROMESSA*'],[P(7,'e emprego'),N(7),'*EMPREGO* TINHA'],[P(8),N(8),'E *ESCOLA?*'],[P(9),P(9,'vinte'),'RÚSSIA: *3 EM CADA 10* LIAM'],[P(9,'vinte'),N(9),'DEPOIS: *3 EM CADA 4*'],[P(10),N(10),'E *MÉDICO?*'],[P(11),P(11,'uma das'),'CUBA: *8 POR MIL*'],[P(11,'uma das'),N(11),'DAS *MAIORES* DO MUNDO'],[P(13),N(13),'QUERO UM *CARRO!*'],[P(14),P(14,'demorava'),'ENTRA NA *FILA*'],[P(14,'demorava'),N(14),'UNS *12 ANOS*'],[P(15),N(15),'*12 ANOS?!*'],[P(16),N(16),'VOU *RECLAMAR!*'],[P(17),N(17),'O JORNAL É *DO ESTADO*'],[P(18),N(18),'VOTO EM *OUTRO!*'],[P(19),P(19,'na prática'),'OUTRO *QUEM?*'],[P(19,'na prática'),N(19),'*UM PARTIDO* SÓ'],[P(21,'aperta'),N(21),'BOTÃO *DOURADO*'],[P(22),P(22,'quase'),'100% *CAPITALISTA*'],[P(22,'quase'),P(22,'abrir'),'*QUASE ZERO* IMPOSTO'],[P(22,'abrir'),N(22),'EMPRESA EM *1 MINUTO*'],[P(23),P(23,'e o pão'),'ABRI *TRÊS!*'],[P(23,'e o pão'),N(23),'*40 MARCAS* DE PÃO'],[P(24),N(24),'LOJA *CHEIA*'],[P(25),P(25,'ai,'),'TÔ *RICO!*'],[P(25,'ai,'),P(25,'cadê'),'TORCI A *PATA!*'],[P(25,'cadê'),N(25),'CADÊ O *SUS?*'],[P(26),N(26),'PASSA O *CARTÃO*'],[P(27),N(27),'E QUEM *NÃO TEM?*'],[P(28),N(28),'*7 EM CADA 10* SÓ TÊM O SUS'],[P(30),P(30,'uma família'),'ESTADOS UNIDOS, *2010*'],[P(30,'uma família'),P(30,'o bombeiro'),'TAXA *NÃO PAGA*'],[P(30,'o bombeiro'),N(30),'FOI E *NÃO APAGOU*'],[P(32,'qual'),N(32),'QUEM É *100%?*'],[P(33),P(33,'a china'),'*NENHUM*'],[P(33,'a china'),P(33,'e singapura'),'CHINA TEM *BILIONÁRIO*'],[P(33,'e singapura'),P(33,'tem oito'),'SINGAPURA: *MERCADO LIVRE*'],[P(33,'tem oito'),N(33),'*8 EM CADA 10* EM PRÉDIO PÚBLICO'],[P(34),N(34),'TODO MUNDO *MISTURA?*'],[P(35),N(35),'A BRIGA É *A RECEITA*'],[P(37),P(37,'tem escola'),'EU IA NO *VERMELHO!*'],[P(37,'tem escola'),P(37,'só quero'),'TEM *ESCOLA E MÉDICO!*'],[P(37,'só quero'),P(37,'e você'),'SÓ QUERO *MEU CARRO!*'],[P(37,'e você'),P(37,'comenta'),'E *VOCÊ?*'],[P(37,'comenta'),F[37].b+.35,'*COMENTA* AÍ!']];
const ET=[['COMO FOI NA PRÁTICA, NÃO NA TEORIA',540,1125,P(5,'tudo')+.5,N(5),.72],['CENSO DE 1897',540,1125,P(9)+.4,P(9,'vinte'),.85],['CENSO DE 1937',540,1125,P(9,'vinte')+.2,N(9),.85],['MÉDICOS PARA CADA MIL PESSOAS',540,1125,P(11)+.4,N(11),.8],['SIMULAÇÃO: SITUAÇÃO INVENTADA',540,1120,P(4)+.4,N(4),.75],['NA ALEMANHA ORIENTAL, O CARRO TRABANT',540,1120,P(14,'na alemanha'),N(14),.7],['HOJE, NO BRASIL. FONTE: IBGE, 2019',540,1120,P(28)+.2,N(28),.75],['CASO REAL: TENNESSEE',540,1120,P(30)+.2,N(30),.8],['CONSTRUÍDO PELO GOVERNO',540,1120,P(33,'tem oito')+.3,N(33),.8]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  let q=MODO.length-1;while(t<MODO[q][0])q--;const M=MODO[q],A=MODO[q-1];h+=(A&&t<M[0]+.7?area('BR',t,-9,A[1],z,999,.85):'')+area('BR',t,M[0],M[1],z,999,.88,.5)+NM.map(n=>nome(...n)).join('')+`<g transform="translate(${BSB})"><path d="${est(44)}" fill="#fff3cf" stroke="#2b0412" stroke-width="7"/></g>`}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
t=t[:i]+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1)))o+=I(JG.console_(1),540,760,1.1,P(1),N(1));
  {const a=P(2,'agora');if(em(a,N(2)))o+=ate(22).map(i=>{const y=((i*263+(t-a)*900)%1300)-60;return y>330&&y<1130?D1(0,90+i*217%900,y,.62,i%2?JG.preco('R$'+(i*7%90+9)):EK.moeda()):''}).join('')}
  if(em(P(4),N(4)))o+=I(JG.console_(0),540,770,1.2,P(4),N(4));
  // vermelho: tudo do Estado
  {const b=N(5),L=[['fábrica',JG.fabrica,300,570],['fazenda',JG.fazenda,790,570],['banco',JG.banco,300,930],['padaria',JG.loja('PADARIA'),790,930]],q=P(5,'tudo');if(em(P(5),b))o+=L.map(([w,c,x,y],i)=>I(c,x,y,.95,P(5,w),b)+I(JG.pro('DO ESTADO'),x,y+60,1.05,q+i*.12,b)).join('')}
  {const a=P(6,'escola')-.4,b=N(6);if(em(a,b))o+=I(JG.maleta,250,650,1.1,a,b)+I(JG.cap,540,860,1.15,P(6,'escola'),b)+I(JG.cruz,830,650,1.05,P(6,'médico'),b)}
  {const a=P(7),q=P(7,'e emprego'),b=N(7);if(em(a,b))o+=t<q?I(JG.maleta,250,650,1.1,a-1,q)+I(JG.cap,540,860,1.15,a-1,q)+I(JG.cruz,830,650,1.05,a-1,q):ate(4).map(i=>anda(JG.gente(i)+JG.capacete,170+i*247,790,.88,q+i*.1,b)).join('')}
  {const q=P(9,'vinte');if(em(P(9),q))o+=ate(10).map(i=>{const x=130+i%5*205,y=600+Math.floor(i/5)*330;return I(JG.gente(i),x,y,.55,P(9)+i*.04,q)+(i<3?I(JG.livro,x,y+90,.72,P(9,'três')+i*.12,q):'')}).join('');
   if(em(q,N(9)))o+=ate(4).map(i=>I(JG.gente(i),165+i*250,740,.85,q+i*.05,N(9))+(i<3?I(JG.livro,165+i*250,900,1.05,P(9,'três em cada quatro')+i*.12,N(9)):'')).join('')}
  if(em(P(11),N(11)))o+=ate(8).map(i=>{const x=165+i%4*250,y=590+Math.floor(i/4)*330;return I(JG.gente(i),x,y,.6,P(11)+i*.05,N(11))+I(JG.cruz,x+62,y+66,.46,P(11,'uns oito')+i*.07,N(11))}).join('');
  {const a=P(14),d=P(14,'demorava'),b=N(14);if(em(a,b)){const k=t<d?(t-a)*60:0;o+=ate(6).map(i=>anda(JG.gente(i),120+i*122,930,.5,a+i*.07,b,-300)).join('')+I(JG.carro,890,930,.72,a+.2,b)+(t>d?`<g transform="translate(540 610) scale(${pop((t-d)/.25)})"><rect x="-300" y="-120" width="600" height="230" rx="26" fill="#140a06" stroke="#ffc400" stroke-width="12"/><text y="60" font-size="170" fill="#ffc400">${Math.max(1,Math.round(12*io((t-d)/.7)))} ANOS</text></g>`:'')}}
  o+=em(P(16),N(17))?I(JG.jornal,540,770,1.3,P(16),N(17))+I(JG.pro('DO ESTADO'),540,880,1.9,P(17,'também'),N(17)):'';
  o+=I(JG.cedula,540,790,1.12,P(19),N(19));
  // dourado
  {const a=P(21,'aperta'),b=N(21);if(em(a,b))o+=I(JG.console_(t>a+.5?2:0),540,770,1.2,a,b)}
  {const a=P(22,'quase'),c=P(22,'abrir'),b=N(22);if(em(P(22),b))o+=t<a?ate(4).map(i=>I(EK.moeda(),190+i*235,680+i%2*180,1.4,P(22)+i*.1,a)).join(''):t<c?I(JG.imposto(Math.max(1,Math.round(34*(1-io((t-a)/.9))))),540,740,1.4,a,c):I(JG.loja('CARAMELO S.A.'.slice(0,8)+' S.A.','#ffc400'),540,800,2,c+.2,b)+giz('ABERTA!',540,1070,110,c+1,b,'#ffc400')}
  {const a=P(23,'e o pão'),b=N(23);if(em(a,b))o+=ate(12).map(i=>I(JG.pao,175+i%4*243,520+Math.floor(i/4)*225,.62,a+i*.05,b)+I(JG.preco('R$'+(4+i*7%13)),190+i%4*243,590+Math.floor(i/4)*225,.6,a+i*.05+.1,b)).join('')}
  o+=I(JG.gondola,540,760,1.12,P(24),N(24))+I(JG.pro('NOVO!'),820,540,1.1,P(24,'e novidade'),N(24));
  {const a=P(25,'cadê'),b=N(25);if(em(a,b))o+=I(JG.cruz,540,760,2,a,b)+giz('?',850,680,280,a+.15,b,'#ffc400')}
  if(em(P(26),N(26))){const c=P(26,'passa');o+=I(JG.maquina,470,780,1.45,P(26),N(26))+(t>c?D1(0,850+Math.sin(t*8)*20,760+Math.sin(t*8)*60,1,JG.cartao):'')}
  if(em(P(28),N(28)))o+=ate(10).map(i=>{const x=130+i%5*205,y=600+Math.floor(i/5)*330,q=P(28,'uns sete')+i*.09;return I(JG.gente(i),x,y,.55,P(28)+i*.04,N(28))+(i<7?I(JG.cruz,x+58,y+62,.42,q,N(28)):'')}).join('');
  // caso real, sem piada com a familia
  {const a=P(30),x=P(30,'uma família'),c=P(30,'o bombeiro'),b=N(30);if(em(a,b))o+=D1(0,t<c?540:330,770,1.15,JG.casa(t))+I(JG.taxa,790,960,.9,x+.4,b)+(t>=c?D1(0,lp(1500,800,io((t-c)/.6)),740,1,JG.caminhao):'')}
  if(em(P(32,'qual'),N(32)))o+=I(JG.console_(0),540,770,1.2,P(32,'qual'),N(32))+giz('?',540,600,220,P(32,'qual')+.2,N(32),'#ffc400');
  {const c=P(33,'a china'),s=P(33,'e singapura'),q=P(33,'tem oito'),b=N(33);if(em(P(33),c))o+=I(JG.console_(0),540,770,1.2,P(33)-1,c)+`<path d="M200 560L880 980M880 560L200 980" stroke="#e2304f" stroke-width="54" stroke-linecap="round" filter="url(#s)"/>`;
   if(em(c,s))o+=ate(8).map(i=>I(EK.moeda('¥'),150+i*111,1010-(i%3)*34,1,c+.2+i*.05,s)).join('')+I(JG.rico,540,790,1.15,c,s);
   if(em(s,q))o+=ate(3).map(i=>I(JG.loja('LOJA '+(i+1),CORL[i]),200+i*340,780,.98,s+i*.12,q)).join('');
   if(em(q,b))o+=ate(10).map(i=>I(JG.predinho(i<8?'#e2304f':'#9a96a8',4+i%2),130+i%5*205,690+Math.floor(i/5)*345,1.02,q+i*.08,b)).join('')}
  if(em(P(35),N(35)))o+=I(JG.panela(t),540,830,1.25,P(35),N(35));
  // painel do jogo
  {let q=MODO.length-1;while(t<MODO[q][0])q--;const M=MODO[q],g=BUG.some(b=>em(...b)),s=g&&t%.5<.25?'BUG! BUG! BUG!':M[2]?(M[2].length<15&&!/DESL|MIST/.test(M[2])||/100/.test(M[2])?'MODO: ':'')+M[2]:'',w=larg(s,52,'A')+130;if(s)o+=`<g transform="translate(540 76)"><rect x="${-w/2}" y="-42" width="${w}" height="84" rx="42" fill="#140a06" stroke="${M[1]}" stroke-width="8"/><circle cx="${-w/2+48}" r="15" fill="${t%.8<.4?'#ff3b4e':'#5a1420'}"/><text x="26" y="20" font-size="52" fill="#fff">${s}</text></g>`;
   if(g)o+=ate(5).map(i=>{const y=330+(i*191+Math.floor(t*12)*137)%780;return`<rect x="${20+(i*83+Math.floor(t*12)*61)%500}" y="${y}" width="${160+i*70}" height="12" fill="${i%2?'#fff':'#35e0ff'}" opacity=".55"/>`}).join('')}
 }
"""+t[j:]
r("const FO=[];","const FO=[],CORL=['#e2304f','#3f7fe8','#3fbf6a'];")
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';
  if(t<P(0,'e o brasil'))v=`<rect width="1080" height="1920" fill="#ff1030" opacity="${.28*(.5+.5*Math.sin(t*22))}"/>`+(t>P(0,'apertei')?icon(JG.console_(1),540,1640,1.05,t,P(0,'apertei'),99):'');
  if(t>=P(2)&&t<N(2))v=icon(JG.console_(t>P(2,'ih,')?2:1),540,1640,1.05,t,P(2),N(2));
  if(t>=P(13)&&t<N(13))v=icon(JG.carro,540,1650,1.9,t,P(13,'agora'),N(13));
  if(t>=P(23)&&t<N(23))v=ate(3).map(i=>icon(JG.loja('LOJA '+(i+1),CORL[i]),200+i*340,1640,.95,t,P(23,'abri')+i*.15,N(23))).join('');
  if(t>=P(25)&&t<P(25,'ai,'))v=ate(14).map(i=>{const y=((i*263+t*900)%2000)-60;return D1(0,70+i*217%960,y,.8,EK.moeda())}).join('');
  if(t>=P(37)&&t<P(37,'tem escola'))v=icon(JG.console_(1),540,1640,1.15,t,P(37,'vermelho')-.2,999);
  else if(t>=P(37)&&t<P(37,'só quero'))v=icon(JG.cap,300,1650,1.15,t,P(37,'escola'),999)+icon(JG.cruz,780,1650,1.15,t,P(37,'médico'),999);
  else if(t>=P(37)&&t<P(37,'e você'))v=icon(JG.carro,540,1650,1.9,t,P(37,'só quero'),999);
  else if(t>=P(37)&&t<P(37,'comenta'))v=icon(JG.console_(0),540,1640,1.15,t,P(37,'e você'),999);
  $('#ov').innerHTML=v}
 if(cri&&t>P(12,'botou')&&t<N(12)){const k=t-P(12,'botou');$('#ov').innerHTML=D1(0,850+Math.sin(t*40)*5,2150-k*620,1.05,JG.foguete)}
""")
r("""if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);""","""if(cri&&t>P(20,'na teoria')&&t<N(20))ti+=etq(['TEORIA DE MARX: O ESTADO SOME NO FIM',540,1420,P(20,'na teoria'),N(20),.75],t);
 if(cri&&t>P(12,'e foi')&&t<N(12))ti+=etq(['YURI GAGARIN, 1961',540,1420,P(12,'e foi')+.3,N(12),.9],t);
 if(cri&&t>P(31,'e olha')&&t<N(31))ti+=etq(['SERVIÇO PÚBLICO, COM TAXA ANUAL',540,1420,P(31,'e olha'),N(31),.85],t);""")
open('src/video.html','w').write(t)
