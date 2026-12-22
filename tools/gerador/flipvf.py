import re
E={('f02_m01.py',182):("O fragmento B3 («o mesmo é pensar e ser») admite mais de uma tradução e leitura.",None),
('f02_m02.py',110):("O *Laques* termina em aporia, sem uma definição de coragem aceita por todos.",None),
('f02_m03.py',117):("Os moístas criticavam os ritos fúnebres prolongados e a música elaborada em nome da frugalidade.",None),
('f02_m04.py',258):("Para o Sāṃkhya, há muitos puruṣa, e não um único para todos os seres.",None),
('f02_m05.py',315):("Segundo 518b–d, educar não é pôr a vista em olhos cegos, mas voltar a alma inteira.",None),
('f02_m06.py',122):("Para Aristóteles, o motor imóvel move o céu como o que é amado, e não empurrando-o.",None),
('f02_m07.py',187):("O *Manual* de Epicteto não foi escrito de próprio punho por ele, mas vem do registro de Arriano.",None)}
for (f,n),(p,ex) in E.items():
    L=open(f).read().split('\n'); l=L[n-1]
    m=re.search(r'(TF\(uid,\d+,)"(?:[^"\\]|\\.)*",False,("(?:[^"\\]|\\.)*")',l); assert m,(f,n)
    new=m.group(1)+'"'+p+'",True,'+('"'+ex+'"' if ex else m.group(2))
    L[n-1]=l[:m.start()]+new+l[m.end():]; open(f,'w').write('\n'.join(L))
