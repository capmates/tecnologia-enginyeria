"""Comprova que la web publicada respon (codi HTTP de cada pàgina dels 8 dissenys, redireccions i presentacions).
Ús: python3 _eines/comprova_publicada.py"""
import json, os, sys, urllib.error, urllib.request

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from comu import ARREL, DISSENYS, PAGINES  # noqa: E402

B = 'https://capmates.github.io/tecnologia-enginyeria/'
urls = ['', '?disseny=e', '?disseny=f2', '1r-bat.html', '2n-bat.html', 'guia.html', 'presentacions/index.html',
        'comu/selector.css', 'comu/selector.js', 'fonts/fonts.css']
with open(os.path.join(ARREL, 'presentacions', 'presentacions.json'), encoding='utf-8') as f:
    urls += ['presentacions/' + p['fitxer'] for p in json.load(f)]
for d in DISSENYS:
    urls += [d[0] + '/'] + [d[0] + '/' + p for p, _ in PAGINES] + [d[0] + '/estil.css']
dolents = 0
for u in urls:
    try:
        codi = urllib.request.urlopen(urllib.request.Request(B + u, headers={'Cache-Control': 'no-cache'}), timeout=20).status
    except urllib.error.HTTPError as e:
        codi = e.code
    dolents += codi != 200
    print(codi, '/' + u)
print('Tot 200' if not dolents else '%d URL no donen 200' % dolents)
sys.exit(1 if dolents else 0)
