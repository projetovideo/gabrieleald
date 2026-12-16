"""Banner do RewindKid: 2560×1440, gerado em código com o elenco do kit.
Zonas do YouTube: a TV mostra tudo; o computador mostra a faixa 2560×423 do meio;
o celular só a área segura 1546×423. Logo e Rewind/Inverted ficam na área segura; o resto do elenco nas laterais.
Rodar: python3 canal/rewindkid/banner.py  → canal/rewindkid/banner.png"""
import math, subprocess, tempfile
from pathlib import Path
from perfil import P, KIT, CHROME

W, H = 2560, 1440
CX, CY = W // 2, H // 2

def raios(c1, c2, n=36):
    R = 3000
    f = "".join(f'<path d="M{CX} {CY} L {CX+R*math.cos(a):.0f} {CY+R*math.sin(a):.0f} L {CX+R*math.cos(a+math.pi/n):.0f} {CY+R*math.sin(a+math.pi/n):.0f} Z" fill="{c2}"/>'
                for a in (2*math.pi*k/n for k in range(n)))
    return f'<svg viewBox="0 0 {W} {H}" style="position:absolute;inset:0"><rect width="{W}" height="{H}" fill="{c1}"/>{f}</svg>'

# (quem, centro x, altura, expressão, chapéu); a base dos bonecos fica na borda de baixo da faixa de 423 px
ELENCO = [
    ("granny", 115, 300, "feliz", "headset"), ("mom", 270, 300, "serio", None), ("oops", 425, 300, "espanto", None),
    ("rewind", 670, 400, "confiante", None), ("inverted", 1870, 400, "raiva", None),
    ("glitch", 2135, 300, "gargalhada", None), ("dad", 2290, 300, "confiante", None), ("mia", 2445, 300, "feliz", None),
]
BASE = CY + 211   # borda de baixo da faixa visível no computador

def html():
    bonecos = "".join(
        f'<div style="position:absolute;left:{x - h*280/380/2:.0f}px;top:{BASE - h:.0f}px;width:{h*280/380:.0f}px;height:{h}px">'
        f'{P.boneco(q, f"b{i}", e, c)}</div>' for i, (q, x, h, e, c) in enumerate(ELENCO))
    return f'''<html><head><style>
@font-face {{ font-family:"Fredoka"; font-weight:700; src:url("{KIT}/fontes/fredoka-latin-700-normal.woff2"); }}
body{{margin:0}} #c{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
#c svg{{width:100%;height:100%;overflow:visible}}
#sub{{position:absolute;left:0;right:0;top:{CY+60}px;text-align:center;font-family:Fredoka;font-weight:700;font-size:58px;color:#1C1A26}}
#sub span{{background:#fff;border:8px solid #1C1A26;border-radius:60px;padding:4px 36px}}
</style></head><body><div id="c">{raios("#FFD21F", "#FFE36B")}{bonecos}
<svg viewBox="0 0 {W} {H}" style="position:absolute;inset:0">
<g transform="translate({CX} {CY})" stroke="#1C1A26" stroke-width="16" stroke-linejoin="round" paint-order="stroke">
<path d="M-385 -100 L -460 -48 L -385 4 Z M-310 -100 L -385 -48 L -310 4 Z" fill="#fff"/>
<text x="45" y="0" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="128" fill="#19C2C2">REWIND<tspan fill="#fff">KID</tspan></text>
</g></svg>
<div class="t" id="sub"><span>New Shorts every day ⏪</span></div></div></body></html>'''

if __name__ == "__main__":
    saida = Path(__file__).parent / "banner.png"
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f: f.write(html())
    subprocess.run([CHROME, "--headless", "--no-sandbox", "--hide-scrollbars", f"--window-size={W},{H}",
                    f"--screenshot={saida}", f"file://{f.name}"], check=True, capture_output=True)
