"""Foto de perfil do RewindKid: 800×800, gerada em código com o personagem do kit.
Rodar: python3 canal/rewindkid/perfil.py  → canal/rewindkid/perfil-*.png"""
import math, sys
from pathlib import Path
KIT = Path(__file__).resolve().parents[2] / "estilos/roblox-e-se/kit"
sys.path.insert(0, str(KIT))
import personagens as P
import subprocess, tempfile
CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"

def raios(c1, c2, n=18):
    fatias = []
    for k in range(n):
        a0, a1 = 2*math.pi*k/n, 2*math.pi*(k+.5)/n
        fatias.append(f'<path d="M400 400 L {400+800*math.cos(a0):.0f} {400+800*math.sin(a0):.0f} L {400+800*math.cos(a1):.0f} {400+800*math.sin(a1):.0f} Z" fill="{c2}"/>')
    return f'<svg viewBox="0 0 800 800" style="position:absolute;inset:0"><rect width="800" height="800" fill="{c1}"/>{"".join(fatias)}</svg>'

VARIANTES = {
    # nome: (fundo, faixa dos raios, expressão). O amarelo foi o que mais se destacou a 40–98 px.
    "final": ("#FFD21F", "#FFE36B", "confiante"),
    "roxo": ("#7A3CFF", "#9A6BFF", "confiante"),
}

def html(fundo, faixa, expr):
    rosto = P.rosto("rewind", "pf", expr)
    return f'''<html><head><style>
@font-face {{ font-family:"Fredoka"; font-weight:700; src:url("{KIT}/fontes/fredoka-latin-700-normal.woff2"); }}
body{{margin:0}} #c{{position:relative;width:800px;height:800px;overflow:hidden}}
#r{{position:absolute;left:115px;top:40px;width:570px;height:674px}} #r svg{{width:100%;height:100%;overflow:visible}}
</style></head><body><div id="c">{raios(fundo, faixa)}
<div id="r">{rosto}</div></div></body></html>'''

if __name__ == "__main__":
    pasta = Path(__file__).parent
    for nome, v in VARIANTES.items():
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f: f.write(html(*v))
        subprocess.run([CHROME, "--headless", "--no-sandbox", "--hide-scrollbars", "--window-size=800,800",
                        f"--screenshot={pasta / f'perfil-{nome}.png'}", f"file://{f.name}"], check=True, capture_output=True)
