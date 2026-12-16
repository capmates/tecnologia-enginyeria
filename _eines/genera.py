"""Genera la web sencera: els 8 dissenys (basic, a … f, f2), cadascun a la seva carpeta de l'arrel, amb la barra
selectora de disseny, i les pàgines de redirecció de l'arrel (index.html, guia.html i els URL antics).

Ús:  python3 _eines/genera.py            (tots els dissenys)
     python3 _eines/genera.py basic a    (només aquests)

Dades: presentacions/presentacions.json (l'omple afegeix.py), _eines/comu.py i _eines/guia_txt.py.
No editeu els HTML generats a mà: es sobreescriuen.
"""
import importlib, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import comu  # noqa: E402

ARREL = comu.ARREL
CLAUS = [d[0] for d in comu.DISSENYS]
PAGINES = [p for p, _ in comu.PAGINES]


def barra(actual, pagina):
    ops = []
    for clau, curt, llarg in comu.DISSENYS:
        etiq = curt if curt == llarg else '<span class="sd-l">%s</span>%s' % (curt, llarg)
        cur = ' aria-current="true"' if clau == actual else ''
        ops.append('<a class="sd-op" href="../%s/%s" data-d="%s"%s>%s</a>' % (clau, pagina, clau, cur, etiq))
    return ('<nav id="sd" aria-label="Selector de disseny de la web"><div class="sd-in"><span class="sd-eti">Disseny:</span>%s</div>'
            '<button class="sd-amaga" type="button" title="Amaga la barra de disseny" aria-label="Amaga la barra de disseny">×</button></nav>'
            '<button id="sd-mostra" type="button" title="Mostra la barra de disseny">Disseny</button>\n') % ''.join(ops)


def injecta(html, clau, pagina):
    """Hi afegeix el selector (separat del disseny) i neteja llistes buides."""
    html = html.replace('<html lang="ca">', '<html lang="ca" data-disseny="%s">' % clau, 1)
    html = html.replace('</head>', '<link rel="stylesheet" href="../comu/selector.css">\n'
                                   '<script src="../comu/selector.js"></script>\n</head>', 1)
    html = re.sub(r'(<body[^>]*>\n)', lambda m: m.group(1) + barra(clau, pagina), html, count=1)
    html = re.sub(r'<ol class="[^"]*"></ol>', '', html)   # presentacions sense etapes
    return html


def redireccio(pagina_desti, prefix, titol):
    """Pàgina que salta al mateix lloc dins del disseny desat (o ?disseny=x)."""
    return '''<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(titol)s · Tecnologia i enginyeria · %(inst)s</title>
<script>
(function () {
  var V = %(v)s, d = V[0], s = null, m = /[?&]disseny=([a-z0-9]+)/.exec(location.search);
  try { s = localStorage.getItem('disseny'); } catch (e) {}
  if (V.indexOf(s) >= 0) d = s;
  if (m && V.indexOf(m[1]) >= 0) { d = m[1]; try { localStorage.setItem('disseny', d); } catch (e) {} }
  location.replace('%(prefix)s' + d + '/%(pag)s' + location.hash);
})();
</script>
<noscript><meta http-equiv="refresh" content="0; url=%(prefix)s%(def)s/%(pag)s"></noscript>
</head>
<body>
<p><a href="%(prefix)s%(def)s/%(pag)s">Tecnologia i enginyeria</a></p>
</body>
</html>
''' % {'titol': titol, 'inst': comu.INSTITUT, 'v': '[%s]' % ', '.join("'%s'" % c for c in CLAUS),
       'prefix': prefix, 'pag': pagina_desti, 'def': CLAUS[0]}


def escriu(cami, text):
    os.makedirs(os.path.dirname(cami), exist_ok=True)
    with open(cami, 'w', encoding='utf-8') as f:
        f.write(text)


def main(claus):
    for clau in claus:
        if clau not in CLAUS:
            raise SystemExit('Disseny desconegut «%s». Opcions: %s' % (clau, ' '.join(CLAUS)))
        mod = importlib.import_module('d_' + clau)
        pags = mod.render()
        assert sorted(pags) == sorted(PAGINES), 'd_%s.py ha de generar %s' % (clau, PAGINES)
        for nom, html in pags.items():
            escriu(os.path.join(ARREL, clau, nom), injecta(html, clau, nom))
        print('Disseny %-5s generat (%d pàgines)' % (clau, len(pags)))
    # arrel i URL antics → mateixa pàgina del disseny desat
    escriu(os.path.join(ARREL, 'index.html'), redireccio('index.html', '', 'Inici'))
    escriu(os.path.join(ARREL, '1r-bat.html'), redireccio('1r-bat.html', '', '1r BAT'))
    escriu(os.path.join(ARREL, '2n-bat.html'), redireccio('2n-bat.html', '', '2n BAT'))
    escriu(os.path.join(ARREL, 'guia.html'), redireccio('guia.html', '', 'Guia'))
    escriu(os.path.join(ARREL, 'presentacions', 'index.html'), redireccio('presentacions.html', '../', 'Presentacions'))
    print('Redireccions de l\'arrel generades')


if __name__ == '__main__':
    main(sys.argv[1:] or CLAUS)
