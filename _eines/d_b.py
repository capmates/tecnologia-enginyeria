"""Disseny B · Sala de control (panell industrial, sinòptic i instruments)."""
from comu import *

CURT = AMBIT_CURT
ADR = {'1r-bat': 'I', '2n-bat': 'Q'}


def shell(actual, titol, cos, extra=''):
    return cap(titol, 'estil.css') + (
        '<body>\n<a class="salta" href="#contingut">Salta al contingut</a>\n'
        '<div class="estat"><div class="estat-in"><span><i class="led verd"></i>En línia</span><span>Curs %s</span>'
        '<span class="amaga-m">%s</span></div></div>\n'
        '<header class="cap"><a class="marca" href="index.html"><span class="placa">TE</span><span>Tecnologia i enginyeria<small>Sala de control · Batxillerat</small></span></a>'
        '<nav class="menu" aria-label="Menú principal">%s</nav></header>\n'
        '<main id="contingut">\n%s\n</main>\n'
        '<footer class="peu"><div class="peu-in"><div class="placa-peu"><b>%s</b><span>%s</span></div>'
        '<div class="mono">TE I · TE II · %s</div><div class="mono"><a href="https://%s">%s</a></div></div></footer>\n'
        '%s</body>\n</html>\n') % (CURS_ESCOLAR, INSTITUT, menu(actual), cos, INSTITUT, ADRECA, CURS_ESCOLAR, WEB, WEB, extra)


def cargols():
    return '<i class="cg c1"></i><i class="cg c2"></i><i class="cg c3"></i><i class="cg c4"></i>'


def sinoptic():
    mig = (len(AMBITS) + 1) // 2          # nodes per costat
    ys = [int(round(210 + (j - (mig - 1) / 2.0) * (316.0 / max(mig - 1, 1)))) for j in range(mig)] if mig > 1 else [210]
    s = ['<svg class="sinoptic" viewBox="0 0 600 420" role="img" aria-label="Sinòptic dels àmbits de Tecnologia i enginyeria">']
    # canonades
    for idx, (k, t, d) in enumerate(AMBITS):
        esq = idx < mig
        y = ys[idx % mig]
        if esq:
            path = 'M182 %d H204 V210 H226' % y
        else:
            path = 'M418 %d H396 V210 H374' % y
        s.append('<path class="tub" d="%s"/><path class="flux%s" d="%s"/>' % (path, ' f2' if idx % 2 else '', path))
    s.append('<g class="nucli"><rect x="226" y="172" width="148" height="76" rx="6"/>'
             '<text x="300" y="203" text-anchor="middle" class="n1">Tecnologia</text>'
             '<text x="300" y="224" text-anchor="middle" class="n1">i enginyeria</text>'
             '<circle cx="364" cy="182" r="4" class="led-s verd"/></g>')
    for idx, (k, t, d) in enumerate(AMBITS):
        esq = idx < mig
        y = ys[idx % mig]
        x = 10 if esq else 418
        act = ' actiu' if k == CA['ambit'] else ''
        s.append('<g class="node%s" transform="translate(%d %d)"><rect width="172" height="48" rx="5"/>'
                 '<g transform="translate(12 12)" class="nic">%s</g><text x="46" y="29">%s</text>'
                 '<circle cx="158" cy="12" r="3.5" class="led-s %s"/></g>'
                 % (act, x, y - 24, ICONES[k].replace('<path', '<path fill="none"').replace('<circle', '<circle fill="none"').replace('<rect', '<rect fill="none"'),
                    CURT[k], 'verd' if act else 'off'))
    s.append('</svg>')
    return ''.join(s)


def instrument(etiq, val, maxim, unitat=''):
    ang = -90 + 180.0 * val / maxim
    ticks = ''.join('<line x1="60" y1="12" x2="60" y2="%d" transform="rotate(%g 60 62)"/>' % (20 if i % 2 == 0 else 17, -90 + i * 18)
                    for i in range(11))
    return ('<div class="instr">%s<svg viewBox="0 0 120 74" aria-hidden="true"><path class="arc" d="M10 62 A50 50 0 0 1 110 62"/>'
            '<path class="arc-ok" d="M80 18.7 A50 50 0 0 1 110 62"/><g class="ticks">%s</g>'
            '<g class="agulla" style="transform:rotate(%gdeg)"><line x1="60" y1="62" x2="60" y2="20"/></g><circle cx="60" cy="62" r="5" class="eix"/></svg>'
            '<div class="lectura"><b>%s</b><span>%s</span></div></div>') % (cargols(), ticks, ang, val, etiq + unitat)


