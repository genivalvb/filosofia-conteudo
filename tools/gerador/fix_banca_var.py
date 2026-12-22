# Aplica as correções da banca às variantes: acha a linha pela unidade, competência e enunciado mais parecido.
import difflib
done={}
for l in open('banca_var.txt'):
    c,rest=l.rstrip('\n').split('|',1); new=rest.split('|'); assert len(new)==9,l[:80]
    p=f'var_{c}.txt'; L=[x for x in open(p).read().split('\n') if x]
    C=[(difflib.SequenceMatcher(None,x.split('|')[3],new[3]).ratio(),i) for i,x in enumerate(L) if x.split('|')[0]==new[0] and i not in done.get(p,set())]
    same=[t for t in C if L[t[1]].split('|')[2]==new[2] and L[t[1]].split('|')[1]==new[1]]
    r,i=max(same or C)
    old=L[i].split('|')[3]
    if r<0.75: print(f'{r:.2f} {c} {new[0]} {old!r} -> {new[3]!r}')
    done.setdefault(p,set()).add(i); L[i]=rest
    open(p,'w').write('\n'.join(L)+'\n')
print(sum(map(len,done.values())))
