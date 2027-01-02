"""Gera shorts/video.html (1080x1920) a partir de src/video.html."""
t=open('src/video.html').read()
def r(a,b):
    global t
    assert a in t,a[:90];t=t.replace(a,b)
def bl(a,b,x):
    global t
    i=t.index(a);j=t.index(b,i);t=t[:i]+x+t[j:]
r('width:1920px;height:1080px','width:1080px;height:1920px');r('width="1920" height="1080"','width="1080" height="1920"')
r("n+o.w.length>34","n+o.w.length>19");r("N(f.l[k])<14","N(f.l[k])<8")
# camera: o mapa ocupa ate y=1450; embaixo fica a faixa vinho dos bonecos
bl("const BSB=","const FO=[","""const BSB=[2841,1341],A0=[2640,1300,.66],SUL=[2420,1300,.56];
const CAM=[[0,...A0],[P(1),...SUL],[P(1,'quem?'),2150,1150,.72],[P(4),2790,1370,1.15],[P(4,'invadiram'),2740,1370,1.4],[P(9),2640,1300,.62],[P(20),...SUL],[P(20,'amigos!'),2350,1200,.64],[P(21),3000,1550,1],[P(21,'atacou'),...SUL],[P(21,'os estados'),2280,1270,.56],[P(23),2620,1300,.56],[P(23,'for o'),2640,1150,.66],[P(30),2640,1300,.62],[P(31),2560,1300,.56],[P(31,'é um país'),2640,1290,.66],[P(32),2620,1200,.95],[P(33),2700,1100,.66],[P(33,'sair'),2480,1000,.95]].sort((a,b)=>a[0]-b[0]);
""")
for a,b in [("560,110,P(3","540,130,P(3"),("1370,110,P(3","540,235,P(3"),("470,330,P(4","290,400,P(4"),("1560,230,P(20)","540,230,P(20)"),("1330,330,P(21)","540,230,P(21)"),("1530,240,P(21,'atacou'),","540,230,P(21,'atacou'),"),("1530,240,P(21,'atacou todos')","540,230,P(21,'atacou todos')"),("1440,150,P(21","540,230,P(21"),("1480,190,P(31","540,230,P(31"),("960,275,P(27)","540,1420,P(27)")]:r(a,b)
r("960/z,4800-960/z","540/z,4800-540/z");r("540/z,2700-540/z","700/z,2700-750/z")
r("X=960-x*z+tr,Y=540-y*z+tr*.6","X=540-x*z+tr,Y=700-y*z+tr*.6")
# fotos
r("Hh=Math.min(790,1330/ar),Ww=Hh*ar","Ww=960,Hh=cl(Ww/ar,800,980)")
r("left:960-Ww/2+'px',top:846-Hh+'px'","left:540-Ww/2+'px',top:1090-Hh+'px'")
r("translate(${-60*(1-x)} 0)\"><rect x=\"${960-w1/2}\" y=\"782\"","translate(${-60*(1-x)} 264)\"><rect x=\"${540-w1/2}\" y=\"782\"");r('<text x="960" y="838"','<text x="540" y="838"');r('${960-w2/2}" y="856"','${540-w2/2}" y="856"');r('<text x="960" y="890"','<text x="540" y="890"')
r('<text x="1900" y="34" text-anchor="end" font-size="20"','<text x="36" y="60" text-anchor="start" font-size="22"')
# infograficos
bl(" if(t>=P(8)&&t<Z(8)&&!cri)"," if(mapa)o+=ET.map(",r"""
 const qb=s=>{if(larg(s.replace(/\*/g,''),118,'A')<=940)return[s];const w=s.split(' ');let b=0,bd=1e9;for(let i=1;i<w.length;i++){const d=Math.abs(larg(w.slice(0,i).join(' '),50,'A')-larg(w.slice(i).join(' '),50,'A'));if(d<bd){bd=d;b=i}}const A=w.slice(0,b).join(' '),B=w.slice(b).join(' '),op=(A.split('*').length-1)%2;return[A+(op?'*':''),(op?'*':'')+B]};
 const tit=s=>qb(s).map((l,j)=>`<text x="540" y="${245+j*135}" font-size="${Math.min(118,980/larg(l.replace(/\*/g,''),100,'A')*100)}" fill="#fff" stroke="#2a1204" stroke-width="24" paint-order="stroke" stroke-linejoin="round">${cor(l)}</text>`).join(''),fon=(s,y)=>`<text x="540" y="${y}" font-size="30" fill="#e9d6a8">${s}</text>`;
 if(t>=P(8)&&t<Z(8)&&!cri)o+=tit('RANKING DE *PODER MILITAR*')+[['br','11º','BRASIL',P(8,'o brasil')],['de','ATRÁS','ALEMANHA',P(8,'na frente')]].map(([b,n,s,a],j)=>{const k=pop((t-a)/.28);return k?`<g transform="translate(540 ${j?860:600}) scale(${k*(j?.8:.9)})"><rect x="-560" y="-105" width="1120" height="210" rx="18" fill="${j?'#e9d6a8':'#ffc400'}" stroke="#2a1204" stroke-width="10"/>${band(-520,-70,200,b)}<text x="-160" y="${j?26:44}" font-size="${j?72:130}" fill="#c4123a">${n}</text><text x="250" y="38" font-size="108" fill="#2a1204">${s}</text></g>`:''}).join('')+fon('Fonte: Global Firepower 2026 (ranking privado)',1060);
 if(t>=P(15)&&t<Z(15)){const n=P(15),c=P(15,'chegaram');o+=Array.from({length:36},(_,j)=>{const X=165+j%6*150,Y=470+(j/6|0)*122,k=pop((t-n-j*.018)/.2),on=j<10&&t>c+j*.05;return`<g transform="translate(${X} ${Y}) scale(${k*(on?1.5:1.25)})" fill="${on?'#ffc400':t>c?'#6b5136':'#e9d6a8'}" stroke="#2a1204" stroke-width="4" stroke-linejoin="round">${AVI}</g>`}).join('')+tit(t<P(15,'era')?'*36* COMPRADOS':t<c?'TUDO ATÉ *2024*?':'CHEGARAM UNS *10*')}
 if(t>=P(17)&&t<Z(17)){const B=[['GENTE',75,'#c4123a',P(17,'setenta')],['EQUIPAMENTO E OBRA',7,'#ffc400',P(17,'uns sete.')],['O RESTO',18,'#8a7350',P(17,'uns sete.')+.5]],w=9.6;let sx=0;o+=tit('DE CADA *R$ 100* DA DEFESA')+`<rect x="60" y="500" width="960" height="260" fill="#e9d6a8" stroke="#2a1204" stroke-width="12"/>`;B.forEach(([s,n,c,a],j)=>{const k=io((t-a)/.45);if(k>0){o+=`<rect x="${60+sx*w}" y="506" width="${n*w*k}" height="248" fill="${c}"/>`;const X=60+(sx+n/2)*w;if(j<2)o+=`<g opacity="${k}">${j?`<path d="M${X} 772V850" stroke="#fff" stroke-width="10"/><text x="540" y="950" font-size="92" fill="#ffc400" stroke="#2a1204" stroke-width="18" paint-order="stroke">R$ 7: ${s}</text>`:`<text x="${X}" y="675" font-size="125" fill="#fff">R$ 75: ${s}</text>`}</g>`}sx+=n});o+=fon('Orçamento de 2026, valores aproximados',1060)}
 if(t>=P(32)&&t<Z(32)&&!cri)o+=icon(MOSQ,290,430,1.4,t,P(32,'mosquito'),Z(32))+icon(BURA,770,640,1.3,t,P(32,'buraco'),Z(32))+icon(obj.boleto,330,930,1.35,t,P(32,'boleto'),Z(32));
 if(t>=P(13,'é fusca')&&t<Z(13))o+=icon(FUSC,530+Math.sin(t*60)*5,780,1.75,t,P(13,'é fusca'),Z(13));
""")
# personagens, faixa de baixo e titulos
r("translate(960 560) rotate(${r})","translate(540 780) rotate(${r})");r("${1500*Math.cos(a)} ${1500*Math.sin(a)}L${1500*Math.cos(b)} ${1500*Math.sin(b)}","${1700*Math.cos(a)} ${1700*Math.sin(a)}L${1700*Math.cos(b)} ${1700*Math.sin(b)}")
r("+'</g>'}$('#fd').innerHTML=bg","+'</g>'}else{const p='M-20 1440L90 1422L180 1456L270 1426L360 1454L450 1426L540 1456L630 1424L720 1456L810 1426L900 1454L990 1424L1100 1440';bg=`<path d=\"${p}V1940H-20Z\" fill=\"#7d0a33\"/><path d=\"${p}\" fill=\"none\" stroke=\"#2a1204\" stroke-width=\"28\"/><path d=\"${p}\" fill=\"none\" stroke=\"#ffc400\" stroke-width=\"13\"/>`}$('#fd').innerHTML=bg")
r("tf(e,960+tr,(k=='car'?610:590)-fa(k)*30,lp(1.45,1.8,en2)","tf(e,540+tr,(k=='car'?820:800)-fa(k)*30,lp(1.5,1.9,en2)")
r("k=='car'?205:1715,872+(1-ent)*520-fa(k)*24,(on?.86:.72)*(fo?.92:1)","k=='car'?265:815,1600+(1-ent)*620-fa(k)*26,(on?1.08:.9)")
r("960+tr,lp(-300,640,k*k)-fa('cri')*14,1.25","540+tr,lp(-300,800,k*k)-fa('cri')*14,1.6")
r("selo(f.t.split('!')[0],960,190,","selo(f.t.split('!')[0],540,300,")
r("translate(960 175) scale","translate(540 230) scale");r("translate(960 420) scale(${pop(u/.25)})","translate(540 420) scale(${pop(u/.25)})")
bl("else ti=TT.slice(2).map(","\n $('#tt')","""else ti=TT.slice(2).flatMap(qb).map((l,j)=>{const fs=Math.min(132,980/larg(l.replace(/\\*/g,''),100,'A')*100);return`<text font-size="${fs}" stroke="#2a1204" stroke-width="28" paint-order="stroke" stroke-linejoin="round" transform="translate(540 ${205+j*142}) scale(${pop((u-j*.12)/.25).toFixed(3)}) translate(0 40)">${cor(l)}</text>`}).join('')}""")
r("fs=76,sp=","fs=Math.min(96,1000/larg(a.map(o=>o.w).join(' '),100)*100),sp=")
r("let x=960-tot/2","let x=540-tot/2");r("translate(960 990)","translate(540 1240)");r("translate(-960 -990)","translate(-540 -1240)");r('y="1010" font-size="${fs}" stroke="#2b0412" stroke-width="17"','y="1262" font-size="${fs}" stroke="#2b0412" stroke-width="22"')
i=t.index("<g font-family=\"L\" transform=\"translate(0 ${lp(-1100");j=t.index("`:'';",i)
t=t[:i]+"""<g font-family="L" transform="translate(0 ${lp(-1960,0,io((t-F.at(-1).b-.35)/.3))})"><rect width="1080" height="1920" fill="#7d0a33"/><path d="M0 0H150L40 1920H0ZM1040 0H1080V1920H930Z" fill="#ffc400"/><g stroke="#2b0412" stroke-width="40" paint-order="stroke" stroke-linejoin="round" fill="#ffc400"><text x="540" y="760" font-size="300">MAPA</text><text x="540" y="1020" font-size="230">MALUCO</text></g><text x="540" y="1190" font-size="76" stroke="#2b0412" stroke-width="18" paint-order="stroke" stroke-linejoin="round" fill="#fff">Se inscreve e comenta aí!</text></g>"""+t[j:]
open('shorts/video.html','w').write(t)
