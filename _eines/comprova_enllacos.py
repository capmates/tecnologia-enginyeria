"""Comprova que els enllaços externs de la guia (comu.GUIA) responen. Ús: python3 _eines/comprova_enllacos.py"""
import os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import comu  # noqa: E402

dolents = 0
for text, url in comu.enllacos_guia():
    r = subprocess.run(['curl', '-sIL', '-o', '/dev/null', '-w', '%{http_code} %{url_effective}', '--max-time', '20',
                        '-A', 'Mozilla/5.0', url], capture_output=True, text=True)
    codi = (r.stdout.split() or ['000'])[0]
    if codi in ('403', '405'):   # alguns servidors no accepten HEAD: es prova amb GET
        r = subprocess.run(['curl', '-sL', '-o', '/dev/null', '-w', '%{http_code} %{url_effective}', '--max-time', '20',
                            '-A', 'Mozilla/5.0', url], capture_output=True, text=True)
        codi = (r.stdout.split() or ['000'])[0]
    ok = codi.startswith('2') and 'error' not in r.stdout.split(' ', 1)[-1].lower()   # p. ex. …/error.php
    dolents += not ok
    print('OK ' if ok else 'ERR', r.stdout.strip() or codi, '<=', url)
print('Tots responen' if not dolents else '%d enllaços no responen bé' % dolents)
