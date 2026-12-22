import helpers  # F15 aprovada pela banca (R1 e R2, 2026-12-22)
from helpers import *
import json
INT="Responda primeiro às questões objetivas. Nas questões discursivas, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
_NB={"SUMMARY":"NOTE","LOGIC_EXERCISE":"ARGUMENT","COMPARISON":"COMPARISON","DEBATE":"DISAGREEMENT","REFLECTION":"REFLECTION","CONCEPT_STUDY":"NOTE","RESEARCH":"NOTE","ESSAY":"OWN_IDEA"}
def S(p,opts,e,c="c04",d="KNOWLEDGE"): return ("s",p,opts,e,c,d)
def V(p,val,e,c="c04",d="ARGUMENTATION"): return ("v",p,val,e,c,d)
def D(t,p,points,rubric,c,d=("INTELLECTUAL_PRODUCTION",)): return ("d",t,p,points,rubric,c,d)
def unit(mod,u,title,level,objectives,theory,concepts,example,reflection,req,comp,sec,prompts,read,task,questions,mins=(120,75),genre=""):
    uid=f"{mod}.u{u:02d}"
    tt,ttitle,tinstr,tcomps=task
    disc=any(q[0]=="d" for q in questions)
    refs=req
    tasks=[T(uid,1,"READING","Ler a fonte: "+title,"Leitura da fonte indicada.","Conhecer o texto na fonte.",
        f"- {read}\n- No caderno, faça um resumo de leitura com as teses, as razões oferecidas e uma dúvida.",mins[0],refs,"Resumo de leitura registrado.","Conhecimento do texto.",["c03","c01"],RS("READING_SUMMARY")),
      T(uid,2,tt,ttitle,"Trabalho sobre o problema da unidade.","Exercitar análise, comparação ou posição própria.",
        tinstr+("\n- Trabalhe em duas rodadas: escreva uma primeira versão com ao menos 1.500 palavras, deixe passar um dia, reescreva e anote o que mudou." if mins[1]==600 and ttitle!="Projeto e versão 1" else "")+("" if ttitle=="Projeto e versão 1" else "\n- Registre no caderno."),mins[1],req+[r for r in comp],"Ensaio salvo no recurso de Ensaios." if ttitle=="Projeto e versão 1" else "Registro no caderno.","Trabalho fundamentado no texto.",tcomps,({"essay":True} if ttitle=="Projeto e versão 1" else RS(_NB[tt])),pre(uid,1,"Pressupõe a leitura.")),
      T(uid,3,"INTERPRETATION","Reler um trecho e fazer a ficha analítica","Releitura atenta de um trecho curto da fonte.","Interpretar com fidelidade, separando texto e comentário.",
        "- Escolha um trecho de até uma página da leitura obrigatória.\n- Parafraseie-o passo a passo, identifique a tese, as razões e os termos cuja tradução pesa no sentido.\n- Termine com uma pergunta que o trecho deixa aberta."+("\n- "+genre if genre else "")+"\n- Registre no caderno como nota.",50,refs,"Ficha registrada com localizador.","Leitura analítica de um trecho.",["c03","c04"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura."))]
    if sec:
        tasks.append(T(uid,4,"RESEARCH","Confrontar sua leitura com um estudo","Leitura de fonte secundária sobre o tema.","Usar a literatura secundária sem substituir a fonte.",
          "- Localize, na fonte secundária indicada, o trecho sobre o autor ou o problema da unidade.\n- Registre um ponto em que ela confirma, um em que altera a sua leitura e um que você contestaria, indicando onde você consultou.\n- Registre no caderno como nota.",45,[sec],"Confronto registrado.","Uso crítico de fonte secundária.",["c01","c02"],RS("NOTE"),pre(uid,1,"Pressupõe a leitura.")))
    n=len(tasks)+1
    tasks.append(T(uid,n,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar a compreensão.",("- Faça a avaliação. Nas questões de escrita, responda ao que cada enunciado pede, aproveitando o que escreveu nas atividades." if tt=="ESSAY" else "- Faça a avaliação depois das atividades."),30 if tt=="ESSAY" or not disc else 60,[],"Avaliação da unidade enviada.","Evidência de compreensão.",["c03"],{"assessmentId":"asmt."+uid},pre(uid,2,"A avaliação pressupõe o trabalho anterior.")))
    links=[(r,"REQUIRED","INTERMEDIARIA") for r in req]+[(r,"COMPLEMENTARY","INTERMEDIARIA") for r in comp]+([(sec,"COMPLEMENTARY","AVANCADA")] if sec else [])
    unit_=U(mod,u,title,level,objectives,theory,concepts,example,reflection,links,prompts,tasks)
    qs=[]; rub=None
    for i,q in enumerate(questions,1):
        if q[0]=="s": qs.append(SC(uid,i,q[1],q[2],"a",q[3],[q[4]],(q[5],)))
        elif q[0]=="v": qs.append(TF(uid,i,q[1],q[2],q[3],[q[4]],(q[5],)))
        else:
            _,t,p,points,rubric,c,d=q; rub=rubric
            qs.append(DQ(uid,i,t,p,points,rubric,"Avalia-se a leitura e o raciocínio, não a adesão a uma posição.",c,d))
    kw=dict(rubric=rub,instr=INT) if rub else dict(kind="OBJECTIVE",instr=OBJ)
    return unit_, A(uid,"Avaliação — "+title,qs,**kw)
def module(n,title,desc,pairs):
    us=[p[0] for p in pairs]; asm=[p[1] for p in pairs]
    dump(f'disciplines/F15/modules/m{n:02d}.json',M("f15",n,title,desc,us))
    json.dump(asm,open(f'/home/user/gen/asm_f15_m{n:02d}.json','w'),ensure_ascii=False)
