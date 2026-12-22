# Passe no banco de questões (P-11): acrescenta questões às avaliações de unidade já geradas.
import json, sys, importlib, glob, os
import common, helpers
from common import ROOT, dump
from lotdisc import shuffle
def apply(code,status):
    b=importlib.import_module("banco_"+code); U=code.upper(); done=set()
    nc=status=="APPROVED"
    for f in sorted(glob.glob(f"{ROOT}/assessments/{U}/m*.json")):
        d=json.load(open(f))
        for a in d["assessments"]:
            key=a["id"].split(f"asmt.{code}.")[-1]; uid=f"{code}.{key}"
            def add(q):
                q.update(neutralityChecked=nc,reviewStatus=status); a["questions"].append(q)
            for i,(u,dim,p,opts,expl,c) in enumerate(b.SC_ITEMS):
                if u!=key: continue
                add(shuffle(helpers.SC(uid,len(a["questions"])+1,p,opts,"a",expl,[c],(dim,)))); done.add(("s",i))
            for i,(u,p,pts,cs) in enumerate(b.SA_ITEMS):
                if u!=key: continue
                add(helpers.DQ(uid,len(a["questions"])+1,"SHORT_ANSWER",p,pts,"rub.producao-curta","Avalia-se o raciocínio, não a posição.",cs,(getattr(b,"SA_DIMS",{}).get(u,"INTELLECTUAL_PRODUCTION"),))); done.add(("d",i))
                a["kind"]="MIXED"; a["rubricId"]=a.get("rubricId") or "rub.producao-curta"
                a["instructionsMarkdown"]="Responda primeiro às questões objetivas. Nas questões discursivas, escreva sem consultar os pontos esperados; eles aparecem depois do envio, junto com a rubrica, para a sua autoavaliação."
        dump(os.path.relpath(f,ROOT),d)
    assert len(done)==len(b.SC_ITEMS)+len(b.SA_ITEMS),(code,len(done))
def cue(code):
    """Distratores reescritos para que o tamanho não denuncie a resposta certa."""
    C=json.load(open(f"/home/user/gen/cue_{code}.json")); done=set()
    for f in sorted(glob.glob(f"{ROOT}/assessments/{code.upper()}/*.json")):
        d=json.load(open(f))
        for a in d["assessments"]:
            for q in a["questions"]:
                k=q["id"].split(f"q.{code}.")[-1]
                if k not in C: continue
                for o in q["options"]:
                    if o["id"] in C[k]:
                        assert o["id"] not in q["answerKey"],(k,o["id"]); o["text"]=C[k][o["id"]]
                done.add(k)
        dump(os.path.relpath(f,ROOT),d)
    assert done==set(C),set(C)-done
def variants(path,status):
    """Variantes (meta de 1,5x): unidade|dimensão|competência|enunciado|correta|d1|d2|d3|explicação."""
    code=os.path.basename(path)[4:7]; U=code.upper(); done=0; D={}
    for l in open(path):
        if l.strip() and not l.startswith('#'):
            p=l.rstrip('\n').split('|'); assert len(p)==9,(path,l[:60]); D.setdefault(p[0],[]).append(p)
    nc=status=="APPROVED"
    for f in sorted(glob.glob(f"{ROOT}/assessments/{U}/m*.json")):
        d=json.load(open(f))
        for a in d["assessments"]:
            key=a["id"].split(f"asmt.{code}.")[-1]
            for u,dim,c,prompt,*opts,expl in D.pop(key,[]):
                q=shuffle(helpers.SC(f"{code}.{key}",len(a["questions"])+1,prompt,opts,"a",expl,["comp."+c if False else c],(dim,)))
                q.update(neutralityChecked=nc,reviewStatus=status); a["questions"].append(q)
        dump(os.path.relpath(f,ROOT),d)
    assert not D,(path,list(D))
STATUS={"f01":"APPROVED"}
for code,st in STATUS.items(): apply(code,st)
VSTATUS={"f%02d"%i:"APPROVED" for i in range(1,16)}
for _p in sorted(glob.glob("/home/user/gen/var_f*.txt")): variants(_p,VSTATUS.get(_p[-7:-4],"IN_REVIEW"))
import os as _o
for code in sorted(f[4:7] for f in _o.listdir("/home/user/gen") if f.startswith("cue_f") and f.endswith(".json")): cue(code)