def targeta_ppt(p, ch='01'):
    et = ''.join('<li><span>%s</span>%s</li>' % e for e in p['etapes'])
    return ('<article class="modul canal" data-curs="%s">%s<div class="canal-cap"><span class="codi">CH-%s</span><span class="estat-led"><i class="led verd"></i>Publicada</span></div>'
            '<div class="pantalla" aria-hidden="true"><svg viewBox="0 0 300 90" preserveAspectRatio="none"><path class="graella-p" d="M0 45H300M75 0V90M150 0V90M225 0V90"/>'
            '<path class="sen" d="M0 45 C18 5 38 5 56 45 S94 85 112 45 S150 5 168 45 S206 85 224 45 S262 5 280 45 S300 70 300 60"/></svg></div>'
            '<span class="eti">%s · %s</span><h3>%s</h3><p class="resum">%s</p><p>%s</p><ol class="etapes">%s</ol>'
            '<dl class="dades"><div><dt>Diapositives</dt><dd>%d</dd></div><div><dt>Data</dt><dd><time datetime="%s">%s</time></dd></div><div><dt>Bloc</dt><dd>%s</dd></div></dl>'
            '<a class="polsador verd" href="%s"><span class="cap-p"></span>Obre la presentació</a></article>'
            ) % (p['slug'], cargols(), ch, p['curs'], p['tema'], p['titol'], p['resum'], p['desc'], et, p['diapos'], p['data'],
                 p['data_curta'], p['bloc'], p['url'])


def targeta_aviat(c):
    return ('<article class="modul canal aviat" data-curs="%s">%s<div class="canal-cap"><span class="codi">CH-—</span><span class="estat-led"><i class="led ambre"></i>Aviat</span></div>'
            '<div class="pantalla apagada" aria-hidden="true"><span>Sense senyal</span></div>'
            '<span class="eti">%s · %s</span><h3>%s</h3><p>Les primeres presentacions d\'aquest curs s\'hi afegiran aviat. Mentrestant, pots consultar els blocs del curs.</p>'
            '<a class="polsador" href="%s.html"><span class="cap-p"></span>Veure el curs</a></article>') % (c['slug'], cargols(), c['curs'], c['nivell'], c['nom'], c['slug'])


def modul_curs(c):
    n = len(c['presentacions'])
    io = ''.join('<li><span class="adr">%s0.%d</span>%s%s</li>' % (ADR[c['slug']], i, b['titol'], ' <i class="led verd"></i>' if i in c['actiu'] else '')
                 for i, b in enumerate(c['blocs']))
    led = '<i class="led verd"></i>' + npres(n) if n else '<i class="led ambre parpelleja"></i>Aviat'
    return ('<article class="modul mcurs">%s<div class="mcap"><span class="codi">Mòdul TE-%s</span><span class="estat-led">%s</span></div>'
            '<h3>%s</h3><p class="niv">%s</p><p>%s</p><ul class="io">%s</ul>'
            '<a class="polsador%s" href="%s.html"><span class="cap-p"></span>Obre el mòdul</a></article>') % (
        cargols(), c['roma'], led, c['nom'], c['nivell'], c['intro'], io, ' verd' if n else '', c['slug'])


def portada():
    llista = ''.join('<li%s>%s<b>%s</b><span>%s</span></li>' % (' class="actiu"' if k == CA['ambit'] else '', icona(k), t, d) for k, t, d in AMBITS)
    cos = '''<section class="zona">
  <div class="modul heroi">%s
    <div class="heroi-txt">
      <span class="codi">Panell principal</span>
      <h1>Tecnologia i enginyeria</h1>
      <p class="lead">Les presentacions de classe de 1r i 2n de batxillerat, organitzades com un sistema: dos cursos, %s àmbits i un mateix objectiu, entendre com funcionen les màquines.</p>
      <div class="botons"><a class="polsador verd" href="presentacions.html"><span class="cap-p"></span>Presentacions</a><a class="polsador" href="#moduls"><span class="cap-p"></span>Els cursos</a></div>
    </div>
    <div class="heroi-sin">%s</div>
  </div>
  <div class="instruments">%s%s%s</div>
</section>
<section class="zona" id="moduls">
  <h2><span class="codi">Mòduls</span>Dos cursos</h2>
  <div class="moduls">%s%s</div>
</section>
<section class="zona">
  <h2><span class="codi">Canal actiu</span>Darrera presentació</h2>
  <div class="destacat">%s</div>
</section>
<section class="zona">
  <h2><span class="codi">Llegenda</span>Els àmbits del sistema</h2>
  <ul class="llegenda">%s</ul>
</section>''' % (cargols(), N_AMBITS, sinoptic(), instrument('Cursos', 2, 2), instrument('Àmbits', len(AMBITS), len(AMBITS)), instrument('Presentacions', len(PRESENTACIONS), max(10, len(PRESENTACIONS))),
                 modul_curs(CURSOS['1r-bat']), modul_curs(CURSOS['2n-bat']), targeta_ppt(CA, '%02d' % CA['n']), llista)
    return shell('index.html', 'Inici', cos)


