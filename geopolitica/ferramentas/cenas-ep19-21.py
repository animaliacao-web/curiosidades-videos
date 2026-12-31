import json,os
src=open('/tmp/claude-0/s/251480333432/scratchpad/cenas.py').read()
exec(src[:src.index("CAO=r'''")])
c=open('ep16-janja/src/capa.html').read();i=src.index('def capa(');exec(src[i:src.index("capa('ep17-cachorro'",i)])
ND=r'''// desenhos dos eps. 19 a 21, centrados em 0,0. Ninguem real.
import {gente} from './jogo.js';
const tx=(s,x,y,f,c='#2b0412')=>`<text x="${x}" y="${y}" font-size="${f}" fill="${c}" stroke="none">${s}</text>`;
export const sacola=`<path d="M-140-90V-210Q-130-262-96-262Q-60-262-52-210V-90Z" fill="#e8a24a"/><path d="M-126-200L-70-222M-126-150L-66-172" stroke="#a8641c" stroke-width="9"/><path d="M-10-100V-190H70V-100Z" fill="#fff"/><path d="M-10-190L10-226H50L70-190Z" fill="#7ec8ff"/><circle cx="118" cy="-146" r="48" fill="#e2304f"/><path d="M118-190Q124-226 150-232" fill="none" stroke-width="12"/><path d="M-170-130H170L200 210H-200Z" fill="#fff3cf"/>${tx('COMPRAS',0,10,92)}${tx('+ IMPOSTO',0,120,84,'#c4123a')}`;
export const sigla=(s,c='#1f5fb0')=>`<rect x="-150" y="-70" width="300" height="140" rx="22" fill="${c}"/>${tx(s,0,38,104,'#fff')}`;
export const cinco=n=>['PIS','COFINS','IPI','ICMS','ISS'].slice(0,n).map((s,i)=>`<g transform="translate(${[-180,180,-180,180,0][i]} ${[-190,-190,-10,-10,170][i]})">${sigla(s,['#1f5fb0','#c4123a','#1e9b45','#7a3fa8','#c96a00'][i]).replace('font-size="104"','font-size="'+(s.length>4?84:104)+'"')}</g>`).join('');
export const dois=`<g transform="translate(-190 -90)">${sigla('CBS','#1e9b45')}</g><g transform="translate(190 -90)">${sigla('IBS','#1e9b45')}</g>`;
export const extra=`<rect x="-340" y="-80" width="680" height="160" rx="22" fill="#c4123a"/>${tx('IMPOSTO SELETIVO',0,34,96,'#fff')}`;
export const copo=`<path d="M-90-120H90L66 140H-66Z" fill="#ffd95a"/><path d="M-100-120Q-110-180-50-170Q-20-210 30-176Q100-190 100-120Z" fill="#fff"/><path d="M84-70Q170-70 156 20Q146 70 72 66" fill="none" stroke-width="22"/>`;
export const cigarro=`<path d="M-200-30H60V40H-200Z" fill="#fff"/><path d="M60-30H190V40H60Z" fill="#e8a24a"/><path d="M-226-30H-200V40H-226Z" fill="#e2304f"/><path d="M-220-60Q-260-110-210-150T-220-240" fill="none" stroke="#8a8f9a" stroke-width="18"/>`;
export const cesta=`<path d="M-150-40Q-150-230 0-230Q150-230 150-40" fill="none" stroke-width="26"/><ellipse cx="-80" cy="-60" rx="80" ry="56" fill="#e8a24a"/><path d="M0-40V-170H80V-40Z" fill="#fff"/>${tx('ARROZ',40,-90,30)}<circle cx="125" cy="-56" r="46" fill="#e2304f"/><path d="M-210-40H210L160 170H-160Z" fill="#a9683a"/><path d="M-196 20H196M-184 76H184M-170 130H170" stroke-width="8"/>`;
export const salsicha=`<path d="M-200-40Q-230 40-150 70Q0 130 150 70Q230 40 200-40Q180-90 130-56Q0 10-130-56Q-180-90-200-40Z" fill="#d9603a"/><path d="M-120-10Q0 50 120-10" fill="none" stroke="#ffb08a" stroke-width="16"/>`;
export const sobe=(up)=>`<path d="${up?'M0-190L150-20H60V170H-60V-20H-150Z':'M0 190L150 20H60V-170H-60V20H-150Z'}" fill="${up?'#e2304f':'#1e9b45'}"/>`;
export const volta=`<circle r="120" fill="#ffc400"/><circle r="90" fill="#ffd95a" stroke-width="7"/>${tx('R$',0,38,104,'#7a4a00')}<path d="M170 60A190 190 0 1 1 130-130" fill="none" stroke="#2b0412" stroke-width="52"/><path d="M170 60A190 190 0 1 1 130-130" fill="none" stroke="#1e9b45" stroke-width="30"/><path d="M70-150L200-190L190-50Z" fill="#1e9b45"/>`;
export const fone=(a,b)=>`<rect x="-210" y="-330" width="420" height="660" rx="50" fill="#241d36"/><rect x="-180" y="-270" width="360" height="540" rx="14" fill="#fff"/><circle cx="-110" cy="-190" r="44" fill="#c4123a"/><path d="M-40-206H140M-40-170H70" stroke="#8a8f9a" stroke-width="14"/>${tx(a,0,-20,104)}${tx(b,0,100,104,'#c4123a')}<path d="M-140 180H140" stroke="#c9cfdb" stroke-width="16"/>`;
export const cron=(s)=>`<path d="M-34-250H34V-190H-34Z" fill="#8a8f9a"/><circle r="200" fill="#fff3cf" stroke-width="22"/><path d="M0-170V-140M170 0H140M0 170V140M-170 0H-140" stroke-width="12"/>${tx(s,0,46,150,'#c4123a')}${tx('SEGUNDOS',0,110,56)}`;
export const grafico=`<rect x="-320" y="-230" width="640" height="460" rx="20" fill="#140a06" stroke="#ffc400"/><path d="M-270 130L-170 30L-90 90L10-80L90-10L250-170" fill="none" stroke="#3fe07a" stroke-width="24"/><path d="M170-186L268-190L262-92" fill="none" stroke="#3fe07a" stroke-width="24"/>`;
export const congresso=`<path d="M-50-260H-8V80H-50ZM12-260H54V80H12Z" fill="#fff"/><path d="M-340 80H340V150H-340Z" fill="#e8edf5"/><path d="M-290 80Q-200-50-110 80Z" fill="#fff"/><path d="M100 10Q210 130 320 10Z" fill="#fff"/><path d="M-380 150H380V190H-380Z" fill="#8a8f9a"/>`;
export const presente=`<rect x="-180" y="-80" width="360" height="270" rx="12" fill="#c4123a"/><rect x="-206" y="-130" width="412" height="80" rx="12" fill="#e2304f"/><path d="M-34-130H34V190H-34Z" fill="#ffc400"/><path d="M0-130Q-130-250-130-160Q-110-120 0-130Q130-250 130-160Q110-120 0-130Z" fill="#ffc400"/>`;
export const obra=`<path d="M-220 190V-70H220V190Z" fill="#fff"/><path d="M-250-60L0-220L250-60Z" fill="#1f5fb0"/><path d="M-22-20H22V24H66V68H22V112H-22V68H-66V24H-22Z" fill="#e2304f"/>`;
export const alvo=`<path d="M0 200Q-150 10-150-70A150 150 0 0 1 150-70Q150 10 0 200Z" fill="#e2304f"/><circle cy="-70" r="58" fill="#fff"/>`;
export const nota=`<path d="M-190-240H190V230L143 190L95 230L48 190L0 230L-48 190L-95 230L-143 190L-190 230Z" fill="#fff3cf"/>${tx('NOTA',0,-120,120,'#1f5fb0')}<path d="M-140-60H140M-140 0H140M-140 60H60" stroke-width="12"/>`;
export const latido=`<path d="M-270-130H270V100H-60L-140 200L-140 100H-270Z" fill="#fff"/>${tx('AU AU!',0,30,170,'#c4123a')}`;
export const poste=`<path d="M-18-190H18V210H-18Z" fill="#8a8f9a"/><path d="M0-190H150V-150" fill="none" stroke-width="24"/><path d="M100-150H200L220-100H80Z" fill="#ffc400"/><path d="M-90 210H90V240H-90Z" fill="#6b7080"/>`;
export const vs=`${tx('X',0,70,220,'#ffc400').replace('stroke="none"','stroke="#1c0a02" stroke-width="26" paint-order="stroke"')}`;
export {gente};
'''
IMP="import * as ND from './novo.js';"
for ep in('ep19-impostos','ep20-posts','ep21-emendas'):open(ep+'/src/novo.js','w').write(ND)
BR="  h+=area('BR',t,-9,'#2f8f3c',z,999,.62)+nome('BRASIL',2560,2700,z<1?130:0)}"
faz('ep19-impostos',IMP,'O imposto de tudo',
"""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],SPA=[2640,2985,1.5],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...SPA],[P(6),...BRA],[P(8),...BSB2],[P(12),...SPA],[P(15),...BRA],[P(17),...BSB2],[P(19),...BRA]];
const FO=[];
const ZO=[[0,P(0,'de quase'),'car',1],[P(0,'de quase'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),P(5,'é imposto'),'car',3],[P(5,'é imposto'),N(5),'car',0],[P(7),N(7),'car',2],[P(9),N(9),'car',3],[P(11),N(11),'car',1],[P(13),N(13),'car',0],[P(16),N(16),'car',3],[P(18),N(18),'car',2],[P(19),P(19,'cada'),'car',1],[P(19,'cada'),N(19),'car',0],[P(21),P(21,'comenta'),'car',1],[P(21,'comenta'),F[21].b+.35,'car',0]];
const TI=[[0,P(0,'de quase'),'VÃO MUDAR O *IMPOSTO*'],[P(0,'de quase'),N(0),'DE QUASE *TUDO!*'],[P(1),P(1,'o supremo'),'ERA EM *JANEIRO*'],[P(1,'o supremo'),N(1),'FICOU PRA *MARÇO*'],[P(2),N(2),'MEU *OSSO!*'],[P(4),N(4),'HOJE SÃO *CINCO*'],[P(5),P(5,'é imposto'),'*CINCO?!*'],[P(5,'é imposto'),N(5),'TIME DE *FUTSAL?*'],[P(6),P(6,'e cria'),'CINCO VIRAM *DOIS*'],[P(6,'e cria'),N(6),'E MAIS UM *EXTRA*'],[P(7),N(7),'TIPO *SEGUNDA-FEIRA?*'],[P(8),N(8),'CIGARRO E *BEBIDA*'],[P(9),N(9),'MINHA *CERVEJINHA!*'],[P(11),N(11),'MAIS *BARATO?*'],[P(12),P(12,'o imposto novo'),'NINGUÉM *SABE*'],[P(12,'o imposto novo'),N(12),'ENTRA UM, *SAI OUTRO*'],[P(13),N(13),'QUEM FEZ A *CONTA?!*'],[P(15),N(15),'PARTE *VOLTA*'],[P(16),N(16),'IMPOSTO QUE *VOLTA?!*'],[P(17),N(17),'SÓ ACABA EM *2033*'],[P(18),N(18),'JÁ VIREI *MÚMIA!*'],[P(19),P(19,'cada'),'O *MEU* IMPOSTO!'],[P(19,'cada'),N(19),'UMA *SALSICHA* CADA!'],[P(21),P(21,'comenta'),'MAIS CARO OU *BARATO?*'],[P(21,'comenta'),F[21].b+.35,'*COMENTA* AÍ!']];
const ET=[['ACORDO AINDA VAI AO PLENÁRIO DO STF',540,1125,P(1,'o supremo'),N(1),.74],['OS CINCO IMPOSTOS DE HOJE',540,1125,P(4)+.4,N(4),.8],['TROCA AOS POUCOS, ATÉ 2033',540,1125,P(6)+.4,N(6),.8],['ENTRAM NO IMPOSTO SELETIVO',540,1125,P(8)+.3,N(8),.8],['RENDA DE ATÉ MEIO SALÁRIO POR PESSOA',540,1125,P(15)+.4,N(15),.72]];
""",BR,
"""  if(em(P(1),N(1))){const c=P(1,'o supremo')-.1;o+=t<c?I(GR.folhinha('2027','JAN'),540,760,1.4,P(1),c):I(GR.folhinha('2027','MAR'),540,760,1.4,c,N(1))}
  if(em(P(4),N(4)))o+=I(ND.cinco(Math.max(1,Math.min(5,Math.ceil((t-P(4))/.35)))),540,770,1.05,P(4),N(4));
  if(em(P(6),N(6))){o+=I(ND.dois,540,780,1.25,P(6),N(6))+I(ND.extra,540,900,1.05,P(6,'e cria'),N(6))}
  if(em(P(8),N(8)))o+=I(ND.cigarro,320,830,1.15,P(8),N(8))+I(ND.copo,790,790,1.35,P(8,'bebida')-.15,N(8));
  if(em(P(12),N(12))){const c=P(12,'o imposto novo')-.1;o+=t<c?placa('?',540,780,330,P(12),c):I(ND.sobe(1),330,770,1,c,N(12))+I(JJ.nome('NOVO ENTRA',420),310,1020,.9,c,N(12))+I(ND.sobe(0),760,770,1,P(12,'mas o velho'),N(12))+I(JJ.nome('VELHO SAI',400),770,1020,.9,P(12,'mas o velho'),N(12))}
  if(em(P(15),N(15)))o+=I(JG.gente(1),290,820,1.15,P(15),N(15))+I(ND.volta,740,780,1.15,P(15,'vai receber'),N(15));
  if(em(P(17),N(17)))o+=I(GR.folhinha('SÓ EM','2033'),540,760,1.4,P(17),N(17));
""",
"""  if(t<N(0))v=J(ND.sacola,540,1650,1,.1);
  else if(t<N(2))v=J(obj.osso,540,1640,1.4,P(2,'dá tempo'));
  else if(t<N(5))v=J(obj.bola,540,1640,1,P(5,'é imposto'));
  else if(t<N(7))v=J(GR.folhinha('DIA','SEG'),540,1640,.9,P(7,'tipo'));
  else if(t<N(9))v=J(ND.copo,540,1640,1.1,P(9,'mexeram'));
  else if(t<N(11))v=J(ND.sacola,540,1650,1,P(11));
  else if(t<N(13))v=J(EK.lupa,540,1600,1.3,P(13));
  else if(t<N(16))v=J(ND.volta,540,1640,.9,P(16));
  else if(t<N(18))v=J(GR.folhinha('ANO','2033'),540,1640,.9,P(18));
  else if(t<N(19))v=J(ND.salsicha,540,1650,1.3,P(19,'cada'));
  else if(t<P(21,'comenta'))v=J(JJ.nome('CARO',320),290,1640,1.4,P(21,'mais caro'))+J(JJ.nome('BARATO',380),790,1640,1.3,P(21,'mais barato'));
""",
""" if(cri&&t>P(10,'mas na')&&t<N(10))ti+=etq(['SÓ OS ITENS DA LISTA OFICIAL',540,1420,P(10,'mas na'),N(10),.8],t);
 if(cri&&t>P(14,'quem')&&t<N(14))ti+=etq(['DADOS DE 31/12/2026',540,1420,P(14,'quem'),N(14),.85],t);""")
