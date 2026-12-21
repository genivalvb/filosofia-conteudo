from common import *
NC=True  # F01 aprovada; lotes em revisão definem helpers.NC=False e helpers.ST="IN_REVIEW"
C={"c%02d"%i:"comp.c%02d"%i for i in range(1,16)}
def T(uid,n,type,title,desc,obj,instr,mins,refs,crit,out,comps,requires=None,prereq=None):
    t={"id":f"task.{uid}.t{n:02d}","type":type,"title":title,"description":desc,"pedagogicalObjective":obj,
       "instructionsMarkdown":instr,"estimatedMinutes":mins,"prerequisites":prereq or [],"referenceIds":refs,
       "completionCriteria":crit,"expectedOutcome":out}
    if requires: t["completionRequires"]=requires
    t["competencyIds"]=[C[c] for c in comps]; t["sequence"]=n; t["reviewStatus"]=ST
    return t
def pre(uid,n,why): return [{"id":f"task.{uid}.t{n:02d}","strength":"RECOMMENDED","rationale":why}]
def U(mod,u,title,level,objectives,theory,concepts,examples,reflection,links,prompts,tasks):
    uid=f"{mod}.u{u:02d}"
    for i,t in enumerate(tasks,1): t["sequence"]=i
    return {"id":"unit."+uid,"title":title,"level":level,"estimatedMinutes":sum(t["estimatedMinutes"] for t in tasks),
      "learningObjectives":objectives,"theoryMarkdown":theory.strip(),
      "concepts":[{"id":"concept."+mod.split(".")[0]+"."+k,"term":t,"definitionMarkdown":d} for k,t,d in concepts],
      "examplesMarkdown":examples.strip(),"reflectionQuestions":reflection,
      "referenceLinks":[{"referenceId":r,"role":role,"readingClass":cls} for r,role,cls in links],
      "reviewPrompts":[{"id":f"rp.{uid}.{i:02d}","promptMarkdown":q,"answerHintMarkdown":a} for i,(q,a) in enumerate(prompts,1)],
      "assessmentIds":["asmt."+uid],"sequence":u,"reviewStatus":ST,"tasks":tasks}
def M(code,n,title,desc,units):
    return {"fileType":"module","module":{"id":f"mod.{code}.m{n:02d}","title":title,"description":desc,"sequence":n,"reviewStatus":ST,"units":units}}
PASS={"objectiveMinPercent":70,"rubricMinLevelPerCriterion":2,"rubricMinAverage":2.5}
def SC(uid,n,prompt,opts,key,expl,comps,dims=("KNOWLEDGE",)):
    return {"id":f"q.{uid}.{n:03d}","type":"SINGLE_CHOICE","promptMarkdown":prompt,"options":[{"id":k,"text":v} for k,v in zip("abcde",opts)],
            "answerKey":[key],"explanationMarkdown":expl,"dimensions":list(dims),"competencyIds":[C[c] for c in comps],"neutralityChecked":NC,"sequence":n,"reviewStatus":ST}
def MC(uid,n,prompt,opts,keys,expl,comps,dims=("KNOWLEDGE",)):
    q=SC(uid,n,prompt,opts,keys[0],expl,comps,dims); q["type"]="MULTIPLE_CHOICE"; q["answerKey"]=list(keys); return q
def TF(uid,n,prompt,val,expl,comps,dims=("KNOWLEDGE",)):
    return {"id":f"q.{uid}.{n:03d}","type":"TRUE_FALSE","promptMarkdown":prompt,"answerKey":val,"explanationMarkdown":expl,"dimensions":list(dims),"competencyIds":[C[c] for c in comps],"neutralityChecked":NC,"sequence":n,"reviewStatus":ST}
def DQ(uid,n,type,prompt,points,rubric,expl,comps,dims,excerpt=None):
    q={"id":f"q.{uid}.{n:03d}","type":type,"promptMarkdown":prompt}
    if excerpt: q["sourceExcerpt"]=excerpt
    q.update({"expectedPoints":points,"rubricId":rubric,"explanationMarkdown":expl,"dimensions":list(dims),"competencyIds":[C[c] for c in comps],"neutralityChecked":NC,"sequence":n,"reviewStatus":ST})
    return q
def A(uid,title,questions,kind="MIXED",rubric=None,instr=None,scope=("UNIT",None)):
    a={"id":"asmt."+uid,"scope":{"type":scope[0],"id":scope[1] or "unit."+uid},"title":title,"kind":kind,
       "instructionsMarkdown":instr or "Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, junto com a rubrica, para a sua autoavaliação.",
       "passRule":PASS}
    if rubric: a["rubricId"]=rubric
    a["reviewStatus"]=ST; a["questions"]=questions; return a
def RS(*t): return {"notebookEntryTypes":list(t)}
def FI(uid,n,prompt,opts,key,expl,comps,dims=("CRITICAL_ANALYSIS",)):
    q=SC(uid,n,prompt,opts,key,expl,comps,dims); q["type"]="FALLACY_IDENTIFICATION"; return q
def LOTE_EM_REVISAO():
    import helpers; helpers.ST="IN_REVIEW"; helpers.NC=False
OBJ="Questões objetivas, corrigidas pelo gabarito. Depois do envio, cada questão mostra a explicação e o trecho a revisar."
