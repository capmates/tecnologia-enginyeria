"""Disseny Bàsic · net i atemporal (web de documentació): Source Sans 3, grisos càlids i un sol accent verd petroli.
És el disseny per defecte de la web."""
from comu import *

FLETXA = '<span class="fl" aria-hidden="true">→</span>'


def shell(actual, titol, cos, extra='', molles=None):
    mol = ''
    if molles:
        mol = '<nav class="molles" aria-label="Sou aquí"><a href="index.html">Inici</a><span aria-hidden="true">/</span>%s</nav>' % molles
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<header class="cap"><div class="amp cap-in">'
        '<a class="marca" href="index.html"><b>Tecnologia i enginyeria</b><span>%s</span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></div></header>\n'
        '<main id="contingut">\n%s%s\n</main>\n'
        '<footer class="peu"><div class="amp peu-in">'
        '<div><b>Tecnologia i enginyeria I i II</b><span>Batxillerat · Curs %s</span></div>'
        '<div><b>%s</b><span>%s</span></div>'
        '<div><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (INSTITUT, menu(actual), ('<div class="amp">%s</div>\n' % mol) if mol else '', cos,
                                   CURS_ESCOLAR, INSTITUT, ADRECA, WEB, WEB, extra)


def etiqueta_curs(p):
    return '<span class="eti eti-%s">%s</span>' % (p['slug'], p['curs'])


def fila_ppt(p):
    """Una presentació en format de fila (llistes)."""
    return ('<li class="fila" data-curs="%s"><time datetime="%s">%s</time>'
            '<div class="fila-t"><a href="%s">%s</a><span>%s</span></div>%s</li>') % (
        p['slug'], p['data'], p['data_txt'], p['url'], p['titol'], p['tema'], etiqueta_curs(p))


def fitxa_ppt(p):
    """Una presentació amb tot el detall (pàgina de presentacions i de curs)."""
    et = ''.join('<li>%s</li>' % e[1] for e in p['etapes'])
    et = '<ol class="etapes">%s</ol>' % et if et else ''
    return ('<article class="fitxa" data-curs="%s">'
            '<div class="fitxa-meta">%s<time datetime="%s">%s</time><span>%d diapositives</span></div>'
            '<div class="fitxa-cos"><h3><a href="%s">%s</a></h3><p class="resum">%s</p><p>%s</p>%s'
            '<p class="fitxa-peu"><a class="boto" href="%s">Obre la presentació %s</a><span class="nota">Bloc: %s</span></p></div>'
            '</article>') % (p['slug'], etiqueta_curs(p), p['data'], p['data_txt'], p['diapos'], p['url'], p['titol'],
                             p['resum'], p['desc'], et, p['url'], FLETXA, p['bloc'])


def fitxa_aviat(c):
    return ('<article class="fitxa aviat" data-curs="%s"><div class="fitxa-meta"><span class="eti eti-%s">%s</span><span>Aviat</span></div>'
            '<div class="fitxa-cos"><h3>%s</h3><p>Encara no hi ha cap presentació d\'aquest curs. S\'hi afegiran a mesura que es facin servir a classe.</p>'
            '<p class="fitxa-peu"><a class="boto alt" href="%s.html">Veure el curs %s</a></p></div></article>') % (
        c['slug'], c['slug'], c['curs'], c['nom'], c['slug'], FLETXA)


def targeta_curs(c):
    n = len(c['presentacions'])
    return ('<a class="curs" href="%s.html"><span class="curs-niv">%s</span><h3>%s</h3><p>%s</p>'
            '<span class="curs-peu"><span>%d blocs</span><span>%s</span>%s</span></a>') % (
        c['slug'], c['nivell'], c['nom'], c['intro'], len(c['blocs']), npres(n) if n else 'Presentacions aviat', FLETXA)


