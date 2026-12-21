import json, os
ROOT='/home/user/filosofia-conteudo/fontes'
def dump(rel, obj):
    p=os.path.join(ROOT,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,'w',encoding='utf-8') as f: json.dump(obj,f,ensure_ascii=False,indent=2); f.write('\n')
ST='IN_REVIEW'
def ver(source):
    return {"status":"PARTIAL","method":"outro","source":source,"checkedAt":"2026-12-21","checkedBy":"autor do lote F01 (philosophy-curriculum-designer); conferência pelo revisor independente pendente"}
