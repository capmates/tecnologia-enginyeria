"""Disseny F · Manual tècnic (minimalisme suís: retícula de 12 columnes, numeració de seccions, un sol vermell)."""
from comu import *


def shell(actual, titol, cos, extra=''):
    items = []
    for i, (href, txt) in enumerate(PAGINES):
        cur = ' aria-current="page" class="actiu"' if href == actual else ''
        items.append('<a href="%s"%s><span>%d</span>%s</a>' % (href, cur, i, txt))
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<header class="cap"><a class="marca" href="index.html"><span class="quadre">TE</span><span>Tecnologia i enginyeria<small>Manual de l\'assignatura · Batxillerat</small></span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-in"><div class="pc"><span class="mono">Centre</span><b>%s</b></div>'
        '<div class="pc"><span class="mono">Adreça</span>%s</div><div class="pc"><span class="mono">Curs</span>%s</div>'
        '<div class="pc"><span class="mono">Web</span><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (''.join(items), cos, INSTITUT, ADRECA, CURS_ESCOLAR, WEB, WEB, extra)


def modul_ambits():
    cel = ''.join('<li class="%s"><span class="mono">A%d</span>%s<b>%s</b></li>' % ('vermell' if k == CA['ambit'] else '', i + 1, icona(k), t)
                  for i, (k, t, d) in enumerate(AMBITS))
    return '<ul class="modul">%s</ul>' % cel


def bloc_ppt(p, num='3'):
    et = ''.join('<li><span class="mono">%s.%d</span>%s</li>' % (num, int(e[0]), e[1]) for e in p['etapes'])
    return ('<article class="ppt" data-curs="%s"><div class="ppt-meta"><dl><dt>Curs</dt><dd>%s</dd><dt>Bloc</dt><dd>%s</dd>'
            '<dt>Diapositives</dt><dd>%d</dd><dt>Data</dt><dd><time datetime="%s">%s</time></dd></dl></div>'
            '<div class="ppt-cos"><h3><a href="%s">%s</a></h3><p class="resum">%s</p><p>%s</p><ol class="etapes">%s</ol>'
            '<a class="boto" href="%s"><span>Obre la presentació</span><i aria-hidden="true">→</i></a></div></article>') % (
        p['slug'], p['curs'], p['bloc'], p['diapos'], p['data'], p['data_curta'], p['url'], p['titol'], p['resum'], p['desc'], et, p['url'])


def bloc_aviat(c):
    return ('<article class="ppt aviat" data-curs="%s"><div class="ppt-meta"><dl><dt>Curs</dt><dd>%s</dd><dt>Estat</dt><dd class="r">Aviat</dd></dl></div>'
            '<div class="ppt-cos"><h3>%s</h3><p>Les primeres presentacions d\'aquest curs s\'hi afegiran aviat. Mentrestant, pots consultar els blocs del curs.</p>'
            '<a class="boto buit" href="%s.html"><span>Veure el curs</span><i aria-hidden="true">→</i></a></div></article>') % (c['slug'], c['curs'], c['nom'], c['slug'])


def secc(num, titol, cos, id_=''):
    return ('<section class="secc"%s><div class="secc-cap"><span class="num">%s</span><h2>%s</h2></div><div class="secc-cos">%s</div></section>'
            % (' id="%s"' % id_ if id_ else '', num, titol, cos))


def portada():
    cursos = ''.join('<a class="curs" href="%s.html"><span class="gran">%s</span><h3>%s</h3><p>%s</p>'
                     '<dl><dt>Nivell</dt><dd>%s</dd><dt>Blocs</dt><dd>%d</dd><dt>Presentacions</dt><dd%s>%s</dd></dl><span class="fl">Obre →</span></a>'
                     % (c['slug'], c['curs'][:2], c['nom'], c['intro'], c['nivell'], len(c['blocs']),
                        '' if c['presentacions'] else ' class="r"', len(c['presentacions']) or 'Aviat')
                     for c in (CURSOS['1r-bat'], CURSOS['2n-bat']))
    amb = ''.join('<tr%s><td class="mono">A%d</td><td><b>%s</b></td><td>%s</td></tr>' % (' class="act"' if k == CA['ambit'] else '', i + 1, t, d)
                  for i, (k, t, d) in enumerate(AMBITS))
    cos = '''<section class="heroi">
  <div class="heroi-txt">
    <p class="mono sup">0 · Introducció</p>
    <h1>Tecnologia<br>i enginyeria</h1>
    <p class="lead">Materials de classe de Tecnologia i enginyeria I i II, al batxillerat de l'%s. Presentacions per projectar a l'aula i per repassar a casa.</p>
    <div class="botons"><a class="boto" href="presentacions.html"><span>Presentacions</span><i aria-hidden="true">→</i></a><a class="boto buit" href="#cursos"><span>Cursos</span><i aria-hidden="true">↓</i></a></div>
  </div>
  <div class="heroi-mod">%s<p class="mono peu-mod">Fig. 0 · %s àmbits. En vermell, el de la darrera presentació.</p></div>
</section>
%s
%s
%s''' % (INSTITUT, modul_ambits(), N_AMBITS.capitalize(),
         secc('1', 'Cursos', '<div class="cursos">%s</div>' % cursos, 'cursos'),
         secc('2', 'Darrera presentació', bloc_ppt(CA, '2')),
         secc('3', 'Àmbits', '<table class="taula"><thead><tr><th>Codi</th><th>Àmbit</th><th>Blocs</th></tr></thead><tbody>%s</tbody></table>' % amb))
    return shell('index.html', 'Inici', cos)


