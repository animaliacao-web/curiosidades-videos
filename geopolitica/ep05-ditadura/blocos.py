"""Gera falas-para-gravar.md: blocos por capitulo e personagem, com etiquetas do Eleven v4"""
import re
feito={'EU CARIMBO!','EU TENHO UM CARIMBO PRA ISSO TAMBÉM!','DEMITIDO!','FATO!','DISCUTÍVEL!','GOLPE! FATO!','PEDIDO NEGADO!','APROVADO!','MUITO BEM!','SILÊNCIO NO TRIBUNAL!','PRÓXIMO!'}
c=0;T={};B={}
for l in open('falas-20min.txt'):
    l=l.strip()
    if l[0]=='#': c+=1;T[c]=l[2:];continue
    if c>3: B.setdefault((c,l[:3]),[]).append(l[5:])
def tag(c,q,t):
    if q=='CAR':
        if c==7: return '[sad]'
        if re.search(r'PARIU|pariu|Caralho|caralho!|Que ódio',t): return '[shocked] [shouting]'
        if re.search(r'gostei do tom|Perdeu a graça|Ah, merda|guardar|Esconderam',t): return '[serious]'
        if t.endswith('?') : return '[confused]'
        return '[excited]' if '!' in t else '[mischievously]'
    if c==7: return '[serious]'
    if re.search(r'cheiro de cavalo|Onze anos|garfo|Demorou, mas|esquecer ele|chama aquele|cartão|sozinho|Era só trocar',t): return '[sarcastic]'
    return '[deadpan]'
o=['# Falas para gravar: capítulos 4 a 11','','**Vozes (modelo Eleven v4):** Caramelo = Nikolas - Animation - Narrative | Pombo = Bane - Storyteller | Carimbo = Sergio - Friendly and Encouraging','','Copie cada bloco inteiro, escolha a voz e gere **uma versão só**. Não apague os [long pause].',''];tot=0;cri=[];res=[]
for c in range(4,12):
    o+=['',f'## {T[c]}',''];r=[c]
    for q,n in(('CAR','🐶 Caramelo (voz Nikolas)'),('POM','🐦 Pombo (voz Bane)')):
        s='';a=''
        for t in B[c,q]:
            g=tag(c,q,t);s+=(' [long pause] ' if s else '')+(g+' ' if g!=a else '')+t;a=g
        k=len(s);tot+=k;r.append(k);o+=[f'### {n}: arquivo {q.lower()}{c}, cerca de {k} créditos','','```',s,'```','']
    for t in B.get((c,'CRI'),[]):
        if t not in feito and t not in cri: cri.append(t)
    res.append(r)
m=[('[serious] [whispering] ' if t=='Fato.' else '')+t for t in sorted(cri,key=lambda t:t=='Fato.')];s='[angry] [shouting] '+' [long pause] '.join(m);tot+=len(s)
o+=['','## Carimbo: o que falta do vídeo inteiro','',f'### 🔴 Carimbo (voz Sergio): arquivo cri4, cerca de {len(s)} créditos','','```',s,'```','','O resto dos gritos dele já está gravado.','',f'**Total: cerca de {tot} créditos.**']
open('falas-para-gravar.md','w').write('\n'.join(o)+'\n');print(res,cri,len(s),tot)
