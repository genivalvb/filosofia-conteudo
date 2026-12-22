import json,glob,sys
U=sys.argv[1]; n=0
for f in sorted(glob.glob(f'/home/user/filosofia-conteudo/fontes/assessments/{U}/*.json')):
    for a in json.load(open(f))['assessments']:
        for q in a['questions']:
            if q['type']!='SINGLE_CHOICE': continue
            o={x['id']:x['text'] for x in q['options']}; k=q['answerKey'][0]
            if len(o[k])>max(len(v) for i,v in o.items() if i!=k):
                n+=1
                # só a chave e dois distratores a reescrever
                ds=[i for i in o if i!=k]
                print(q['id'].split('.',2)[2],len(o[k]),o[k],'||',' / '.join(f'{i}:{o[i]}' for i in ds[:2]))
print(n)
