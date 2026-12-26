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
const MODO=[[-1,G0,''],[P(0,'e o brasil')-.05,V,'COMUNISTA'],[P(2,'agora')-.05,O,'100% CAPITALISTA'],[P(4),G0,'ESCOLHA UM BOTÃO'],[P(5),V,'COMUNISTA'],[P(16,'aperta')+.5,O,'100% CAPITALISTA'],[P(27,'qual'),G0,'DESLIGADO'],[P(30),'#e8801c','MISTURADO']];
const BUG=[[P(11),N(15)],[P(22),N(24)]];
const CAM=[[0,2640,1300,.62],[P(2,'agora'),2700,1300,.7],[P(4),2640,1300,.6],[P(5),2640,1300,.66],[P(9),2700,1300,.8],[P(12),2640,1300,.62],[P(17),2640,1300,.66],[P(19),2700,1300,.8],[P(23),2640,1300,.62],[P(25),2700,1300,.8],[P(28),2640,1300,.62],[P(30),2640,1300,.72]];
const FO=[];
const ZO=[[0,P(0,'e o brasil')-.05,'car',1],[P(2),P(2,'agora')-.05,'car',3],[P(6),P(6,'escola')-.4,'car',0],[P(8),N(8),'car',0],[P(10),N(10),'car',3],[P(13),N(13),'car',1],[P(16),P(16,'aperta'),'car',1],[P(18),P(18,'e o pão'),'car',0],[P(20),P(20,'cadê'),'car',0],[P(22),N(22),'car',3],[P(24),N(24),'car',1],[P(27),P(27,'qual'),'car',1],[P(29),N(29),'car',2],[P(32),P(32,'comenta'),'car',0],[P(32,'comenta'),F[32].b+.35,'car',1]];
const TI=[[0,P(0,'e o brasil')-.05,'*SOCORRO!*'],[P(0,'e o brasil'),N(1),'O BRASIL VIROU *COMUNISTA!*'],[P(2,'agora'),N(2),'AGORA VIROU *CAPITALISTA!*'],[P(4),N(4),'SIMULADOR DE *BRASIL*'],[P(5),P(5,'tudo'),'BRASIL *COMUNISTA*'],[P(5,'tudo'),N(5),'TUDO *DO ESTADO*'],[P(6,'escola')-.4,N(6),'TUDO *DE GRAÇA?*'],[P(7),P(7,'e emprego'),'ESSA É A *PROMESSA*'],[P(7,'e emprego'),N(7),'*EMPREGO* TINHA'],[P(8),N(8),'QUERO UM *CARRO!*'],[P(9),P(9,'demorava'),'ENTRA NA *FILA*'],[P(9,'demorava'),N(9),'UNS *12 ANOS*'],[P(10),N(10),'*12 ANOS?!*'],[P(11),N(11),'VOU *RECLAMAR!*'],[P(12),N(12),'O JORNAL É *DO ESTADO*'],[P(13),N(13),'VOTO EM *OUTRO!*'],[P(14),P(14,'na prática'),'OUTRO *QUEM?*'],[P(14,'na prática'),N(14),'*UM PARTIDO* SÓ'],[P(16,'aperta'),N(16),'BOTÃO *DOURADO*'],[P(17),P(17,'quase'),'100% *CAPITALISTA*'],[P(17,'quase'),P(17,'abrir'),'*QUASE ZERO* IMPOSTO'],[P(17,'abrir'),N(17),'EMPRESA EM *1 MINUTO*'],[P(18),P(18,'e o pão'),'ABRI *TRÊS!*'],[P(18,'e o pão'),N(18),'*40 MARCAS* DE PÃO'],[P(19),N(19),'LOJA *CHEIA*'],[P(20),P(20,'ai,'),'TÔ *RICO!*'],[P(20,'ai,'),P(20,'cadê'),'TORCI A *PATA!*'],[P(20,'cadê'),N(20),'CADÊ O *SUS?*'],[P(21),N(21),'PASSA O *CARTÃO*'],[P(22),N(22),'E QUEM *NÃO TEM?*'],[P(23),N(23),'*7 EM CADA 10* SÓ TÊM O SUS'],[P(25),P(25,'uma família'),'ESTADOS UNIDOS, *2010*'],[P(25,'uma família'),P(25,'o bombeiro'),'TAXA *NÃO PAGA*'],[P(25,'o bombeiro'),N(25),'FOI E *NÃO APAGOU*'],[P(27,'qual'),N(27),'QUEM É *100%?*'],[P(28),P(28,'a china'),'*NENHUM*'],[P(28,'a china'),P(28,'e singapura'),'CHINA TEM *BILIONÁRIO*'],[P(28,'e singapura'),P(28,'tem oito'),'SINGAPURA: *MERCADO LIVRE*'],[P(28,'tem oito'),N(28),'*8 EM CADA 10* EM PRÉDIO PÚBLICO'],[P(29),N(29),'TODO MUNDO *MISTURA?*'],[P(30),N(30),'A BRIGA É *A RECEITA*'],[P(32),P(32,'comenta'),'*VERMELHO* OU *DOURADO?*'],[P(32,'comenta'),F[32].b+.35,'*COMENTA* AÍ!']];
const ET=[['SIMULAÇÃO: SITUAÇÃO INVENTADA',540,1120,P(4)+.4,N(4),.75],['NA ALEMANHA ORIENTAL, O CARRO TRABANT',540,1120,P(9,'na alemanha'),N(9),.7],['HOJE, NO BRASIL. FONTE: IBGE, 2019',540,1120,P(23)+.2,N(23),.75],['CASO REAL: TENNESSEE',540,1120,P(25)+.2,N(25),.8],['CONSTRUÍDO PELO GOVERNO',540,1120,P(28,'tem oito')+.3,N(28),.8]];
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
  {const a=P(9),d=P(9,'demorava'),b=N(9);if(em(a,b)){const k=t<d?(t-a)*60:0;o+=ate(6).map(i=>anda(JG.gente(i),120+i*122,930,.5,a+i*.07,b,-300)).join('')+I(JG.carro,890,930,.72,a+.2,b)+(t>d?`<g transform="translate(540 610) scale(${pop((t-d)/.25)})"><rect x="-300" y="-120" width="600" height="230" rx="26" fill="#140a06" stroke="#ffc400" stroke-width="12"/><text y="60" font-size="170" fill="#ffc400">${Math.max(1,Math.round(12*io((t-d)/.7)))} ANOS</text></g>`:'')}}
  o+=em(P(11),N(12))?I(JG.jornal,540,770,1.3,P(11),N(12))+I(JG.pro('DO ESTADO'),540,880,1.9,P(12,'também'),N(12)):'';
  o+=I(JG.cedula,540,790,1.12,P(14),N(14));
  // dourado
  {const a=P(16,'aperta'),b=N(16);if(em(a,b))o+=I(JG.console_(t>a+.5?2:0),540,770,1.2,a,b)}
  {const a=P(17,'quase'),c=P(17,'abrir'),b=N(17);if(em(P(17),b))o+=t<a?ate(4).map(i=>I(EK.moeda(),190+i*235,680+i%2*180,1.4,P(17)+i*.1,a)).join(''):t<c?I(JG.imposto(Math.max(1,Math.round(34*(1-io((t-a)/.9))))),540,740,1.4,a,c):I(JG.loja('CARAMELO S.A.'.slice(0,8)+' S.A.','#ffc400'),540,800,2,c+.2,b)+giz('ABERTA!',540,1070,110,c+1,b,'#ffc400')}
  {const a=P(18,'e o pão'),b=N(18);if(em(a,b))o+=ate(12).map(i=>I(JG.pao,175+i%4*243,520+Math.floor(i/4)*225,.62,a+i*.05,b)+I(JG.preco('R$'+(4+i*7%13)),190+i%4*243,590+Math.floor(i/4)*225,.6,a+i*.05+.1,b)).join('')}
  o+=I(JG.gondola,540,760,1.12,P(19),N(19))+I(JG.pro('NOVO!'),820,540,1.1,P(19,'e novidade'),N(19));
  {const a=P(20,'cadê'),b=N(20);if(em(a,b))o+=I(JG.cruz,540,760,2,a,b)+giz('?',850,680,280,a+.15,b,'#ffc400')}
  if(em(P(21),N(21))){const c=P(21,'passa');o+=I(JG.maquina,470,780,1.45,P(21),N(21))+(t>c?D1(0,850+Math.sin(t*8)*20,760+Math.sin(t*8)*60,1,JG.cartao):'')}
  if(em(P(23),N(23)))o+=ate(10).map(i=>{const x=130+i%5*205,y=600+Math.floor(i/5)*330,q=P(23,'uns sete')+i*.09;return I(JG.gente(i),x,y,.55,P(23)+i*.04,N(23))+(i<7?I(JG.cruz,x+58,y+62,.42,q,N(23)):'')}).join('');
  // caso real, sem piada com a familia
  {const a=P(25),x=P(25,'uma família'),c=P(25,'o bombeiro'),b=N(25);if(em(a,b))o+=D1(0,t<c?540:330,770,1.15,JG.casa(t))+I(JG.taxa,790,960,.9,x+.4,b)+(t>=c?D1(0,lp(1500,800,io((t-c)/.6)),740,1,JG.caminhao):'')}
  if(em(P(27,'qual'),N(27)))o+=I(JG.console_(0),540,770,1.2,P(27,'qual'),N(27))+giz('?',540,600,220,P(27,'qual')+.2,N(27),'#ffc400');
  {const c=P(28,'a china'),s=P(28,'e singapura'),q=P(28,'tem oito'),b=N(28);if(em(P(28),c))o+=I(JG.console_(0),540,770,1.2,P(28)-1,c)+`<path d="M200 560L880 980M880 560L200 980" stroke="#e2304f" stroke-width="54" stroke-linecap="round" filter="url(#s)"/>`;
   if(em(c,s))o+=ate(8).map(i=>I(EK.moeda('¥'),150+i*111,1010-(i%3)*34,1,c+.2+i*.05,s)).join('')+I(JG.rico,540,790,1.15,c,s);
   if(em(s,q))o+=ate(3).map(i=>I(JG.loja('LOJA '+(i+1),CORL[i]),200+i*340,780,.98,s+i*.12,q)).join('');
   if(em(q,b))o+=ate(10).map(i=>I(JG.predinho(i<8?'#e2304f':'#9a96a8',4+i%2),130+i%5*205,690+Math.floor(i/5)*345,1.02,q+i*.08,b)).join('')}
  if(em(P(30),N(30)))o+=I(JG.panela(t),540,830,1.25,P(30),N(30));
  // painel do jogo
  {let q=MODO.length-1;while(t<MODO[q][0])q--;const M=MODO[q],g=BUG.some(b=>em(...b)),s=g&&t%.5<.25?'BUG! BUG! BUG!':M[2]?(M[2].length<15&&!/DESL|MIST/.test(M[2])||/100/.test(M[2])?'MODO: ':'')+M[2]:'',w=larg(s,52,'A')+130;if(s)o+=`<rect x="14" y="14" width="1052" height="1160" rx="34" fill="none" stroke="${g&&t%.5<.25?'#fff':M[1]}" stroke-width="14"/><g transform="translate(540 76)"><rect x="${-w/2}" y="-42" width="${w}" height="84" rx="42" fill="#140a06" stroke="${M[1]}" stroke-width="8"/><circle cx="${-w/2+48}" r="15" fill="${t%.8<.4?'#ff3b4e':'#5a1420'}"/><text x="26" y="20" font-size="52" fill="#fff">${s}</text></g>`;
   if(g)o+=ate(5).map(i=>{const y=330+(i*191+Math.floor(t*12)*137)%780;return`<rect x="${20+(i*83+Math.floor(t*12)*61)%500}" y="${y}" width="${160+i*70}" height="12" fill="${i%2?'#fff':'#35e0ff'}" opacity=".55"/>`}).join('')}
 }
