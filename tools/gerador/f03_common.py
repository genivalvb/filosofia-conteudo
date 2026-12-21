from helpers import *
INT="Responda primeiro às questões objetivas. Na questão discursiva, escreva sem consultar os pontos esperados; eles aparecem depois do envio, com a rubrica, para a sua autoavaliação."
def READ(uid,title,refs,mins,what,comps=("c03","c10"),note="No caderno, faça um resumo de leitura com a tese e os passos do argumento."):
    return T(uid,1,"READING",title,"Leitura da fonte indicada.","Conhecer o texto na fonte.",
      f"- {what}\n- {note}",mins,refs,"Resumo de leitura registrado.","Conhecimento do texto.",list(comps),RS("READING_SUMMARY"))
def AV(uid,n,mins,prev,comps,why="A avaliação pressupõe a atividade anterior."):
    return T(uid,n,"ASSESSMENT","Fazer a avaliação da unidade","Avaliação da unidade.","Verificar a compreensão.","- Faça a avaliação depois das atividades.",mins,[],"Avaliação da unidade enviada.","Evidência de compreensão.",comps,{"assessmentId":"asmt."+uid},pre(uid,prev,why))
P1="Pressupõe a leitura."
