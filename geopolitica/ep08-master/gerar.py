"""Gera src/video.html (1080x1920) a partir do motor do ep. 6 em Shorts."""
import re
t=open('../ep06-guerra/shorts/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r("import {obj} from './desenhos.js';","import {obj} from './desenhos.js';import * as EK from './escola.js';")
r("// ep. 6 no mapa antigo.","// ep. 8: o golpe do Banco Master contado como uma escola.")
bl("const BSB=","const cam=","""const N=i=>i+1<F.length?F[i+1].a-.12:F[i].b+.35,BSB=[2841,1341];
const CAM=[[0,2640,1300,.62],[P(17),2640,1300,.62],[P(17,'o brb'),2800,1340,.9],[P(27),2800,1340,.9]];
const MP=[[P(17),N(17)],[P(27),N(27)]];
const FO=[];
const ZO=[[P(2),N(2),'car',0],[P(4),N(4),'car',1],[P(8),N(8),'car',2],[P(12),N(12),'car',3],[P(16),N(16),'car',1],[P(18),N(18),'car',1],[P(22),N(22),'car',3],[P(26),N(26),'car',1],[P(29),P(29,'comenta'),'car',0],[P(29,'comenta'),F[29].b+.35,'car',1]];
const TI=[[.35,P(0,'explica'),'O GOLPE DO','*BANCO MASTER*'],[P(0,'explica'),N(0),'EXPLICADO PRA','*10 ANOS*'],[P(1),P(1,'você me'),'IMAGINA UMA *ESCOLA*'],[P(3),P(3,'me dá'),'AÍ CHEGA UM *MENINO...*'],[P(4),N(4),'*TOMA TUDO!*'],[P(5),N(5),'ESSE É O','*BANCO MASTER*'],[P(6),N(6),'E SE ELE *SUMIR?*'],[P(7),P(7,'até um'),'A *CAIXINHA* PAGA'],[P(7,'até um'),N(7),'MAS TEM *LIMITE*'],[P(9),N(9),'DEU *BILHÕES*'],[P(11),P(11,'e faltou'),'PAGAR *15* PRA TODOS?'],[P(11,'e faltou'),N(11),'*FALTOU* DINHEIRO'],[P(13),P(13,'o zé'),'E AÍ ELE *INVENTOU...*'],[P(13,'o zé'),N(13),'PAPEIZINHOS *FALSOS*'],[P(14),N(14),'E O *ZÉ* DEVIA?'],[P(15),P(15,'pegaram'),'ELE *NEM SABIA!*'],[P(15,'pegaram'),N(15),'NOME DE *LISTA VELHA*'],[P(17),P(17,'o brb'),'VENDEU OS *PAPEIZINHOS*'],[P(17,'o brb'),N(17),'PRO *BRB*, DE BRASÍLIA'],[P(18),N(18),'DINHEIRO *REAL*, DÍVIDA *FALSA*'],[P(21),P(21,'ela foi'),'A *PROFESSORA*'],[P(21,'ela foi'),P(21,'não achou'),'FOI *CONFERIR*'],[P(21,'não achou'),N(21),'NÃO ACHOU *NADA*'],[P(23),P(23,'e o dono'),'BANCO *FECHADO*'],[P(23,'e o dono'),N(23),'DONO *PRESO*'],[P(24),N(24),'QUEM DEU O *LANCHE?*'],[P(25),P(25,'a conta'),'ATÉ *R$ 250 MIL*','POR PESSOA'],[P(25,'a conta'),P(25,'um terço'),'UNS *R$ 40 BILHÕES*'],[P(25,'um terço'),N(25),'*1/3* DA CAIXINHA'],[P(27),N(27),'AINDA *PAGANDO*'],[P(29,'comenta'),F[29].b+.35,'*COMENTA* AÍ!']];
const ET=[['É SÓ UM EXEMPLO',540,1060,P(1,'você me'),N(1),.7],['É SÓ UM EXEMPLO',540,1060,P(3,'me dá'),N(3),.7],['SEGUNDO A POLÍCIA FEDERAL',540,1070,P(13),N(13),.75],['SEGUNDO A POLÍCIA FEDERAL',540,1070,P(15,'pegaram'),N(15),.75],['ESTIMATIVA DA POLÍCIA FEDERAL',540,1030,P(19,'a polícia'),N(19),.75],['PROFESSORA = BANCO CENTRAL',540,1070,P(21,'é o'),N(21),.75],['INVESTIGADO, AINDA SEM CONDENAÇÃO',540,1070,P(23,'e o dono'),N(23),.72],['FUNDO GARANTIDOR DE CRÉDITOS (FGC)',540,1070,P(25),N(25),.68],['BANCO PÚBLICO DE BRASÍLIA',540,1120,P(17,'o brb')+.2,N(17),.75]];
""")
r("bl=fo||[8,15,17].some(j=>t>=P(j)&&t<Z(j))?6:v>1.2?Math.min(9,v):0,mapa=!cri&&!zo;","bl=fo?6:v>1.2?Math.min(9,v):0,mapa=!cri&&!zo,noM=mapa&&MP.some(q=>t>=q[0]&&t<q[1]);$('#sala').style.display=mapa&&!noM?'':'none';")
r("inf=[8,15,17].some(j=>t>=P(j)&&t<Z(j));","inf=0;")
bl("  h+=area('BR',t,.25"," const G=$('#mp')","""  const a=noM?MP.find(q=>t>=q[0]&&t<q[1])[0]:0;h+=area('BR',t,a,'#e8b51c',z,999,.6,.8)+NM.map(n=>nome(...n)).join('')+`<g transform="translate(${BSB})"><path d="${est(44)}" fill="#c4123a" stroke="#fff3cf" stroke-width="7"/></g>`}
""")
r('<rect width="1080" height="1920" fill="url(#vg)"/><rect id="esc"','<g id="sala">${EK.sala}</g><rect width="1080" height="1920" fill="url(#vg)"/><rect id="esc"')
i=t.index(" if(t>=P(8)&&t<Z(8)&&!cri)");j=t.index(" if(mapa)o+=ET.map(",i)
t=t[:i]+r"""
 const D1=(s,x,y,k,c)=>`<g transform="translate(${x} ${y}) scale(${k})" filter="url(#s)" stroke="#2b0412" stroke-width="10" stroke-linejoin="round" stroke-linecap="round">${c}</g>`,
 anda=(c,x,y,s,a,b,x0=1400)=>{if(t<a||t>=b)return'';const k=io((t-a)/.4),X1=lp(x0,x,k),pulo=Math.abs(Math.sin(t*(k<1?18:4)))*(k<1?40:8);return D1(0,X1,y-pulo,s,c)},
 moe=(x,y,s,a,b,v='R$')=>icon(EK.moeda(v),x,y,s,t,a,b),
 giz=(s,x,y,f,a,b,c='#fff')=>{if(t<a||t>=b)return'';return`<text x="${x}" y="${y}" font-size="${f}" fill="${c}" stroke="#0d2e22" stroke-width="16" paint-order="stroke" transform="translate(${x} ${y}) scale(${pop((t-a)/.22)}) translate(${-x} ${-y})">${s}</text>`},
 voa=(c,x0,y0,x1,y1,a,d,s,arco=260)=>{const k=(t-a)/d;if(k<0||k>1)return'';const e=io(k);return D1(0,lp(x0,x1,e),lp(y0,y1,e)-Math.sin(Math.PI*e)*arco,s*(1-.35*e)+'',c)},
 ate=n=>Array.from({length:n},(_,i)=>i);
 if(mapa&&!noM){
  if(t<N(0))o+=anda(EK.menino(),540,760,1.4,.3,N(0),540)+(t<.7?'':moe(230,900,1,.7,N(0))+moe(860,860,1.1,.9,N(0)));
  // 10 vira 11
  {const a=P(1,'você me'),b=N(1),c=P(1,'e eu devolvo');o+=anda(EK.ze,540,720,1.35,P(1),a,540)+(t>=a&&t<b?D1(0,540,880-Math.abs(Math.sin(t*4))*8,.88,EK.ze):'')+giz('VOCÊ ME DÁ',310,330,72,a,b)+moe(310,560,2,a+.1,b,'10')+giz('EU DEVOLVO',770,330,72,c,b)+moe(770,560,2.2,c+.1,b,'11')+(t>=c&&t<b?seta(440,600,640,600,-.2,c,b,t,'#ffc400',.55):'')}
  // o menino promete 15
  {const a=P(3,'me dá'),b=N(3),c=P(3,'que eu devolvo');o+=anda(EK.menino(),t<a?540:300,760,t<a?1.4:1.25,P(3),b)+giz('ME DÁ 10',300,290,92,a,b)+giz('DEVOLVO 15!',720,440,112,c,b,'#ffc400')+moe(740,680,2.7,c+.1,b,'15')}
  o+=anda(EK.menino(),540,740,1.5,P(5),N(5),540);
  // sumir e a caixinha
  if(t>=P(6)&&t<N(6)){const k=cl((t-P(6)-.35)/.7);o+=D1(0,lp(540,1500,k*k),800-Math.abs(Math.sin(t*20))*40,1.4,EK.menino())+(k>.3?giz('...',400,820,200,P(6)+.6,N(6)):'')}
  if(t>=P(7)&&t<N(7)){const L=P(7,'até um');o+=icon(EK.caixa(),540,740,1.75,t,P(7),N(7))+ate(6).map(i=>voa(EK.moeda(),i%2?1040:40,900,540,520,P(7,'pra emerg')+i*.22,.6,1.1)).join('')+(t>P(7,'a caixinha paga')&&t<L?ate(5).map(i=>voa(EK.moeda(),540,560,160+i*190,1000,P(7,'a caixinha paga')+i*.09,.7,1.1,200)).join(''):'')+(t>L?`<path d="M90 940H990" stroke="#e2304f" stroke-width="22" stroke-dasharray="54 30"/>`:'')}
  if(t>=P(9)&&t<N(9))o+=D1(0,540,740,1.45,EK.menino())+ate(16).map(i=>voa(EK.moeda(),i%2?1150:-70,350+i*137%600,540+(i*53%120-60),620,P(9,'e deu')-.3+i*.1,.6,1.2,220)).join('');
  // faltou dinheiro
  if(t>=P(11)&&t<N(11)){const b=P(11,'e faltou');o+=t<b?ate(4).map(i=>anda([EK.ze,EK.ze.replace('#ffc400','#e2304f').replace('#3a2213','#a85c14'),EK.ze.replace('#ffc400','#3fbf6a').replace(/#d99a62/g,'#a9683a'),EK.ze.replace('#ffc400','#8a4be0')][i],190+i*235,860,.82,P(11)+i*.15,b)+giz('15?',190+i*235,600,84,P(11)+.5+i*.15,b,'#ffc400')).join(''):D1(0,540+Math.sin(t*38)*4,745,1.45,EK.menino(1))+giz('R$ 0',540,925,110,b+.3,N(11),'#ffc400')}
  // papeizinhos
  if(t>=P(13)&&t<N(13)){const a=P(13,'o zé'),b=P(13,'a ana');o+=t<a?D1(0,540,740,1.4,EK.menino())+ate(7).map(i=>voa(EK.papel('?','?'),540,760,60+i*160,420+i%2*420,P(13,'inventou')+i*.09,1,.55,160)).join(''):icon(EK.papel('ZÉ','100',t>b+1.2),295,740,1.35,t,a,N(13),-5)+icon(EK.papel('ANA','200',t>b+1.2),785,740,1.35,t,b,N(13),5)}
  if(t>=P(14)&&t<P(15,'pegaram'))o+=D1(0,540+(t>P(15)?Math.sin(t*22)*8:0),750,1.5,EK.ze)+giz('?',190,600,230,P(15),N(15),'#ffc400')+giz('?',890,600,230,P(15)+.15,N(15),'#ffc400');
  if(t>=P(15,'pegaram')&&t<N(15))o+=icon(EK.lista,540,745,1.45,t,P(15,'pegaram'),N(15));
  // 17 bilhoes
  if(t>=P(19)&&t<N(19)){const c=P(19,'a polícia'),k=pop((t-P(19))/.25),n=Math.round(17*io((t-c)/.7));o+=ate(14).map(i=>{const y=((i*211+t*420)%1100)+80;return y<1040&&y>150?D1(0,90+i*173%920,y,.42,EK.papel(i%2?'ZÉ':'ANA',100*(i%5+1))):''}).join('')+`<g transform="translate(540 640) scale(${k})"><rect x="-450" y="-250" width="900" height="500" rx="30" fill="#140a06" stroke="#ffc400" stroke-width="14"/>${t<c?`<text y="65" font-size="190" fill="#ffc400">BILHÕES</text>`:`<text y="20" font-size="270" fill="#ffc400">R$ ${n}</text><text y="190" font-size="150" fill="#fff">BILHÕES</text>`}</g>`}
  // professora
  if(t>=P(21)&&t<N(21)){const a=P(21,'ela foi'),p=P(21,'cadê o pix'),q=P(21,'cadê o boleto'),n=P(21,'não achou');o+=t<p?anda(EK.prof,540,740,1.45,P(21),p)+(t>a?icon(EK.lupa,760+Math.sin(t*4)*50,660,1.1,t,a,p):''):icon(EK.linha('PIX',t>n),540,560,1.05,t,p,N(21))+icon(EK.linha('BOLETO',t>n+.2),540,790,1.05,t,q,N(21))+(t<n?icon(EK.lupa,700+Math.sin(t*5)*150,t<q?560:790,1,t,p,n):'')}
  if(t>=P(23)&&t<N(23)){const b=P(23,'fechou');o+=D1(0,540,745,1.45,EK.menino(1))+(t>b?`<g transform="translate(540 850) rotate(-7) scale(${lp(1.8,1,io((t-b)/.12))})"><rect x="-440" y="-105" width="880" height="210" rx="22" fill="#c4123a" stroke="#2b0412" stroke-width="14"/><text y="66" font-size="180" fill="#fff">FECHADO</text></g>`:'')+icon(obj.cadeado,880,520,.95,t,b+.25,N(23))}
  // quem pagou
  if(t>=P(24)&&t<N(24))o+=icon(EK.lanche,300,560,1.2,t,P(24),N(24))+icon(EK.tenis,780,620,1.15,t,P(24)+.15,N(24))+icon(obj.avo,540,880,1,t,P(24)+.3,N(24));
  if(t>=P(25)&&t<N(25)){const c=P(25,'a conta'),q=P(25,'um terço');o+=t<q?icon(EK.caixa(),540,780,1.6,t,P(25),q)+(t<c?ate(9).map(i=>voa(EK.moeda(),540,600,120+i%3*420,1010,P(25,'até')+i*.3,.8,1.15,240)).join(''):ate(40).map(i=>voa(EK.moeda(),540,600,i*97%1080,1080,c+i*.06,.8,.95,330)).join('')):(()=>{const k=io((t-q)/.5)/3*Math.PI*2,R=330;return`<g transform="translate(540 700)"><circle r="${R}" fill="#e9d6a8" stroke="#2a1204" stroke-width="16"/>${k>.02?`<path d="M0 0V${-R}A${R} ${R} 0 0 1 ${R*Math.sin(k)} ${-R*Math.cos(k)}Z" fill="#c4123a" stroke="#2a1204" stroke-width="10"/>`:''}<text x="135" y="-85" font-size="120" fill="#fff" opacity="${io((t-q-.4)/.2)}">1/3</text></g>`})()}
 }
 if(noM&&t<N(17)){const b=P(17,'o brb');o+=ate(24).map(i=>voa(EK.papel(i%2?'ZÉ':'ANA',100*(i%5+1)),t<b?-80:-80,300+i*61%700,t<b?665:577,t<b?725:701,P(17)+.2+i*.19,.8,.42,300)).join('')+icon(EK.predio('BRB'),820,480,1.05,t,b,N(17))}
 if(noM&&t>=P(27))o+=icon(EK.predio('BRB'),540,520,1.25,t,P(27),N(27))+ate(8).map(i=>voa(EK.moeda(),540,560,i*160,1150,P(27)+i*.12,.7,1.1,260)).join('');
"""+t[j:]
r("if(zo&&zo[3]==3&&!cri)$('#ov').innerHTML=ET.map(e=>etq(e,t)).join('');","""if(zo&&!cri){let v='';if(t>=P(4)&&t<N(4))v=icon(EK.lanche,200,470,1,t,P(4,'lanche'),N(4),-10)+icon(EK.tenis,880,470,1,t,P(4,'meu tênis'),N(4),10)+icon(obj.avo,880,1010,1.05,t,P(4,'minha vó'),N(4));if(t>=P(18)&&t<N(18))v=icon(EK.moeda(),180,560,1.7,t,P(18,'dinheiro'),N(18))+icon(EK.papel('ZÉ','100',1),890,1010,.95,t,P(18,'dívida'),N(18),8);$('#ov').innerHTML=v}
 if(cri&&t<N(10)&&t>P(10,'chama'))$('#ov').innerHTML='';""")
r("$('#tt').innerHTML=ti;","if(cri&&t>P(10,'chama')&&t<N(10))ti+=etq(['FUNDO GARANTIDOR DE CRÉDITOS',540,1420,P(10,'chama'),N(10),.85],t);$('#tt').innerHTML=ti;")
r("foto:[...FO.map(f=>[f[0],'F'])]","foto:[]")
open('src/video.html','w').write(t)