"""+t[j:]
r("const FO=[];","const FO=[],CORL=['#e2304f','#3f7fe8','#3fbf6a'];")
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';
  if(t<P(0,'e o brasil'))v=`<rect width="1080" height="1920" fill="#ff1030" opacity="${.28*(.5+.5*Math.sin(t*22))}"/>`+(t>P(0,'apertei')?icon(JG.console_(1),540,1640,1.05,t,P(0,'apertei'),99):'');
  if(t>=P(2)&&t<N(2))v=icon(JG.console_(t>P(2,'ih,')?2:1),540,1640,1.05,t,P(2),N(2));
  if(t>=P(8)&&t<N(8))v=icon(JG.carro,540,1650,1.9,t,P(8,'agora'),N(8));
  if(t>=P(18)&&t<N(18))v=ate(3).map(i=>icon(JG.loja('LOJA '+(i+1),CORL[i]),200+i*340,1640,.95,t,P(18,'abri')+i*.15,N(18))).join('');
  if(t>=P(20)&&t<P(20,'ai,'))v=ate(14).map(i=>{const y=((i*263+t*900)%2000)-60;return D1(0,70+i*217%960,y,.8,EK.moeda())}).join('');
  if(t>=P(32)&&t<P(32,'comenta'))v=icon(JG.console_(0),540,1640,1.15,t,P(32,'apertava'),99);
  $('#ov').innerHTML=v}
""")
r("""if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);""","""if(cri&&t>P(15,'e na')&&t<N(15))ti+=etq(['NA TEORIA DE MARX, O ESTADO SOME NO FIM',540,1420,P(15,'e na'),N(15),.75],t);
 if(cri&&t>P(26,'e olha')&&t<N(26))ti+=etq(['SERVIÇO PÚBLICO, COM TAXA ANUAL',540,1420,P(26,'e olha'),N(26),.85],t);""")
open('src/video.html','w').write(t)
