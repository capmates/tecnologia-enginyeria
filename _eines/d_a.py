"""Disseny A · Oscil·loscopi (molt propera a la presentació de corrent altern)."""
from comu import *

COLORS = ['v', 'i', 'p', 'r', 'l', 'c', 'q', 'v']

LOGO = ('<svg class="logo" width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="15.5" '
        'fill="none" stroke="currentColor" stroke-opacity=".35"/><path d="M5 17c3-9 6-9 9 0s6 9 9 0 5-7 6-3" fill="none" '
        'stroke="#FFC24B" stroke-width="2.4" stroke-linecap="round"/></svg>')


def shell(actual, titol, cos, extra=''):
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<header class="barra"><a class="marca" href="index.html">%s<span>Tecnologia i enginyeria</span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-in"><div><b>%s</b><span>%s</span></div>'
        '<div class="mono">Tecnologia i enginyeria I i II · Curs %s</div><div class="mono"><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (LOGO, menu(actual), cos, INSTITUT, ADRECA, CURS_ESCOLAR, WEB, WEB, extra)


def ona(color, w=90, h=40):
    return ('<svg class="ona" width="%d" height="%d" viewBox="0 0 90 40" aria-hidden="true"><path d="M2 20 Q13 -2 24 20 T46 20 T68 20 T90 20" '
            'fill="none" stroke="var(--%s)" stroke-width="3" stroke-linecap="round"/></svg>') % (w, h, color)


def targeta_ppt(p, n='01'):
    et = ''.join('<li><b class="c%s">%s</b>%s</li>' % (COLORS[i % 8], e[0], e[1]) for i, e in enumerate(p['etapes']))
    return ('<article class="card pcard" data-curs="%s"><div class="pcard-cim"><span class="no">%s</span>%s</div>'
            '<span class="tag">%s · %s</span><h3>%s</h3><p class="resum">%s</p><p>%s</p>'
            '<ol class="etapes">%s</ol>'
            '<div class="pmeta mono"><span>%d diapositives</span><span><time datetime="%s">%s</time></span></div>'
            '<a class="btn pri" href="%s">Obre la presentació <span aria-hidden="true">→</span></a></article>'
            ) % (p['slug'], n, ona('v'), p['curs'], p['tema'], p['titol'], p['resum'], p['desc'], et,
                 p['diapos'], p['data'], p['data_curta'], p['url'])


def targeta_aviat(c):
    return ('<article class="card pcard aviat" data-curs="%s"><div class="pcard-cim"><span class="no">—</span>'
            '<span class="badge"><i></i>Aviat</span></div><span class="tag">%s · %s</span><h3>%s</h3>'
            '<p>Les primeres presentacions d\'aquest curs s\'hi afegiran aviat. Mentrestant, pots fer una ullada als blocs del curs.</p>'
            '<a class="btn" href="%s.html">Veure el curs</a></article>') % (c['slug'], c['curs'], c['nivell'], c['nom'], c['slug'])


