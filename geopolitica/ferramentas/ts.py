import json,sys
F=json.load(open(sys.argv[1]))['falas'];o=[]
for f in F:
    d=f['b']-f['a'];n=1 if d<1.6 else 2 if d<3.6 else 4 if d<7 else 7
    o+=[round(f['a']+d*(k+.6)/n,2) for k in range(n)]
print(','.join(map(str,o+[F[-1]['b']+2.5])))
