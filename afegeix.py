#!/usr/bin/env python3
"""Afegeix una presentació a la web i regenera les pàgines.

Ús:
  python3 afegeix.py FITXER.html --titol "Corrent altern" --curs "2n BAT" \
      --tema "Electricitat: corrent altern" [--data AAAA-MM-DD]
  python3 afegeix.py --regenera        (només torna a generar les pàgines)

Copia l'HTML a presentacions/<curs>/, actualitza presentacions/presentacions.json
i regenera index.html, 1r-bat.html, 2n-bat.html i presentacions/index.html
(HTML estàtic: no cal fetch ni servidor).
"""
import argparse
import datetime
import html
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ARREL = Path(__file__).resolve().parent
JSON = ARREL / "presentacions" / "presentacions.json"
NOM = "Tecnologia i enginyeria I i II"
CURSOS = [  # (nom, slug, pàgina, títol de la pàgina de curs)
    ("1r BAT", "1r-bat", "1r-bat.html", "Tecnologia i enginyeria I"),
    ("2n BAT", "2n-bat", "2n-bat.html", "Tecnologia i enginyeria II"),
]
MESOS = ["gener", "febrer", "març", "abril", "maig", "juny", "juliol",
         "agost", "setembre", "octubre", "novembre", "desembre"]


def esc(s):
    return html.escape(str(s), quote=True)


def slug(text):
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def data_llarga(iso):
    try:
        d = datetime.date.fromisoformat(iso)
    except ValueError:
        return iso
    return f"{d.day} de {MESOS[d.month - 1]} de {d.year}"


def llegeix():
    if JSON.exists():
        return json.loads(JSON.read_text(encoding="utf-8"))
    return []


