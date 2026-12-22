import sys
code=sys.argv[1]; U=code.upper(); date="2026-12-22"
def patch(fn,a,b,c=1):
    s=open(fn).read(); assert s.count(a)==c,(fn,a,s.count(a)); open(fn,'w').write(s.replace(a,b))
for f in (f'disc_{code}.py',f'{code}_common.py'):
    patch(f,'import helpers; helpers.LOTE_EM_REVISAO()',f'import helpers  # {U} aprovada pela banca (R1 e R2, {date})')
patch('common.py','    else: who+="; conferência pelo revisor independente pendente"',f'    elif LOTE=="{U}": who+="; pareceres {U} R1 e R2/conferência do philosophy-reviewer ({date}), só com os arquivos do lote, sem edição nem catálogo: conferência em fonte autorizada pendente antes de VERIFIED"\n    else: who+="; conferência pelo revisor independente pendente"')
patch('base.py',f'({U} em revisão)',f'(até {U}, todas aprovadas pela banca)')
s=open('base.py').read(); import re
s,n=re.subn(rf'({U} [^.]*?\(lote \d+\)) em revisão\.',r'\1 aprovada pela banca.',s); assert n==1
open('base.py','w').write(s)
