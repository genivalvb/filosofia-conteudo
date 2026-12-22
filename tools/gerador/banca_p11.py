# Ajustes da banca sobre o passe de distratores (P-11). (questão, trecho que identifica a alternativa, texto novo)
import json,glob
O=r'''
f08.m03.u04.001|justificação dispense|a crença falsa conte como conhecimento se o processo for confiável
f08.m05.u01.004|a descrição da experiência pode dispensar|em que região do cérebro se localiza cada um dos atos de percepção descritos
f08.m05.u01.004|só justifica depois|em que ano o autor redigiu cada um dos capítulos que dedicou à percepção
f09.m02.u01.005|as cores são propriedades|se as duas maçãs são, na verdade, um só e mesmo objeto
f07.m01.u02.004|Que Aquiles desista|Que Aquiles troque as premissas A e B por outras que a Tartaruga julgue evidentes por si mesmas
f07.m01.u03.003|biólogos|Ela supera a linguagem comum em qualquer finalidade, como o microscópio supera o olho nu
f07.m03.u03.002|com a mesma ordem|Todo M é P; todo S é M; todo S é P
f07.m03.u03.002|com um termo trocado|Todo M é P; todo S é M; nenhum S é P
f07.m03.u03.004|Begriffsschrift|No American Journal of Mathematics, revista ligada à Johns Hopkins
f07.m06.u03.004|esses objetos não existem|Porque tais propriedades não existem em lugar algum
f07.m06.u03.004|razões sobre eles|Porque as razões que as envolvem são sempre falsas
f07.m06.u04.004|não raciocinavam|Os moístas já operavam com as figuras e os modos do silogismo, mudando apenas a língua
f08.final.011|pode ser demonstrável|se p pode ser demonstrado por alguém
f08.final.015|só se pode obter pelo testemunho|um testemunho de quem mediu pessoalmente o comprimento da barra
f08.m01.u01.001|mesmo quando acerta|é sempre falsa, ainda que pareça certa a quem a tem
f09.m04.u01.003|pensamento é o sangue|afirma sem ambiguidade que o intelecto tem órgão corporal
f10.m01.u03.001|ideia de utilidade que Aristóteles|depende de uma ideia de dever que Aristóteles já teria formulado em detalhe
f10.m02.u03.003|imperativo categórico não existe|a fórmula da lei universal a proíbe, e por isso se deve dizer a verdade ao assassino
f10.m05.u04.004|capítulo citado|se não há um eu, então o meu sofrimento passa a contar mais do que o sofrimento alheio
f10.m06.u01.004|abandonar a ética|demonstrar que a distância anula todo dever de ajuda, por mais grave que seja o mal
f11.m04.u04.003|problema de matemática|trata apenas da propriedade privada
f11.m06.u01.003|o livro de fato existe|autoria ou data do capítulo
f11.m06.u01.003|é uma poesia|causas econômicas ou climáticas
f11.m06.u03.001|volte a colonizar|exagera a agência dos africanos
f03.m02.u03.003|pensá-la|Não pode existir, ainda que se possa pensá-lo
f05.final.017|garantir sozinha|garantir sozinho a emancipação de todos
f03.m04.u04.001|todos que o leem|Evidente para todos os homens
f05.m04.u03.001|que ela nomeia|o objeto que se nomeia
f02.m06.u01.005|fora do pensamento|Nega que os indivíduos existam fora do pensamento humano
f05.m01.u02.005|pontos de interpretação|coincidem em todos os pontos que importam
f05.m04.u01.005|linguagem comum do dia|o uso de nomes próprios na linguagem comum do dia a dia
f03.m03.u03.004|Deus, todos|Vêm todos diretamente de Deus
f02.final.005|todos os três|Com a definição de Laques aceita por todos os presentes
f04.m05.u04.001|Descartes|o nome do vice-rei que então governava a Nova Espanha
f04.m05.u07.004|geometria disfarçado|como o critério permite dispensar de vez todo costume e toda circunstância
f04.m05.u07.004|alguma vida diária|em que data exata o critério foi formulado pelo autor do texto
f02.m01.u01.003|numa língua|Porque Aristóteles copia palavra por palavra um livro de Tales já adulterado, sem interpretar nada do que ali lê
f02.m05.u03.002|Mantineia|Está comprovada por vários documentos da própria época
f02.m05.u03.002|cartas|Foi descartada por todos os estudiosos, sem exceção alguma
f05.final.005|gramática|do consumo e do lazer
f05.final.005|geometria|da língua e da memória
f03.m02.u06.002|um a um|Somente a matemática admite definições, porque só os seus objetos são construídos por inteiro pela mente de quem os define
'''
def apply(root):
    files=glob.glob(root+'/assessments/*/*.json'); D={f:json.load(open(f)) for f in files}
    Q={q['id']:q for d in D.values() for a in d['assessments'] for q in a['questions']}
    bad=[]
    for l in O.strip().split('\n'):
        i,k,t=l.split('|'); q=Q['q.'+i]
        m=[o for o in q['options'] if k in o.get('text',o.get('label','')) and o['id'] not in q['answerKey']]
        if len(m)!=1:
            if any(t==o.get('text',o.get('label')) for o in q['options']): continue
            bad.append((i,k,[o.get('text',o.get('label')) for o in q['options']])); continue
        m[0]['text' if 'text' in m[0] else 'label']=t
    q=Q['q.f03.m01.u04.002']; q['promptMarkdown']="Para a Filosofia, o conhecido é compreendido segundo a capacidade de quem conhece, e não segundo a sua própria natureza."
    Q['q.f02.m05.u05.003']['explanationMarkdown']="Sócrates nega que educar seja pôr vista em olhos cegos: educar é voltar a alma inteira."
    for f,d in D.items():
        with open(f,'w') as h: json.dump(d,h,ensure_ascii=False,indent=2); h.write('\n')
    assert not bad,bad
if __name__=='__main__': apply('/home/user/filosofia-conteudo/fontes')
