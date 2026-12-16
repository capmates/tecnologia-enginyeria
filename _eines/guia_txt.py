"""Guia de l'assignatura (pàgina guia.html de tots els dissenys): metodologia, avaluació, PAU i recursos.

Textos del Google Site de l'assignatura (pàgines Metodologia, Avaluació, Orientacions per a les PAU i Recursos),
revisats i polits. Sense dades d'alumnes ni adreces de correu. comu.py ho importa: els dissenys hi accedeixen
amb `from comu import *` (GUIA, GUIA_INTRO, guia_cos, guia_index).

Cada secció és una llista de peces:
  ('p', text) · ('h', subtítol) · ('ul', [ítems]) · ('passos', [(nom, text)]) · ('avis', títol, text)
  ('taula', [capçalera], [[cel·les]]) · ('enllacos', [(text, url, nota)])
Els textos poden portar <b> i entitats HTML; no s'escapen.
"""
import html, re

GUIA_INTRO = ("Com es treballa a Tecnologia i enginyeria I i II, com s'avalua, com era la PAU i on trobar "
              "recursos i simuladors per estudiar pel teu compte.")

GUIA = [
    dict(id='metodologia', titol='Metodologia', cos=[
        ('p', "La metodologia es basa en el <b>fer</b> de l'alumne, que aprèn a partir dels nombrosos recursos digitals "
              "que hi ha, validats pel professorat de l'Institut. El docent planifica i proposa les activitats segons "
              "els aprenentatges de cada alumne, l'acompanya i certifica els aprenentatges assolits."),
        ('h', 'Seqüència de cada unitat'),
        ('passos', [
            ('Resum', "A partir dels documents digitals que rep, l'alumne elabora el seu material d'estudi."),
            ('Investigació', "Seguint unes instruccions, investiga una situació i respon unes preguntes que acaben en "
                             "conclusions i discussió de resultats. Sempre que es pot, inclou treball experimental al "
                             "taller del centre o parteix de dades experimentals."),
            ('Debat', 'Debats a partir de situacions reals de la nostra societat.'),
            ('Activitats del llibre', 'Activitats del llibre de text.'),
            ('Activitats PAU', "Qüestions i problemes de les proves d'accés a la universitat relacionats amb la unitat."),
            ('Qüestionaris', 'Preguntes sobre els continguts treballats a la unitat.'),
            ('Esquema', "Per tancar la unitat, un esquema de tot el que s'hi ha treballat."),
            ('Prova', "Una prova de coneixements per validar el que s'ha après amb les activitats de la unitat."),
        ]),
        ('h', 'Pràctiques i projectes'),
        ('p', 'Als blocs de sistemes electrotècnics i de sistemes mecànics de 1r es fan pràctiques o petits projectes:'),
        ('ul', ['Instal·lacions elèctriques.', "Muntatge d'algun circuit elèctric o electrònic.",
                "Muntatge d'algun sistema mecànic accionat per motor.", 'Simulació de circuits.']),
        ('h', 'Material necessari'),
        ('ul', ['Un ordinador amb connexió a internet.', 'El correu electrònic del centre.', 'Una calculadora científica.',
                'El llibre de text i els continguts complementaris que el professorat publica al Classroom.']),
        ('p', "Alguns documents de treball són en anglès, la llengua original de la major part de la documentació tècnica."),
    ]),
    dict(id='avaluacio', titol='Avaluació', cos=[
        ('h', 'Cada trimestre'),
        ('taula', ['Què es valora', 'Pes'], [
            ["Prova o examen de final d'avaluació", '60 %'],
            ['Les altres activitats del trimestre: proves parcials, treballs, pràctiques, projectes, exercicis…', '40 %'],
        ]),
        ('p', "El professorat també té en compte l'actitud a classe, l'assistència i l'interès. D'acord amb la normativa "
              "del centre per al batxillerat, amb un <b>20 % de faltes injustificades</b> en una matèria i un trimestre "
              "es pot perdre el dret a ser avaluat."),
        ('h', 'Recuperació de les avaluacions'),
        ('p', "Si se suspèn una avaluació, es fa un examen de recuperació o altres activitats de recuperació, sobre una part "
              "o sobre tots els objectius de l'avaluació, segons decideixi el professorat. Els treballs, projectes o "
              "exercicis suspesos, o no lliurats sense justificació, s'han de repetir o fer en les condicions que digui "
              "el professorat."),
        ('h', 'Nota final del curs'),
        ('p', "L'avaluació és contínua. La nota final és la <b>mitjana aritmètica</b> de les avaluacions, arrodonida a "
              "l'alça si les dècimes són 0,5 o més, i es té en compte la progressió en l'adquisició de les competències."),
        ('h', 'Prova extraordinària'),
        ('p', "És una prova global de tot el curs (llevat de casos excepcionals, a criteri del departament), amb qüestions "
              "i activitats de la programació del curs. La matèria queda recuperada amb un <b>5</b>, i la nota màxima "
              "és un <b>6</b>."),
        ('h', 'Matèria pendent de 1r'),
        ('p', "Es recupera seguint les pautes del departament. Igual que a la prova extraordinària, s'aprova amb un 5 i "
              "la nota màxima és un 6."),
    ]),
    dict(id='pau', titol='Orientacions per a la PAU', cos=[
        ('avis', 'Comproveu-ho amb els models vigents',
         "L'estructura d'aquesta taula és la de l'examen de l'antiga matèria <b>Tecnologia industrial</b>. "
         "La matèria actual és <b>Tecnologia i enginyeria</b> i les PAU del 2025 i el 2026 ja tenen un altre format: "
         "consulteu sempre els models d'examen vigents abans de preparar-vos."),
        ('h', "Estructura de l'antic examen de Tecnologia industrial"),
        ('taula', ['Part', 'Contingut', 'Punts'], [
            ['1 · Qüestionari', '5 preguntes tipus test; les respostes errònies resten.', '2,5 de 10'],
            ['2 · Lògica digital', 'Un exercici de lògica binària.', '2,5 de 10'],
            ['3 · Exercicis', '2 exercicis a triar entre 4 (opció A o B).', '5 de 10'],
        ]),
        ('h', 'Enllaços per preparar la PAU'),
        ('enllacos', [
            ("Exàmens de la PAU de Tecnologia i enginyeria",
             'https://universitats.gencat.cat/ca/pau/models-examen-anys-anteriors/tecnologia-industrial/',
             'Generalitat de Catalunya (Canal Universitats). Els exàmens de les darreres convocatòries: el format actual.'),
            ('El nou batxillerat', 'https://projectes.xtec.cat/nou-curriculum/batxillerat/', 'XTEC. El currículum actual.'),
            ('Exàmens de selectivitat', 'https://examenselectivitat.cat/#/selectivitat/tecnologia-industrial',
             'examenselectivitat.cat. Exàmens antics de Tecnologia industrial.'),
            ('Exàmens de Tecnologia industrial (Catalunya)',
             'https://www.examenesdepau.com/examenes/catalunya/tecnologia-industrial/', 'examenesdepau.com. Exàmens antics.'),
            ('Apunts de batxillerat', 'https://seleactivitat.cat/apunts/', 'seleactivitat.cat.'),
            ('VICTEC', 'https://www.youtube.com/channel/UCz2j21PYA9GcR2E9w3ce9dA',
             'Canal de YouTube per preparar la selectivitat de tecnologia.'),
        ]),
    ]),
    dict(id='recursos', titol='Recursos i simuladors', cos=[
        ('h', 'Per estudiar pel teu compte'),
        ('enllacos', [
            ('Tecnologia industrial (IOC)', 'https://educaciodigital.cat/ioc-batx/moodle/course/view.php',
             "Curs d'autoformació de l'Institut Obert de Catalunya."),
            ('Tecno Bloc', 'http://www.tecnobloc.com/tecnologia-industrial-1/', 'Institut de Bellvitge. Tecnologia industrial I.'),
        ]),
        ('h', 'Simuladors'),
        ('enllacos', [
            ('PhET: circuits de corrent continu',
             'https://phet.colorado.edu/sims/html/circuit-construction-kit-dc/latest/circuit-construction-kit-dc_all.html',
             'Universitat de Colorado. Munta circuits i mesura tensions i intensitats.'),
            ('Logic.ly', 'https://logic.ly/demo', 'Portes lògiques i circuits digitals (versió de demostració).'),
            ('Logic Lab', 'http://www.neuroproductions.be/logic-lab/', 'Simulador de circuits lògics.'),
        ]),
        ('h', 'Currículum'),
        ('enllacos', [
            ('Currículum de batxillerat', 'http://xtec.gencat.cat/ca/curriculum/batxillerat/', 'XTEC.'),
        ]),
    ]),
]