faz('ep20-posts',IMP,'Pagam pra ler o Trump antes',
"""const USA=[1700,1740,.8],NYC=[2100,1680,1.7],WAS=[2040,1720,1.4],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...USA],[P(1),...NYC],[P(4),...USA],[P(6),...WAS],[P(8),...USA],[P(11),...NYC],[P(13),...WAS],[P(14),...USA],[P(16),...NYC],[P(17),...USA]];
const FO=[];
const ZO=[[0,P(0,'pra ler'),'car',1],[P(0,'pra ler'),N(0),'car',0],[P(2),N(2),'car',3],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',1],[P(15),N(15),'car',2],[P(17),P(17,'e você'),'car',1],[P(17,'e você'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'pra ler'),'US$ 100 MIL *POR MÊS*'],[P(0,'pra ler'),N(0),'PRA LER O *TRUMP ANTES!*'],[P(1),P(1,'provavelmente'),'UM *JUIZ* FALOU'],[P(1,'provavelmente'),N(1),'E A *CONSTITUIÇÃO?*'],[P(2),N(2),'E A CONTA DE *LUZ?*'],[P(4),P(4,'vende'),'A *EMPRESA* DA REDE'],[P(4,'vende'),N(4),'VENDE *RAPIDEZ*'],[P(5),N(5),'UMA *SEMANA?*'],[P(6),N(6),'*17* SEGUNDOS'],[P(7),N(7),'QUAL É MEU *NOME?*'],[P(8),P(8,'quem lê'),'UM POST *MEXE* EM TUDO'],[P(8,'quem lê'),N(8),'NEGOCIA *PRIMEIRO*'],[P(9),N(9),'É TIPO *VER A PROVA!*'],[P(11),P(11,'e o juiz'),'JORNALISTAS *PROCESSARAM*'],[P(11,'e o juiz'),N(11),'ACESSO *PRIVILEGIADO*'],[P(12),N(12),'FECHOU A *LOJINHA?*'],[P(13),N(13),'*AINDA* NÃO'],[P(14),P(14,'e o lado'),'“É *COMUM*”'.replace(/[“”]/g,'')],[P(14,'e o lado'),N(14),'E VAI *RECORRER*'],[P(15),N(15),'EU QUERO *VENDER!*'],[P(16),N(16),'VENDER *O QUÊ?*'],[P(17),P(17,'e você'),'MEU *LATIDO!*'],[P(17,'e você'),N(17),'ANTES DO *VIZINHO!*'],[P(19),P(19,'comenta'),'NEGÓCIO OU *SACANAGEM?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['DECISÃO DE 29/12/2026, EM NOVA YORK',540,1125,P(1)+.4,N(1),.74],['SERVIÇO: TRUTH API',540,1125,P(4)+.4,N(4),.8],['OUTRAS FONTES DÃO NÚMERO MENOR',540,1125,P(6)+.4,N(6),.78],['THE INTERCEPT E FREEDOM OF THE PRESS',540,1125,P(11)+.4,N(11),.72],['O SERVIÇO CONTINUA NO AR',540,1125,P(13)+.3,N(13),.8],['VERSÃO DA EMPRESA',540,1125,P(14)+.4,N(14),.8]];
""",
"  h+=area('US',t,-9,'#2f62a8',z,999,.55)+(z<1?nome('EUA',1690,1700,120):'')}",
"""  if(em(P(1),N(1)))o+=I(obj.martelo,540,720,1.5,P(1),P(1,'provavelmente'))+I(JJ.doc('JUIZ',['PROVAVELMENTE','FERE A','CONSTITUIÇÃO'],AZ),540,760,1.35,P(1,'provavelmente'),N(1));
  if(em(P(4),N(4)))o+=I(ND.fone('POST','NOVO'),320,790,1,P(4),N(4))+I(ND.cron('+').replace('SEGUNDOS','RÁPIDO'),770,780,.95,P(4,'mais rápido')-.1,N(4));
  if(em(P(6),N(6)))o+=I(ND.cron('17'),540,790,1.35,P(6),N(6));
  if(em(P(8),N(8)))o+=I(ND.fone('POST','NOVO'),230,790,.85,P(8),N(8))+I(ND.grafico,745,780,.86,P(8,'o dólar')-.1,N(8));
  if(em(P(11),N(11))){const c=P(11,'e o juiz')-.1;o+=t<c?I(JG.gente(1),320,820,1.3,P(11),c)+I(obj.microfone,770,790,1.2,P(11)+.2,c):I(JJ.doc('JUIZ',['ACESSO','PRIVILEGIADO'],AZ),540,760,1.35,c,N(11))}
  if(em(P(13),N(13)))o+=I(GR.folhinha('JANEIRO','15'),540,760,1.4,P(13),N(13));
  if(em(P(14),N(14))){const c=P(14,'e o lado')-.1;o+=t<c?I(JJ.doc('EMPRESA',['É COMUM','NO MERCADO']),540,760,1.35,P(14),c):I(JJ.doc('RECURSO',['VAMOS','RECORRER']),540,760,1.35,c,N(14))}
  if(em(P(16),N(16)))o+=placa('O QUÊ?',540,760,190,P(16),N(16));
""",
"""  if(t<N(0))v=J(ND.fone('POST','NOVO'),540,1650,.72,P(0,'pra ler'));
  else if(t<N(2))v=J(JJ.doc('CONTA',['DE LUZ']),540,1650,.75,P(2,'eu não'));
  else if(t<N(5))v=J(GR.folhinha('UMA','SEM.'),540,1640,.9,P(5,'uma semana')-.1);
  else if(t<N(7))v=J(JJ.nome('NOME: ???',480),540,1640,1.4,P(7,'lembrar'));
  else if(t<N(9))v=J(JJ.doc('PROVA',['RESPOSTA: B']),540,1650,.75,P(9,'é tipo'));
  else if(t<N(12))v=J(JG.loja('POSTS'),540,1640,1.2,P(12));
  else if(t<N(15))v=J(GR.maco,540,1640,1.3,P(15,'então'));
  else if(t<N(17))v=J(ND.latido,540,1640,1,P(17));
  else if(t<P(19,'comenta'))v=J(JJ.nome('NEGÓCIO',400),290,1640,1.2,P(19,'negócio'))+J(JJ.nome('SACANAGEM',460),790,1640,1.1,P(19,'sacanagem'));
""",
""" if(cri&&t>P(3,'a decisão')&&t<N(3))ti+=etq(['O PREÇO CHEGA A US$ 100 MIL',540,1420,P(3,'a decisão'),N(3),.8],t);""")
faz('ep21-emendas',IMP,'Quem manda em 68 bilhoes',
"""const BRA=[2540,2790,.72],BSB2=[2642,2830,1.3],NE=[2800,2700,1.1],AZ='#c4123a',VD='#1f5fb0';
const CAM=[[0,...BRA],[P(1),...BSB2],[P(4),...NE],[P(6),...BRA],[P(8),...BSB2],[P(11),...BRA],[P(13),...BSB2],[P(14),...NE],[P(17),...BRA]];
const FO=[];
const ZO=[[0,P(0,'pros políticos'),'car',1],[P(0,'pros políticos'),N(0),'car',0],[P(2),N(2),'car',2],[P(5),N(5),'car',2],[P(7),N(7),'car',3],[P(9),N(9),'car',0],[P(12),N(12),'car',3],[P(15),N(15),'car',2],[P(17),P(17,'um bilhão'),'car',1],[P(17,'um bilhão'),N(17),'car',0],[P(19),P(19,'comenta'),'car',1],[P(19,'comenta'),F[19].b+.35,'car',0]];
const TI=[[0,P(0,'pros políticos'),'QUASE *R$ 69 BILHÕES*'],[P(0,'pros políticos'),N(0),'ELES ESCOLHEM *ONDE!*'],[P(1),N(1),'*R$ 68,7* BILHÕES'],[P(2),N(2),'QUANTA *SALSICHA?*'],[P(4),P(4,'aponta'),'O NOME É *EMENDA*'],[P(4,'aponta'),N(4),'ELE *APONTA* A OBRA'],[P(5),N(5),'UM *VALE-PRESENTE?*'],[P(6),N(6),'*VOCÊ* PAGA'],[P(7),N(7),'EU NEM *TRABALHO!*'],[P(8),P(8,'e o lula'),'O CONGRESSO *AUMENTOU*'],[P(8,'e o lula'),N(8),'QUASE UM *ASSALTO*'],[P(9),N(9),'CHAMA A *POLÍCIA!*'],[P(11),P(11,'o presidente'),'R$ 45 BI *OBRIGATÓRIOS*'],[P(11,'o presidente'),N(11),'NÃO DÁ PRA *NEGAR*'],[P(12),N(12),'QUEM *MANDA?!*'],[P(13),N(13),'OS *DOIS*'],[P(14),P(14,'quem critica'),'QUEM *DEFENDE*'],[P(14,'quem critica'),N(14),'QUEM *CRITICA*'],[P(15),N(15),'QUEM TÁ *CERTO?*'],[P(17),P(17,'um bilhão'),'EMENDA DO *CARAMELO!*'],[P(17,'um bilhão'),N(17),'1 BILHÃO PRA *POSTE!*'],[P(19),P(19,'comenta'),'QUEM DEVIA *ESCOLHER?*'],[P(19,'comenta'),F[19].b+.35,'*COMENTA* AÍ!']];
const ET=[['ORÇAMENTO DE 2027. FALTA A SANÇÃO',540,1125,P(1)+.4,N(1),.76],['EXEMPLO DE COMO FUNCIONA',540,1125,P(4)+.4,N(4),.8],['FRASE DO LULA, EM DEZEMBRO',540,1125,P(8,'e o lula')+.2,N(8),.8],['CERCA DE R$ 44,7 BILHÕES',540,1125,P(11)+.6,N(11),.8],['OS DOIS LADOS',540,1125,P(14)+.4,N(14),.8]];
""",BR,
"""  if(em(P(1),N(1)))o+=I(ND.congresso,540,700,1.2,P(1),N(1))+I(JJ.nome('APROVADO',420),540,1010,1.1,P(1,'o congresso'),N(1));
  if(em(P(4),N(4))){const c=P(4,'aponta')-.1;o+=t<c?I(JJ.autor(0),540,800,1.45,P(4),c):I(ND.obra,310,800,1.1,c,N(4))+I(ND.alvo,770,770,1.1,P(4,'uma cidade')-.1,N(4))}
  if(em(P(6),N(6)))o+=I(ND.presente,330,790,1.2,P(6),N(6))+I(JJ.doc('CONTA',['PAGA POR','VOCÊ'],AZ),770,780,.78,P(6,'só que'),N(6));
  if(em(P(8),N(8))){const c=P(8,'e o lula')-.1;o+=t<c?I(ND.congresso,400,820,.9,P(8),c)+I(ND.sobe(1),890,770,1,P(8,'o congresso'),c):I(JJ.pres,250,840,1.1,c,N(8))+I(JJ.doc('LULA',['“QUASE UM','ASSALTO”'],AZ),720,740,.95,c+.1,N(8))}
  if(em(P(11),N(11))){const c=P(11,'o presidente')-.1;o+=t<c?I(GR.monte(15),540,760,1.05,P(11),c):I(JJ.pres,540,800,1.4,c,N(11))+I(JJ.nome('TEM QUE PAGAR',560),540,1040,.9,c+.1,N(11))}
  if(em(P(13),N(13)))o+=I(JJ.pres,230,840,1.05,P(13),N(13))+I(ND.vs,470,800,1,P(13)+.1,N(13))+I(ND.congresso,790,830,.72,P(13)+.1,N(13));
  if(em(P(14),N(14))){const c=P(14,'quem critica')-.1;o+=t<c?I(JJ.doc('A FAVOR',['ELE CONHECE','A CIDADE'],'#1e9b45'),540,760,1.35,P(14),c):I(JJ.doc('CONTRA',['FALTA','TRANSPARÊNCIA'],AZ),540,760,1.35,c,N(14))}
""",
"""  if(t<N(0))v=J(GR.monte(15),540,1650,.8,.1);
  else if(t<N(2))v=J(ND.salsicha,540,1650,1.3,P(2,'dá pra'));
  else if(t<N(5))v=J(ND.presente,540,1650,1,P(5,'tipo'));
  else if(t<N(7))v=J(JJ.nome('TRABALHO: 0',560),540,1640,1.3,P(7,'mas eu'));
  else if(t<N(9))v=J(GR.distintivo,540,1640,1.1,P(9,'alguém'));
  else if(t<N(12))v=J(GR.monte(6),540,1600,1,P(12));
  else if(t<N(15))v=J(EK.lupa,540,1600,1.3,P(15));
  else if(t<N(17))v=J(ND.poste,540,1630,.95,P(17,'um bilhão'));
  else if(t<P(19,'comenta'))v=J(JJ.nome('PRESIDENTE',480),280,1640,1.1,P(19,'o presidente'))+J(JJ.nome('CONGRESSO',460),800,1640,1.1,P(19,'o congresso'));
""",
""" if(cri&&t>P(3,'esse')&&t<N(3))ti+=etq(['É DINHEIRO PRA OBRA E SERVIÇO',540,1420,P(3,'esse'),N(3),.8],t);
 if(cri&&t>P(16,'mas')&&t<N(16))ti+=etq(['O STF COBRA MAIS TRANSPARÊNCIA',540,1420,P(16,'mas'),N(16),.78],t);""")
capa('ep19-impostos',IMP,('VAI MUDAR O',180),('IMPOSTO!',225),"${g(540,860,1.35,ND.sacola)}",'MAIS CARO','OU MAIS BARATO?',118,125)
capa('ep20-posts',IMP,('US$ 100 MIL',180),('POR MÊS!',215),"${g(330,880,1.05,ND.fone('POST','NOVO'))}${g(780,880,1.05,ND.cron('17'))}",'PRA LER O TRUMP','ANTES DE VOCÊ',112,130)
capa('ep21-emendas',IMP,('R$ 68,7',200),('BILHÕES!',220),"${g(540,860,1.3,ND.congresso)}",'QUEM ESCOLHE','ONDE GASTAR?',118,130)
