"""Gera src/video.html (1080x1920) a partir do ep. 8. A decoracao de Natal de Sao Paulo."""
import re
g=open('../ep10-salario/gerar.py').read()
t=open('../ep08-master/src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import * as EK from './escola.js';","import * as EK from './escola.js';import * as JG from './jogo.js';import * as NT from './natal.js';")
r("// ep. 8: o golpe do Banco Master contado como uma escola.","// ep. 11: o Natal que foi parar na Justica.")
bl("const CAM=","const cam=","""const CSP=[2860,1660,1.25],CB=[2790,1290,.66];
const CAM=[[0,...CSP],[P(3),...CB],[P(5),...CSP],[P(7),2860,1640,1.5],[P(10),...CSP],[P(12),2860,1640,1.5],[P(13),...CSP],[P(15),2860,1640,1.5],[P(18),...CSP],[P(20),2860,1640,1.5]];
const FO=[];
const ZO=[[0,N(0),'car',1],[P(2),P(2,'que porra'),'car',3],[P(2,'que porra'),N(2),'car',1],[P(4),N(4),'car',0],[P(6),N(6),'car',2],[P(9),N(9),'car',2],[P(11),P(11,'cadê'),'car',3],[P(11,'cadê'),N(11),'car',0],[P(14),N(14),'car',3],[P(17),N(17),'car',2],[P(19),N(19),'car',1],[P(21),N(21),'car',2],[P(23),P(23,'comenta'),'car',0],[P(23,'comenta'),F[23].b+.35,'car',1]];
const TI=[[0,N(0),'PRENDERAM O *ANJO!*'],[P(1),P(1,'cercaram'),'*NÃO* PRENDERAM'],[P(1,'cercaram'),P(1,'pra ninguém'),'CERCARAM COM *GRADE*'],[P(1,'pra ninguém'),N(1),'PRA NÃO DAR *CHOQUE*'],[P(2),P(2,'que porra'),'*CHOQUE?!*'],[P(2,'que porra'),N(2),'QUE NATAL *É ESSE?!*'],[P(3),P(3,'dois'),'NATAL DE *SÃO PAULO*'],[P(3,'dois'),N(3),'QUASE *20 MILHÕES*'],[P(4),N(4),'DEVE TÁ *LINDO!*'],[P(5),P(5,'a internet'),'ENFEITE *NO POSTE*'],[P(5,'a internet'),N(5),'A INTERNET *ODIOU*'],[P(6),N(6),'E O *PREFEITO?*'],[P(7),P(7,'e mandou'),'*TAMBÉM* NÃO GOSTOU'],[P(7,'e mandou'),N(7),'MANDOU *TROCAR*'],[P(9),N(9),'*QUEM* GANHOU?'],[P(10),P(10,'segundo'),'*R$ 6,1 MILHÕES*'],[P(10,'segundo'),N(10),'*NUNCA* VENCEU EDITAL'],[P(11),P(11,'cadê'),'EU *TAMBÉM* NÃO!'],[P(11,'cadê'),N(11),'CADÊ *MEUS 6 MILHÕES?*'],[P(12),P(12,'por menos'),'FICOU EM *PRIMEIRO*'],[P(12,'por menos'),N(12),'POR *MENOS DE 1 PONTO*'],[P(13),P(13,'achou'),'O *MP* FOI OLHAR'],[P(13,'achou'),N(13),'*FIO SOLTO!*'],[P(14),N(14),'PISCA-PISCA QUE *PISCA VOCÊ!*'],[P(15),P(15,'multa'),'JUIZ MANDOU *DESLIGAR*'],[P(15,'multa'),N(15),'MULTA: *R$ 50 MIL* POR DIA'],[P(17),N(17),'SOBROU PRA *QUEM?*'],[P(18),N(18),'O SECRETÁRIO *SAIU*'],[P(19),N(19),'DEMITIDO PELO *PAPAI NOEL?!*'],[P(20),P(20,'e a investigação'),'*DEPENDE* DE QUEM CONTA'],[P(20,'e a investigação'),N(20),'INVESTIGAÇÃO *ABERTA*'],[P(21),P(21,'uma árvore'),'EU FAZIA *MELHOR!*'],[P(21,'uma árvore'),N(21),'10 BOLINHAS E *1 OSSO*'],[P(23),P(23,'comenta'),'E NA *SUA CIDADE?*'],[P(23,'comenta'),F[23].b+.35,'*COMENTA* AÍ!']];
const ET=[['ENFEITES DA AVENIDA PAULISTA',540,1125,P(1)+.4,N(1),.8],['PAULISTA + CENTRO HISTÓRICO',540,1125,P(3,'dois')+.2,N(3),.8],['OS NOVOS ENTRARAM EM DEZEMBRO',540,1125,P(7,'e mandou')+.3,N(7),.78],['CONTRATO DA AVENIDA PAULISTA',540,1125,P(10)+.4,N(10),.8],['NOTA DA SELEÇÃO, DE 0 A 60',540,1125,P(12)+.3,N(12),.8],['VISTORIA DO MINISTÉRIO PÚBLICO',540,1125,P(13)+.4,N(13),.78],['DECISÃO PROVISÓRIA DE 17/12',540,1125,P(15)+.4,N(15),.8],['INVESTIGADO NÃO É CONDENADO',540,1125,P(20,'e a investigação')+.2,N(20),.8]];
""")
r("noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';","noM=mapa;$('#sala').style.display='none';")
bl("  const a=noM?MP.find"," const G=$('#mp')","""  h+=area('BR',t,-9,'#e8b51c',z,999,.5)+NM.map(n=>nome(...n)).join('')+area('eSP',t,t<P(5)?P(3)+.1:-9,'#c4123a',z,999,.85,.5)}
""")
i=t.index(" if(mapa&&!noM){");j=t.index(" if(mapa)o+=ET.map(",i)
pl=g[g.index(" const placa="):g.index(",rs=n=>")]+";"
t=t[:i]+"\n"+pl+r"""
 if(mapa){const I=(c,x,y,s,a,b,R=0)=>icon(c,x,y,s,t,a,b,R),em=(a,b)=>t>=a&&t<b;
  if(em(P(1),N(1))){const c=P(1,'cercaram'),k=cl((t-c)/.25),q=P(1,'choque')-.2;o+=I(NT.anjo,540,740,1.25,P(1)-1,N(1))+(t>c?D1(0,540,lp(-300,830,k*k),1.25,NT.grade):'')+(t>q?I(NT.raio,190,600,.9,q,N(1),-12)+I(NT.raio,890,600,.9,q+.1,N(1),12):'')}
  if(em(P(3),N(3))){const a=P(3,'quase');o+=t<a?I(NT.arvore(0),540,720,1.1,P(3)+.4,a):placa('R$ 19,7 MILHÕES',540,560,120,a,N(3))+ate(18).map(i=>{const y=((i*263+(t-a)*900)%620)+640;return D1(0,90+i*217%900,y,.6,EK.moeda())}).join('')}
  if(em(P(5),N(5))){const q=P(5,'a internet');o+=ate(3).map(i=>D1(0,210+i*330,690,.95*pop((t-P(5,'enfeites')-i*.12)/.25)||.01,NT.poste(NT.noel,[-9,6,-14][i]+Math.sin(t*3+i)*3))).join('')+(t>q?ate(8).map(i=>I(NT.naogostei,130+i%4*270,520+Math.floor(i/4)*430,.85,q+i*.07,N(5))).join(''):'')}
  if(em(P(7),N(7))){const c=P(7,'e mandou');o+=I(NT.terno('#2b3350'),260,790,1.15,P(7),N(7))+(t<c?I(NT.noel,770,760,1.1,P(7)-1,c)+I(NT.naogostei,560,560,.9,P(7,'também'),c):I(NT.noel,770,760,1.1,c-1,N(7))+`<path d="M620 560L920 960M920 560L620 960" stroke="#2b0412" stroke-width="66" stroke-linecap="round"/><path d="M620 560L920 960M920 560L620 960" stroke="#e2304f" stroke-width="42" stroke-linecap="round"/>`)}
  if(em(P(10),N(10))){const c=P(10,'segundo');o+=t<c?I(JG.loja('INSTITUTO'.slice(0,9),'#3f7fe8'),540,880,1.35,P(10),c)+placa('R$ 6,1 MILHÕES',540,540,130,P(10,'seis'),c):I(JG.loja('INSTITUTO','#3f7fe8'),280,820,1.2,c-1,N(10))+placa('EDITAIS',760,600,80,P(10,'nunca'),N(10),'#fff')+placa('0',760,820,230,P(10,'vencido'),N(10))}
  if(em(P(12),N(12)))o+=D1(0,330,1060,1.05,NT.placar('1º','48','#1e9b45',Math.max(160,480*io((t-P(12))/.6))))+D1(0,750,1060,1.05,NT.placar('2º','47,3','#7a7488',Math.max(160,473*io((t-P(12)-.15)/.6))));
  if(em(P(13),N(13))){const c=P(13,'achou');o+=t<c?I(NT.anjo,560,740,1.2,P(13),c)+D1(0,560+Math.sin(t*2.4)*230,720+Math.cos(t*3)*90,1.5,EK.lupa):I(NT.fio,560,680,1.6,c,N(13))+(Math.sin(t*30)>-.3?D1(0,770,650,.8,NT.raio):'')+I(NT.anjo,560,960,.55,P(13,'estrutura'),N(13))}
  if(em(P(15),N(15))){const c=P(15,'multa'),k=Math.abs(Math.sin((t-P(15))*5));o+=t<c?`<g transform="translate(540 760) rotate(${-34+k*38}) scale(1.5)" ${E10}>${NT.martelo}</g>`:D1(0,240,820,1,NT.martelo)+placa('R$ 50 MIL',640,620,150,c,N(15))+placa('POR DIA',640,850,100,P(15,'por dia'),N(15),'#fff')}
  if(em(P(18),N(18))){const x=lp(420,900,cl((t-P(18,'saiu'))/1.3));o+=I(JG.loja('CULTURA','#8a4bd0'),260,820,1.25,P(18)-1,N(18))+D1(0,x,860+Math.abs(Math.sin(t*9))*-16,1,NT.terno('#4a5a48'))+D1(0,x+120,950,.5,JG.maleta)}
  if(em(P(20),N(20))){const a=P(20,'a prefeitura'),b=P(20,'ele diz'),c=P(20,'e a investigação');o+=t<c?I(NT.terno('#4a5a48'),540,760,1.3,P(20),a)+I(NT.balao('PREFEITURA','REFORMA NA EQUIPE','#c4123a'),540,600,1.05,a,c)+I(NT.balao('SECRETÁRIO','FOI COMBINADO','#1f5fb0'),540,890,1.05,b,c):I(EK.lupa,540,760,2.4,c,N(20))}
 }
"""+t[j:]
bl("if(zo&&!cri){let v='';"," // personagens\n","""if(zo&&!cri){let v='';const J=(c,x,y,s,a)=>icon(c,x,y,s,t,a,999);
  if(t<N(0))v=J(NT.anjo,540,1660,.95,P(0,'o anjo')-.5);
  else if(t<N(2))v=J(NT.raio,170,1600,1.2,P(2))+J(NT.raio,540,1660,1.4,P(2)+.12)+J(NT.raio,910,1600,1.2,P(2)+.24);
  else if(t<N(4))v=J(NT.arvore(0),540,1660,.95,P(4,'deve'));
  else if(t<N(6))v=J(NT.terno('#2b3350'),540,1660,1,P(6));
  else if(t<N(9))v=J(EK.moeda('R$'),540,1650,2.2,P(9));
  else if(t>=P(11,'cadê')&&t<N(11))v=ate(14).map(i=>{const y=((i*263+t*900)%2000)-60;return D1(0,70+i*217%960,y,.8,EK.moeda())}).join('');
  else if(t>=P(14)&&t<N(14))v=icon(NT.pisca(t),540,1600,1.1,t,P(14,'pisca'),999);
  else if(t>=P(17)&&t<N(17))v=giz('?',540,1720,300,P(17),999,'#ffc400');
  else if(t>=P(19)&&t<N(19))v=J(NT.noel,540,1640,1.15,P(19,'pelo'));
  else if(t>=P(21)&&t<N(21))v=J(NT.arvore(t>P(21,'e um osso'),t<P(21,'dez')?0:Math.ceil(10*cl((t-P(21,'dez'))/.7))),540,1670,.95,P(21,'uma árvore'));
  else if(t>=P(23)&&t<P(23,'comenta'))v=t<P(23,'ou ficou')?J(NT.arvore(0),540,1670,.95,P(23,'o natal')):J(NT.noel,540,1640,1.15,P(23,'ou ficou'));
  $('#ov').innerHTML=v}
 if(cri)$('#ov').innerHTML='';
""")
r("if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);","""if(cri&&t>P(8,'os dos')&&t<P(8,'e a pref'))ti+=etq(['POSTES: CONTRATO DE ILUMINAÇÃO',540,1420,P(8,'os dos'),N(8),.85],t);
 if(cri&&t>P(8,'e a pref')&&t<N(8))ti+=etq(['SEGUNDO A PREFEITURA',540,1420,P(8,'e a pref'),N(8),.9],t);
 if(cri&&t>P(16,'e a pref')&&t<N(16))ti+=etq(['SEGUNDO A PREFEITURA',540,1420,P(16,'e a pref'),N(16),.9],t);""")
open('src/video.html','w').write(t)
