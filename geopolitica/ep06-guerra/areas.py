"""Contornos na escala da placa (4800x2700). Uso: areas.py <pa.geojson> <est.geojson> (Natural Earth 50m, dominio publico)"""
import json,math,sys
m=lambda la:math.asinh(math.tan(math.radians(la)))
P=lambda lo,la:(round(2400+2500*math.radians(lo+58),1),round(1350-2500*(m(la)-m(-16)),1))
A=lambda r:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
def pol(g,f=lambda lo,la:True,mn=60):
    ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];o=[]
    for p in ps:
        if not f(*p[0][0]):continue
        r=[P(*c[:2]) for c in p[0]]
        if A(r)>mn:o.append(r)
    return sorted(o,key=A,reverse=True)
d=lambda rs:''.join('M'+'L'.join(f'{x} {y}' for x,y in r)+'Z' for r in rs)
F={(f['properties'].get('ISO_A2_EH') or f['properties']['ISO_A2']):f['geometry'] for f in json.load(open(sys.argv[1]))['features']}
O={k:d(pol(F[k])) for k in 'BR AR BO PE CO VE PY UY GY SR CL EC'.split()}
O['GF']=d(pol(F['FR'],lambda lo,la:-56<lo<-50 and 0<la<8))
E={f['properties']['iso_3166_2']:f['geometry'] for f in json.load(open(sys.argv[2]))['features'] if f['properties'].get('iso_a2')=='BR'}
for k in ('GO','DF'):O[k]=d(pol(E['BR-'+k],mn=5))
r=pol(F['BR'])[0];q=lambda p:min(range(len(r)),key=lambda i:math.dist(r[i],p));a,b=q(P(-51.6,4.3)),q(P(-53.4,-33.75))
c1=r[a:b+1] if a<b else r[a:]+r[:b+1];c2=(r[b:a+1] if b<a else r[b:]+r[:a+1])[::-1]
mx=lambda c:max(x for x,y in c);cs,te=(c1,c2) if mx(c1)>mx(c2) else (c2,c1)
O['costa']='M'+'L'.join(f'{x} {y}' for x,y in cs);O['terra']='M'+'L'.join(f'{x} {y}' for x,y in te)
json.dump(O,open('src/areas.json','w'));print({k:len(v) for k,v in O.items()})
