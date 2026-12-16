# Propostes de disseny de la web (encàrrec de l'Adrià, 16/12/2026)

- Galeria: `propostes/index.html` → https://capmates.github.io/tecnologia-enginyeria/propostes/
- Sis maquetes a `a/` … `f/` (portada, presentacions, 2n BAT, 1r BAT), cadascuna amb el seu `estil.css`.
- Generades amb `python3 propostes/_eines/genera.py` (contingut comú a `_eines/comu.py`, una plantilla per proposta `d_X.py`).
  No editeu els HTML a mà: torneu a generar.
- Comprovació: `python3 propostes/_eines/comprova.py` (dept-captura, escriptori i mòbil) i
  `/srv/departament/.venv/bin/python propostes/_eines/miniatures.py` (miniatures i mida pissarra 1920×1080).
- Tipografies locals (OFL) a `fonts/`, baixades amb `_eines/fonts.py`.
- Pendent: que l'Adrià en triï una; validar els textos dels blocs de cada curs (són provisionals);
  després, portar-la a `afegeix.py` i `css/` de la web principal (encara no tocats).
