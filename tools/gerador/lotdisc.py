import json, hashlib, os
def shuffle(q):
    if q["type"] not in ("SINGLE_CHOICE","MULTIPLE_CHOICE","FALLACY_IDENTIFICATION"): return q
    order=sorted(q["options"],key=lambda o:hashlib.sha256((q["id"]+o["id"]).encode()).hexdigest())
    new={o["id"]:"abcde"[i] for i,o in enumerate(order)}
    q["options"]=[{"id":new[o["id"]],"text":o["text"]} for o in order]
    q["answerKey"]=sorted(new[k] for k in q["answerKey"])
    return q
def run(h,code,nmods,meta,F,DISC,extra_dims=None,EXTRA=()):
    """h: módulo helpers já importado (ST/NC definidos pelo lote). Ajustes da banca em fixes_<code>.json."""
    U=code.upper(); path=f'/home/user/gen/fixes_{code}.json'
    fx=json.load(open(path)) if os.path.exists(path) else {}
    OPT={tuple(k.split("|")):v for k,v in fx.get("options",{}).items()}
    used=set()
    PTS=fx.get("points",{}); usedp=set()
    def fix(q):
        k=q["id"][len(f"q.{code}."):]
        if k in PTS:
            assert "expectedPoints" in q,k; q["expectedPoints"]=PTS[k]; usedp.add(k)
        for o in q.get("options",[]):
            if (k,o["id"]) in OPT:
                assert o["id"] not in q["answerKey"],("CHAVE",k,o["id"]); o["text"]=OPT[(k,o["id"])]; used.add((k,o["id"]))
        return q
    h.dump(f'disciplines/{U}/discipline.json',{"fileType":"discipline","discipline":dict(meta,reviewStatus=h.ST,modules=[])})
    for i in range(1,nmods+1):
        m=json.load(open(f'/home/user/gen/asm_{code}_m{i:02d}.json'))
        for a in m: a["questions"]=[fix(shuffle(q)) for q in a["questions"]]
        h.dump(f'assessments/{U}/m{i:02d}.json',{"fileType":"assessments","disciplineId":f"disc.{code}","assessments":m})
    uid=f"{code}.final"
    qs=[h.SC(uid,i,p,o,"a",e,[c],(d,)) for i,(p,o,e,c,d) in enumerate(F,1)]
    for t,p,points,rubric,expl,comps,dims in DISC:
        qs.append(h.DQ(uid,len(qs)+1,t,p,points,rubric,expl,comps,dims))
    for p,o,e,c,d in EXTRA: qs.append(h.SC(uid,len(qs)+1,p,o,"a",e,[c],(d,)))
    qs=[fix(shuffle(q)) for q in qs]
    assert set(OPT)==used,set(OPT)-used
    assert set(PTS)==usedp,set(PTS)-usedp
    h.dump(f'assessments/{U}/final.json',{"fileType":"assessments","disciplineId":f"disc.{code}","assessments":[h.A(uid,"Avaliação final — "+meta["title"],qs,kind="MIXED",rubric=DISC[0][3],instr="Avaliação final da disciplina. Responda primeiro às questões objetivas (mínimo de 70%). Depois escreva as respostas discursivas; os pontos esperados e a rubrica aparecem depois do envio, para a sua autoavaliação.",scope=("DISCIPLINE",f"disc.{code}"))]})
