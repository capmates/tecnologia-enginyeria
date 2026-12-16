"""Disseny C · Plànol (cianotípia, quadern d'enginyeria: cotes, vistes, llista de peces i caixetí)."""
from comu import *

FULLS = {'index.html': 1, 'presentacions.html': 2, '1r-bat.html': 3, '2n-bat.html': 4, 'guia.html': 5}


def caixeti(actual, titol):
    return ('<table class="caixeti"><tbody>'
            '<tr><th>Centre</th><td colspan="3">%s</td><th>Full</th><td class="gran">%02d<small>/%02d</small></td></tr>'
            '<tr><th>Assignatura</th><td colspan="3">Tecnologia i enginyeria I i II</td><th>Escala</th><td>1:1</td></tr>'
            '<tr><th>Plànol</th><td class="titol-c">%s</td><th>Curs</th><td>%s</td><th>Format</th><td>Web</td></tr>'
            '</tbody></table>') % (INSTITUT, FULLS[actual], len(FULLS), titol, CURS_ESCOLAR)


def shell(actual, titol, cos, extra=''):
    regle = ''.join('<span>%s</span>' % l for l in 'ABCDEF')
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<div class="full"><div class="regle regle-h" aria-hidden="true">%s</div>\n'
        '<header class="cap"><a class="marca" href="index.html"><svg width="40" height="40" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/>'
        '<path d="M20 2v36M2 20h36" stroke="currentColor" stroke-width="1" stroke-dasharray="6 2 1 2"/></svg><span>Tecnologia i enginyeria</span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-txt"><b>%s</b><span>%s</span><a href="https://%s">%s</a></div>%s</footer></div>\n'
        '%s</body>\n</html>\n') % (regle, menu(actual), cos, INSTITUT, ADRECA, WEB, WEB, caixeti(actual, titol), extra)


DEFS = ('<defs><marker id="fl" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" orient="auto">'
        '<path d="M0 1.5L10 5 0 8.5z" fill="currentColor"/></marker>'
        '<marker id="fi" viewBox="0 0 10 10" refX="0" refY="5" markerWidth="9" markerHeight="9" orient="auto">'
        '<path d="M10 1.5L0 5 10 8.5z" fill="currentColor"/></marker>'
        '<pattern id="ratllat" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="currentColor" stroke-width="1.2" opacity=".75"/></pattern></defs>')


def dibuix_engranatge():
    from math import cos, sin, pi
    cx, cy, ro, ri, z = 170, 190, 112, 98, 18
    n = z * 4
    pts = []
    for k in range(n):
        a = 2 * pi * k / n
        r = ro if k % 4 in (1, 2) else ri
        pts.append('%.1f %.1f' % (cx + r * cos(a), cy + r * sin(a)))
    g = 'M' + ' L'.join(pts) + 'Z'
    return ('<svg class="dibuix" viewBox="0 0 560 400" role="img" aria-label="Plànol d\'un engranatge: vista frontal i secció">%s'
            '<g class="eix-l"><path d="M30 190H316M170 50V330M360 190H540"/></g>'
            '<path class="peca" d="%s"/><circle class="peca" cx="170" cy="190" r="70"/><circle class="peca" cx="170" cy="190" r="22"/>'
            '<rect class="peca" x="164" y="164" width="12" height="8"/>'
            '<circle class="prim" cx="170" cy="190" r="105" stroke-dasharray="10 3 2 3"/>'
            # secció
            '<path class="secc" d="M400 78H440V168H400ZM400 212H440V302H400Z"/>'
            '<path class="peca" d="M400 78H440V302H400Z"/><path class="peca" d="M384 168H456M384 212H456"/>'
            '<path class="peca" d="M384 168V212M456 168V212"/>'
            # cotes
            '<g class="cota"><path d="M58 44V30M282 44V30" /><path d="M58 36H282" marker-start="url(#fi)" marker-end="url(#fl)"/><text x="170" y="28">Ø 224</text></g>'
            '<g class="cota"><path d="M400 320V346M440 320V346"/><path d="M400 340H440" marker-start="url(#fi)" marker-end="url(#fl)"/><text x="420" y="366">40</text></g>'
            '<g class="cota"><path d="M470 168H492M470 212H492"/><path d="M486 168V212" marker-start="url(#fi)" marker-end="url(#fl)"/><text x="500" y="195" text-anchor="start">Ø 44</text></g>'
            '<g class="nota"><path d="M236 120L292 98H338"/><circle cx="236" cy="120" r="3"/><text x="294" y="90" text-anchor="start">z = 18</text></g>'
            '<text class="eti-v" x="170" y="388">Vista frontal</text><text class="eti-v" x="420" y="388">Secció A-A</text>'
            '</svg>') % (DEFS, g)


