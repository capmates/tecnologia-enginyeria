# Web de Tecnologia i enginyeria I i II

Maqueta de web estàtica (HTML + CSS, sense CDN ni recursos externs) per a l'assignatura
«Tecnologia i enginyeria I i II» de l'Institut Escola Sant Pol de Mar. Imita l'aspecte dels
Google Sites públics de l'institut i funciona sense internet, també obrint `index.html` directament.
No conté dades d'alumnes.

## Afegir una presentació nova

**Per a un professor:** demana a Claude: *«Afegeix aquesta presentació a la web de tecno»*
(indica el fitxer, el títol, el curs i el tema).

**Per fer-ho a mà:**

```
python3 afegeix.py FITXER.html --titol "Títol" --curs "2n BAT" --tema "Tema" [--data AAAA-MM-DD]
```

- `--curs` ha de ser `1r BAT` o `2n BAT`.
- L'script copia l'HTML a `presentacions/<curs>/`, actualitza `presentacions/presentacions.json`
  i regenera `index.html`, `1r-bat.html`, `2n-bat.html` i `presentacions/index.html`.
- `python3 afegeix.py --regenera` només torna a generar les pàgines.
- Les pàgines generades no s'han d'editar a mà: es sobreescriuen. Els textos i l'aspecte són a
  `afegeix.py` (contingut) i `css/estil.css` (estil).
- Després, revisa el resultat obrint `index.html` al navegador i fes el commit.

## Publicació
La web és pública a **https://capmates.github.io/tecnologia-enginyeria/**
(repositori `capmates/tecnologia-enginyeria`, GitHub Pages des de `main` / arrel).
Per actualitzar-la: `afegeix.py`, revisar, `git add -A && git commit -m "..." && git push`.
GitHub Pages la torna a publicar en 1–2 minuts.

## Estructura

```
index.html                 portada
1r-bat.html, 2n-bat.html   pàgines de curs
presentacions/index.html   índex de targetes
presentacions/presentacions.json   dades de les presentacions
presentacions/<curs>/      les presentacions (HTML)
css/estil.css              estil
afegeix.py                 afegeix una presentació i regenera les pàgines
```

## Notes

- Les presentacions poden portar enllaços externs (p. ex. simuladors) i tipografies de Google Fonts:
  sense internet es veuen amb tipografia de reserva i aquells enllaços no s'obren.
- Pensat per a Chrome 79 o posterior (portàtils i pissarres del centre).
