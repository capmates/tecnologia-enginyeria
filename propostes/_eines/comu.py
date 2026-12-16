"""Contingut comú de les 6 propostes de disseny (maquetes). Sense dades d'alumnes.

Els textos dels blocs de cada curs són descriptius i provisionals: cal validar-los amb
el professorat de Tecnologia abans de passar-los a la web definitiva.
"""
from math import cos, sin, pi

INSTITUT = 'Institut Escola Sant Pol de Mar'
ADRECA = 'Camp Balmanya, 08395 Sant Pol de Mar'
WEB = 'iesantpol.cat'
CURS_ESCOLAR = '2026-2027'
PPT = '../../presentacions/2n-bat/corrent-altern-v2.html'

PAGINES = [('index.html', 'Inici'), ('1r-bat.html', '1r BAT'), ('2n-bat.html', '2n BAT'),
           ('presentacions.html', 'Presentacions')]


def _engranatge(cx=12, cy=12, ro=10, ri=7.4, dents=8):
    n = dents * 4
    pts = []
    for k in range(n):
        a = 2 * pi * k / n
        r = ro if k % 4 in (1, 2) else ri
        pts.append('%.2f %.2f' % (cx + r * cos(a), cy + r * sin(a)))
    return '<path d="M%sZ"/><circle cx="%d" cy="%d" r="3"/>' % (' L'.join(pts), cx, cy)


ICONES = {
    'mecanica': _engranatge(),
    'materials': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 16.5l9 5 9-5"/>',
    'energia': '<path d="M5 20c-1-9 5-15 15-16 1 10-5 16-14 16"/><path d="M5 20l8-8"/>',
    'electronica': '<rect x="6" y="6" width="12" height="12" rx="1.5"/><rect x="10" y="10" width="4" height="4"/>'
                   '<path d="M9.5 2v4M14.5 2v4M9.5 18v4M14.5 18v4M2 9.5h4M2 14.5h4M18 9.5h4M18 14.5h4"/>',
    'control': '<path d="M3 21h9"/><path d="M7.5 21v-3"/><circle cx="7.5" cy="16" r="2"/><path d="M8.8 14.5l5.4-6"/>'
               '<circle cx="15.5" cy="7" r="2"/><path d="M17.2 8l3.3 3.5M20.5 11.5l-2 2M20.5 11.5l1 2.5"/>',
    'programacio': '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>',
    'fabricacio': '<circle cx="12" cy="12" r="7"/><circle cx="12" cy="12" r="1.6"/><path d="M12 1.5v5M12 17.5v5M1.5 12h5M17.5 12h5"/>',
    'cad': '<path d="M12 2.5l8.5 4.8v9.4L12 21.5l-8.5-4.8V7.3z"/><path d="M3.5 7.3l8.5 4.8 8.5-4.8M12 12.1v9.4"/>',
}


def icona(clau, cls='ic', mida=24):
    return ('<svg class="%s" width="%d" height="%d" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>'
            % (cls, mida, mida, ICONES[clau]))


AMBITS = [
    ('mecanica', 'Mecànica i màquines', 'Mecanismes, transmissions, motors i màquines tèrmiques.'),
    ('materials', 'Materials', 'Propietats, assajos i tractaments dels materials d\'enginyeria.'),
    ('energia', 'Energia i sostenibilitat', 'Fonts d\'energia, eficiència i impacte ambiental.'),
    ('electronica', 'Electricitat i electrònica', 'Corrent continu i altern, electrònica analògica i digital.'),
    ('control', 'Control i robòtica', 'Sensors, actuadors i sistemes automàtics que responen a l\'entorn.'),
    ('programacio', 'Programació', 'Algorismes, microcontroladors i tractament de dades.'),
    ('fabricacio', 'Disseny i fabricació digital', 'Del croquis al prototip: tall làser, CNC i prototipatge.'),
    ('cad', 'CAD i impressió 3D', 'Modelatge, plànols normalitzats i peces impreses.'),
]