def plot_ca():
    return ('<svg class="plot" viewBox="0 0 420 200" aria-hidden="true">%s'
            '<path class="ax" d="M30 100H405M30 180V16" marker-end="url(#fl)"/>'
            '<path class="sen" d="M30 100 C55 20 80 20 105 100 S155 180 180 100 S230 20 255 100 S305 180 330 100 S380 20 395 70"/>'
            '<path class="sen s2" d="M55 100 C80 40 105 40 130 100 S180 160 205 100 S255 40 280 100 S330 160 355 100 S390 60 400 80"/>'
            '<g class="cota"><path d="M105 42H255" marker-start="url(#fi)" marker-end="url(#fl)"/><text x="180" y="36">T = 20 ms</text></g>'
            '<text class="lbl" x="400" y="118">t</text><text class="lbl" x="40" y="24" text-anchor="start">v, i</text>'
            '</svg>') % DEFS


def globus(n):
    return '<span class="globus">%s</span>' % n


def targeta_ppt(p, codi='TE2-01'):
    et = ''.join('<li>%s%s</li>' % (globus(int(e[0])), e[1]) for e in p['etapes'])
    return ('<article class="detall ppt" data-curs="%s"><div class="det-cap"><span>Plànol %s</span><span>Rev. A · <time datetime="%s">%s</time></span></div>'
            '<div class="det-cos"><div class="det-fig">%s</div><div class="det-txt"><span class="eti">%s · %s</span><h3>%s</h3>'
            '<p class="resum">%s</p><p>%s</p><ol class="globus-llista">%s</ol>'
            '<p class="spec">%d diapositives · Bloc: %s</p><a class="boto" href="%s">Obre la presentació <span aria-hidden="true">→</span></a></div></div></article>'
            ) % (p['slug'], codi, p['data'], p['data_curta'], plot_ca(), p['curs'], p['tema'], p['titol'], p['resum'], p['desc'], et,
                 p['diapos'], p['bloc'], p['url'])


def codi(p):
    return 'TE%d-%02d' % (1 if p['slug'] == '1r-bat' else 2, p['n_curs'])


def files_registre():
    f = ''.join('<tr data-curs="%s"><td class="m">%s</td><td><a href="%s"><b>%s</b></a></td><td>%s</td><td>%s</td><td>%s</td><td>Publicat</td></tr>'
                % (p['slug'], codi(p), p['url'], p['titol'], p['curs'], p['bloc'], p['data_curta']) for p in PRESENTACIONS)
    f += ''.join('<tr data-curs="%s"><td class="m">TE%d-01</td><td><b>%s</b></td><td>%s</td><td>—</td><td>—</td><td class="marca-r">Aviat</td></tr>'
                 % (c['slug'], 1 if c['slug'] == '1r-bat' else 2, c['nom'], c['curs']) for c in CURSOS.values() if not c['presentacions'])
    return f


def targeta_aviat(c):
    return ('<article class="detall ppt aviat" data-curs="%s"><div class="det-cap"><span>Plànol TE%d-01</span><span class="marca-r">Pendent de traçar</span></div>'
            '<div class="det-cos uni"><div class="det-txt"><span class="eti">%s · %s</span><h3>%s</h3>'
            '<p>Les primeres presentacions d\'aquest curs s\'hi afegiran aviat. Mentrestant, pots consultar els blocs del curs.</p>'
            '<a class="boto" href="%s.html">Veure el curs <span aria-hidden="true">→</span></a></div></div></article>') % (c['slug'], 1 if c['slug'] == '1r-bat' else 2, c['curs'], c['nivell'], c['nom'], c['slug'])


def vista(c, lletra):
    n = len(c['presentacions'])
    return ('<a class="detall vista" href="%s.html"><div class="det-cap"><span>Vista %s</span><span>%s</span></div>'
            '<div class="vista-cos"><span class="num-roma">%s</span><h3>%s</h3><p>%s</p>'
            '<p class="spec">%d blocs · %s</p><span class="boto-t">Obre el full <span aria-hidden="true">→</span></span></div></a>') % (
        c['slug'], lletra, c['curs'], lletra, c['nom'], c['intro'], len(c['blocs']),
        npres(n) if n else '<span class="marca-r">Presentacions aviat</span>')


