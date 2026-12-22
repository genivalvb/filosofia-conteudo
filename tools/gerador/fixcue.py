# "qid|texto": substitui o primeiro distrator de uma questão já ajustada (cue_<code>.json).
import sys,json
code=sys.argv[2]; p=f'/home/user/gen/cue_{code}.json'; C=json.load(open(p))
for l in open(sys.argv[1]):
    if l.strip():
        k,t=l.rstrip('\n').split('|',1); C[k][next(iter(C[k]))]=t
json.dump(C,open(p,'w'),ensure_ascii=False,indent=1)
