"""Relevo das Americas. Uso: mapa.py <tiles z5> <paises.geojson> <bra.topo.json> <saida>
Altitude: Terrain Tiles (AWS Open Data). Fronteiras: Natural Earth. Goias: datamaps (MIT).
mascaras.png: R=Brasil, G=Goias, B=Estados Unidos (parte continental)."""
import json,math,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
T,G,B,O=sys.argv[1:5]; X0,Y0,NX,NY,Z=1,2,14,20,5; W,H=NX*256,NY*256  # norte completo: Canada, Alasca e Groenlandia
e=np.zeros((H,W),np.float32)
for i in range(NX):
    for j in range(NY):
        a=np.asarray(Image.open(f'{T}/{X0+i}-{Y0+j}.png').convert('RGB')).astype(np.float32)
        e[j*256:j*256+256,i*256:i*256+256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
def px(lon,lat):
    n=2**Z; s=math.radians(max(-85,min(85,lat)))
    return ((lon+180)/360*n-X0)*256,((1-math.asinh(math.tan(s))/math.pi)/2*n-Y0)*256
C={'Brazil':'#1fae4b','United States of America':'#3f7fe8','Canada':'#e2304f','Mexico':'#ff9a1f','Bolivia':'#ff7a3d','Chile':'#e8407a','Peru':'#ffb020','Argentina':'#4aa8f0','Paraguay':'#9a55e0','Uruguay':'#ff8fc0','Ecuador':'#ff9a1f','Colombia':'#e8407a','Venezuela':'#9a55e0','Guyana':'#ff8fc0','Suriname':'#ff7a3d','France':'#4aa8f0','Cuba':'#ff9a1f','Greenland':'#dfeef7','Iceland':'#9a55e0'}
S=1.5; col=Image.new('RGBA',(int(W*S),int(H*S)),(92,13,38,0)); d=ImageDraw.Draw(col)
M={k:Image.new('L',(W,H),0) for k in('base','Brazil','GO','United States of America')}; D={k:ImageDraw.Draw(v) for k,v in M.items()}; lines=[]
for f in json.load(open(G))['features']:
    n=f['properties']['name']; g=f['geometry']
    if n in('Russia','Fiji','Antarctica'): continue
    for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]):
        r=[px(*q[:2]) for q in p[0]]
        if max(q[0] for q in r)<0 or min(q[0] for q in r)>W or max(q[1] for q in r)<0 or min(q[1] for q in r)>H: continue
        D['base'].polygon(r,fill=80)
        if n in M: D[n].polygon(r,fill=255)
        r2=[(x*S,y*S) for x,y in r]; d.polygon(r2,fill=C.get(n,'#d98a5b')); lines.append((r2,n))
t=json.load(open(B)); k=t['transform']; arcs=[]
for a in t['arcs']:
    x=y=0; o=[]
    for q in a: x+=q[0]; y+=q[1]; o.append((x*k['scale'][0]+k['translate'][0],y*k['scale'][1]+k['translate'][1]))
    arcs.append(o)
gm=[q for q in t['objects']['bra']['geometries'] if q['properties'].get('name')=='Goiás'][0]
df=[q for q in t['objects']['bra']['geometries'] if q.get('id')=='BR.DF' or q['properties'].get('name')=='Distrito Federal'][0]
go=[]  # o Distrito Federal entra junto, senao abre um buraco no bloco de Goias
for p in [p for g in(gm,df) for p in (g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']])]:
    o=[]
    for i in p[0]: o+=arcs[i] if i>=0 else arcs[~i][::-1]
    r=[px(*q) for q in o]; D['GO'].polygon(r,fill=255); go.append([(x*S,y*S) for x,y in r])
for r,n in lines: d.line(r+[r[0]],fill='#fff3cf',width=5,joint='curve')
for r,n in lines:
    if n=='Brazil': d.line(r+[r[0]],fill='#fffbe8',width=8,joint='curve')
bs=np.asarray(M['base'].filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)/255
em=np.clip(e,0,6500)*(np.asarray(M['base'])>0)
for _ in range(2):
    for ax in(0,1): em=(np.roll(em,1,ax)+2*em+np.roll(em,-1,ax))/4
h=(np.clip(bs+(em/6500)**.55*.95,0,2)/2*65535).astype(np.uint16)
Image.fromarray(np.dstack([h>>8,h&255,h*0]).astype(np.uint8)).save(f'{O}/relevo.png'); col.save(f'{O}/cores.png')
M['GO']=M['GO'].filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>127 else 0)
f=lambda q:np.asarray(M[q].filter(ImageFilter.GaussianBlur(1.2)))
Image.fromarray(np.dstack([f('Brazil'),f('GO'),f('United States of America')])).save(f'{O}/mascaras.png')
for q in((-52,-10),(-48.22,-13.53),(-98,39),(-49.5,-16)): print(q,px(*q))
print(W,H)
# contorno.png: distancia (px*8) para dentro da borda, usada para a linha branca de Brasil, Goias e EUA
from scipy.ndimage import distance_transform_edt as dt
Image.fromarray(np.dstack([np.clip(dt(np.asarray(M[q])>0)*8,0,255) for q in('Brazil','GO','United States of America')]).astype(np.uint8)).save(f'{O}/contorno.png')