def portada():
    files = ''.join('<tr%s><td class="m">%s</td><td class="ic-c">%s</td><td><b>%s</b></td><td>%s</td></tr>'
                    % (' class="act"' if k == CA['ambit'] else '', globus(i + 1), icona(k), t, d) for i, (k, t, d) in enumerate(AMBITS))
    cos = '''<section class="heroi">
  <div class="heroi-txt">
    <div class="cota-h" aria-hidden="true"><span>1r BAT + 2n BAT</span></div>
    <h1>Tecnologia i enginyeria</h1>
    <p class="lead">Els materials de classe de batxillerat, dibuixats com un projecte: cada curs és una vista, cada presentació un plànol que pots tornar a consultar.</p>
    <div class="botons"><a class="boto ple" href="presentacions.html">Veure les presentacions <span aria-hidden="true">→</span></a><a class="boto" href="#vistes">Els cursos</a></div>
  </div>
  <div class="heroi-fig">%s</div>
</section>
<section class="sec" id="vistes">
  <h2><span class="n">1</span>Vistes del projecte</h2>
  <div class="vistes">%s%s</div>
</section>
<section class="sec">
  <h2><span class="n">2</span>Darrer plànol publicat</h2>
  %s
</section>
<section class="sec">
  <h2><span class="n">3</span>Llista de peces</h2>
  <p class="lead">Tecnologia i enginyeria no és només electricitat: aquests són els àmbits que componen l'assignatura.</p>
  <div class="taula-w"><table class="peces"><thead><tr><th>Marca</th><th>Símbol</th><th>Denominació</th><th>Blocs</th></tr></thead><tbody>%s</tbody></table></div>
</section>''' % (dibuix_engranatge(), vista(CURSOS['1r-bat'], 'A'), vista(CURSOS['2n-bat'], 'B'), targeta_ppt(CA, codi(CA)), files)
    return shell('index.html', 'Inici', cos)


def presentacions():
    cos = '''<section class="sec cap-pag">
  <div class="cota-h" aria-hidden="true"><span>Registre</span></div>
  <h1>Presentacions</h1>
  <p class="lead">El registre de plànols: totes les presentacions de classe. S'obren al navegador i es passen amb les fletxes del teclat o tocant la pantalla.</p>
  <div class="filtre" role="group" aria-label="Filtra per curs"><button data-filtre="tots" aria-pressed="true">Tots</button><button data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>
</section>
<section class="sec">
  <div class="taula-w"><table class="registre"><thead><tr><th>Plànol</th><th>Títol</th><th>Curs</th><th>Bloc</th><th>Data</th><th>Estat</th></tr></thead><tbody>
  %s
  </tbody></table></div>
  <div class="llista-ppt">%s</div>
</section>''' % (files_registre(), totes(lambda p: targeta_ppt(p, codi(p)), targeta_aviat))
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    n = len(c['presentacions'])
    bl = ''.join('<li class="%s">%s<div><b>%s</b><span>%s</span>%s%s</div></li>' % (
        'act' if i in c['actiu'] else '', globus(b['n']), b['titol'], b['desc'], unitats(b),
        '<em class="marca-r">Amb presentació</em>' if i in c['actiu'] else '')
        for i, b in enumerate(c['blocs']))
    pres = ''.join(targeta_ppt(p, codi(p)) for p in c['presentacions']) or targeta_aviat(c)
    cos = '''<section class="sec cap-pag">
  <div class="cota-h" aria-hidden="true"><span>%s · %s</span></div>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <p class="spec">%d blocs · %s · Curs %s</p>
</section>
<section class="sec">
  <h2><span class="n">1</span>Blocs del curs</h2>
  <ol class="blocs">%s</ol>
</section>
<section class="sec">
  <h2><span class="n">2</span>Plànols del curs</h2>
  %s
</section>''' % (c['curs'], c['nivell'], c['nom'], c['intro'], len(c['blocs']),
                 npres(n) if n else 'Presentacions aviat', CURS_ESCOLAR, bl, pres)
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join('<section class="sec g-sec" id="%s"><h2><span class="n">%d</span>%s</h2>%s</section>'
                   % (s['id'], i + 1, s['titol'], guia_cos(s)) for i, s in enumerate(GUIA))
    cos = '''<section class="sec cap-pag">
  <div class="cota-h" aria-hidden="true"><span>Memòria</span></div>
  <h1>Guia de l'assignatura</h1>
  <p class="lead">%s</p>
  %s
</section>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', 'Guia', cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
