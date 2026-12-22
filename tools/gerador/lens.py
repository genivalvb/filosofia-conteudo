import sys
L=[l.split('|') for l in open(f'var_{sys.argv[1]}.txt').read().split('\n') if l]
c=[i for i,p in enumerate(L) if len(p[4])>max(len(x) for x in p[5:8])]
print(len(L),len(c))
for n,i in enumerate(c):
    if n%3!=0 or len(c)<len(L)*.25: print(i,len(L[i][4]),'|',L[i][5]) if len(c)>len(L)*.28 else None
