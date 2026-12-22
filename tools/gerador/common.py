import json, os
ROOT='/home/user/filosofia-conteudo/fontes'
def dump(rel, obj):
    p=os.path.join(ROOT,rel); os.makedirs(os.path.dirname(p),exist_ok=True)
    with open(p,'w',encoding='utf-8') as f: json.dump(obj,f,ensure_ascii=False,indent=2); f.write('\n')
ST='APPROVED'  # parecer F01 R2 + conferência dos ajustes (philosophy-reviewer, 2026-12-21)
R1_OK={"ref.platao.apologia.integral","ref.platao.apologia.38a","ref.platao.teeteto.155d","ref.platao.eutifron.integral","ref.platao.eutifron.10a","ref.aristoteles.metafisica.a2","ref.diogenes.vidas.prologo","ref.seneca.cartas.2-84","ref.descartes.meditacoes.m1","ref.russell.problemas.cap1","ref.russell.problemas.cap15","ref.midgley.encanamento.integral","ref.confucio.analectos.sel","ref.zhuangzi.cap2-17","ref.upanisad.chandogya.6","ref.nyaya.sutra.1-1","ref.hadot.filosofia-antiga.integral","ref.vannorden.retomar.integral"}
R1_FIX={"ref.kant.esclarecimento.integral","ref.hountondji.filosofia-africana.cap1"}
LOTE="F01"
def ver(source,rid=None):
    who=f"autor do lote {LOTE} (philosophy-curriculum-designer)"
    if rid in R1_OK: who+="; localizador e dados conferidos pelo philosophy-reviewer no parecer F01 R1 (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: promovível a VERIFIED após conferência em fonte autorizada"
    elif rid in R1_FIX: who+="; dados corrigidos após o parecer F01 R1 (2026-12-21) com as fontes indicadas; nova conferência pelo revisor pendente"
    elif LOTE=="F01": who+="; parecer F01 R1 (2026-12-21): ainda não promovível; conferência pelo revisor pendente"
    elif LOTE=="F07" and rid in ("ref.mozi.canones.sel","ref.gangesa.joia.vyapti"): who+="; pareceres F07 R1/R2 do philosophy-reviewer (2026-12-21): não promovível; numeração ou seções e tradução de referência a conferir em edição antes do pacote stable"
    elif LOTE=="F07": who+="; localizador conferido pelo philosophy-reviewer nos pareceres F07 R1/R2 (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: promovível a VERIFIED após conferência em fonte autorizada"
    elif LOTE=="F02": who+="; localizador conferido pelo philosophy-reviewer nos pareceres F02 R1/R2 e na conferência (2026-12-21), só com os arquivos do lote, sem edição; secundárias novas conferidas em catálogos pela web pelo autor do lote: promovível a VERIFIED após conferência em fonte autorizada"
    elif LOTE=="F03": who+="; pareceres F03 R1/R2 e conferência do philosophy-reviewer (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F04": who+="; pareceres F04 R1/R2 e conferência do philosophy-reviewer (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F08": who+="; pareceres F08 R1 e R2/conferência do philosophy-reviewer (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F10": who+="; pareceres F10 R1 e R2/conferência do philosophy-reviewer (2026-12-21), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F14": who+="; pareceres F14 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F09": who+="; pareceres F09 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F11": who+="; pareceres F11 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F05": who+="; pareceres F05 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F06": who+="; pareceres F06 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F13": who+="; pareceres F13 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F12": who+="; pareceres F12 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    elif LOTE=="F15": who+="; pareceres F15 R1 e R2/conferência do philosophy-reviewer (2026-12-22), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"
    else: who+="; conferência pelo revisor independente pendente"
    return {"status":"PARTIAL","method":"outro","source":source,"checkedAt":"2026-12-21","checkedBy":who}
