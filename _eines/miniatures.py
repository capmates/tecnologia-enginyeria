#!/srv/departament/.venv/bin/python
"""Miniatures (primer pla 1280×720 de cada portada) i comprovació a mida de pissarra (1920×1080).
Ús: /srv/departament/.venv/bin/python _eines/miniatures.py"""
import os
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/srv/departament/.playwright')
from playwright.sync_api import sync_playwright
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comu import DISSENYS  # noqa: E402

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAPT = os.path.join(ARREL, 'captures')
with sync_playwright() as p:
    b = p.chromium.launch()
    for l in [d[0] for d in DISSENYS]:
        for vw, vh, nom in ((1280, 720, 'miniatura'), (1920, 1080, 'pissarra')):
            pg = b.new_page(viewport={'width': vw, 'height': vh})
            errs = []
            pg.on('pageerror', lambda e: errs.append(str(e)))
            for pag in ('index', 'presentacions', '2n-bat', '1r-bat'):
                pg.goto('file://' + os.path.join(ARREL, l, pag + '.html'))
                pg.wait_for_timeout(1800 if pag == 'index' else 300)
                w = pg.evaluate('document.documentElement.scrollWidth')
                if w > vw + 2:
                    errs.append('%s: més ample (%dpx)' % (pag, w))
                if pag == 'index':
                    pg.screenshot(path=os.path.join(CAPT, '%s-%s.png' % (l, nom)))
            print(l, nom, 'OK' if not errs else errs)
            pg.close()
    b.close()
