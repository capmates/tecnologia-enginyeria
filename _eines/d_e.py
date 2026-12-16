"""Disseny E · Revista (editorial de ciència i tecnologia: capçalera de revista, portada, sumari i arxiu)."""
from comu import *


def shell(actual, titol, cos, gran=False, extra=''):
    mast = ('<div class="mast-gran"><a href="index.html">Tecnologia <em>i</em> enginyeria</a></div>' if gran else
            '<div class="mast-petit"><a href="index.html">Tecnologia <em>i</em> enginyeria</a></div>')
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<header class="cap"><div class="filet-sup"><span>Batxillerat</span><span>%s</span><span>Curs %s</span></div>%s'
        '<nav class="menu" aria-label="Menú principal">%s</nav></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-in"><div class="peu-mast">Tecnologia <em>i</em> enginyeria</div>'
        '<div><b>%s</b><span>%s</span><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (INSTITUT, CURS_ESCOLAR, mast, menu(actual), cos, INSTITUT, ADRECA, WEB, WEB, extra)


def il_fasor():
    # gravat: cercle amb fasor i projecció sinusoidal, amb ratllat
    linies = ''.join('<line x1="%d" y1="40" x2="%d" y2="360"/>' % (x, x) for x in range(52, 330, 8))
    return ('<svg class="gravat" viewBox="0 0 640 400" aria-hidden="true">'
            '<defs><clipPath id="cl"><circle cx="190" cy="200" r="138"/></clipPath></defs>'
            '<g class="ratlla" clip-path="url(#cl)">%s</g>'
            '<circle class="tr" cx="190" cy="200" r="138"/><circle class="tr fi" cx="190" cy="200" r="92"/>'
            '<path class="tr fi" d="M30 200H620M190 40V360"/>'
            '<path class="ona" d="M330 81 C 370 81 390 200 420 200 S 470 319 500 319 S 550 200 580 200 S 610 120 620 100"/>'
            '<path class="proj" d="M287 81H330"/>'
            '<line class="fasor" x1="190" y1="200" x2="287" y2="81"/><circle class="punta" cx="287" cy="81" r="7"/>'
            '<path class="tr fi" d="M240 200 A50 50 0 0 0 222 162"/><text x="250" y="180">ωt</text>'
            '</svg>')


def article_ppt(p, gran=False):
    et = ''.join('<li><i>%s</i>%s</li>' % (int(e[0]), e[1]) for e in p['etapes'])
    return ('<article class="art" data-curs="%s"><div class="art-data"><time datetime="%s">%s</time><span>%s</span></div>'
            '<div class="art-cos"><span class="cat">%s</span><h3><a href="%s">%s</a></h3><p class="deck">%s</p><p>%s</p>'
            '<ol class="capitols">%s</ol><p class="peu-art">%d diapositives · <a class="llegeix" href="%s">Obre la presentació →</a></p></div></article>') % (
        p['slug'], p['data'], p['data_txt'], p['curs'], p['tema'], p['url'], p['titol'], p['resum'], p['desc'], et, p['diapos'], p['url'])


def article_aviat(c):
    return ('<article class="art aviat" data-curs="%s"><div class="art-data"><span class="properament">Properament</span><span>%s</span></div>'
            '<div class="art-cos"><span class="cat">%s</span><h3>%s</h3><p class="deck">Les primeres presentacions d\'aquest curs arribaran aviat.</p>'
            '<p class="peu-art"><a class="llegeix" href="%s.html">Veure la secció del curs →</a></p></div></article>') % (c['slug'], c['curs'], c['nivell'], c['nom'], c['slug'])


def edicio():
    a, m = CA['data'].split('-')[:2]
    return '%s de %s' % (MESOS[int(m) - 1].capitalize(), a)


def tambe():
    # el curs que no surt a portada
    c = CURSOS['1r-bat'] if CA['slug'] == '2n-bat' else CURSOS['2n-bat']
    n = len(c['presentacions'])
    return ('<a href="%s.html"><span class="cat">%s</span><b>%s</b><span>%s</span></a>'
            % (c['slug'], c['curs'], c['nom'], (npres(n) + ' a la secció.') if n else 'Les primeres presentacions, aviat.'))


def sumari_cursos():
    out = []
    for i, c in enumerate((CURSOS['1r-bat'], CURSOS['2n-bat'])):
        n = len(c['presentacions'])
        out.append('<li><a href="%s.html"><span class="pg">%02d</span><span class="t">%s<small>%s · %d blocs · %s</small></span></a></li>'
                   % (c['slug'], i + 1, c['nom'], c['nivell'], len(c['blocs']), npres(n) if n else 'aviat'))
    return '\n    '.join(out)


