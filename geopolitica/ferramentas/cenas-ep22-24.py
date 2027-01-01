import json,os
src=open('/tmp/claude-0/s/251480333432/scratchpad/cenas.py').read()
exec(src[:src.index("CAO=r'''")])
c=open('ep16-janja/src/capa.html').read();i=src.index('def capa(');exec(src[i:src.index("capa('ep17-cachorro'",i)])
ND=open('ep21-emendas/src/novo.js').read().replace('export {gente};','')+r'''// eps. 22 a 24
export const posto=`<path d="M130-150H190Q230-150 230-100V90Q230 140 190 140T150 90V20H130" fill="none" stroke="#2b0412" stroke-width="44"/><path d="M130-150H190Q230-150 230-100V90Q230 140 190 140T150 90V20H130" fill="none" stroke="#5b6170" stroke-width="22"/><rect x="-150" y="-260" width="290" height="480" rx="26" fill="#e2304f"/><rect x="-110" y="-220" width="210" height="140" rx="12" fill="#dff6ff"/>${tx('R$',-5,-124,110,'#1c0a02')}${tx('GASOLINA',-5,0,58,'#fff')}<path d="M-5 40Q-70 120-5 160Q60 120-5 40Z" fill="#ffc400"/><rect x="-180" y="205" width="350" height="46" rx="10" fill="#5b6170"/>`;
export const iogurte=`<path d="M-130-110H130L100 180H-100Z" fill="#fff"/><path d="M-150-150H150V-104H-150Z" fill="#ff8fb0"/>${tx('VALE ATÉ',0,-10,58)}${tx('31/01',0,90,98,'#c4123a')}`;
export const bala=`<path d="M-110 0L-220-80V80ZM110 0L220-80V80Z" fill="#ff8fb0"/><circle r="120" fill="#e2304f"/><path d="M-80-60Q0 0-60 86M10-112Q70 0 30 110" fill="none" stroke="#fff" stroke-width="20"/>`;
export const litros=n=>[0,1,2,3].map(i=>`<g transform="translate(${-330+i*220} 0)"><path d="M-40-170H40V-130H-40Z" fill="#5b6170"/><path d="M-85-90Q-85-130-40-130H40Q85-130 85-90V170H-85Z" fill="${i<n?'#e2304f':'#ffc400'}"/>${tx(i<n?'ICMS':'1 L',0,60,i<n?66:84,i<n?'#fff':'#2b0412')}</g>`).join('');
export const carsal=`<ellipse cx="0" cy="-20" rx="300" ry="92" fill="#d9603a"/><path d="M-190-50Q0 20 190-50" fill="none" stroke="#ffb08a" stroke-width="18"/><path d="M-90-96L-50-180H70L120-94Z" fill="#dff6ff"/><circle cx="-170" cy="76" r="62" fill="#1c1210"/><circle cx="-170" cy="76" r="26" fill="#c9cfdb"/><circle cx="170" cy="76" r="62" fill="#1c1210"/><circle cx="170" cy="76" r="26" fill="#c9cfdb"/>`;
export const tv=(a,b)=>`<path d="M-90 190H90L130 250H-130Z" fill="#5b6170"/><rect x="-340" y="-230" width="680" height="430" rx="26" fill="#241d36"/><rect x="-306" y="-196" width="612" height="362" rx="10" fill="#8e0d28"/>${tx(a,0,-20,118,'#fff')}${tx(b,0,110,118,'#ffc400')}`;
export const cat=n=>{let o='';for(let i=0;i<50;i++)o+=`<rect x="${-370+(i%10)*75}" y="${-230+Math.floor(i/10)*92}" width="62" height="80" rx="8" fill="${i<n?'#1e9b45':'#8a8f9a'}" stroke-width="6"/>`;return o};
export const portinha=(f)=>`<rect x="-190" y="-270" width="380" height="520" fill="#a9683a"/><circle cx="140" cy="-40" r="18" fill="#ffc400"/><rect x="-110" y="40" width="220" height="210" rx="20" fill="${f?'#c4123a':'#1c0a02'}"/>${f?tx('VETO',0,165,84,'#fff'):''}`;
export const aluguel=`<path d="M-230 0L0-200L230 0" fill="#c4123a"/><path d="M-180-10H180V200H-180Z" fill="#a9683a"/><path d="M-80 200V80Q-80 0 0 0T80 80V200Z" fill="#1c0a02"/>${tx('CARAMELO',0,-46,54,'#fff')}`;
export const chip=`${[-110,-40,40,110].map(k=>`<path d="M${k}-230V230M-230 ${k}H230" stroke="#2b0412" stroke-width="34"/><path d="M${k}-224V224M-224 ${k}H224" stroke="#ffc400" stroke-width="18"/>`).join('')}<rect x="-170" y="-170" width="340" height="340" rx="22" fill="#1f3a34"/><rect x="-100" y="-100" width="200" height="200" rx="12" fill="#2f6b5c" stroke-width="7"/>${tx('CHIP',0,32,88,'#fff')}`;
export const batata=`<path d="M-130-170Q0-230 130-170L110 200H-110Z" fill="#e2304f"/>${[[-70,-200,-20],[-10,-230,8],[60,-204,26]].map(p=>`<ellipse cx="${p[0]}" cy="${p[1]}" rx="56" ry="40" fill="#ffd95a" transform="rotate(${p[2]} ${p[0]} ${p[1]})"/>`).join('')}<path d="M-126-130Q0-170 126-130L110 200H-110Z" fill="#e2304f"/>${tx('CHIPS',0,20,86,'#fff')}${tx('CHURRASCO',0,100,42,'#ffc400')}`;
export const cerca=[-240,-120,0,120,240].map(x=>`<path d="M${x-46} 180V-110L${x}-170L${x+46}-110V180Z" fill="#fff3cf"/>`).join('')+`<path d="M-310-40H310V0H-310ZM-310 90H310V130H-310Z" fill="#e8c98a"/>`;
export const fala=(a,c)=>`<path d="M-400-120H400V110H-40L-130 200V110H-400Z" fill="#fff"/>${tx(a,0,36,a.length>16?84:104,c)}`;
import {claquete} from './cuba.js';
export const filme=claquete.replace('IRAQUE','FILME').replace('2003','BRASIL');
export const urna=`<rect x="-170" y="-60" width="340" height="240" rx="14" fill="#1f5fb0"/><path d="M-90-60H90" stroke="#1c0a02" stroke-width="26"/><path d="M-70-210H70V-62H-70Z" fill="#fff"/><path d="M-36-140L-8-110L40-172" fill="none" stroke="#1e9b45" stroke-width="18"/>${tx('VOTO',0,90,100,'#fff')}`;
export {gente};
'''
IMP="import * as ND from './novo.js';"
for ep in('ep22-gasolina','ep23-streaming','ep24-taiwan'):open(ep+'/src/novo.js','w').write(ND)
BR="  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}"
def zo(g,m,f):   # g: corte do gancho, m: modos, f: corte da parte 6
    a=[f"[0,P(0,'{g}'),'car',1],[P(0,'{g}'),N(0),'car',0]"]+[f"[P({k}),N({k}),'car',{v}]" for k,v in m.items()]
    return "const ZO=["+','.join(a)+f",[P(17),P(17,'{f}'),'car',1],[P(17,'{f}'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];"
