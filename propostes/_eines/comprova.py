"""Comprova les propostes amb dept-captura (escriptori i mòbil) i desa les captures a propostes/captures/.
Ús: python3 propostes/_eines/comprova.py [a b ...] [--nomes index]"""
import os, subprocess, sys

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPT = os.path.join(ARREL, 'captures')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
nomes = None
if '--nomes' in sys.argv:
    nomes = sys.argv[sys.argv.index('--nomes') + 1]
    args = [a for a in args if a != nomes]
lletres = args or list('abcdef')
PAG = {'index': 'portada', 'presentacions': 'presentacions', '2n-bat': 'curs-2n', '1r-bat': 'curs-1r'}
os.makedirs(CAPT, exist_ok=True)
for l in lletres:
    for pag, nom in PAG.items():
        if nomes and pag != nomes:
            continue
        for mobil in (False, True):
            out = os.path.join(CAPT, '%s-%s-%s.png' % (l, nom, 'mobil' if mobil else 'escriptori'))
            cmd = ['dept-captura', os.path.join(ARREL, l, pag + '.html'), '--sortida', out] + (['--mobil'] if mobil else [])
            r = subprocess.run(cmd, capture_output=True, text=True)
            estat = 'OK ' if r.returncode == 0 else 'ERR'
            print(estat, os.path.relpath(out, ARREL), '' if r.returncode == 0 else r.stdout.strip().replace('\n', ' | '))
