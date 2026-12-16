"""Disseny F2 · Manual tècnic amb un color per curs.

Reutilitza el disseny F tal qual (`d_f.py` i `f/estil.css`) i només hi afegeix:
- el full `f2/estil.css`, que es carrega després de `../f/estil.css` i redefineix `--vermell` (l'èmfasi de F)
  segons el curs: neutre (tinta) de manera general, blau a 1r BAT i vermell a 2n BAT;
- marques perquè el CSS sàpiga de quin curs és cada peça (classe al <body> de les pàgines de curs,
  `data-curs` als elements que F ja marca com a «actius» per la darrera presentació) i una llegenda discreta.
"""
import d_f
from comu import CA, CURSOS, N_AMBITS

CSS_F = '<link rel="stylesheet" href="estil.css">'
CSS_F2 = '<link rel="stylesheet" href="../f/estil.css">\n<link rel="stylesheet" href="estil.css">'


def llegenda():
    return ('<p class="llegenda mono" aria-label="Color de cada curs">%s</p>'
            % ''.join('<span data-curs="%s"><i aria-hidden="true"></i>%s</span>' % (c['slug'], c['curs']) for c in CURSOS.values()))


def retoca(html, pagina):
    html = html.replace(CSS_F, CSS_F2, 1)
    if pagina in CURSOS:
        # tota la pàgina pren el color del curs
        return html.replace('<body>\n', '<body class="c-%s">\n' % pagina, 1)
    # portada i presentacions: les peces que F pinta de vermell per la darrera presentació prenen el color
    # del seu curs (les targetes, fitxes i files ja porten data-curs o l'enllaç al curs)
    html = html.replace('<li class="vermell">', '<li class="vermell" data-curs="%s">' % CA['slug'])
    html = html.replace('<tr class="act">', '<tr class="act" data-curs="%s">' % CA['slug'])
    peu = 'Fig. 0 · %s àmbits. En %%s, el de la darrera presentació.' % N_AMBITS.capitalize()
    return html.replace('<p class="mono peu-mod">%s</p>' % (peu % 'vermell'),
                        '<p class="mono peu-mod">%s</p>' % (peu % 'color') + llegenda())


def render():
    return {nom: retoca(html, nom.replace('.html', '')) for nom, html in d_f.render().items()}
