#!/usr/bin/env python3
"""Afegeix una presentació a la web i regenera les pàgines.

Ús:
  python3 afegeix.py FITXER.html --titol "Corrent altern" --curs "2n BAT" \
      --tema "Electricitat: corrent altern" [--data AAAA-MM-DD]
  python3 afegeix.py --regenera        (només torna a generar les pàgines)

Copia l'HTML a presentacions/<curs>/, actualitza presentacions/presentacions.json
i regenera tots els dissenys de la web (basic/, a/ … f/, f2/) amb _eines/genera.py.
Al JSON s'hi poden afegir a mà camps opcionals (resum, descripcio, etapes, bloc, ambit,
subtitol, titular, entradeta): vegeu _eines/comu.py. En tornar a afegir el mateix fitxer, es conserven.
"""
import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

ARREL = Path(__file__).resolve().parent
JSON = ARREL / "presentacions" / "presentacions.json"
CURSOS = [  # (nom, slug, pàgina, títol de la pàgina de curs)
    ("1r BAT", "1r-bat", "1r-bat.html", "Tecnologia i enginyeria I"),
    ("2n BAT", "2n-bat", "2n-bat.html", "Tecnologia i enginyeria II"),
]


def slug(text):
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def llegeix():
    if JSON.exists():
        return json.loads(JSON.read_text(encoding="utf-8"))
    return []


def desa(llista):
    JSON.parent.mkdir(parents=True, exist_ok=True)
    JSON.write_text(json.dumps(llista, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def genera():
    """Regenera els 8 dissenys i les redireccions de l'arrel (_eines/genera.py)."""
    r = subprocess.run([sys.executable, str(ARREL / "_eines" / "genera.py")])
    if r.returncode:
        sys.exit("Error en generar la web (mira el missatge de sobre).")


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
        abans = [p for p in llista if p["fitxer"] == rel]  # reafegir = actualitzar (conserva els camps opcionals)
        nova = dict(abans[0]) if abans else {}
        nova.update({"titol": a.titol, "curs": a.curs, "tema": a.tema, "data": a.data, "fitxer": rel})
        llista = [p for p in llista if p["fitxer"] != rel] + [nova]
        desa(llista)
        print(f"Copiada a presentacions/{rel}")
    genera()
    print("Web regenerada (tots els dissenys).")


if __name__ == "__main__":
    main()
