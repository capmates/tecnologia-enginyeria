"""Comprova tots els dissenys amb dept-captura (escriptori i mòbil): errors de JavaScript i captura PNG.
Les captures van a captures/ (fora del git).
Ús: python3 _eines/comprova.py [basic a ...] [--nomes index]"""
import os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from comu import ARREL, DISSENYS  # noqa: E402

CAPT = os.path.join(ARREL, 'captures')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
nomes = None
if '--nomes' in sys.argv:
    nomes = sys.argv[sys.argv.index('--nomes') + 1]
    args = [a for a in args if a != nomes]
claus = args or [d[0] for d in DISSENYS]
PAG = {'index': 'portada', 'presentacions': 'presentacions', '2n-bat': 'curs-2n', '1r-bat': 'curs-1r', 'guia': 'guia'}
os.makedirs(CAPT, exist_ok=True)
errors = 0
for l in claus:
    for pag, nom in PAG.items():
        if nomes and pag != nomes:
            continue
        for mobil in (False, True):
            out = os.path.join(CAPT, '%s-%s-%s.png' % (l, nom, 'mobil' if mobil else 'escriptori'))
            cmd = ['dept-captura', os.path.join(ARREL, l, pag + '.html'), '--sortida', out] + (['--mobil'] if mobil else [])
            r = subprocess.run(cmd, capture_output=True, text=True)
            ok = r.returncode == 0 and 'Cap error de JavaScript' in r.stdout
            errors += 0 if ok else 1
            print('OK ' if ok else 'ERR', os.path.relpath(out, ARREL), '' if ok else (r.stdout + r.stderr).strip().replace('\n', ' | '))
print('Cap error' if not errors else '%d pàgines amb errors' % errors)
sys.exit(1 if errors else 0)
