# "índice|texto": substitui o primeiro distrator da linha <índice> (sem contar vazias/comentários) de var_<code>.txt.
import sys
p=f'var_{sys.argv[1]}.txt'; L=[l for l in open(p).read().split('\n') if l]
for x in open(sys.argv[2]):
    i,t=x.rstrip('\n').split('|'); c=L[int(i)].split('|'); c[5]=t; L[int(i)]='|'.join(c)
open(p,'w').write('\n'.join(L)+'\n')
