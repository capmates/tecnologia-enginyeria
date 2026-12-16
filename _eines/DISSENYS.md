# Dissenys de la web de Tecnologia i enginyeria

Vuit dissenys sobre el mateix contingut (`comu.py`, `guia_txt.py` i `presentacions/presentacions.json`),
cadascun amb les mateixes 5 pàgines (inici, 1r BAT, 2n BAT, presentacions i guia). Cada un és
una plantilla Python (`_eines/d_<x>.py`) i un full d'estil (`<x>/estil.css`). Tipografies locals a
`/fonts/` (Google Fonts, SIL Open Font License 1.1). Tots funcionen amb Chrome 79 i sense internet.

Per reaprofitar-ne un en un altre projecte: copia `<x>/estil.css`, les tipografies que fa servir
(i el seu bloc de `fonts/fonts.css`) i l'estructura HTML de `d_<x>.py`.

---

## Bàsic (per defecte)
- **Fitxers:** `_eines/d_basic.py`, `basic/estil.css`
- **Idea:** web de documentació o de departament, neta i atemporal. Gens temàtica: molt espai en blanc,
  jerarquia clara, files i targetes sòbries amb filets d'1 px, un sol color d'accent. Ritme vertical sobre 8 px
  (seccions de 80 px, 56 px al mòbil), amplada màxima 1120 px, mesura de text ≈ 40 em.
- **Tipografia:** Source Sans 3 (400–700), sola. Cos 18 px / 1,6 (17 px al mòbil); h1 52 px, h2 30 px.
- **Colors:** fons `#FFFFFF`, fons secundari `#F6F6F3`, filets `#E3E2DC` / `#D1D0C8`; text `#191B1D`,
  secundari `#4B4F54`, apagat `#6F737A`; accent verd petroli `#0B6B66` (fosc `#08524E`, suau `#E6F1F0`).
  Contrast de l'accent sobre blanc ≈ 6:1.
- **Peces:** botó ple / botó contorn, etiquetes de curs en càpsula, filtre segmentat, llista de files
  (data · títol · curs), fitxa de presentació amb columna de metadades, blocs numerats amb cercle.

## A · Oscil·loscopi
- **Fitxers:** `_eines/d_a.py`, `a/estil.css`, `a/ones.js` (ones animades de la portada)
- **Idea:** parteix de la presentació «Corrent altern»: pantalla d'oscil·loscopi fosca, quadrícula, ones
  trifàsiques animades, fasor que gira i lectura de freqüència.
- **Tipografia:** Space Grotesk (títols), Inter (text), JetBrains Mono (lectures).
- **Colors:** fons `#060A13` / `#0A1120`, text `#E9EEF8`; traces `#FFC24B` (tensió), `#3DE0FF` (corrent),
  `#FF5FA2` (potència), més `#FF8A5B`, `#8EA2FF`, `#4BE3A0`, `#B98CFF`.

## B · Sala de control
- **Fitxers:** `_eines/d_b.py`, `b/estil.css`
- **Idea:** panell industrial mat: mòduls cargolats, LEDs d'estat, sinòptic animat dels àmbits,
  instruments d'agulla i polsadors.
- **Tipografia:** Chakra Petch (títols), IBM Plex Sans (text), IBM Plex Mono (codis).
- **Colors:** fons `#16191D`, panells `#22262C` / `#2A2F36`, vores `#363C45`; text `#E7EAEE`;
  LEDs verd `#5BE38F`, ambre `#FFB020`, vermell `#FF5252`, blau `#59B8FF`.

## C · Plànol tècnic
- **Fitxers:** `_eines/d_c.py`, `c/estil.css`
- **Idea:** cianotípia i quadern d'enginyeria: full emmarcat amb regles de coordenades, cotes, línies de
  traç i punt, ratllat de secció, globus numerats, llista de peces i caixetí al peu.
- **Tipografia:** Barlow Condensed (títols), Barlow (text), IBM Plex Mono (cotes i rètols).
- **Colors:** blau `#0E3A6A` / `#0A2F58` / `#13497F`; línies blanques translúcides; text `#F2F7FF`;
  accent taronja `#FF9A3C`.

## D · Taller
- **Fitxers:** `_eines/d_d.py`, `d/estil.css`
- **Idea:** maker i fabricació: tauler perforat amb etiquetes penjades, cinta de pintor, estora de tall
  verda, cinta de perill i «ordres de treball» amb segell i codi de barres.
- **Tipografia:** Bricolage Grotesque (títols i text), Space Mono (etiquetes), Saira Stencil One (números).
- **Colors:** fusta `#B7874F`, kraft `#E6D5B5`, paper `#FAF6EE`, tinta `#1A1712`; taronja `#FF5A1F`,
  groc `#FFCF1F`, estora `#2C6A55`, blau `#2F5BD3`.

