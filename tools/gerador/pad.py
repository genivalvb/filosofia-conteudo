import sys
L=[l.split('|') for l in open(f'var_{sys.argv[1]}.txt').read().split('\n') if l]
ids=[i for i,p in enumerate(L) if len(p[4])>max(len(x) for x in p[5:8])]
need=len(ids)-round(len(L)*.25)
# escolhe os de menor diferença de comprimento, espalhados
ids.sort(key=lambda i:len(L[i][4])-len(L[i][5]))
for i in ids[:max(need,0)]: print(i,len(L[i][4]),'|',L[i][5])
