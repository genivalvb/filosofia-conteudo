# Campos exibidos como texto puro pelo app não podem levar marcação: tira *itálico* e **negrito** deles.
# attributionNote não entra: o app o mostra com MarkdownText (UnitEnrichment.kt).
import json,glob,re
def walk(o,k):
    if isinstance(o,dict): return {a:walk(b,a) for a,b in o.items()}
    if isinstance(o,list): return [walk(b,k) for b in o]
    if isinstance(o,str) and not (k.endswith('Markdown') or k == 'attributionNote'):
        return re.sub(r'(\*{1,2})(?=[^*\s])([^*]*?[^*\s])\1',r'\2',o)
    return o
n=0
for p in glob.glob('/home/user/filosofia-conteudo/fontes/**/*.json',recursive=True):
    s=open(p,encoding='utf-8').read(); d=json.loads(s); e=walk(d,'')
    if e!=d:
        open(p,'w',encoding='utf-8').write(json.dumps(e,ensure_ascii=False,indent=2)+('\n' if s.endswith('\n') else '')); n+=1
print(n,'arquivo(s) sem marcação em campos de texto puro')
