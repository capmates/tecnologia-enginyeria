"""Descarrega tipografies de Google Fonts (OFL) a fonts/ i genera fonts.css local."""
import re, os, urllib.request

DEST = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'fonts')
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36'
FAM = [
    'Space+Grotesk:wght@300..700',
    'Inter:wght@400..700',
    'JetBrains+Mono:wght@400..700',
    'Chakra+Petch:wght@500;700',
    'IBM+Plex+Sans:wght@400;600',
    'IBM+Plex+Mono:wght@400;600',
    'Barlow+Condensed:wght@500;700',
    'Barlow:wght@400;600',
    'Bricolage+Grotesque:wght@400..800',
    'Space+Mono:wght@400;700',
    'Saira+Stencil+One',
    'Fraunces:ital,wght@0,300..900;1,300..900',
    'Public+Sans:wght@400..700',
    'Archivo:wght@400..900',
    'Source+Sans+3:wght@400..700',
]
KEEP = {'latin', 'latin-ext', 'greek'}
os.makedirs(DEST, exist_ok=True)

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=30).read()

out = ['/* Tipografies locals (Google Fonts, SIL Open Font License 1.1). Generat per fonts.py */']
for f in FAM:
    css = get('https://fonts.googleapis.com/css2?family=%s&display=swap' % f).decode()
    for sub, block in re.findall(r'/\* ([\w-]+) \*/\s*(@font-face \{.*?\})', css, re.S):
        if sub not in KEEP:
            continue
        fam = re.search(r"font-family: '([^']+)'", block).group(1)
        style = re.search(r'font-style: (\w+)', block).group(1)
        weight = re.search(r'font-weight: ([\d ]+);', block).group(1).strip().replace(' ', '-')
        url = re.search(r'url\((https://[^)]+\.woff2)\)', block).group(1)
        name = '%s-%s-%s-%s.woff2' % (fam.lower().replace(' ', '-'), style, weight, sub)
        path = os.path.join(DEST, name)
        if not os.path.exists(path):
            open(path, 'wb').write(get(url))
        out.append(block.replace(url, name))
open(os.path.join(DEST, 'fonts.css'), 'w').write('\n'.join(out) + '\n')
lic = get('https://raw.githubusercontent.com/google/fonts/main/ofl/spacegrotesk/OFL.txt')
open(os.path.join(DEST, 'OFL.txt'), 'wb').write(lic)
print(len(os.listdir(DEST)), 'fitxers')
