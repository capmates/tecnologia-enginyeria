# Anàlisi de l'estil de la presentació «Corrent altern»

Font: `presentacions/2n-bat/corrent-altern-v2.html` (34 diapositives, escenari fix de 1600×900 escalat).
Captures: `p01.png` (portada), `s2.png` (quatre preguntes), `s5.png` (itinerari), `s9.png` (fasor), `s18.png` (circuit RLC).

## Tipografia
- **Space Grotesk** 500–700 per als títols (`h1` de portada a 168 px, interlineat .9, tracking −.045em).
- **Inter** 400–700 per al text; **JetBrains Mono** per a etiquetes («kicker»), lectures i peus, en majúscules amb espaiat .12–.2em.
- **STIX Two Text** per a les fórmules (amb fraccions i arrels fetes amb CSS).

## Paleta
- Fons nocturn `#060A13`, tinta `#E9EEF8`, text suau `#C3CCE0`, apagat `#8592AE`, línies `rgba(140,170,230,.16)`.
- Colors per magnitud: tensió `#FFC24B` (groc), corrent `#3DE0FF` (cian), potència `#FF5FA2` (rosa),
  R `#FF8A5B`, L `#8EA2FF`, C `#4BE3A0`, Q `#B98CFF`. El groc és també el color d'èmfasi (`em`).

## Fons i textura
- Dos degradats radials (cian a dalt a la dreta, groc a baix a l'esquerra) i una quadrícula de 40 px
  amb màscara el·líptica que l'esvaeix a les vores: aspecte de pantalla d'oscil·loscopi.
- Portada amb foto d'una torre elèctrica en blanc i negre, zoom lent i tres ones trifàsiques amb resplendor.

## Components
- **Targetes** de vidre (`rgba(16,25,46,.78)`, vora fina, radi 18 px, `backdrop-filter`).
- **Kicker** en mono cian amb una etiqueta numerada («02») en caixa translúcida.
- **Itinerari d'etapes**: graella 3×2 de targetes amb número gran perfilat (`-webkit-text-stroke`), icona SVG
  de colors, i marca «Hi éreu» a l'etapa actual; botó «Itinerari» fix a dalt a la dreta.
- **Fasors**: canvas amb sinusoides amb resplendor i el fasor que gira, sincronitzats.
- **Botons**: vora fina, fons gairebé transparent; actiu en cian ple. Controls lliscants amb polze blanc i halo.
- Xips amb punt lluminós, lectures en mono amb línia discontínua, barra de progrés en degradat groc→cian.

## Animació i to
- Entrades suaus (`translateY(18px)` → 0, corba `cubic-bezier(.2,.7,.2,1)`), fragments que apareixen pas a pas,
  traços SVG que es dibuixen. To: tècnic, nocturn, precís i una mica «de laboratori».

## Què en fem a les propostes
- **A · Oscil·loscopi** i **B · Sala de control** en surten directament (com a màxim dues de properes).
- **C–F** prenen altres mons de Tecnologia i enginyeria (plànol, taller, revista, manual suís), perquè l'estil
  de la presentació és molt d'electricitat i l'assignatura n'abasta molt més.