def enllacos_guia():
    return [(e[0], e[1]) for s in GUIA for peca in s['cos'] if peca[0] == 'enllacos' for e in peca[1]]


def _url_curt(u):
    return re.sub(r'^https?://(www\.)?', '', u).split('/')[0]


def guia_cos(s, h='h3'):
    """HTML del cos d'una secció de la guia, amb classes neutres (g-…) que cada disseny estila al seu estil.css."""
    out = []
    for peca in s['cos']:
        t = peca[0]
        if t == 'p':
            out.append('<p class="g-p">%s</p>' % peca[1])
        elif t == 'h':
            out.append('<%s class="g-h">%s</%s>' % (h, peca[1], h))
        elif t == 'ul':
            out.append('<ul class="g-llista">%s</ul>' % ''.join('<li>%s</li>' % x for x in peca[1]))
        elif t == 'passos':
            out.append('<ol class="g-passos">%s</ol>' % ''.join(
                '<li><span class="g-n">%d</span><div><b>%s</b><span>%s</span></div></li>' % (i + 1, a, b)
                for i, (a, b) in enumerate(peca[1])))
        elif t == 'avis':
            out.append('<div class="g-avis" role="note"><p class="g-avis-t"><span class="g-avis-i" aria-hidden="true">!</span>'
                       '<b>Atenció:</b> %s</p><p>%s</p></div>' % (peca[1], peca[2]))
        elif t == 'taula':
            cap = ''.join('<th scope="col">%s</th>' % x for x in peca[1])
            files = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % x for x in fila) for fila in peca[2])
            out.append('<div class="g-taula-w"><table class="g-taula"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
                       % (cap, files))
        elif t == 'enllacos':
            out.append('<ul class="g-enllacos">%s</ul>' % ''.join(
                '<li><a href="%s" target="_blank" rel="noopener">%s <span class="g-ext" aria-hidden="true">↗</span></a>'
                '<span class="g-nota">%s</span><span class="g-url">%s</span></li>'
                % (html.escape(u, quote=True), txt, nota, html.escape(_url_curt(u))) for txt, u, nota in peca[1]))
        else:
            raise ValueError('Peça desconeguda a la guia: %r' % (t,))
    return '<div class="guia">%s</div>' % ''.join(out)


def guia_index(cls='g-index'):
    """Índex de la pàgina (enllaços a les quatre seccions)."""
    return '<nav class="%s" aria-label="En aquesta pàgina">%s</nav>' % (
        cls, ''.join('<a href="#%s">%s</a>' % (s['id'], s['titol']) for s in GUIA))