def presentacions():
    files = ''.join('<tr data-curs="%s"><td class="mono">P%d</td><td><a href="%s"><b>%s</b></a></td><td>%s</td><td>%s</td><td class="mono">%s</td><td>Publicada</td></tr>'
                    % (p['slug'], p['n'], p['url'], p['titol'], p['curs'], p['bloc'], p['data_curta']) for p in PRESENTACIONS)
    files += ''.join('<tr data-curs="%s"><td class="mono">—</td><td><b>%s</b></td><td>%s</td><td>—</td><td class="mono">—</td><td class="r">Aviat</td></tr>'
                     % (c['slug'], c['nom'], c['curs']) for c in CURSOS.values() if not c['presentacions'])
    filtre = ('<div class="filtre" role="group" aria-label="Filtra per curs"><button data-filtre="tots" aria-pressed="true">Tots</button>'
              '<button data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>')
    cos = '''<section class="cap-pag"><p class="mono sup">3 · Presentacions</p><h1>Presentacions</h1>
<p class="lead">Totes les presentacions de classe. S'obren al navegador i es passen amb les fletxes del teclat o tocant la pantalla.</p>%s</section>
%s
%s''' % (filtre,
         secc('3.1', 'Registre', '<table class="taula registre"><thead><tr><th>Núm.</th><th>Títol</th><th>Curs</th><th>Bloc</th><th>Data</th><th>Estat</th></tr></thead><tbody>%s</tbody></table>' % files),
         secc('3.2', 'Fitxes', totes(lambda p: bloc_ppt(p, 'P%d' % p['n']), bloc_aviat)))
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    num = '1' if slug == '1r-bat' else '2'
    n = len(c['presentacions'])
    bl = ''.join('<li%s><span class="mono">%s.%d</span><b>%s</b><span class="d">%s%s</span>%s</li>' % (
        ' class="act"' if i in c['actiu'] else '', num, b['n'], b['titol'], b['desc'], unitats(b),
        '<span class="mono r">Amb presentació</span>' if i in c['actiu'] else '<span></span>')
        for i, b in enumerate(c['blocs']))
    pres = ''.join(bloc_ppt(p, 'P%d' % p['n']) for p in c['presentacions']) or bloc_aviat(c)
    cos = '''<section class="cap-pag curs-cap"><span class="roma" aria-hidden="true">%s</span><p class="mono sup">%s · %s</p><h1>%s</h1>
<p class="lead">%s</p>
<dl class="fitxa"><dt>Nivell</dt><dd>%s</dd><dt>Blocs</dt><dd>%d</dd><dt>Presentacions</dt><dd%s>%s</dd><dt>Curs</dt><dd>%s</dd></dl></section>
%s
%s''' % (c['roma'], num, c['curs'], c['nom'], c['intro'], c['nivell'], len(c['blocs']), '' if n else ' class="r"', n or 'Aviat', CURS_ESCOLAR,
         secc(num + '.A', 'Blocs del curs', '<ol class="blocs">%s</ol>' % bl),
         secc(num + '.B', 'Presentacions', pres))
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join(secc('4.%d' % (i + 1), s['titol'], guia_cos(s), s['id']) for i, s in enumerate(GUIA))
    cos = '''<section class="cap-pag"><p class="mono sup">4 · Guia</p><h1>Guia de l'assignatura</h1>
<p class="lead">%s</p>%s</section>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