faz('ep22-gasolina',IMP,'O imposto da gasolina subiu',
"""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...SPA],[P(4),...BSB2],[P(6),...BRA],[P(8),...NE],[P(11),...SPA],[P(13),...BSB2],[P(14),...BRA],[P(17),...SPA],[P(19),...BRA]];
const FO=[];
"""+zo('feliz',{2:2,5:0,7:3,9:1,12:3,15:2},'movido')+"""
const TI=[[0,P(0,'feliz'),'A *GASOLINA*'],[P(0,'feliz'),N(0),'O *IMPOSTO* SUBIU!'],[P(1),P(1,'e em fev'),'*10 CENTAVOS* POR LITRO'],[P(1,'e em fev'),N(1),'E TEM *OUTRO!*'],[P(2),N(2),'TÔ DE *RESSACA!*'],[P(4),P(4,'agora'),'O *DESCONTO* ERA'],[P(4,'agora'),N(4),'O DESCONTO *CAIU*'],[P(5),N(5),'AINDA TEM *DESCONTO?*'],[P(6),N(6),'SÓ ATÉ *JANEIRO*'],[P(7),N(7),'IGUAL *IOGURTE?!*'],[P(8),P(8,'mais sete'),'SOBE O *ICMS*'],[P(8,'mais sete'),N(8),'*+ 7 CENTAVOS*'],[P(9),N(9),'NEM UMA *BALA!*'],[P(11),P(11,'só o icms'),'*R$ 6,44* O LITRO'],[P(11,'só o icms'),N(11),'QUASE *UM QUARTO*'],[P(12),N(12),'1 EM CADA *4?!*'],[P(13),N(13),'E FALTAM *OUTROS*'],[P(14),P(14,'o posto'),'NINGUÉM *SABE*'],[P(14,'o posto'),N(14),'O *POSTO* DECIDE'],[P(15),N(15),'REPASSAR *NADA?!*'],[P(17),P(17,'movido'),'MINHA *INVENÇÃO!*'],[P(17,'movido'),N(17),'A *SALSICHA!*'],[P(19),P(19,'comenta'),'QUANTO TÁ O *LITRO?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['GASOLINA PURA, ANTES DA MISTURA',540,1125,P(1)+.4,P(1,'e em fev'),.78],['IMPOSTO FEDERAL (PIS E COFINS)',540,1125,P(4)+.4,N(4),.8],['DE R$ 1,57 PARA R$ 1,64',540,1125,P(8,'mais sete'),N(8),.85],['MÉDIA DO BRASIL, 20 A 26/12 (ANP)',540,1125,P(11)+.4,N(11),.76],['O REPASSE NÃO É AUTOMÁTICO',540,1125,P(14)+.4,N(14),.8]];
""",BR,
"""  if(em(P(1),N(1))){const c=P(1,'e em fev')-.1;o+=t<c?I(ND.posto,300,780,1.1,P(1),c)+I(JJ.nome('+ R$ 0,10',380),760,760,1.25,P(1)+.15,c):I(GR.folhinha('FEVEREIRO','01'),540,760,1.4,c,N(1))}
  if(em(P(4),N(4))){const c=P(4,'agora')-.1;o+=I(JJ.doc('ANTES',['R$ 0,89'],'#1e9b45'),t<c?540:290,760,t<c?1.3:.78,P(4),N(4));if(t>=c)o+=I(JJ.doc('AGORA',['R$ 0,79'],AZ),790,760,.78,c,N(4))}
  if(em(P(6),N(6)))o+=I(GR.folhinha('JANEIRO','31'),540,760,1.4,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'mais sete')-.1;o+=t<c?I(GR.folhinha('FEVEREIRO','01'),300,770,1.1,P(8),c)+I(ND.sigla('ICMS','#7a3fa8'),760,770,1.2,P(8,'sobe'),c):I(ND.posto,300,780,1.1,c,N(8))+I(JJ.nome('+ R$ 0,07',380),760,760,1.25,c+.1,N(8))}
  if(em(P(11),N(11))){const c=P(11,'só o icms')-.1;o+=t<c?I(ND.posto,540,760,1.4,P(11),c):I(ND.litros(1),540,780,1.05,c,N(11))}
  if(em(P(13),N(13)))o+=I(ND.sigla('PIS','#1f5fb0'),320,680,1.25,P(13),N(13))+I(ND.sigla('COFINS','#c4123a').replace('font-size="104"','font-size="84"'),760,680,1.25,P(13)+.15,N(13))+I(ND.sigla('ICMS','#7a3fa8'),540,900,1.25,P(13)+.3,N(13));
  if(em(P(14),N(14))){const c=P(14,'o posto')-.1;o+=t<c?placa('?',540,780,330,P(14),c):I(JJ.nome('TUDO',300),540,620,1.5,P(14,'tudo')-.15,N(14))+I(JJ.nome('UM POUCO',440),540,790,1.5,P(14,'só um')-.15,N(14))+I(JJ.nome('NADA',300),540,960,1.5,P(14,'ou nada')-.15,N(14))}
""",
"""  if(t<N(0))v=J(ND.posto,540,1640,.95,.1);
  else if(t<N(2))v=J(GR.folhinha('JANEIRO','01'),540,1640,.9,P(2));
  else if(t<N(5))v=J(JJ.nome('DESCONTO',420),540,1640,1.4,P(5,'então'));
  else if(t<N(7))v=J(ND.iogurte,540,1630,1,P(7,'igual')-.3);
  else if(t<N(9))v=J(ND.bala,540,1640,1.1,P(9,'isso'));
  else if(t<N(12))v=J(ND.litros(1),540,1640,.95,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15,'existe'));
  else if(t<N(17))v=J(ND.carsal,540,1650,1.2,P(17,'movido')-.2);
  else if(t<P(19,'comenta'))v=J(ND.posto,540,1640,.95,P(19));
""",
""" if(cri&&t>P(10,'num')&&t<N(10))ti+=etq(['50 LITROS x R$ 0,07 = R$ 3,50',540,1420,P(10,'num'),N(10),.82],t);""")
faz('ep23-streaming',IMP,'A lei do streaming',
"""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...BRA],[P(6),...SPA],[P(8),...NE],[P(11),...BSB2],[P(13),...BSB2],[P(14),...BRA],[P(17),...SPA],[P(19),...BRA]];
const FO=[];
"""+zo('que mexe',{2:1,5:2,7:0,9:3,12:3,15:2},'três')+"""
const TI=[[0,P(0,'que mexe'),'TEM *LEI NOVA!*'],[P(0,'que mexe'),N(0),'MEXE NA *NETFLIX!*'],[P(1),P(1,'dez'),'A LEI DO *STREAMING*'],[P(1,'dez'),N(1),'*10%* BRASILEIRO'],[P(2),N(2),'VAI TER FILME *MEU?!*'],[P(4),P(4,'e sobe'),'COMEÇA COM *2%*'],[P(4,'e sobe'),N(4),'CHEGA A *10%*'],[P(5),N(5),'TIPO *DIETA?*'],[P(6),N(6),'METADE *INDEPENDENTE*'],[P(7),N(7),'*INDEPENDENTE* IGUAL EU!'],[P(8),P(8,'vai pra'),'PAGAM ATÉ *3%*'],[P(8,'vai pra'),N(8),'VIRA *FILME E SÉRIE*'],[P(9),N(9),'E A *MENSALIDADE?*'],[P(11),P(11,'o lula'),'TINHA UMA *SAÍDA*'],[P(11,'o lula'),N(11),'O LULA *VETOU*'],[P(12),N(12),'FECHOU A *PORTINHA?!*'],[P(13),N(13),'PODE *ABRIR* DE NOVO'],[P(14),P(14,'as plat'),'QUEM *DEFENDE*'],[P(14,'as plat'),N(14),'QUEM *CRITICA*'],[P(15),N(15),'QUEM TÁ *CERTO?*'],[P(17),P(17,'três'),'*CARAMELO,* O FILME!'],[P(17,'três'),N(17),'*3 HORAS* DE MOTO!'],[P(19),P(19,'comenta'),'COTA: BOA OU *RUIM?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['LEI 15.616, DE DEZEMBRO DE 2026',540,1125,P(1)+.4,N(1),.78],['CADA QUADRADINHO = 2% DO CATÁLOGO',540,1125,P(4)+.4,N(4),.74],['YOUTUBE E TIKTOK: ATÉ 0,8%',540,1125,P(8)+.4,N(8),.8],['O QUE O CONGRESSO TINHA APROVADO',540,1125,P(11)+.4,P(11,'o lula'),.76],['DEPUTADOS E SENADORES AINDA VOTAM',540,1125,P(13)+.3,N(13),.76],['OS DOIS LADOS',540,1125,P(14)+.4,N(14),.8]];
""",BR,
"""  if(em(P(1),N(1))){const c=P(1,'dez')-.1;o+=t<c?I(JJ.doc('LEI DO',['STREAMING']),540,760,1.35,P(1),c):I(ND.tv('10%','BRASIL'),540,770,1.3,c,N(1))}
  if(em(P(4),N(4))){const c=P(4,'e sobe')-.1,n=t<c?1:Math.min(5,1+Math.ceil((t-c)/.45));o+=I(ND.cat(n),540,720,1.15,P(4),N(4))+I(JJ.nome(t<c?'2027: 2%':n<5?'SOBE TODO ANO':'2032: 10%',t<c||n>4?420:560),540,1040,1,P(4)+.1,N(4))}
  if(em(P(6),N(6)))o+=I(ND.filme,540,760,1.5,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'vai pra')-.1;o+=t<c?I(GR.maco,310,760,1.7,P(8),c)+I(JJ.nome('ATÉ 3%',340),790,760,1.25,P(8,'até três')-.1,c):I(GR.maco,270,780,1.3,c,N(8))+I(ND.filme,760,760,1.2,c+.15,N(8))}
  if(em(P(11),N(11))){const c=P(11,'o lula')-.1;o+=t<c?I(ND.portinha(0),290,780,1.05,P(11),c)+I(JJ.nome('+ DE 700',380),760,690,1.25,P(11,'quem')-.1,c)+I(JJ.nome('SEM COTA',380),760,860,1.25,P(11,'escapava')-.1,c):I(JJ.pres,290,840,1.15,c,N(11))+I(ND.portinha(1),760,770,1.05,c+.1,N(11))}
  if(em(P(13),N(13)))o+=I(ND.congresso,540,760,1.3,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'as plat')-.1;o+=t<c?I(JJ.doc('A FAVOR',['FORTALECE O','CINEMA DAQUI'],'#1e9b45'),540,760,1.35,P(14),c):I(JJ.doc('CONTRA',['O VETO TIRA','O EQUILÍBRIO'],AZ),540,760,1.35,c,N(14))}
""",
"""  if(t<N(0))v=J(ND.tv('LEI','NOVA'),540,1640,.9,.1);
  else if(t<N(2))v=J(ND.filme,540,1640,1.1,P(2,'vai ter'));
  else if(t<N(5))v=J(GR.folhinha('SÓ NA','SEG'),540,1640,.9,P(5,'tipo'));
  else if(t<N(7))v=J(ND.aluguel,540,1630,1.05,P(7,'moro')-.2);
  else if(t<N(9))v=J(JJ.doc('CONTA',['R$ ???']),540,1650,.75,P(9,'e a minha'));
  else if(t<N(12))v=J(ND.portinha(1),540,1620,.85,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15));
  else if(t<N(17))v=J(ND.tv('CARAMELO','O FILME'),540,1640,.9,P(17,'caramelo'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('BOA',280),290,1640,1.5,P(19,'boa'))+J(JJ.nome('RUIM',300),790,1640,1.5,P(19,'ruim'));
""",
""" if(cri&&t>P(3,'a lei')&&t<N(3))ti+=etq(['A PARTIR DO FIM DE 2027',540,1420,P(3,'a lei'),N(3),.85],t);
 if(cri&&t>P(10,'quem')&&t<N(10))ti+=etq(['NADA CONFIRMADO SOBRE AUMENTO',540,1420,P(10,'quem'),N(10),.8],t);""")
