# Consulta o Wikimedia Commons com espera entre pedidos. Uso: python3 -I commons.py "File:Nome.jpg" ...
# ou: python3 -I commons.py --busca "termos". Imprime URL, tamanho e licença.
import json, sys, time, urllib.parse, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (educational license check)'}

def api(**p):
    p.update(action='query', format='json')
    url = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(p)
    for n in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())
        except Exception as e:
            print(' espera:', e, flush=True); time.sleep(45 * (n + 1))
    sys.exit('limite do Wikimedia')

if sys.argv[1] == '--busca':
    for q in sys.argv[2:]:
        print(q, [x['title'] for x in api(list='search', srsearch=q, srnamespace=6, srlimit=8)['query']['search']]); time.sleep(12)
else:
    r = api(titles='|'.join(sys.argv[1:]), prop='imageinfo', iiprop='url|size|extmetadata')
    for p in r['query']['pages'].values():
        if 'imageinfo' not in p: print('SEM', p['title']); continue
        i = p['imageinfo'][0]; m = i['extmetadata']
        print(p['title'], i['width'], i['height'], i['size'], i['url'].split('?')[0])
        print('   ', {k: str(m[k]['value'])[:160] for k in ('LicenseShortName', 'Artist', 'DateTimeOriginal', 'Restrictions') if k in m})
