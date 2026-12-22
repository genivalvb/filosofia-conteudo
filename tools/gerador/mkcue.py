# Lê "qid|letra|texto" (letra ignorada) e aplica, em ordem, aos dois primeiros distratores da questão.
import sys,json,glob,collections
T=collections.defaultdict(list)
for l in open(sys.argv[1]):
    if l.strip():
        k,_,t=l.rstrip('\n').split('|',2); T[k].append(t)
code=sys.argv[2]; C={}
for f in glob.glob(f'/home/user/filosofia-conteudo/fontes/assessments/{code.upper()}/*.json'):
    for a in json.load(open(f))['assessments']:
        for q in a['questions']:
            k=q['id'].split(f'q.{code}.')[-1]
            if k in T:
                ds=[o['id'] for o in q['options'] if o['id'] not in q['answerKey']]
                C[k]=dict(zip(ds,T[k]))
assert set(C)==set(T),set(T)-set(C)
json.dump(C,open(f'/home/user/gen/cue_{code}.json','w'),ensure_ascii=False,indent=1)