faz('ep24-taiwan',IMP,'Trump, Taiwan e os chips',
"""const ASI=[5800,1900,.62],TWN=[6020,2050,3.2],CHN=[5780,1850,.8],EST=[5960,2010,1.7],CHP=[6020,2130,2],USA=[1700,1740,.8],WAS=[2040,1720,1.4],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...ASI],[P(1),...USA],[P(4),...TWN],[P(4,'mas a')-.3,...CHN],[P(6),...CHN],[P(8),...EST],[P(11),...CHP],[P(13),...EST],[P(14),...WAS],[P(17),...ASI]];
const FO=[];
"""+zo('fodeu',{2:3,5:2,7:3,9:0,12:3,15:0},'sabor')+"""
const TI=[[0,P(0,'fodeu'),'CHAMOU *TAIWAN*'],[P(0,'fodeu'),N(0),'DE *CHINA!*'],[P(1),P(1,'e botou'),'FOI NUM *POST*'],[P(1,'e botou'),N(1),'*(ENTRE PARÊNTESES)*'],[P(2),N(2),'UM *PARÊNTESE?!*'],[P(4),P(4,'mas a')-.3,'A ILHA DE *TAIWAN*'],[P(4,'mas a')-.3,N(4),'A CHINA DIZ: *É MINHA*'],[P(5),N(5),'O *MEU* QUINTAL?!'],[P(6),N(6),'VIZINHO COM *BOMBA*'],[P(7),N(7),'FICA COM *TUDO!*'],[P(8),P(8,'e a china'),'A ILHA *RESPONDEU*'],[P(8,'e a china'),N(8),'E A *CHINA* TAMBÉM'],[P(9),N(9),'E OS *EUA?*'],[P(11),P(11,'porque em'),'POR QUE *IMPORTA?*'],[P(11,'porque em'),N(11),'A *MAIOR* DO MUNDO'],[P(12),N(12),'SEM *CELULAR?!*'],[P(13),N(13),'VOCÊ NEM *TEM*'],[P(14),P(14,'pra ele'),'A *LEI* DOS CHIPS'],[P(14,'pra ele'),N(14),'ELE É *CONTRA*'],[P(15),N(15),'POR *BATATINHA?!*'],[P(17),P(17,'sabor'),'CHIP *BRASILEIRO!*'],[P(17,'sabor'),N(17),'SABOR *CHURRASCO!*'],[P(19),P(19,'comenta'),'DEFENDER OU FICAR *FORA?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['POST DE 27/12/2026',540,1125,P(1)+.4,N(1),.85],['TEM GOVERNO, ELEIÇÃO E EXÉRCITO',540,1125,P(4)+1.2,P(4,'mas a')-.3,.78],['RESPOSTA DO GOVERNO DE TAIWAN',540,1125,P(8)+.3,P(8,'e a china'),.78],['TSMC: FAZ CHIP PARA OUTRAS MARCAS',540,1125,P(11,'porque em')+.3,N(11),.76],['CHIPS DE INTELIGÊNCIA ARTIFICIAL',540,1125,P(14)+.4,N(14),.78]];
""",
"  h+=area('CN',t,-9,'#c4123a',z,999,.55)+area('TW',t,-8.9,'#ffc400',z,999,.95)+area('US',t,-9,'#2f62a8',z,999,.55)+nome('CHINA',5620,1830,z<1?120:0)+nome('TAIWAN',z>2?6020:6130,z>2?2000:2110,z>2?30:z<1?70:0)+(z<1?nome('EUA',1690,1700,120):'')}",
"""  if(em(P(1),N(1))){const c=P(1,'e botou')-.1;o+=I(TR.post(AZ,t<c?['CHIPS: FEITOS','NA CHINA']:['CHINA','(TAIWAN!)'],104),540,760,1.15,t<c?P(1):c,t<c?c:N(1))}
  if(em(P(6),N(6)))o+=I(CB.bomba,540,790,1.5,P(6),N(6));
  if(em(P(8),N(8))){const c=P(8,'e a china')-.1;o+=t<c?I(ND.fala('TAIWAN É TAIWAN',VD),540,720,1.1,P(8),c):I(ND.fala('SÓ EXISTE UMA CHINA',AZ),540,720,1.1,c,N(8))}
  if(em(P(11),N(11))){const c=P(11,'porque em')-.1;o+=t<c?I(ND.chip,540,800,1.15,P(11),c):I(JG.fabrica,300,890,1.05,c,N(11))+I(ND.chip,790,870,.85,P(11,'chips por')-.1,N(11))}
  if(em(P(13),N(13)))o+=I(ND.fone('SEM','SINAL'),540,770,.95,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'pra ele')-.1;o+=t<c?I(JJ.doc('LEI',['LIMITA CHIP','PRA CHINA']),540,760,1.35,P(14),c):I(JJ.doc('ELE DIZ',['ESTRAGA A','RELAÇÃO'],AZ),540,760,1.35,c,N(14))}
""",
"""  if(t<N(0))v=J(ND.fone('POST','NOVO'),540,1650,.72,.1);
  else if(t<N(2))v=J(JJ.nome('(       )',360),540,1640,1.6,P(2,'um'));
  else if(t<N(7))v=J(ND.cerca,540,1640,1.1,t<N(5)?P(5,'tipo'):P(7));
  else if(t<N(9))v=J(JJ.nome('EUA: ???',420),540,1640,1.5,P(9));
  else if(t<N(12))v=J(ND.fone('SEM','SINAL'),540,1650,.72,P(12));
  else if(t<N(15))v=J(ND.batata,540,1630,.95,P(15,'por causa')-.1);
  else if(t<N(17))v=J(ND.batata,540,1630,.95,P(17,'vou'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('DEFENDER',430),290,1640,1.15,P(19,'deviam'))+J(JJ.nome('FICAR FORA',460),790,1640,1.1,P(19,'ficar'));
""",
""" if(cri&&t>P(10,'o governo')&&t<N(10))ti+=etq(['SEGUNDO O DEPARTAMENTO DE ESTADO',540,1420,P(10,'o governo'),N(10),.78],t);""")
capa('ep22-gasolina',IMP,('IMPOSTO DA',180),('GASOLINA!',210),"${g(540,880,1.3,ND.posto)}",'SUBIU HOJE E VAI','SUBIR DE NOVO',108,130)
capa('ep23-streaming',IMP,('NOVA LEI DA',180),('NETFLIX!',225),"${g(540,850,1.3,ND.tv('10%','BRASIL'))}",'FILME BRASILEIRO','OBRIGATÓRIO?',108,130)
capa('ep24-taiwan',IMP,('TAIWAN É',200),('CHINA?!',230),"${g(540,870,1.35,ND.chip)}",'TRUMP POSTOU','E DEU TRETA',118,130)