## E · Revista
- **Fitxers:** `_eines/d_e.py`, `e/estil.css`
- **Idea:** revista de divulgació científica: capçalera a tota amplada, portada amb titular, gravat
  ratllat del fasor, «també en aquest número», sumari, caplletres i arxiu (hemeroteca).
- **Tipografia:** Fraunces (titulars, cursives), Public Sans (text i rètols).
- **Colors:** paper `#F3EDE2` / `#EAE2D3`, tinta `#1C1A17`, secundari `#3F3A33`; vermell `#E2432A`.
- **Camps propis del JSON:** `titular` (amb `*cursiva*`) i `entradeta`.

## F · Manual tècnic
- **Fitxers:** `_eines/d_f.py`, `f/estil.css`
- **Idea:** minimalisme suís: retícula de 12 columnes visible, seccions numerades (1, 1.A, 3.2…),
  taules de registre, mòdul de quadres i un sol vermell.
- **Tipografia:** Archivo (títols i text), IBM Plex Mono (numeració).
- **Colors:** blanc `#FFFFFF`, grisos `#F2F2F0` / `#E3E3E0`, tinta `#111111`; vermell `#E4002B`.

## F2 · Manual tècnic · color per curs
- **Fitxers:** `_eines/d_f2.py` (fa servir la sortida de `d_f.py` i només la retoca), `f2/estil.css`
  (es carrega **després** de `../f/estil.css` i només hi canvia l'èmfasi).
- **Idea:** el mateix manual suís que F, però cada curs té el seu color d'èmfasi. F fa servir `var(--vermell)`
  per a tot l'accent; F2 redefineix aquesta variable segons on és cada peça:
  - **pàgina de curs** (`<body class="c-1r-bat">` / `c-2n-bat`): tot l'èmfasi (logo, menú actiu, números de
    secció, retícula, fitxes, botons) pren el color d'aquell curs;
  - **portada i presentacions**: el general (logo, menú, botó principal, números de secció, retícula) és
    **tinta**; cada targeta de curs, fitxa, fila del registre i el mòdul de la darrera presentació prenen
    el color del seu curs (`data-curs` o l'enllaç al curs). Al mòbil, cada fila del registre porta un filet
    de color (la columna «Curs» s'hi amaga).
  - **llegenda:** els números «1» i «2» del menú van en el color del curs a totes les pàgines; a la portada,
    sota la figura dels àmbits, ■ 1r BAT ■ 2n BAT; a presentacions, els quadrets del filtre fan de llegenda.
- **Colors:** 1r BAT blau cobalt `#0050B4` (7,5:1 sobre blanc, 6,7:1 sobre `#F2F2F0`);
  2n BAT el vermell de F `#E4002B` (4,9:1 sobre blanc). La resta, com F.
- **Per què:** el blau i el vermell purs són la parella clàssica del grafisme suís amb el negre i el blanc;
  tenen tons oposats (es distingeixen també amb daltonisme vermell-verd, perquè el blau és molt més fosc),
  i el blau, fosc i saturat, no es confon amb un enllaç de navegador ni amb un estat d'«OK» o d'avís
  (descartats el verd, el groc i el taronja). El vermell es manté a 2n BAT perquè és el color propi del sistema F.
- **Afegir un curs nou:** un `--c3` a `f2/estil.css` i una línia `.c-<slug>,[data-curs="<slug>"],…{--vermell:var(--c3)}`.

---

## Peces comunes a tots els dissenys
- **Unitats dels blocs** (`comu.unitats(b)`): `<ul class="unitats">` amb `.u-num` (U0, U5b…) i `.u-t`;
  les presentacions del bloc hi surten com a `li.u-ppt` amb enllaç.
- **Guia** (`guia_txt.guia_cos(s)`): `.guia` amb `.g-h`, `.g-p`, `.g-llista`, `.g-passos` (`.g-n`),
  `.g-avis` (avís ben visible, `role="note"`), `.g-taula`, `.g-enllacos` (`.g-nota`, `.g-url`), i l'índex `.g-index`.
  L'estructura és al final de cada `estil.css` (bloc «Unitats dels blocs i guia»); cada disseny hi posa colors i
  tipografia. A F2 l'avís va en tinta (el vermell hi vol dir 2n BAT).
- **Àmbits de la portada:** sis, derivats dels blocs dels dos cursos; les graelles són de 3 columnes
  (B: el sinòptic posa la meitat dels nodes a cada costat).

## Barra selectora (comuna)
- **Fitxers:** `comu/selector.css`, `comu/selector.js`; la insereix `genera.py` (no les plantilles).
- Barra fixa de 36 px (42 px al mòbil), gris fosc `#1D1F23`, tipografia del sistema. Aïllada del disseny
  amb `all: initial` i reserva el seu espai amb `padding-top` a `<html>`. Es pot amagar (×).
- Desa el disseny a `localStorage` (`disseny`, `sd-amagat`). Les claus poden portar xifres (`f2`).
