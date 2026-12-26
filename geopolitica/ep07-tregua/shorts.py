"""Gera shorts/video.html (1080x1920) a partir de src/video.html."""
t=open('src/video.html').read()
def r(a,b,n=1):
    global t
    assert t.count(a)>=1,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r('width:1920px;height:1080px','width:1080px;height:1920px');r('width="1920" height="1080"','width="1080" height="1920"')
r('<div id="ft"></div>','<div id="d1"><img><svg width="1080" height="744" text-anchor="middle" font-family="A"><g></g></svg></div><div id="d2"><img><svg width="1080" height="1176" text-anchor="middle" font-family="A"><g></g></svg></div><div id="ft"></div>')
r('</style>','#w>#d1{height:744px;overflow:hidden}#w>#d2{top:744px;height:1176px;overflow:hidden}#d1 img,#d2 img{position:absolute;left:0;top:0;transform-origin:0 0}</style>')
r("m.src='mapa.jpg';","m.src='mapa.jpg';for(const i of D.querySelectorAll('#d1 img,#d2 img'))i.src='mapa.jpg';")
# legenda em linhas curtas
r("n+o.w.length>34","n+o.w.length>19");r("N(f.l[k])<14","N(f.l[k])<8")
bl("const CAM=[","const FO=[","""const EV=[1700,1700,.8],CV=[5650,1830,.78],BV=[2560,2700,.95],MV=[2700,2200,.48];
const CAM=[[0,...EV],[P(3),...MV],[P(6),...EV],[P(9,'nem'),...BV],[P(10),...EV],[P(18),...CV],[P(22,'e a china'),5650,1830,.86],[P(23),5500,1830,.62],[P(25),...BV],[P(33),2540,2500,.8]].sort((a,b)=>a[0]-b[0]);
const pU=[1640,1690,.72],pC=[5700,1800,.5],pB=[2560,2760,.76];
const DUO=[[0,Z(1),pU,pC,'US','CN',.2,.35],[P(6,'contra a'),Z(6),pU,pC,'US','CN',P(6,'contra a'),P(6,'contra a')+.1],[P(18,'prometeu'),Z(18),pU,pC,0,'CN',0,P(18,'prometeu')],[P(25),Z(25),pU,pC,0,0,0,0],[P(26),P(26,'é a nossa'),pC,pB,'CN','BR',P(26),P(26,'reserva')],[P(31),Z(32),pU,pC,'US','CN',P(31),P(31)+.1]];
""")
r("960,735,P(16)+.35","540,1010,P(16)+.35");r("Z(16),.62]","Z(16),.72]");r("960,200,P(22,'e a china')","540,330,P(22,'e a china')")
r("960/z,7200-960/z","540/z,7200-540/z");r("540/z,4050-540/z","700/z,4050-1220/z")
r("X=960-x*z+tr,Y=540-y*z+tr*.6","X=540-x*z+tr,Y=700-y*z+tr*.6")
r("mapa=!cri&&!zo;","mapa=!cri&&!zo,du=mapa&&!fo&&DUO.find(q=>t>=q[0]&&t<q[1]);")
# mapa duplo
r(" const G=$('#mp')",""" for(const[id,oy,j]of[['#d1',480,0],['#d2',246,1]]){const e=$(id);e.style.display=du?'':'none';if(!du)continue;const q=du[2+j],zz=q[2]*(1+.02*Math.min(4,t-du[0])),en=t-du[0]<.35&&du[0]>0?(1-pop((t-du[0])/.35))*(j?1:-1)*700:0,X2=540-q[0]*zz+tr+en*(j?1:1),Y2=oy-q[1]*zz;e.firstChild.style.transform=`translate(${X2}px,${Y2}px) scale(${zz})`;const g=e.querySelector('g');g.setAttribute('transform',`translate(${X2} ${Y2}) scale(${zz})`);g.innerHTML=(du[4+j]?area(du[4+j],t,du[6+j],{US:'#1f5fb0',CN:'#c4142a',BR:'#e8b51c'}[du[4+j]],zz,999,.72,.6):'')+NM.map(n=>nome(...n)).join('')}
 const G=$('#mp')""")