def desa(llista):
    JSON.parent.mkdir(parents=True, exist_ok=True)
    JSON.write_text(json.dumps(llista, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ---------- plantilla comuna ----------
def pagina(arrel, actual, titol, subtitol, cos, petita=False):
    """arrel: prefix relatiu a l'arrel ('' o '../'); actual: clau del menú actiu."""
    menu = [
        ("inici", "Inici", "index.html"),
        ("1r-bat", "Tecnologia i enginyeria I (1r BAT)", "1r-bat.html"),
        ("2n-bat", "Tecnologia i enginyeria II (2n BAT)", "2n-bat.html"),
        ("presentacions", "Presentacions", "presentacions/index.html"),
    ]
    actiu = ' aria-current="page"'
    enllacos = "\n".join(
        f'    <a class="enllac" href="{arrel}{h}"{actiu if k == actual else ""}>{esc(t)}</a>'
        for k, t, h in menu)
    sub = f"\n      <p>{esc(subtitol)}</p>" if subtitol else ""
    return f"""<!DOCTYPE html>
<html lang="ca">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(titol)} · {esc(NOM)}</title>
<link rel="stylesheet" href="{arrel}css/estil.css">
</head>
<body>
<header class="capcalera{' petita' if petita else ''}">
  <nav class="menu" aria-label="Menú principal">
    <a class="marca" href="{arrel}index.html">Tecnologia i enginyeria</a>
{enllacos}
  </nav>
  <div class="titol-pagina">
    <h1>{esc(titol)}</h1>{sub}
  </div>
</header>
<main>
{cos}
</main>
<footer class="peu">
  <div class="interior">
    <div>
      <strong>Institut Escola Sant Pol de Mar</strong>
      <p>Camp Balmanya, 08395 Sant Pol de Mar</p>
    </div>
    <div>
      <p>admin.ie@iesantpol.cat</p>
      <p>93 760 00 58</p>
      <p>iesantpol.cat</p>
    </div>
  </div>
</footer>
</body>
</html>
"""


def targeta(p, arrel_pres=""):
    fitxer = f"{arrel_pres}{p['fitxer']}"
    return f"""      <li class="targeta">
        <div class="cim"></div>
        <div class="cos">
          <h3>{esc(p['titol'])}</h3>
          <p><b>Curs:</b> {esc(p['curs'])}</p>
          <p><b>Tema:</b> {esc(p['tema'])}</p>
          <p><b>Data:</b> <time datetime="{esc(p['data'])}">{esc(data_llarga(p['data']))}</time></p>
        </div>
        <a class="boto" href="{esc(fitxer)}">Obre la presentació</a>
      </li>"""


def bloc_curs(nom, llista, arrel_pres):
    if not llista:
        return '    <p class="buit"><strong>Aviat</strong>Encara no hi ha cap presentació d\'aquest curs.</p>'
    cartes = "\n".join(targeta(p, arrel_pres) for p in llista)
    return f'    <ul class="targetes">\n{cartes}\n    </ul>'


def genera(llista):
    llista = sorted(llista, key=lambda p: (p["data"], p["titol"]), reverse=True)

    def del_curs(nom):
        return [p for p in llista if p["curs"] == nom]

    # Portada
    cos = f"""  <div class="contingut">
    <p class="lead">Materials de les assignatures de Tecnologia i enginyeria de batxillerat: Tecnologia i enginyeria I (1r BAT) i Tecnologia i enginyeria II (2n BAT).</p>
    <p>Aquí trobaràs les presentacions que es projecten a classe, ordenades per curs i per tema, per poder-les tornar a consultar quan vulguis.</p>
    <ul class="accessos">
      <li><a href="1r-bat.html"><strong>Tecnologia i enginyeria I</strong><span>1r de batxillerat</span></a></li>
      <li><a href="2n-bat.html"><strong>Tecnologia i enginyeria II</strong><span>2n de batxillerat</span></a></li>
      <li><a href="presentacions/index.html"><strong>Presentacions</strong><span>Índex de totes les presentacions</span></a></li>
    </ul>
  </div>"""
    (ARREL / "index.html").write_text(
        pagina("", "inici", NOM, "Institut Escola Sant Pol de Mar", cos), encoding="utf-8")

    # Pàgines de curs
    for nom, sl, pag, titol in CURSOS:
        cos = f"""  <h2 class="banda-grisa">{esc(nom)}</h2>
  <div class="contingut">
    <p>Pàgina de {esc(titol)} ({esc(nom)}). Aquí tens les presentacions del curs; l'índex complet és a <a href="presentacions/index.html">Presentacions</a>.</p>
    <h2>Presentacions</h2>
{bloc_curs(nom, del_curs(nom), "presentacions/")}
  </div>"""
        (ARREL / pag).write_text(
            pagina("", sl, titol, nom, cos, petita=True), encoding="utf-8")

    # Índex de presentacions
    parts = []
    for nom, sl, pag, titol in CURSOS:
        parts.append(f"""  <h2 class="banda-grisa" id="{sl}">{esc(nom)}</h2>
  <div class="contingut">
{bloc_curs(nom, del_curs(nom), "")}
  </div>""")
    cos = '  <h2 class="banda-negra">Per curs</h2>\n' + "\n".join(parts)
    (ARREL / "presentacions" / "index.html").write_text(
        pagina("../", "presentacions", "Presentacions", "Índex de presentacions per curs", cos, petita=True),
        encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Afegeix una presentació a la web i regenera les pàgines.")
    ap.add_argument("fitxer", nargs="?", help="presentació en HTML")
    ap.add_argument("--titol")
    ap.add_argument("--curs", help="p. ex. «2n BAT» o «1r BAT»")
    ap.add_argument("--tema")
    ap.add_argument("--data", default=datetime.date.today().isoformat(), help="AAAA-MM-DD (per defecte, avui)")
    ap.add_argument("--regenera", action="store_true", help="només regenera les pàgines")
    a = ap.parse_args()

    llista = llegeix()
    if not a.regenera:
        if not (a.fitxer and a.titol and a.curs and a.tema):
            ap.error("calen FITXER, --titol, --curs i --tema")
        origen = Path(a.fitxer).expanduser()
        if not origen.is_file():
            sys.exit(f"No existeix el fitxer: {origen}")
        noms_curs = [c[0] for c in CURSOS]
        if a.curs not in noms_curs:
            sys.exit(f"Curs desconegut «{a.curs}». Opcions: {', '.join(noms_curs)}")
        try:
            datetime.date.fromisoformat(a.data)
        except ValueError:
            sys.exit("La data ha de ser AAAA-MM-DD")
        sl = [c[1] for c in CURSOS if c[0] == a.curs][0]
        dest_dir = ARREL / "presentacions" / sl
        dest_dir.mkdir(parents=True, exist_ok=True)
        nom_fitxer = slug(origen.stem) + ".html"
        shutil.copyfile(origen, dest_dir / nom_fitxer)
        rel = f"{sl}/{nom_fitxer}"
        llista = [p for p in llista if p["fitxer"] != rel]  # reafegir = actualitzar
        llista.append({"titol": a.titol, "curs": a.curs, "tema": a.tema, "data": a.data, "fitxer": rel})
        desa(llista)
        print(f"Copiada a presentacions/{rel}")
    genera(llista)
    print("Pàgines regenerades.")


if __name__ == "__main__":
    main()
