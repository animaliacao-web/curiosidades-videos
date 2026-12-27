"""Acrescenta os seis estados em src/areas.json. Uso: estados.py <est.geojson> (Natural Earth 50m, dominio publico)"""
import json,math,sys
m=lambda la:math.asinh(math.tan(math.radians(la)))
P=lambda c:(round(2400+2500*math.radians(c[0]+58),1),round(1350-2500*(m(c[1])-m(-16)),1))
O=json.load(open('src/areas.json'))
for f in json.load(open(sys.argv[1]))['features']:
    c=(f['properties'].get('iso_3166_2') or '')
    if c[:3]=='BR-' and c[3:] in 'RN RJ PE SC MS PR'.split():
        g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'];p=[max(ps,key=lambda p:len(p[0]))]
        O['e'+c[3:]]=''.join('M'+'L'.join('%s %s'%P(q) for q in x[0])+'Z' for x in p)
json.dump(O,open('src/areas.json','w'));print({k:len(v) for k,v in O.items() if k[0]=='e'})