bl("  jun('US','#1f5fb0',.2","  h+=NM.map(","""  if(!du){jun('US','#1f5fb0',P(6),P(6,'contra a'));jun('BR','#e8b51c',P(9,'nem'),Z(9));jun('CN','#c4142a',P(18),Z(18),.75);jun('CN','#c4142a',P(20),P(22,'mais de'),.7);
  if(t>=P(23)&&t<Z(23)){jun('CN','#c4142a',P(23),Z(23),.75);ic(obj.cadeado,5600,1800,1.7,P(23,'fechar'),Z(23));for(const[a,b,j]of[[4750,1250,0],[4760,2300,.12],[6250,2380,.24]])h+=seta(...(j==.24?[5950,1950]:[5150,1800]),a,b,.12,P(23)+.1+j,Z(23),t,'#b3121f',.6)}
  jun('BR','#e8b51c',P(26,'é a nossa'),Z(26),.75);
  if(t>=P(35)){jun('BR','#e8b51c',P(35),999);h+=seta(2050,2080,2330,2520,.2,P(35,'estados'),999,t,'#1f5fb0',.7)+seta(3080,2080,2790,2540,-.2,P(35,'china'),999,t,'#b3121f',.7)}}
""")
# fotos em pe
r("Hh=Math.min(790,1330/ar),Ww=Hh*ar","Ww=960,Hh=cl(Ww/ar,820,980)")
r("left:960-Ww/2+'px',top:846-Hh+'px'","left:540-Ww/2+'px',top:1090-Hh+'px'")
r("translate(${-60*(1-x)} 0)\"><rect x=\"${960-w1/2}\" y=\"782\"","translate(${-60*(1-x)} 264)\"><rect x=\"${540-w1/2}\" y=\"782\"");r('<text x="960" y="838"','<text x="540" y="838"');r('${960-w2/2}" y="856"','${540-w2/2}" y="856"');r('<text x="960" y="890"','<text x="540" y="890"')
r('<text x="1900" y="34" text-anchor="end" font-size="20"','<text x="36" y="84" text-anchor="start" font-size="22"')
# infograficos
bl(" const tit=("," if(mapa)o+=ET.map(",r"""
 const qb=s=>{if(larg(s.replace(/\*/g,''),118,'A')<=940)return[s];const w=s.split(' ');let b=0,bd=1e9;for(let i=1;i<w.length;i++){const d=Math.abs(larg(w.slice(0,i).join(' '),50,'A')-larg(w.slice(i).join(' '),50,'A'));if(d<bd){bd=d;b=i}}const A=w.slice(0,b).join(' '),B=w.slice(b).join(' '),op=(A.split('*').length-1)%2;return[A+(op?'*':''),(op?'*':'')+B]};
 const tit=s=>qb(s).map((l,j)=>`<text x="540" y="${245+j*135}" font-size="${Math.min(118,980/larg(l.replace(/\*/g,''),100,'A')*100)}" fill="#fff" stroke="#2a1204" stroke-width="24" paint-order="stroke" stroke-linejoin="round">${cor(l)}</text>`).join(''),fon=(s,y=1130)=>`<text x="540" y="${y}" font-size="30" fill="#e9d6a8">${s}</text>`,sc=(s,x,y,c)=>`<g transform="translate(${x} ${y}) scale(${s})">${c}</g>`;
 if(du){o+=`<path d="M0 744L90 726L180 760L270 730L360 758L450 730L540 760L630 728L720 760L810 730L900 758L990 728L1080 744" fill="none" stroke="#2a1204" stroke-width="26"/><path d="M0 744L90 726L180 760L270 730L360 758L450 730L540 760L630 728L720 760L810 730L900 758L990 728L1080 744" fill="none" stroke="#ffc400" stroke-width="12"/>`;const d=DUO.indexOf(du),sv=(x0,y0,x1,y1,c,a,q,b=999)=>seta(x0,y0,x1,y1,c,a,b,t,q,.62);
  if(d==0)o+=icon(obj.coracao,540,744,1.5,t,P(0,'fizeram'),Z(1));if(d==1)o+=sv(540,560,540,930,-.35,du[0],'#1f5fb0');if(d==2)o+=sv(540,960,540,580,-.35,du[0],'#b3121f');
  if(d==3)o+=circ(540,485,430,190,t,du[0],99,1)+circ(540,985,360,220,t,du[0]+.6,99,1);
  if(d==4)for(const[x,y,n,a]of[[230,480,'1º',P(26)+.1],[230,960,'2º',P(26,'reserva')]])o+=`<g transform="translate(${x} ${y}) scale(${pop((t-a)/.25)})"><circle r="92" fill="#ffc400" stroke="#2a1204" stroke-width="12"/><text y="42" font-size="118" fill="#c4123a">${n}</text></g>`;
  if(d==5){const A=P(32),B=P(32,'o outro'),C=P(32,'ninguém se'),S=P(31,'separados');if(t<S)o+=icon(obj.coracao,540,744,1.5,t,P(31),S);else if(t<Z(31))o+=icon(obj.partido,540,744,1.5,t,S,Z(31));else if(t>=C)o+=icon(obj.partido,540,744,1.7,t,C,999);else if(t>=A){o+=sv(300,560,300,930,.12,A+.1,'#1f5fb0')+icon(CHIP,300,744,.68,t,A+.3,C);if(t>B)o+=sv(790,960,790,560,.12,B,'#b3121f')+icon(PEDR,790,744,.68,t,B+.2,C)}}}
 if(t>=P(35)&&mapa)for(const[x,b,a]of[[90,'us',P(35,'estados')],[790,'cn',P(35,'china')]]){const k=pop((t-a)/.25);if(k)o+=`<g transform="translate(${x+100} 420) scale(${k})">${band(-100,-70,200,b)}</g>`}
 if(t>=P(3)&&t<Z(3)){const A=P(3,'ia vencer'),B=P(3,'esticaram'),cal=(y,m,dd,a,c)=>{const k=pop((t-a)/.28);return k?`<g transform="translate(540 ${y}) scale(${k*.86})" filter="url(#s)"><rect x="-250" y="-170" width="500" height="340" rx="26" fill="#fff3cf" stroke="#2b0412" stroke-width="12"/><path d="M-250-60V-144Q-250-170-224-170H224Q250-170 250-144V-60Z" fill="${c}" stroke="#2b0412" stroke-width="12"/><text y="-82" font-size="80" fill="#fff">${m}</text><text y="142" font-size="200" fill="#2b0412">${dd}</text></g>`:''};
  o+=tit(t<A?'TRÉGUA *COMERCIAL*':t<B?'IA VENCER EM *JANEIRO*':'ESTICARAM *6 MESES*')+(t<A?icon(obj.contrato.replace('CONTRATO','TRÉGUA').replace('15 ANOS','6 MESES'),540,770,2.3,t,P(3),A):cal(t>B?600:740,'JANEIRO','10',A,'#8a7350')+(t>B?`<path d="M300 480L${lp(300,780,io((t-B)/.2))} ${lp(480,720,io((t-B)/.2))}" stroke="#e2304f" stroke-width="36" stroke-linecap="round"/>`:'')+cal(1000,'JULHO','10',B+.35,'#c4123a')+(t>B+.3?`<path d="M516 760H564V806H604L540 862L476 806H516Z" fill="#ffc400" stroke="#2a1204" stroke-width="10" stroke-linejoin="round"/>`:''))}
 if(t>=P(8)&&t<Z(8)){const n=Math.round(331*io((t-P(8))/.7)),k=pop((t-P(8))/.25);o+=`<g transform="translate(540 380) scale(${k*.88})"><rect x="-560" y="-190" width="1120" height="400" rx="26" fill="#140a06" fill-opacity=".95" stroke="#e9d6a8" stroke-width="12"/><text y="-105" font-size="64" fill="#e9d6a8">CÂMARA DOS DEPUTADOS DOS EUA</text><text x="-260" y="100" font-size="230" fill="#ffc400">${n}</text><text x="70" y="75" font-size="130" fill="#fff">x</text><text x="290" y="100" font-size="230" fill="#e2304f">0</text><text x="-260" y="172" font-size="56" fill="#fff">A FAVOR</text><text x="290" y="172" font-size="56" fill="#fff">CONTRA</text></g>`}
 if(t>=P(10,'os chips')&&t<Z(10)){const c=(y,a,b,cc,q,g)=>{const k=pop((t-q)/.25);return k?`<g transform="translate(540 ${y}) scale(${k*1.05}) rotate(${g})"><rect x="-430" y="-125" width="860" height="250" rx="24" fill="#fff3cf" stroke="#2b0412" stroke-width="12"/><text y="-22" font-size="86" fill="#2b0412">${a}</text><text y="94" font-size="112" fill="${cc}">${b}</text></g>`:''};o+=c(300,'MAIS POTENTES','PROIBIDO','#c4123a',P(10,'mais potentes'),-3)+c(890,'MAIS FRACOS','COM LICENÇA','#1c8f5a',P(10,'os mais fracos'),3)}
 if(t>=P(22,'celular')&&t<P(22,'até caça'))o+=tit('ONDE *VAI* ISSO?')+icon(obj.celular,290,740,2.1,t,P(22,'celular'),P(22,'até caça'))+icon(obj.carro,740,800,1.75,t,P(22,'carro'),P(22,'até caça'));
 if(t>=P(22,'mais de')&&t<Z(22)){const a=P(22,'mais de'),k=io((t-a)/.6)*.7*Math.PI*2,x=230*Math.sin(k),y=-230*Math.cos(k);o+=tit('MAIS DE *2/3* DO MUNDO')+`<g transform="translate(540 730) scale(1.12)"><circle r="230" fill="#e9d6a8" stroke="#2a1204" stroke-width="14"/>${k>.01?`<path d="M0 0V-230A230 230 0 ${k>Math.PI?1:0} 1 ${x} ${y}Z" fill="#d92027" stroke="#2a1204" stroke-width="8"/>`:''}</g><g opacity="${io((t-a-.2)/.2)}">${band(585,670,200,'cn')}</g>`+fon('Produção de terras raras em 2025. Fonte: USGS',1070)}
 if(t>=P(28)&&t<Z(28)){const a=P(28),k=io((t-a)/.5);o+=tit('QUEM *PRODUZ?*')+band(90,420,190,'cn')+`<text x="310" y="528" text-anchor="start" font-size="110" fill="#fff" opacity="${io((t-a-.3)/.2)}">270 MIL t</text><rect x="90" y="580" width="${900*k}" height="110" fill="#d92027" stroke="#2a1204" stroke-width="8"/>`+band(90,760,190,'br')+`<text x="310" y="868" text-anchor="start" font-size="110" fill="#fff">2 MIL t <tspan fill="#ffc400" opacity="${t>P(28,'meio')?1:0}">(0,5%)</tspan></text><rect x="90" y="920" width="9" height="110" fill="#ffc400" stroke="#2a1204" stroke-width="8"/>`+fon('Terras raras produzidas em 2025, aproximado. Fonte: USGS',1100)}
 if(t>=P(30)&&t<P(30,'pizza')-.12){const e=P(30,'pizza')-.12;o+=tit('A GENTE TEM *TUDO*')+icon(CHUR,540,560,1.5,t,P(30,'a churrasqueira'),e)+icon(obj.carne,290,960,1.5,t,P(30,'a carne'),e)+icon(CARV,790,960,1.4,t,P(30,'o carvão'),e)}
 if(t>=P(30,'pizza')-.12&&t<Z(30)&&!fo)o+=tit('E PEDE *PIZZA*')+icon(PIZZ,540,740,2.3,t,P(30,'pizza')-.12,Z(30));
 if(t>=P(4,'é boleto')-.12&&t<Z(4))ovz=icon(obj.boleto,830,980,1.5,t,P(4,'é boleto')-.12,Z(4),8);
 if(t>=P(19)&&t<Z(19))ovz=icon(obj.missil,890,350,1.25,t,P(19,'míssil'),Z(19),15);
""")
# personagens
r("translate(960 560) rotate(${r})","translate(540 780) rotate(${r})")
r("tf(e,960+tr,(k=='car'?610:590)-fa(k)*30,lp(1.45,1.8,en2)","tf(e,540+tr,(k=='car'?820:800)-fa(k)*30,lp(1.5,1.9,en2)")
r("k=='car'?205:1715,872+(1-ent)*520-fa(k)*24,(on?.86:.72)*(fo?.92:1)","k=='car'?265:815,1600+(1-ent)*620-fa(k)*26,(on?1.08:.9)")
r("960+tr,lp(-300,640,k*k)-fa('cri')*14,1.25","540+tr,lp(-300,800,k*k)-fa('cri')*14,1.6")
r("selo(f.t.split('!')[0],960,190,","selo(f.t.split('!')[0],540,300,")
r("translate(960 420) scale(${pop(u/.25)})","translate(540 400) scale(${pop(u/.25)})")
bl("else ti=TT.slice(2).map(","\n $('#tt')","""else ti=TT.slice(2).flatMap(qb).map((l,j)=>{const fs=Math.min(132,980/larg(l.replace(/\\*/g,''),100,'A')*100);return`<text font-size="${fs}" stroke="#2a1204" stroke-width="28" paint-order="stroke" stroke-linejoin="round" transform="translate(540 ${205+j*142}) scale(${pop((u-j*.12)/.25).toFixed(3)}) translate(0 40)">${cor(l)}</text>`}).join('')}""")
r("fs=76,sp=","fs=Math.min(96,1000/larg(a.map(o=>o.w).join(' '),100)*100),sp=")
r("let x=960-tot/2","let x=540-tot/2");r("translate(960 990)","translate(540 1240)");r("translate(-960 -990)","translate(-540 -1240)");r('y="1010" font-size="${fs}" stroke="#2b0412" stroke-width="17"','y="1262" font-size="${fs}" stroke="#2b0412" stroke-width="22"')
i=t.index("<g font-family=\"L\" transform=\"translate(0 ${lp(-1100");j=t.index("`:'';",i)
t=t[:i]+"""<g font-family="L" transform="translate(0 ${lp(-1960,0,io((t-F.at(-1).b-.35)/.3))})"><rect width="1080" height="1920" fill="#7d0a33"/><path d="M0 0H150L40 1920H0ZM1040 0H1080V1920H930Z" fill="#ffc400"/><g stroke="#2b0412" stroke-width="40" paint-order="stroke" stroke-linejoin="round" fill="#ffc400"><text x="540" y="760" font-size="300">MAPA</text><text x="540" y="1020" font-size="230">MALUCO</text></g><text x="540" y="1190" font-size="76" stroke="#2b0412" stroke-width="18" paint-order="stroke" stroke-linejoin="round" fill="#fff">Se inscreve e comenta aí!</text></g>"""+t[j:]
r('RESERVA DO MUNDO','RESERVA');open('shorts/video.html','w').write(t)