def portada():
    amb = ''.join('<li><span class="n">%s</span>%s<h3>%s</h3><p>%s</p></li>' % (i + 1, icona(k), t, d) for i, (k, t, d) in enumerate(AMBITS))
    cos = '''<div class="edicio"><span>Número %d</span><span>%s</span><span>Presentacions de classe</span></div>
<section class="coberta">
  <div class="tema-portada">
    <span class="cat">A portada · %s</span>
    <h1><a href="%s">%s</a></h1>
    <p class="deck">%s</p>
    <p class="signa">%s · %d diapositives</p>
    <a class="boto" href="%s">Obre la presentació <span aria-hidden="true">→</span></a>
  </div>
  <figure class="il">%s<figcaption>Un fasor que gira i la sinusoide que dibuixa.</figcaption></figure>
  <aside class="tambe">
    <h2>També en aquest número</h2>
    %s
    <a href="#ambits"><span class="cat">Assignatura</span><b>%s àmbits, una sola mirada</b><span>Molt més que electricitat.</span></a>
    <a href="presentacions.html"><span class="cat">Arxiu</span><b>Totes les presentacions</b><span>Per curs i per tema.</span></a>
  </aside>
</section>
<section class="sec sumari">
  <h2 class="sec-tit">Sumari</h2>
  <ol>
    %s
    <li><a href="%s"><span class="pg">03</span><span class="t">%s<small>%s</small></span></a></li>
    <li><a href="presentacions.html"><span class="pg">04</span><span class="t">Arxiu de presentacions<small>Totes, per curs</small></span></a></li>
    <li><a href="guia.html"><span class="pg">05</span><span class="t">Guia de l'assignatura<small>Metodologia, avaluació, PAU i recursos</small></span></a></li>
  </ol>
</section>
<section class="sec" id="ambits">
  <h2 class="sec-tit">%s àmbits, una sola mirada</h2>
  <p class="entrada"><span class="caplletra">T</span>ecnologia i enginyeria és l'assignatura on les idees es converteixen en objectes que funcionen. Al llarg de dos cursos s'hi creuen l'energia, l'electricitat, els materials, la mecànica, el control i la programació: disciplines diferents que comparteixen una manera de pensar, la de qui dissenya, calcula, prova i torna a començar.</p>
  <ul class="ambits">%s</ul>
</section>''' % (len(PRESENTACIONS), edicio(), CA['curs'], CA['url'], CA['titular'], CA['entradeta'], CA['tema'], CA['diapos'], CA['url'],
       il_fasor(), tambe(), N_AMBITS.capitalize(), sumari_cursos(), CA['url'], CA['titol'], CA['subtitol'][:1].upper() + CA['subtitol'][1:] or CA['resum'], N_AMBITS.capitalize(), amb)
    return shell('index.html', 'Inici', cos, gran=True)


def presentacions():
    cos = '''<section class="sec cap-pag">
  <span class="cat">Hemeroteca</span>
  <h1>L'arxiu de <em>presentacions</em></h1>
  <p class="deck">Totes les presentacions de classe, de la més recent a la més antiga. S'obren al navegador i es passen amb les fletxes del teclat o tocant la pantalla.</p>
  <div class="filtre" role="group" aria-label="Filtra per curs"><button data-filtre="tots" aria-pressed="true">Tots els cursos</button><button data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div>
</section>
<section class="sec arxiu">%s</section>''' % totes(article_ppt, article_aviat)
    return shell('presentacions.html', 'Presentacions', cos, extra=FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    n = len(c['presentacions'])
    toc = ''.join('<li%s><span class="t">%s<small>%s</small>%s</span><span class="punts" aria-hidden="true"></span><span class="pg">%s</span></li>'
                  % (' class="act"' if i in c['actiu'] else '', b['titol'], b['desc'], unitats(b),
                     'Amb presentació' if i in c['actiu'] else '%02d' % b['n'])
                  for i, b in enumerate(c['blocs']))
    pres = ''.join(article_ppt(p) for p in c['presentacions']) or article_aviat(c)
    cos = '''<section class="sec obertura">
  <div class="roma" aria-hidden="true">%s</div>
  <div class="ob-txt">
    <span class="cat">Secció · %s</span>
    <h1>%s</h1>
    <p class="entrada"><span class="caplletra">%s</span>%s</p>
    <p class="signa">%d blocs · %s · Curs %s</p>
  </div>
</section>
<section class="sec">
  <h2 class="sec-tit">En aquesta secció</h2>
  <ol class="toc">%s</ol>
</section>
<section class="sec arxiu">
  <h2 class="sec-tit">Presentacions</h2>
  %s
</section>''' % (c['roma'], c['nivell'], c['nom'], c['intro'][0], c['intro'][1:], len(c['blocs']),
                 npres(n) if n else 'presentacions aviat', CURS_ESCOLAR, toc, pres)
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join('<section class="sec g-sec" id="%s"><h2 class="sec-tit">%s</h2>%s</section>'
                   % (s['id'], s['titol'], guia_cos(s)) for s in GUIA)
    cos = '''<section class="sec cap-pag">
  <span class="cat">Manual de l'alumne</span>
  <h1>Guia de <em>l'assignatura</em></h1>
  <p class="deck">%s</p>
  %s
</section>
%s''' % (GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
