"""Disseny D · Taller (maker i fabricació: tauler perforat, etiquetes penjades, estora de tall, ordres de treball)."""
from comu import *


def shell(actual, titol, cos, extra=''):
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<header class="cap"><div class="cap-in"><a class="marca" href="index.html"><span class="stencil">TE</span>'
        '<span>Tecnologia i enginyeria<small>Taller de batxillerat</small></span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></div></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-in"><div><b>%s</b><span>%s</span></div>'
        '<div class="mono">Fet al taller · Curs %s</div><div class="mono"><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (menu(actual), cos, INSTITUT, ADRECA, CURS_ESCOLAR, WEB, WEB, extra)


ROT = [-4, 3, -2, 5, 2, -5, 4, -3]


def etiquetes():
    return ''.join('<li class="etiq" style="--r:%ddeg"><span class="corda" aria-hidden="true"></span><div class="etiq-cos">%s<b>%s</b><span>%s</span></div></li>'
                   % (ROT[i], icona(k), t, d) for i, (k, t, d) in enumerate(AMBITS))


def ordre(p, n='001'):
    et = ''.join('<li><span class="caixa" aria-hidden="true"></span><b>%s</b> %s</li>' % e for e in p['etapes'])
    return ('<article class="ordre" data-curs="%s"><div class="ordre-cap"><span class="mono">Ordre de treball</span><span class="stencil">nº %s</span></div>'
            '<span class="segell" aria-hidden="true">Publicada</span>'
            '<div class="ordre-cos"><span class="mono eti">%s · %s</span><h3>%s</h3><p class="resum">%s</p><p>%s</p>'
            '<ol class="passos">%s</ol>'
            '<table class="spec"><tr><th>Bloc</th><td>%s</td></tr><tr><th>Diapositives</th><td>%d</td></tr><tr><th>Data</th><td><time datetime="%s">%s</time></td></tr></table>'
            '<a class="boto" href="%s">Obre la presentació <span aria-hidden="true">→</span></a></div>'
            '<div class="codi-barres" aria-hidden="true"></div></article>') % (
        p['slug'], n, p['curs'], p['tema'], p['titol'], p['resum'], p['desc'], et, p['bloc'], p['diapos'], p['data'], p['data_curta'], p['url'])


def ordre_aviat(c):
    return ('<article class="ordre aviat" data-curs="%s"><div class="ordre-cap"><span class="mono">Ordre de treball</span><span class="stencil">nº —</span></div>'
            '<span class="segell blau" aria-hidden="true">Aviat</span>'
            '<div class="ordre-cos"><span class="mono eti">%s · %s</span><h3>%s</h3>'
            '<p>Encara és al banc de treball: les primeres presentacions d\'aquest curs s\'hi afegiran aviat.</p>'
            '<a class="boto blanc" href="%s.html">Veure el curs <span aria-hidden="true">→</span></a></div></article>') % (c['slug'], c['curs'], c['nivell'], c['nom'], c['slug'])


def fitxa(c, n):
    k = len(c['presentacions'])
    return ('<a class="fitxa" href="%s.html"><span class="forat" aria-hidden="true"></span><span class="stencil num">%s</span>'
            '<span class="mono eti">%s · %s</span><h3>%s</h3><p>%s</p>'
            '<table class="spec"><tr><th>Blocs</th><td>%d</td></tr><tr><th>Presentacions</th><td>%s</td></tr></table>'
            '<span class="fl">Entra al curs <span aria-hidden="true">→</span></span></a>') % (
        c['slug'], n, c['curs'], c['nivell'], c['nom'], c['intro'], len(c['blocs']), k if k else '<mark>Aviat</mark>')


