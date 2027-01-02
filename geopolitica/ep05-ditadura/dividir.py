# Gera roteiro-20min.md a partir de falas-20min.txt, marcando cada 10.000 creditos (media do ep. 4: 2397 creditos / 1426 letras)
T=2397/1426; L=open('falas-20min.txt').read().strip().split('\n'); N={'CAR':'CARAMELO','POM':'POMBO','CRI':'CARIMBO'}
o=['# O julgamento da ditadura (roteiro completo, vídeo longo)','','Conta usada: 1,68 crédito por letra, a média medida no episódio 4. É estimativa.','','# ▶ PARTE 1'];p=1;c=w=0
for l in L:
    if l[0]=='#':o+=['','## '+l[2:],''];continue
    q,f=l.split(': ',1);k=len(f)*T
    if c+k>9900:
        print(p,round(c),'| próxima começa em:',f);o+=['',f'# ⛔ ATÉ AQUI GASTOU 10.000 CRÉDITOS (cerca de {round(c)})',f'# ▶ PARTE {p+1}',''];p+=1;c=0
    c+=k;w+=len(f.split());o+=[f'**{N[q]}:** {f}','']
o+=['',f'# ⛔ FIM DO ROTEIRO. A PARTE {p} GASTOU CERCA DE {round(c)} CRÉDITOS']
open('roteiro-20min.md','w').write('\n'.join(o)+'\n');print(p,round(c),'palavras',w)