def presentacions():
    cos = '''<section class="zona">
  <div class="modul cap-pag">%s<span class="codi">Registre de canals</span><h1>Presentacions</h1>
  <p class="lead">Totes les presentacions projectades a classe. S'obren al navegador i es controlen amb les fletxes del teclat o tocant la pantalla.</p>
  <div class="selector" role="group" aria-label="Filtra per curs"><span class="sel-eti">Curs</span><button data-filtre="tots" aria-pressed="true">Tots</button><button data-filtre="1r-bat" aria-pressed="false">1r BAT</button><button data-filtre="2n-bat" aria-pressed="false">2n BAT</button></div></div>
</section>
<section class="zona"><div class="canals">%s</div></section>''' % (cargols(), totes(lambda p: targeta_ppt(p, '%02d' % p['n']), targeta_aviat))
    return shell('presentacions.html', 'Presentacions', cos, FILTRE_JS + '\n')


def curs(slug):
    c = CURSOS[slug]
    n = len(c['presentacions'])
    brk = ''.join('<li class="intr%s"><span class="adr">%s0.%d</span><span class="palanca" aria-hidden="true"><i></i></span><b>%s</b><span class="d">%s</span>%s<span class="est">%s</span></li>'
                  % (' on' if i in c['actiu'] else '', ADR[slug], i, b['titol'], b['desc'], unitats(b),
                     'Amb presentació' if i in c['actiu'] else 'Properament')
                  for i, b in enumerate(c['blocs']))
    pres = ''.join(targeta_ppt(p, '%02d' % p['n']) for p in c['presentacions']) or targeta_aviat(c)
    cos = '''<section class="zona">
  <div class="modul cap-pag">%s<span class="codi">Mòdul TE-%s · %s</span><h1>%s</h1><p class="lead">%s</p>
  <div class="xips"><span class="xip">%d blocs</span><span class="xip">%s</span><span class="xip">Curs %s</span></div></div>
</section>
<section class="zona">
  <h2><span class="codi">Quadre</span>Blocs del curs</h2>
  <ol class="quadre">%s</ol>
</section>
<section class="zona">
  <h2><span class="codi">Canals</span>Presentacions del curs</h2>
  <div class="canals">%s</div>
</section>''' % (cargols(), c['roma'], c['curs'], c['nom'], c['intro'], len(c['blocs']),
                 ('<i class="led verd"></i>' + npres(n)) if n else '<i class="led ambre parpelleja"></i>Presentacions aviat',
                 CURS_ESCOLAR, brk, pres)
    return shell(slug + '.html', c['nom'], cos)


def guia():
    secs = ''.join('<section class="zona g-sec" id="%s"><h2><span class="codi">G-%02d</span>%s</h2><div class="modul g-mod">%s%s</div></section>'
                   % (s['id'], i + 1, s['titol'], cargols(), guia_cos(s)) for i, s in enumerate(GUIA))
    cos = '''<section class="zona">
  <div class="modul cap-pag">%s<span class="codi">Manual d'operació</span><h1>Guia de l'assignatura</h1><p class="lead">%s</p>%s</div>
</section>
%s''' % (cargols(), GUIA_INTRO, guia_index(), secs)
    return shell('guia.html', "Guia de l'assignatura", cos)


def render():
    return {'index.html': portada(), 'presentacions.html': presentacions(),
            '1r-bat.html': curs('1r-bat'), '2n-bat.html': curs('2n-bat'), 'guia.html': guia()}
