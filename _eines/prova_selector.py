#!/srv/departament/.venv/bin/python
"""Prova automàtica del selector de disseny (servidor local + Chromium sense pantalla).
Ús: /srv/departament/.venv/bin/python _eines/prova_selector.py"""
import functools, http.server, os, sys, threading
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH', '/srv/departament/.playwright')
from playwright.sync_api import sync_playwright

ARREL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=ARREL))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = 'http://127.0.0.1:%d/' % srv.server_address[1]
fallades = []


def comprova(desc, real, esperat):
    ok = real == esperat
    print('OK ' if ok else 'ERR', desc, '->', real)
    if not ok:
        fallades.append(desc)


with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    rel = lambda: pg.url[len(B):]
    pg.goto(B); pg.wait_for_url('**/basic/index.html')
    comprova('arrel, per defecte', rel(), 'basic/index.html')
    pg.goto(B + 'basic/1r-bat.html'); pg.click('#sd a[data-d="e"]'); pg.wait_for_url('**/e/1r-bat.html')
    comprova('clic E des de basic/1r-bat', rel(), 'e/1r-bat.html')
    pg.click('nav.menu a[href="presentacions.html"]'); pg.wait_for_url('**/e/presentacions.html')
    comprova('navegar pel menú', rel(), 'e/presentacions.html')
    comprova('opció activa', pg.get_attribute('#sd [aria-current]', 'data-d'), 'e')
    pg.goto(B); pg.wait_for_url('**/e/index.html')
    comprova("tornar a l'arrel", rel(), 'e/index.html')
    pg.goto(B + '2n-bat.html'); pg.wait_for_url('**/e/2n-bat.html')
    comprova('URL antic 2n-bat.html', rel(), 'e/2n-bat.html')
    pg.goto(B + 'presentacions/index.html'); pg.wait_for_url('**/e/presentacions.html')
    comprova('URL antic presentacions/', rel(), 'e/presentacions.html')
    pg.goto(B + '?disseny=c'); pg.wait_for_url('**/c/index.html')
    comprova('?disseny=c', rel(), 'c/index.html')
    pg.goto(B); pg.wait_for_url('**/c/index.html')
    comprova('la tria de ?disseny es manté', rel(), 'c/index.html')
    pg.goto(B + 'a/index.html#cursos'); pg.click('#sd a[data-d="f"]'); pg.wait_for_url('**/f/index.html*')
    comprova("conserva l'ancoratge", rel(), 'f/index.html#cursos')
    pg.click('#sd .sd-amaga')
    comprova('amaga la barra', (pg.is_visible('#sd'), pg.is_visible('#sd-mostra')), (False, True))
    pg.goto(B + 'f/1r-bat.html')
    comprova('segueix amagada en navegar', pg.is_visible('#sd'), False)
    pg.click('#sd-mostra')
    comprova('es torna a mostrar', pg.is_visible('#sd'), True)
    pg.click('#sd a[data-d="f2"]'); pg.wait_for_url('**/f2/1r-bat.html')
    comprova('clic F2 des de f/1r-bat (pàgina de curs)', rel(), 'f2/1r-bat.html')
    comprova('opció activa F2', pg.get_attribute('#sd [aria-current]', 'data-d'), 'f2')
    pg.goto(B + '?disseny=f2'); pg.wait_for_url('**/f2/index.html')
    comprova('?disseny=f2 (clau amb xifra)', rel(), 'f2/index.html')
    pg.goto(B + '2n-bat.html'); pg.wait_for_url('**/f2/2n-bat.html')
    comprova('la tria de F2 es manté', rel(), 'f2/2n-bat.html')
    comprova('F2 té totes les opcions a la barra', pg.eval_on_selector_all('#sd .sd-op', 'e => e.map(x => x.dataset.d).join(" ")'),
             'basic a b c d e f f2')
    # pàgina de la guia: al menú de tots els dissenys, el selector hi conserva l'ancoratge i l'arrel hi redirigeix
    for d in ('basic', 'a', 'b', 'c', 'd', 'e', 'f', 'f2'):
        pg.goto(B + d + '/index.html'); pg.click('nav.menu a[href="guia.html"]'); pg.wait_for_url('**/%s/guia.html' % d)
        comprova('menú → guia (%s)' % d, rel(), '%s/guia.html' % d)
    pg.goto(B + 'basic/guia.html#pau'); pg.click('#sd a[data-d="c"]'); pg.wait_for_url('**/c/guia.html*')
    comprova('guia: canvi de disseny amb ancoratge', rel(), 'c/guia.html#pau')
    pg.goto(B + 'guia.html'); pg.wait_for_url('**/c/guia.html')
    comprova('URL de l\'arrel guia.html', rel(), 'c/guia.html')
    comprova('errors de JavaScript', errs, [])
    b.close()
srv.shutdown()
print('Tot correcte' if not fallades else 'FALLADES: %s' % ', '.join(fallades))
sys.exit(1 if fallades else 0)