def portada():
    cos = '''<section class="tauler">
  <div class="tauler-in">
    <div class="full-paper">
      <span class="cinta c1" aria-hidden="true"></span><span class="cinta c2" aria-hidden="true"></span>
      <span class="mono eti">Batxillerat · %s</span>
      <h1><span class="nw">Tecnologia i</span> enginyeria</h1>
      <p class="lead">Aquí es pensa, es calcula i es construeix. Les presentacions de classe de 1r i 2n de batxillerat, a punt per tornar-les a fer servir.</p>
      <div class="botons"><a class="boto" href="presentacions.html">Veure les presentacions <span aria-hidden="true">→</span></a><a class="boto blanc" href="#cursos">Els cursos</a></div>
    </div>
    <ul class="etiquetes" aria-label="Àmbits de l'assignatura">%s</ul>
  </div>
</section>
<div class="perill" aria-hidden="true"></div>
<section class="estora" id="cursos">
  <div class="regle" aria-hidden="true"></div>
  <div class="sec">
    <h2><span class="mono">01</span>Tria el curs</h2>
    <div class="fitxes">%s%s</div>
  </div>
</section>
<section class="sec">
  <h2><span class="mono">02</span>Acabat de sortir del taller</h2>
  <div class="ordres">%s</div>
</section>''' % (INSTITUT, etiquetes(), fitxa(CURSOS['1r-bat'], '01'), fitxa(CURSOS['2n-bat'], '02'), ordre(CA, '%03d' % CA['n']))
    return shell('index.html', 'Inici', cos)


def presentacions():
    cos = '''<section class="cap-pag"><div class="sec">
  <span class="mono eti">Safata de sortida</span>
  <h1>Presentacions</h1>
  <p class="lead">Totes les presentacions de classe. S'obren al navegador i es passen amb les fletxes del teclat o tocant la pantalla.</p>
  <div class="filtre" role="group" aria-label="Filtra per curs"><button data-filtre="tots" aria-pressed="true">Tots</button><button data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>
</div></section>
<div class="perill" aria-hidden="true"></div>
<section class="sec"><div class="ordres">%s</div></section>''' % totes(lambda p: ordre(p, '%03d' % p['n']), ordre_aviat)
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    n = len(c['presentacions'])
    cal = ''.join('<li class="calaix%s"><span class="porta-eti"><b>%s</b><span>%s</span></span><span class="nansa" aria-hidden="true"></span>%s%s</li>'
                  % (' ple' if i in c['actiu'] else '', b['titol'], b['desc'], unitats(b),
                     '<span class="mono avis">Amb presentació</span>' if i in c['actiu'] else '')
                  for i, b in enumerate(c['blocs']))
    pres = ''.join(ordre(p, '%03d' % p['n']) for p in c['presentacions']) or ordre_aviat(c)
    cos = '''<section class="cap-pag"><div class="sec">
  <span class="mono eti">%s · %s</span>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <p class="mono xips"><span>%d blocs</span><span>%s</span><span>Curs %s</span></p>
</div></section>
<div class="perill" aria-hidden="true"></div>
<section class="sec">
  <h2><span class="mono">01</span>La calaixera del curs</h2>
  <ol class="calaixera">%s</ol>
</section>
<section class="sec">
  <h2><span class="mono">02</span>Presentacions</h2>
  <div class="ordres">%s</div>
</section>''' % (c['curs'], c['nivell'], c['nom'], c['intro'], len(c['blocs']), npres(n) if n else 'Presentacions aviat',
                 CURS_ESCOLAR, cal, pres)
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join('<section class="sec g-sec" id="%s"><h2><span class="mono">%02d</span>%s</h2><div class="g-full">%s</div></section>'
                   % (s['id'], i + 1, s['titol'], guia_cos(s)) for i, s in enumerate(GUIA))
    cos = '''<section class="cap-pag"><div class="sec">
  <span class="mono eti">Normes del taller</span>
  <h1>Guia de l'assignatura</h1>
  <p class="lead">%s</p>
  %s
</div></section>
<div class="perill" aria-hidden="true"></div>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
