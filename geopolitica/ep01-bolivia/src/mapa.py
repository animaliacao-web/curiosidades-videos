"""Gera relevo.png (altura em 16 bits: R*256+G) e cores.png. Uso: mapa.py <tiles> <paises.geojson> <saida>
Altitude: Terrain Tiles (AWS Open Data). Fronteiras: Natural Earth."""
import json,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
T,G,O=sys.argv[1:4]; X0,Y0,NX,NY,Z=17,31,7,8,6; W,H=NX*256,NY*256
e=np.zeros((H,W),np.float32)
for i in range(NX):
    for j in range(NY):
        a=np.asarray(Image.open(f'{T}/{X0+i}-{Y0+j}.png').convert('RGB')).astype(np.float32)
        e[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
def px(lon,lat,s):
    n=2**Z; s2=math.radians(max(-85,min(85,lat)))
    return (((lon+180)/360*n-X0)*256*s,((1-math.asinh(math.tan(s2))/math.pi)/2*n-Y0)*256*s)
C={'Bolivia':'#ffc400','Chile':'#ff4b2e','Peru':'#12b8a6','Brazil':'#43b649','Argentina':'#4aa8f0','Paraguay':'#9a55e0','Uruguay':'#ff8fc0','Ecuador':'#ff9a1f','Colombia':'#e8407a'}
S=2; col=Image.new('RGBA',(W*S,H*S),(92,13,38,0)); d=ImageDraw.Draw(col); base=Image.new('L',(W,H),0); b=ImageDraw.Draw(base); lines=[]
bo=Image.new('L',(W,H),0); bd=ImageDraw.Draw(bo); li=Image.new('L',(W,H),0); ld=ImageDraw.Draw(li)
for f in json.load(open(G))['features']:
    n=f['properties']['name']; g=f['geometry']
    if n in ('Russia','Fiji','Antarctica'): continue  # cruzam o meridiano 180
    ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    for p in ps:
        r=[px(*q[:2],1) for q in p[0]]
        if max(q[0] for q in r)<0 or min(q[0] for q in r)>W or max(q[1] for q in r)<0 or min(q[1] for q in r)>H: continue
        b.polygon(r,fill=80)
        if n=='Bolivia': bd.polygon(r,fill=255)
        if n=='Chile': ld.polygon(r,fill=255)
        r2=[(x*S,y*S) for x,y in r]
        d.polygon(r2,fill=C.get(n,'#d98a5b')); lines.append((r2,n))
for r,n in lines: d.line(r+[r[0]],fill='#fff3cf',width=7,joint='curve')
for r,n in lines:
    if n=='Bolivia': d.line(r+[r[0]],fill='#fffbe8',width=12,joint='curve')
bs=np.asarray(base.filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
em=np.clip(e,0,6500)*(np.asarray(base)>0)
for _ in range(3):
    for ax in (0,1): em=(np.roll(em,1,ax)+2*em+np.roll(em,-1,ax))/4
h=np.clip(bs*1.0+em/6500*0.85,0,2)/2*65535
h=h.astype(np.uint16); Image.fromarray(np.dstack([h>>8,h&255,h*0]).astype(np.uint8)).save(f'{O}/relevo.png'); col.save(f'{O}/cores.png')
print(W,H,px(-65,-17,1),px(-70.4,-23.6,1))
# litoral boliviano antes de 1879, aproximado: rio Loa (~21,4 S) ate o paralelo 24 S
a=np.asarray(li).copy(); a[:int(px(-70,-21.4,1)[1])]=0; a[int(px(-70,-24,1)[1]):]=0
f=lambda q:np.asarray(q.filter(ImageFilter.GaussianBlur(1.2)))
Image.fromarray(np.dstack([f(bo),f(Image.fromarray(a)),a*0]).astype(np.uint8)).save(f'{O}/mascaras.png')
