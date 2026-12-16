"""Genera les pàgines HTML de les propostes de disseny (propostes/a … f).
Ús: python3 propostes/_eines/genera.py [a b c ...]"""
import importlib, os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
ARREL = os.path.dirname(AQUI)

lletres = sys.argv[1:] or list('abcdef')
for l in lletres:
    mod = importlib.import_module('d_' + l)
    dest = os.path.join(ARREL, l)
    os.makedirs(dest, exist_ok=True)
    for nom, html in mod.render().items():
        with open(os.path.join(dest, nom), 'w', encoding='utf-8') as f:
            f.write(html)
    print('Proposta', l, 'generada')