CA = dict(
    titol='Corrent altern', curs='2n BAT', slug='2n-bat', tema='Electricitat: corrent altern',
    bloc='Sistemes elèctrics i electrònics', unitat='Circuits de corrent altern',
    data='2026-12-15', data_txt='15 de desembre de 2026', data_curta='15/12/2026', diapos=34,
    resum='Circuits R, L, C · Potències · Sistemes trifàsics',
    desc="De l'alternador als sistemes trifàsics: fasors, impedància, triangle de potències i "
         "correcció del factor de potència, amb simuladors i un repte final.",
    etapes=[('01', 'Generació i valors'), ('02', 'Fasors i complexos'), ('03', 'Receptors R, L, C'),
            ('04', 'Circuits RL, RC, RLC'), ('05', 'Potències i cos φ'), ('06', 'Sistemes trifàsics')],
    practica='Simuladors · Repte final · Formulari',
    url=PPT, ambit='electronica',
)

CURSOS = {
    '1r-bat': dict(
        slug='1r-bat', curs='1r BAT', nom='Tecnologia i enginyeria I', nivell='1r de batxillerat', roma='I',
        intro="Primer contacte amb l'enginyeria: com es dissenya, es calcula i es fabrica un objecte tècnic, "
              "des dels mecanismes fins als circuits i la programació.",
        blocs=[
            ('Projectes i disseny', 'Del problema al prototip: especificacions, croquis, planificació i documentació.'),
            ('Materials i fabricació', 'Propietats dels materials, assajos i tècniques de fabricació, també digitals.'),
            ('Sistemes mecànics', 'Transmissió i transformació del moviment, esforços i estructures.'),
            ('Sistemes elèctrics i electrònics', 'Circuits de corrent continu, magnituds i components bàsics.'),
            ('Programació i sistemes informàtics', 'Algorismes i programació de microcontroladors.'),
            ('Sistemes automàtics i robòtica', 'Sensors, actuadors i control per respondre a l\'entorn.'),
            ('Tecnologia sostenible', 'Energia, consum i impacte ambiental de les solucions tècniques.'),
        ],
        presentacions=[], actiu=None,
    ),
    '2n-bat': dict(
        slug='2n-bat', curs='2n BAT', nom='Tecnologia i enginyeria II', nivell='2n de batxillerat', roma='II',
        intro="Aprofundim en els sistemes de l'enginyeria: materials, màquines, corrent altern, "
              "control automàtic i sostenibilitat, amb la mirada posada en la PAU i en els estudis tècnics.",
        blocs=[
            ('Materials', 'Estructura interna, assajos i tractaments dels materials d\'enginyeria.'),
            ('Màquines i sistemes mecànics', 'Màquines tèrmiques, motors elèctrics, pneumàtica i hidràulica.'),
            ('Sistemes elèctrics i electrònics', 'Corrent altern, circuits RLC, potències, trifàsica i electrònica digital.'),
            ('Sistemes automàtics i de control', 'Llaç obert i tancat, diagrames de blocs i control programat.'),
            ('Tecnologia sostenible', 'Eficiència energètica i cicle de vida dels productes.'),
            ('Projectes d\'enginyeria', 'Un projecte complet, amb CAD i fabricació digital.'),
        ],
        presentacions=[CA], actiu=2,
    ),
}

PRESENTACIONS = [CA]


def menu(actual, cls_actiu='actiu'):
    out = []
    for href, txt in PAGINES:
        cur = ' aria-current="page" class="%s"' % cls_actiu if href == actual else ''
        out.append('<a href="%s"%s>%s</a>' % (href, cur, txt))
    return ''.join(out)


FILTRE_JS = """<script>
(function(){
  var bs=document.querySelectorAll('[data-filtre]'), cs=document.querySelectorAll('[data-curs]');
  for(var i=0;i<bs.length;i++){bs[i].addEventListener('click',function(){
    var f=this.getAttribute('data-filtre');
    for(var j=0;j<bs.length;j++){bs[j].setAttribute('aria-pressed',bs[j]===this?'true':'false');}
    for(var k=0;k<cs.length;k++){cs[k].hidden=!(f==='tots'||cs[k].getAttribute('data-curs')===f);}
  });}
})();
</script>"""


def cap(titol, css, extra_head=''):
    return ('<!DOCTYPE html>\n<html lang="ca">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s · Tecnologia i enginyeria · %s</title>\n'
            '<link rel="stylesheet" href="../fonts/fonts.css">\n<link rel="stylesheet" href="%s">\n%s</head>\n'
            % (titol, INSTITUT, css, extra_head))
