# Piloto de imagens e parábolas na F01 (schemaVersion 2; ADR-046 e ADR-047 do repositório do app).
# Roda depois das fontes das disciplinas: cria as listas novas em todas as unidades, preenche a F01,
# agrupa as variantes de questões da F01, leva o manifest a 2.0.0 e gera changes/1.0.0-to-2.0.0.json.
import glob, json, os
from common import ROOT, dump

FROM, TO = '1.0.0', '2.0.0'
# Parecer e conferência da banca: reviews/FIGURAS_F01_philosophy-reviewer.md (2026-12-24).
STATUS, NEUTRAL = 'APPROVED', True
# Imagens de acervos: parecer em reviews/FIGURAS_F01_philosophy-reviewer.md.
ACERVO_STATUS = 'APPROVED'

def load(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return json.load(f)

changes = []
def change(entity, etype, ctype, note):
    changes.append({"entityId": entity, "entityType": etype, "changeType": ctype, "note": note})

# ---------- diagramas próprios (tools/diagramas/gerar.js)
def diagram(unit, name, size, section, heading, caption, alt, long):
    return unit, {"id": f"fig.f01.{unit.replace('.', '')}.{name}", "sequence": 1, "reviewStatus": STATUS,
        "kind": "DIAGRAM", "file": f"media/F01/{name}.webp", "width": size[0], "height": size[1],
        "placement": {"section": section, "afterHeading": heading}, "captionMarkdown": caption, "altText": alt,
        "longDescriptionMarkdown": long,
        "credit": {"creator": "Curso Filosofia — Jornada do Pensamento", "title": caption.rstrip('.').replace('*', ''), "date": "2026"},
        "license": {"code": "COURSE_ORIGINAL", "basis": "Diagrama desenhado para o curso (tools/diagramas/gerar.js)."}}

FIGURES = [
    diagram("m02.u02", "etapas-da-duvida", (900, 750), "THEORY", "Um exemplo: a dúvida metódica de Descartes",
        "As etapas da dúvida na *Primeira Meditação*.",
        "Três caixas em coluna, ligadas por setas para baixo: os sentidos enganam, o argumento do sonho e o Deus enganador ou gênio maligno.",
        "A dúvida avança em três etapas:\n\n1. Os sentidos às vezes enganam, por exemplo sobre coisas pequenas ou distantes.\n2. Argumento do sonho: não há sinais seguros que distingam vigília e sono.\n3. A hipótese de um Deus enganador e, por fim, a de um gênio maligno alcançam até verdades simples, como dois mais três são cinco."),
    diagram("m03.u02", "dilema-de-eutifron", (900, 910), "THEORY", "O dilema de Eutífron",
        "As duas direções da explicação em *Eutífron* 10a.",
        "Duas caixas, «X é piedoso» em cima e «X é amado pelos deuses» embaixo, ligadas por duas setas de sentidos opostos.",
        "A caixa de cima diz «X é piedoso»; a de baixo, «X é amado pelos deuses». Cada seta vai da razão ao que ela explica.\n\n- A seta que desce é a explicação (1): o piedoso é amado porque é piedoso.\n- A seta que sobe é a explicação (2): o piedoso é piedoso porque é amado.\n\nJuntas, as duas seriam circulares. Eutífron aceita (1); logo, ser amado pelos deuses não é o que torna algo piedoso."),
    diagram("m04.u01", "origens-segundo-diogenes", (900, 950), "THEORY", "Um debate que já era antigo",
        "Alguns dos povos a quem se atribuía a origem da filosofia, segundo o Prólogo de Diógenes Laércio. É um esquema, não um mapa.",
        "Esquema com cinco povos (persas, caldeus, indianos, celtas, egípcios), a discordância de Diógenes e, embaixo, três outros nomes citados.",
        "Segundo o Prólogo (§§ 1–2), alguns autores atribuíam a origem da filosofia a povos não gregos:\n\n- os magos, entre os persas;\n- os caldeus, da Babilônia ou da Assíria;\n- os gimnosofistas, da Índia;\n- os druidas, entre celtas e gauleses;\n- os egípcios.\n\nO Prólogo cita ainda Mocos, fenício, Zálmoxis, trácio, e Atlas, líbio.\n\nDiógenes discorda (§§ 3–4): para ele, foram os gregos que começaram a filosofia, e o próprio nome «filosofia» recusaria tradução."),
]

# ---------- imagens de museus e arquivos (registro de licença em reviews/licencas/)
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figuras_f01_acervos.json'), encoding='utf-8') as f:
    for x in json.load(f):
        FIGURES.append((x['unit'], {"id": f"fig.f01.{x['unit'].replace('.', '')}.{x['slug']}", "sequence": 1,
            "reviewStatus": ACERVO_STATUS, "kind": x['kind'], "file": f"media/F01/{x['file']}.webp",
            "width": x['size'][0], "height": x['size'][1], "placement": {"section": "THEORY", "afterHeading": x['heading']},
            "captionMarkdown": x['caption'], "altText": x['alt'], "contextNote": x['note'], "credit": x['credit'],
            "source": {"page": x['page'], "checkedAt": "2026-12-24", "originalSha256": x['orig']},
            "license": {"code": x['code'], "basis": x['basis'], "modifications": x['mods']}}))

# ---------- narrativas
def narrative(unit, slug, heading, kind, title, body, concepts, question, ref=None, note=None):
    n = {"id": f"narr.f01.{unit.replace('.', '')}.{slug}", "sequence": 1, "reviewStatus": STATUS,
         "placement": {"section": "THEORY", "afterHeading": heading}, "kind": kind, "title": title, "bodyMarkdown": body,
         "origin": "SOURCED" if ref else "ORIGINAL", "conceptIds": [f"concept.f01.{c}" for c in concepts],
         "questionMarkdown": question, "neutralityChecked": NEUTRAL}
    if ref: n["referenceId"] = ref
    if note: n["attributionNote"] = note
    return unit, n

NARRATIVES = [
    narrative("m01.u01", "tales-e-o-poco", "O espanto", "ANECDOTE", "Tales e o poço",
        "O Sócrates do *Teeteto* conta que, segundo se diz, Tales, andando com os olhos nos astros, caiu num poço. Uma serva da Trácia, espirituosa, zombou dele: queria saber tudo o que se passa no céu e não via o que estava diante dos próprios pés. Sócrates acrescenta que a mesma zombaria vale para todos os que passam a vida na filosofia: podem não saber o que o vizinho faz, mas perguntam o que é um ser humano.",
        ["espanto", "pergunta-conceitual"], "A serva tem alguma razão? O que se perde e o que se ganha ao olhar tão longe?",
        ref="ref.platao.teeteto.174a", note="Recontado de Platão, *Teeteto* 174a–b."),
    narrative("m01.u02", "o-moscardo", "O exame", "PARABLE", "O moscardo",
        "No tribunal, Sócrates compara a cidade a um cavalo grande e de boa raça, mas lento por causa do próprio tamanho, que precisa de um moscardo para despertar. Diz que o deus o pôs em Atenas para esse papel: pousar o dia inteiro sobre cada um, despertando, instando e censurando. E avisa os juízes: quem é acordado de um cochilo pode se irritar e matar o inseto com um tapa; depois disso, a cidade passaria o resto da vida dormindo, a menos que o deus lhe enviasse outro.",
        ["elenchos", "vida-examinada"], "Quando ser interrogado incomoda, isso é sinal de que a pergunta é boa? Pode não ser?",
        ref="ref.platao.apologia.30e", note="Recontado de Platão, *Apologia de Sócrates* 30e–31a."),
    narrative("m01.u03", "tales-e-os-lagares", "A objeção do «homem prático»", "ANECDOTE", "Tales e os lagares",
        "Zombavam de Tales por ser pobre, como prova de que a filosofia não serve para nada. Conta-se, relata Aristóteles, que, pelo estudo dos astros, ele previu ainda no inverno uma grande colheita de azeitonas. Juntou um pouco de dinheiro e pagou sinais para reservar todos os lagares de Mileto e de Quios, a preço baixo, pois ninguém disputava. Na época da colheita, todos os quiseram de uma vez, e ele os alugou como quis. Mostrou, assim, que aos filósofos é fácil enriquecer, se quiserem, mas que não é disso que se ocupam. Aristóteles observa que o expediente, atribuído a Tales por sua sabedoria, é na verdade um princípio geral dos negócios: o monopólio.",
        ["valor-da-incerteza"], "Essa história responde ao «homem prático» ou aceita o critério dele? Compare com Russell.",
        ref="ref.aristoteles.politica.1259a", note="Recontado de Aristóteles, *Política* I, 1259a."),
    narrative("m02.u01", "os-cegos-e-o-elefante", "Por que um mapa", "PARABLE", "Os cegos e o elefante",
        "Um rei mandou reunir pessoas cegas de nascença e apresentar-lhes um elefante, a cada uma por uma parte: a cabeça, a orelha, a presa, a tromba, o corpo, a pata, a cauda. Perguntadas sobre o que era um elefante, cada qual o comparou a uma coisa diferente, um pote, uma peneira, uma relha de arado, e todas passaram a brigar, certas de que só a sua resposta valia. No *Udāna*, o Buda conta a história para descrever andarilhos de outras escolas que disputavam sobre questões como se o mundo é eterno, cada um tomando um lado pelo todo.",
        ["metafisica", "epistemologia"], "Ao usar o mapa das áreas, o que se perderia se alguém tomasse uma área pelo todo?",
        ref="ref.udana.6.4", note="Recontado do *Udāna* 6.4. A cegueira é a imagem do texto antigo para um conhecimento parcial, não um juízo sobre pessoas cegas; no original, a parábola serve a uma polêmica contra outras escolas."),
    narrative("m02.u02", "a-mensagem-de-voz", "Um exemplo: a dúvida metódica de Descartes", "THOUGHT_EXPERIMENT", "A mensagem de voz",
        "Chega ao seu telefone uma mensagem com a voz de um parente. Ele diz que está em apuros e pede dinheiro com urgência, de um número desconhecido. A voz é a dele, o jeito de falar também. Você sabe, porém, que hoje uma voz pode ser imitada. Antes de fazer qualquer coisa, pergunta a si mesmo: que parte do que ouvi ainda serve de prova? O que eu poderia verificar por outro caminho? E o que continua certo mesmo que tudo seja falso, por exemplo que estou ouvindo uma voz e me preocupando?",
        ["duvida-metodica", "experimento-mental"], "Em que essa dúvida se parece com a de Descartes e em que difere?"),
    narrative("m02.u03", "o-moleiro-o-filho-e-o-burro", "A pergunta de 1784", "PARABLE", "O moleiro, o filho e o burro",
        "Um moleiro e seu filho levam o burro para vender na feira. Para que chegue descansado, carregam-no suspenso, e riem deles. Põem o animal no chão e o filho monta: acham que o velho é que devia montar. O pai monta: censuram-no por deixar o menino a pé. Montam os dois: têm dó do burro. Descem ambos: zombam de quem gasta sapato para poupar o animal. Por fim o moleiro conclui que, digam o que disserem, fará o que lhe der na cabeça. E, diz o narrador, fez bem.",
        ["menoridade", "esclarecimento"], "Seguir todas as opiniões ou não ouvir nenhuma: alguma das duas é pensar por si mesmo, no sentido de Kant?",
        ref="ref.lafontaine.fabulas.3-1", note="Recontado de La Fontaine, *Fábulas* III, 1."),
    narrative("m03.u02", "a-versao-fraca", "Reconstruir antes de avaliar", "CASE", "A versão fraca",
        "Numa reunião de bairro, Rui propõe que a rua da escola seja fechada aos carros nos quinze minutos de entrada e saída das aulas. Lia responde: «Então o Rui quer proibir carro no bairro. Como vão trabalhar os que moram aqui?» Várias pessoas concordam com ela. Carla pede a palavra e repete a proposta com as palavras de Rui, pergunta se é isso mesmo e só depois aponta o que considera o seu ponto mais fraco: os pais que vêm de longe não teriam onde parar.",
        ["principio-caridade", "espantalho"], "O que mudou entre a resposta de Lia e a de Carla? Qual das duas pode convencer Rui?"),
    narrative("m04.u02", "a-ra-do-poco", "Zhuangzi: perspectivas e a alegria dos peixes", "PARABLE", "A rã do poço",
        "Uma rã de um poço velho gabava-se à tartaruga do mar do Leste: saltava na borda, descansava num tijolo quebrado, afundava os pés na lama, e nenhum bicho dali se comparava a ela. Convidou a tartaruga a entrar. A tartaruga mal pôs a pata esquerda, e a direita já ficou presa. Recuou e falou do mar: mil *li* não dão a sua largura; nem nove anos de enchente em dez o aumentam, nem sete de seca em oito o diminuem. Ouvindo isso, a rã ficou sem saber o que dizer.",
        ["shi-fei"], "A tartaruga também fala de um lugar. O que a faria descobrir os limites do seu mar?",
        ref="ref.zhuangzi.cap17.ra", note="Recontado do *Zhuangzi*, cap. 17 (fora dos capítulos internos)."),
    narrative("m04.u03", "o-homem-de-gandhara", "Chāndogya Upaniṣad 6: aquilo que, conhecido, faz conhecer tudo", "PARABLE", "O homem de Gandhāra",
        "Uddālaka pede ao filho que imagine um homem levado de Gandhāra com os olhos vendados e abandonado num lugar ermo. Sem ver, ele grita para todos os lados. Alguém lhe tira a venda e diz: «Gandhāra fica naquela direção; vá por ali.» Instruído e perspicaz, perguntando de aldeia em aldeia, o homem chega à sua terra. Assim também, diz o pai, quem tem um mestre alcança o conhecimento. E o trecho termina com o refrão do diálogo, «tat tvam asi», «tu és aquilo».",
        ["tat-tvam-asi"], "O que o guia faz pelo viajante e o que o viajante precisa fazer sozinho?",
        ref="ref.upanisad.chandogya.6", note="Recontado da *Chāndogya Upaniṣad* 6.14."),
]

# ---------- variantes que cobram o mesmo ponto: uma só por prova (números das questões de cada unidade)
GROUPS = {
    "m01.u01": {"etimologia": [1, 10], "resposta-pela-lei": [12, 14], "espanto-como-tese": [8, 13]},
    "m01.u02": {"apologia-como-fonte": [4, 8], "vantagem-de-socrates": [2, 7, 9]},
    "m01.u03": {"encanamento": [2, 9, 11]},
    "m02.u01": {"mapa-como-convencao": [3, 7, 9]},
    "m02.u02": {"genio-maligno": [2, 13], "fundamentos": [5, 11]},
    "m02.u03": {"obediencia-e-critica": [7, 11]},
    "m03.u01": {"paginacao-stephanus": [1, 11], "entender-antes": [7, 10]},
    "m03.u02": {"pergunta-10a": [2, 10], "caridade": [3, 14]},
    "m03.u03": {"tipos-de-anotacao": [1, 8], "fonte-incerta": [4, 11]},
    "m04.u01": {"criterio-dos-temas": [8, 12]},
    "m04.u02": {"aprender-e-pensar": [1, 8], "comparar-com-cautela": [7, 10], "leituras-dos-peixes": [4, 11]},
    "m04.u03": {"pramanas": [1, 8], "sal-na-agua": [6, 9], "tat-tvam-asi": [3, 11]},
    "m04.u04": {"sabio-filosofo": [3, 10], "conducao-da-entrevista": [7, 11]},
}

# ---------- referências das narrativas
NEW_BOOKS = [
    {"id": "book.tripitaka.udana", "authors": ["Anônimo (cânone budista em páli)"], "titlePt": "Udāna", "titleOriginal": "Udāna",
     "originalLanguage": "páli", "originalDate": "tradição oral antiga, fixada por escrito séculos depois (datação debatida)", "workType": "OBRA",
     "sourceType": "PRIMARY", "tradition": "Budismo antigo", "region": "IND", "period": "Índia antiga"},
    {"id": "book.lafontaine.fabulas", "authors": ["Jean de La Fontaine"], "titlePt": "Fábulas", "titleOriginal": "Fables",
     "originalLanguage": "francês", "originalDate": "1668 (livros I a VI)", "workType": "OBRA",
     "sourceType": "PRIMARY", "tradition": "Literatura moralista francesa", "region": "EUR", "period": "Modernidade"},
]

def source(sid, book, locator, title, url):
    return {"id": sid, "bookId": book, "locator": locator, "sourceType": "PRIMARY", "verification": {
        "status": "VERIFIED", "method": "outro", "checkedAt": "2026-12-24",
        "source": f"Texto aberto ({title}): {url}. Confere obra, autor e localizador; não confere edição brasileira.",
        "checkedBy": "autor do lote (extração do trecho) e philosophy-reviewer (confirmação), ver reviews/FIGURAS_F01_philosophy-reviewer.md"}}

PERSEUS = "https://raw.githubusercontent.com/PerseusDL/canonical-greekLit/master/data"
NEW_REFS = [
    source("ref.platao.teeteto.174a", "book.platao.teeteto", "174a–b (paginação Stephanus)", "tradução inglesa, Theaetetus",
           f"{PERSEUS}/tlg0059/tlg006/tlg0059.tlg006.perseus-eng2.xml"),
    source("ref.platao.apologia.30e", "book.platao.apologia", "30e–31a (paginação Stephanus)", "tradução inglesa, Apology",
           f"{PERSEUS}/tlg0059/tlg002/tlg0059.tlg002.perseus-eng2.xml"),
    source("ref.aristoteles.politica.1259a", "book.aristoteles.politica", "Livro I, 1259a (paginação Bekker)", "tradução inglesa, Politics",
           f"{PERSEUS}/tlg0086/tlg035/tlg0086.tlg035.perseus-eng1.xml"),
    source("ref.udana.6.4", "book.tripitaka.udana", "6.4", "tradução inglesa de Sujato, SuttaCentral",
           "https://raw.githubusercontent.com/suttacentral/bilara-data/published/translation/en/sujato/sutta/kn/ud/vagga6/ud6.4_translation-en-sujato.json"),
    source("ref.lafontaine.fabulas.3-1", "book.lafontaine.fabulas", "Livro III, fábula 1", "original francês, Projeto Gutenberg",
           "https://www.gutenberg.org/cache/epub/56327/pg56327.txt"),
    source("ref.zhuangzi.cap17.ra", "book.zhuangzi", "cap. 17, «Qiushui», a rã do poço e a tartaruga do mar do Leste",
           "tradução inglesa de Herbert Giles, Projeto Gutenberg", "https://www.gutenberg.org/cache/epub/59709/pg59709.txt"),
]

# ---------- aplicação
bib = load('bibliography/f01.json')
for key, new, etype in (('books', NEW_BOOKS, 'BOOK'), ('references', NEW_REFS, 'REFERENCE')):
    ids = {x['id'] for x in new}
    bib[key] = [x for x in bib[key] if x['id'] not in ids] + new
    for x in new:
        change(x['id'], etype, 'ADDED', 'Fonte das narrativas do piloto da F01.')
dump('bibliography/f01.json', bib)

for path in sorted(glob.glob(f'{ROOT}/disciplines/*/modules/*.json')):
    rel = os.path.relpath(path, ROOT)
    d = load(rel)
    for u in d['module']['units']:
        key = u['id'].split('unit.f01.')[-1] if u['id'].startswith('unit.f01.') else None
        u['figures'] = [f for k, f in FIGURES if k == key]
        u['narratives'] = [n for k, n in NARRATIVES if k == key]
        u['externalLinks'] = []
    dump(rel, d)
for _, f in FIGURES:
    change(f['id'], 'FIGURE', 'ADDED', 'Figura do piloto da F01.')
for _, n in NARRATIVES:
    change(n['id'], 'NARRATIVE', 'ADDED', 'Narrativa do piloto da F01.')

pending = {f"q.f01.{u}.{i:03d}": f"vg.f01.{u.replace('.', '')}.{g}" for u, gs in GROUPS.items() for g, nums in gs.items() for i in nums}
for path in sorted(glob.glob(f'{ROOT}/assessments/F01/m*.json')):
    rel = os.path.relpath(path, ROOT)
    d = load(rel)
    for a in d['assessments']:
        for q in a['questions']:
            group = pending.pop(q['id'], None)
            if group:
                q['variantGroup'] = group
                change(q['id'], 'QUESTION', 'MODIFIED_EDITORIAL', 'Entrou num grupo de variantes; enunciado e gabarito iguais.')
            if q['id'] == 'q.f01.m03.u02.010' and 'KNOWLEDGE' not in q['dimensions']:
                q['dimensions'] = ['KNOWLEDGE'] + q['dimensions']
    dump(rel, d)
assert not pending, sorted(pending)

m = load('manifest.json')
m.update(schemaVersion=2, packageVersion=TO, previousPackageVersion=FROM, previousCurriculumVersion=m['curriculumVersion'],
         createdAt='2026-12-24T16:00:00Z', minAppVersionCode=2, maintainer='Piloto de imagens e parábolas — repositório de conteúdo',
         releaseNotes='Currículo 1.0 sem mudança de atividades. Piloto na Introdução à Filosofia: diagramas e narrativas em algumas unidades, e uma só questão de cada grupo de variantes por prova.')
dump('manifest.json', m)
dump(f'changes/{FROM}-to-{TO}.json', {"fileType": "changes", "fromPackageVersion": FROM, "toPackageVersion": TO,
    "fromCurriculumVersion": m['curriculumVersion'], "toCurriculumVersion": m['curriculumVersion'],
    "summary": "Piloto de imagens, narrativas e grupos de variantes na F01; nenhuma atividade muda.", "changes": changes})
print(f'F01: {len(FIGURES)} figuras, {len(NARRATIVES)} narrativas, {len(changes)} mudanças declaradas')