def portada():
    c1, c2 = CURSOS['1r-bat'], CURSOS['2n-bat']

    def tcurs(c):
        n = len(c['presentacions'])
        estat = ('<span class="chip"><i class="cc"></i>%s</span>' % npres(n)) if n else '<span class="chip"><i class="cv"></i>Aviat</span>'
        return ('<a class="card it" href="%s.html"><span class="no">%s</span><span class="kick mono">%s · %s</span>'
                '<h3>%s</h3><p>%s</p><div class="chips"><span class="chip">%d blocs</span>%s</div><span class="fl" aria-hidden="true">→</span></a>'
                ) % (c['slug'], c['curs'][:2], c['curs'], c['nivell'], c['nom'], c['intro'], len(c['blocs']), estat)

    amb = ''.join('<li class="card amb" style="--c:var(--%s)">%s<h3>%s</h3><p>%s</p></li>' % (COLORS[i], icona(k), t, d)
                  for i, (k, t, d) in enumerate(AMBITS))
    et = ''.join('<li><b class="c%s">%s</b>%s</li>' % (COLORS[i % 8], e[0], e[1]) for i, e in enumerate(CA['etapes']))
    cos = '''<section class="hero">
  <canvas id="ones" aria-hidden="true"></canvas>
  <div class="hero-txt">
    <div class="kicker">Batxillerat <b>1r · 2n</b></div>
    <h1>Tecnologia i <em>enginyeria</em></h1>
    <p class="sub">%s</p>
    <div class="ctas"><a class="btn pri" href="presentacions.html">Veure les presentacions</a><a class="btn" href="#cursos">Tria el curs</a></div>
  </div>
  <div class="readout mono" aria-hidden="true">CH1-3 · f = <span id="freq">50,00</span> Hz · 120°</div>
  <div class="meta mono"><span>Centre · <b>%s</b></span><span>Curs · <b>%s</b></span></div>
</section>
<section class="sec" id="cursos">
  <div class="kicker">Itinerari</div>
  <h2>Dos cursos, <em>un mateix camí</em></h2>
  <div class="cursos">%s%s</div>
</section>
<section class="sec">
  <div class="kicker">Darrera presentació</div>
  <h2>%s</h2>
  <div class="card destacat">
    <div class="fasor" aria-hidden="true"><svg viewBox="0 0 240 240" width="240" height="240">
      <circle cx="120" cy="120" r="100" fill="none" stroke="rgba(170,190,230,.28)"/>
      <circle cx="120" cy="120" r="64" fill="none" stroke="rgba(170,190,230,.22)" stroke-dasharray="2 5"/>
      <path d="M10 120H230M120 10V230" stroke="rgba(170,190,230,.18)"/>
      <g class="gira"><line x1="120" y1="120" x2="120" y2="22" stroke="#FFC24B" stroke-width="4" stroke-linecap="round"/><circle cx="120" cy="22" r="6" fill="#FFC24B"/>
      <g transform="rotate(35 120 120)"><line x1="120" y1="120" x2="120" y2="58" stroke="#3DE0FF" stroke-width="4" stroke-linecap="round"/><circle cx="120" cy="58" r="5" fill="#3DE0FF"/></g></g>
      <text x="200" y="40" class="w">ω</text></svg></div>
    <div class="destacat-txt">
      <span class="tag">%s · %s</span>
      <h3>%s</h3><p class="resum">%s</p><p>%s</p>
      <ol class="etapes">%s</ol>
      <div class="ctas"><a class="btn pri" href="%s">Obre la presentació <span aria-hidden="true">→</span></a><span class="mono cm">%d diapositives · %s</span></div>
    </div>
  </div>
</section>
<section class="sec">
  <div class="kicker">Què hi treballem</div>
  <h2>Molt més que <em>electricitat</em></h2>
  <p class="lead">Tecnologia i enginyeria és l'assignatura on es dissenya, es calcula i es construeix. Aquests són els àmbits que recorren els dos cursos, amb els blocs de cadascun.</p>
  <ul class="ambits">%s</ul>
</section>''' % (' <span>·</span> '.join(AMBIT_CURT[k] for k, t, d in AMBITS), INSTITUT, CURS_ESCOLAR, tcurs(c1), tcurs(c2),
                 ('%s, <em>%s</em>' % (CA['titol'], CA['subtitol'])) if CA['subtitol'] else CA['titular'], CA['curs'], CA['bloc'], CA['titol'], CA['resum'], CA['desc'],
                 et, CA['url'], CA['diapos'], CA['data_txt'], amb)
    return shell('index.html', 'Inici', cos, '<script src="ones.js"></script>\n')


def presentacions():
    cos = '''<section class="cap-pag">
  <div class="kicker">Presentacions</div>
  <h1>Totes les <em>presentacions</em></h1>
  <p class="lead">Les presentacions que es projecten a classe, per tornar-les a mirar a casa. Funcionen al navegador, amb el teclat (fletxes) o tocant la pantalla.</p>
  <div class="filtre" role="group" aria-label="Filtra per curs"><button class="btn" data-filtre="tots" aria-pressed="true">Tots</button><button class="btn" data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button class="btn" data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>
</section>
<section class="sec sec-tight"><div class="graella">%s</div></section>''' % totes(lambda p: targeta_ppt(p, '%02d' % p['n']), targeta_aviat)
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    its = []
    for i, b in enumerate(c['blocs']):
        cur = ' cur' if i in c['actiu'] else ''
        its.append('<li class="card it%s"><span class="no">%02d</span><h3>%s</h3><p>%s</p>%s</li>' % (cur, b['n'], b['titol'], b['desc'], unitats(b)))
    pres = ''.join(targeta_ppt(p, '%02d' % p['n_curs']) for p in c['presentacions']) or targeta_aviat(c)
    n = len(c['presentacions'])
    cos = '''<section class="cap-pag">
  <div class="kicker"><b>%s</b> %s · %s</div>
  <h1>Tecnologia i enginyeria <em>%s</em></h1>
  <p class="lead">%s</p>
  <div class="chips"><span class="chip">%d blocs</span><span class="chip"><i class="%s"></i>%s</span><span class="chip">Curs %s</span></div>
</section>
<section class="sec sec-tight">
  <div class="kicker">Itinerari</div>
  <h2>Els blocs <em>del curs</em></h2>
  <ol class="it-grid">%s</ol>
</section>
<section class="sec">
  <div class="kicker">Presentacions</div>
  <h2>Per tornar-hi <em>a casa</em></h2>
  <div class="graella">%s</div>
</section>''' % (c['roma'], c['curs'], c['nivell'], c['roma'], c['intro'], len(c['blocs']), 'cc' if n else 'cv',
                 npres(n) if n else 'Presentacions aviat', CURS_ESCOLAR, ''.join(its), pres)
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join('<section class="sec g-sec" id="%s"><div class="kicker">%02d</div><h2>%s</h2>%s</section>'
                   % (s['id'], i + 1, s['titol'], guia_cos(s)) for i, s in enumerate(GUIA))
    cos = '''<section class="cap-pag">
  <div class="kicker">Tecnologia i enginyeria <b>I · II</b></div>
  <h1>Guia de <em>l'assignatura</em></h1>
  <p class="lead">%s</p>
  %s
</section>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