def portada():
    darreres = ''.join(fila_ppt(p) for p in PRESENTACIONS[:5])
    amb = ''.join('<li><span class="amb-ic">%s</span><div><h3>%s</h3><p>%s</p></div></li>' % (icona(k, mida=22), t, d)
                  for k, t, d in AMBITS)
    cos = '''<section class="heroi"><div class="amp heroi-in">
  <div class="heroi-txt">
    <p class="avant">Batxillerat · Curs %s</p>
    <h1>Tecnologia i enginyeria</h1>
    <p class="lead">Els materials de classe de Tecnologia i enginyeria I i II: les presentacions que es projecten a l'aula, ordenades per curs i per tema, per tornar-hi sempre que calgui.</p>
    <p class="botons"><a class="boto" href="presentacions.html">Totes les presentacions %s</a><a class="boto alt" href="#cursos">Els cursos</a></p>
  </div>
  <aside class="destacat" aria-label="Darrera presentació">
    <p class="destacat-eti">Darrera presentació</p>
    <h2><a href="%s">%s</a></h2>
    <p>%s</p>
    <p class="destacat-meta">%s<time datetime="%s">%s</time></p>
  </aside>
</div></section>
<section class="sec" id="cursos"><div class="amp">
  <div class="sec-cap"><h2>Cursos</h2><p>Dues assignatures encadenades, una per curs de batxillerat.</p></div>
  <div class="cursos">%s%s</div>
</div></section>
<section class="sec"><div class="amp">
  <div class="sec-cap"><h2>Darreres presentacions</h2><p><a href="presentacions.html">Veure-les totes %s</a></p></div>
  <ul class="files">%s</ul>
</div></section>
<section class="sec sec-gris"><div class="amp">
  <div class="sec-cap"><h2>Què s'hi treballa</h2><p>Els blocs dels dos cursos, agrupats per àmbits.</p></div>
  <ul class="ambits">%s</ul>
</div></section>''' % (CURS_ESCOLAR, FLETXA, CA['url'], CA['titol'], CA['resum'], etiqueta_curs(CA), CA['data'], CA['data_txt'],
                       targeta_curs(CURSOS['1r-bat']), targeta_curs(CURSOS['2n-bat']), FLETXA, darreres, amb)
    return shell('index.html', 'Inici', cos)


def filtre():
    return ('<div class="filtre" role="group" aria-label="Filtra per curs"><button type="button" data-filtre="tots" aria-pressed="true">Tots</button>'
            '<button type="button" data-filtre="1r-bat" aria-pressed="false">1r BAT</button>'
            '<button type="button" data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>')


def presentacions():
    cos = '''<section class="cap-pag"><div class="amp">
  <h1>Presentacions</h1>
  <p class="lead">Totes les presentacions de classe, de la més recent a la més antiga. S'obren al navegador i es passen amb les fletxes del teclat o tocant la pantalla.</p>
  %s
</div></section>
<section class="sec sec-primera"><div class="amp"><div class="fitxes">%s</div></div></section>''' % (filtre(), totes(fitxa_ppt, fitxa_aviat))
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n', molles='<span aria-current="page">Presentacions</span>')


def curs(slug):
    c = CURSOS[slug]
    n = len(c['presentacions'])
    blocs = ''.join('<li%s><span class="num">%d</span><div><h3>%s</h3><p>%s</p>%s%s</div></li>' % (
        ' class="amb-ppt"' if i in c['actiu'] else '', b['n'], b['titol'], b['desc'], unitats(b),
        '<span class="marca-ppt">Amb presentació</span>' if i in c['actiu'] else '')
        for i, b in enumerate(c['blocs']))
    pres = ''.join(fitxa_ppt(p) for p in c['presentacions']) or fitxa_aviat(c)
    cos = '''<section class="cap-pag"><div class="amp">
  <p class="avant">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <dl class="dades"><div><dt>Blocs</dt><dd>%d</dd></div><div><dt>Presentacions</dt><dd>%s</dd></div><div><dt>Curs</dt><dd>%s</dd></div></dl>
</div></section>
<section class="sec sec-primera"><div class="amp">
  <div class="sec-cap"><h2>Presentacions</h2></div>
  <div class="fitxes">%s</div>
</div></section>
<section class="sec"><div class="amp">
  <div class="sec-cap"><h2>Blocs del curs</h2><p>L'itinerari de l'assignatura, bloc a bloc.</p></div>
  <ol class="blocs">%s</ol>
</div></section>''' % (c['nivell'], c['nom'], c['intro'], len(c['blocs']), n if n else 'Aviat', CURS_ESCOLAR, pres, blocs)
    return shell(slug + '.html', c['nom'], cos, molles='<span aria-current="page">%s</span>' % c['curs'])


def guia():
    secs = ''.join('<section class="sec g-sec" id="%s"><div class="amp"><div class="sec-cap"><h2>%s</h2></div>%s</div></section>'
                   % (s['id'], s['titol'], guia_cos(s)) for s in GUIA)
    cos = '''<section class="cap-pag"><div class="amp">
  <p class="avant">Tecnologia i enginyeria I i II</p>
  <h1>Guia de l'assignatura</h1>
  <p class="lead">%s</p>
  %s
</div></section>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos, molles='<span aria-current="page">Guia</span>')


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
