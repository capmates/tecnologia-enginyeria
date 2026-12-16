# Web de Tecnologia i enginyeria I i II

Web estàtica (HTML + CSS, sense CDN ni recursos externs) de l'assignatura «Tecnologia i enginyeria I i II»
de l'Institut Escola Sant Pol de Mar. Té **vuit dissenys** que es poden canviar en qualsevol moment
amb la barra de dalt de tot: **Bàsic** (per defecte) · A Oscil·loscopi · B Sala de control · C Plànol tècnic ·
D Taller · E Revista · F Manual tècnic · F2 Manual tècnic amb un color per curs. No conté dades d'alumnes.

Pública a **https://capmates.github.io/tecnologia-enginyeria/** (repositori `capmates/tecnologia-enginyeria`,
GitHub Pages des de `main` / arrel). Es torna a publicar sola 1–2 minuts després de cada `git push`.

## Afegir una presentació nova

**Per a un professor:** demana a Claude: *«Afegeix aquesta presentació a la web de tecno»*
(indica el fitxer, el títol, el curs i el tema).

**Per fer-ho a mà:**

```
python3 afegeix.py FITXER.html --titol "Títol" --curs "2n BAT" --tema "Tema" [--data AAAA-MM-DD]
python3 _eines/comprova.py --nomes presentacions      # captures + errors de JS (opcional però recomanat)
git add -A && git commit -m "Presentació: Títol" && git push
```

- `--curs` ha de ser `1r BAT` o `2n BAT`.
- L'script copia l'HTML a `presentacions/<curs>/`, l'apunta a `presentacions/presentacions.json`
  i regenera **els 8 dissenys** (crida `_eines/genera.py`).
- `python3 afegeix.py --regenera` (o `python3 _eines/genera.py`) només torna a generar les pàgines.
- Les presentacions **no** es tematitzen ni porten la barra, i el seu URL no canvia mai:
  `…/presentacions/<curs>/<fitxer>.html`.
- Per lluir més la presentació a les portades, al JSON s'hi poden afegir a mà camps opcionals:
  `resum`, `descripcio`, `etapes` (llista de textos), `bloc` (un dels blocs del curs, per marcar-lo),
  `ambit` (`mecanica`, `materials`, `energia`, `electronica`, `control`, `programacio`, `fabricacio`, `cad`),
  `subtitol`, `titular` (amb `*cursiva*`, per a la Revista), `entradeta`, `diapositives`
  (si no hi és, es compten soles). Si no hi són, es dedueixen del títol i el tema.
  En tornar a afegir el mateix fitxer amb `afegeix.py`, aquests camps es conserven.

## Enllaços i selector de disseny

- `/` (arrel) salta a la portada del disseny desat al navegador (per defecte, Bàsic).
- `/?disseny=e` obre un disseny concret (i el deixa desat): és l'enllaç per compartir. També `/e/` directament.
- Cada disseny és a la seva carpeta amb les mateixes pàgines: `index.html`, `1r-bat.html`, `2n-bat.html`,
  `presentacions.html`. En canviar de disseny, et quedes a la mateixa pàgina.
- Els URL antics (`/1r-bat.html`, `/2n-bat.html`, `/presentacions/index.html`) redirigeixen a la pàgina
  equivalent del disseny desat.
- La barra es pot amagar amb la `×` (queda un botó «Disseny» a baix a la dreta per tornar-la a mostrar).

## Estructura

```
index.html, 1r-bat.html, 2n-bat.html      redireccions (generades)
basic/ a/ b/ c/ d/ e/ f/ f2/               un disseny per carpeta: 4 pàgines HTML (generades) + estil.css (a mà)
comu/selector.css, comu/selector.js       barra selectora de disseny, comuna a tots
fonts/                                    tipografies locals (OFL) i fonts.css
presentacions/presentacions.json          dades de les presentacions
presentacions/<curs>/                     les presentacions (HTML)
presentacions/index.html                  redirecció (URL antic)
afegeix.py                                afegeix una presentació i regenera la web
_eines/                                   generador (no es publica: Jekyll ignora les carpetes amb _)
  genera.py      genera els 8 dissenys + redireccions
  comu.py        contingut comú (textos, cursos, blocs, àmbits, icones) i lectura del JSON
  d_<x>.py       plantilla de cada disseny (d_f2.py reutilitza d_f.py i ../f/estil.css)
  comprova.py    dept-captura de totes les pàgines (escriptori i mòbil) → captures/
  prova_selector.py  prova automàtica del selector (canvis de disseny, redireccions, ?disseny=)
  comprova_publicada.py  després del push: totes les pàgines publicades donen 200
  miniatures.py  captures a 1280×720 i 1920×1080 (pissarra)
  fonts.py       baixa les tipografies a fonts/
  DISSENYS.md    fitxa de cada disseny (per reaprofitar-los)
captures/                                 captures de comprovació (fora del git)
```

No editeu els HTML generats a mà: es sobreescriuen. Els textos són a `_eines/comu.py` i a cada `d_<x>.py`;
l'aspecte, a `<x>/estil.css`.

## Afegir un disseny nou

1. Crea `_eines/d_<clau>.py` amb una funció `render()` que torni un diccionari amb les 4 pàgines
   (`index.html`, `1r-bat.html`, `2n-bat.html`, `presentacions.html`). Fes servir `cap()`, `menu()`,
   `totes()`, `CURSOS`, `PRESENTACIONS`, `CA` (la darrera presentació) de `comu.py`; copia l'estructura de `d_basic.py`.
2. Crea `<clau>/estil.css`. Si cal una tipografia nova, afegeix-la a `_eines/fonts.py` i executa'l.
3. Afegeix `('<clau>', 'Lletra curta', 'Nom')` a `DISSENYS` de `_eines/comu.py` (el primer és el per defecte).
4. `python3 _eines/genera.py`, `python3 _eines/comprova.py <clau>` i
   `/srv/departament/.venv/bin/python _eines/prova_selector.py`. Mira les captures i fes el commit.
5. Afegeix-ne la fitxa a `_eines/DISSENYS.md`.

## Notes

- Pensat per a Chrome 79 o posterior (ordinadors i pissarres del centre): JavaScript ES5 i CSS sense
  `gap` en flex, `inset`, `:is()` ni `aspect-ratio`.
- El disseny triat es desa al navegador (`localStorage`); sense JavaScript, l'arrel obre el Bàsic.
- Les presentacions poden portar enllaços externs (p. ex. simuladors) i tipografies de Google Fonts:
  sense internet es veuen amb tipografia de reserva i aquells enllaços no s'obren.
- Els textos dels blocs de cada curs (a `comu.py`) són descriptius i provisionals: cal validar-los
  amb el professorat de Tecnologia.
