"""Foto de perfil (800×800) e banner (2560×1440) do RewindKid, versão 2 (2026-12-10).
Usa o padrão das miniaturas aprovadas: personagens com contorno branco de adesivo e halo neon, luz forte atrás
do herói, fundo de jogo detalhado (ilhas flutuantes desfocadas, raios), poses expressivas e título em relevo.
A versão 1 (perfil.py, banner.py, *.png) fica intacta.
Rodar da raiz:  PYTHONUTF8=1 python canal/rewindkid/arte_v2.py  → canal/rewindkid/perfil-v2.png e banner-v2.png"""
import math, os, re, subprocess, sys, tempfile
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[2]
for p in ("estilos/roblox-e-se/kit", "estilos/roblox-longo/kit", "videos/roblox-longo/noob-torre/roteiro"):
    sys.path.insert(0, str(RAIZ / p))
import personagens as P
import pecas as PC          # fundos de jogo (ilha_ceu) e Robux, do vídeo-teste aprovado
FONTES = (RAIZ / "estilos/roblox-e-se/kit/fontes").as_uri()
CHROME = os.environ.get("CHROME_PATH") or next((RAIZ.home() / ".cache/hyperframes/chrome").rglob("chrome-headless-shell.exe"))
C = "#2B2340"

# ---------- peças (mesmas regras de noob-torre/miniatura/montar.py)
def pose(svg, e, d):
    """Braços girados no ombro (graus) + reflexo brilhante no braço."""
    for cls, so, ang in (("braco-e", "40 152", e), ("braco-d", "200 152", d)):
        alvo = f'<g class="{cls}" data-svg-origin="{so}">'; assert alvo in svg
        svg = svg.replace(alvo, f'<g class="{cls}" transform="rotate({ang} {so})">', 1)
    svg = re.sub(r'(<rect x="(16|180)" y="146" width="44" height="104" rx="12"[^>]*/>)',
                 lambda m: m.group(1) + f'<rect x="{int(m.group(2))+9}" y="156" width="9" height="58" rx="4.5" fill="#fff" opacity=".35"/>', svg)
    return svg.replace('<svg ', '<svg style="overflow:visible;width:100%;height:100%" ', 1).replace('<ellipse cx="120" cy="336"', '<ellipse opacity="0" cx="120" cy="336"', 1)

def adesivo(html, brilho):
    return (f'<div style="width:100%;height:100%;filter:url(#contorno) drop-shadow(0 0 6px #fff) drop-shadow(0 0 16px {brilho}) '
            f'drop-shadow(0 0 34px {brilho}) drop-shadow(0 0 60px {brilho})">{html}</div>')

def caixa(html, x, y, w, h, z=5, rot=0):
    return f'<div style="position:absolute;left:{x - w/2:.0f}px;top:{y:.0f}px;width:{w:.0f}px;height:{h:.0f}px;z-index:{z};transform:rotate({rot}deg)">{html}</div>'

def boneco(quem, x, y_cabeca, h, expr, e=-12, d=12, chapeu=None, halo="rgba(255,240,120,1)", z=5):
    """Boneco inteiro com o topo do cabelo em y_cabeca; h = altura total (viewBox 280×380)."""
    w = h * 280 / 380
    return caixa(adesivo(pose(P.boneco(quem, f"b{quem}{x}", expr, chapeu), e, d), halo), x, y_cabeca - 0.02 * h, w, h, z)

def brilho(x, y, s, c="#fff"):
    return (f'<svg viewBox="-10 -10 20 20" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;overflow:visible;z-index:9;filter:drop-shadow(0 0 8px {c})">'
            f'<path d="M0 -10 Q 1 -1 10 0 Q 1 1 0 10 Q -1 1 -10 0 Q -1 -1 0 -10 Z" fill="{c}"/></svg>')

def fundo(cx, cy, blur=3, seed=3):
    """Ilhas do jogo desfocadas + raios + clarão no ponto (cx, cy) em %, + vinheta."""
    return (f'<div style="position:absolute;inset:-20px;filter:blur({blur}px) saturate(1.15)">{PC.ilha_ceu(seed=seed, desfoque=0)}</div>'
            f'<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at {cx}% {cy}%, rgba(255,250,225,.28) 0 6deg, rgba(255,250,225,0) 6deg 14deg)"></div>'
            f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 34% 48% at {cx}% {cy}%, rgba(255,255,240,.95), rgba(255,236,160,.55) 45%, rgba(255,236,160,0) 80%)"></div>'
            f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 85% 85% at 50% 50%, rgba(0,0,0,0) 62%, rgba(20,10,60,.4))"></div>')

def logo(px, cx, cy, W, H):
    """REWIND (ciano) KID (dourado) em Luckiest Guy com relevo, contorno branco e ◄◄ na frente; em SVG para centralizar."""
    def camada(fill, stroke, sw, dy=0):
        return (f'<text x="{cx + px*0.42:.0f}" y="{cy + dy:.0f}" text-anchor="middle" font-family="Luckiest Guy" font-size="{px}" letter-spacing="3" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke">'
                f'<tspan fill="{fill if fill != "url(#gc)" else "url(#gc)"}">REWIND</tspan><tspan fill="{fill if fill != "url(#gc)" else "url(#go)"}">KID</tspan></text>')
    s, x0 = px / 100, cx - px * 2.95
    seta = lambda dx, f, st, sw, dy=0: (f'<path transform="translate({x0 + dx*s:.0f} {cy - px*0.36 + dy:.0f}) scale({s:.3f})" d="M70 0 L 0 40 L 70 80 Z M140 0 L 70 40 L 140 80 Z" '
                                        f'fill="{f}" stroke="{st}" stroke-width="{sw/s:.1f}" stroke-linejoin="round" paint-order="stroke"/>')
    return (f'<svg viewBox="0 0 {W} {H}" style="position:absolute;inset:0;z-index:8;overflow:visible"><defs>'
            f'<linearGradient id="gc" x1="0" y1="0" x2="0" y2="1"><stop offset=".1" stop-color="#E8FFFF"/><stop offset=".5" stop-color="#5FE6E6"/><stop offset="1" stop-color="#139CB0"/></linearGradient>'
            f'<linearGradient id="go" x1="0" y1="0" x2="0" y2="1"><stop offset=".05" stop-color="#FFF8C2"/><stop offset=".45" stop-color="#FFD43B"/><stop offset="1" stop-color="#F5960F"/></linearGradient></defs>'
            # sem a seta ◄◄ ao lado: no banner ela bate no Rewind; o ◄◄ já está no peito dele e na faixa de baixo
            + camada("#160F2A", "#160F2A", px * .36, px * .09) + camada("#fff", "#fff", px * .34) + camada("url(#gc)", C, px * .14)
            + '</svg>')

DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%">'
        '<feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')

def pagina(W, H, corpo):
    return (f'<html><head><meta charset="utf-8"><style>'
            f'@font-face{{font-family:"Luckiest Guy";src:url("{FONTES}/luckiest-guy-latin-400-normal.woff2")}}'
            f'@font-face{{font-family:"Fredoka";font-weight:700;src:url("{FONTES}/fredoka-latin-700-normal.woff2")}}'
            f'body{{margin:0}}#c{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}</style></head>'
            f'<body><div id="c">{DEFS}{corpo}</div></body></html>')

# ---------- foto de perfil: o Rewind em close, alegre, braços para cima, halo ciano
def perfil():
    h = 1180
    corpo = fundo(50, 42, blur=2.5, seed=3)
    corpo += boneco("rewind", 400, 62, h, "feliz", e=162, d=-162, halo="rgba(95,230,230,1)")
    corpo += "".join(brilho(x, y, s) for x, y, s in ((92, 150, 46), (668, 120, 40), (700, 470, 30), (70, 520, 26)))
    return pagina(800, 800, corpo)

# ---------- banner: logo no centro (área segura do celular 1546×423), elenco expressivo dos dois lados
def banner():
    W, H, CX, CY = 2560, 1440, 1280, 720
    corpo = fundo(50, 50, blur=3, seed=5)
    corpo += logo(150, CX, CY + 20, W, H)
    corpo += (f'<div style="position:absolute;left:0;right:0;top:{CY + 90}px;text-align:center;z-index:8;font:700 54px Fredoka;color:#1C1A26">'
              f'<span style="background:#fff;border:8px solid #1C1A26;border-radius:60px;padding:6px 40px;box-shadow:0 8px 0 rgba(0,0,0,.25)">'
              f'Roblox stories <span style="color:#19C2C2">⏪</span> new videos every week</span></div>')
    corpo += boneco("rewind", 730, 470, 520, "feliz", e=165, d=-165, halo="rgba(95,230,230,1)", z=6)
    corpo += boneco("inverted", 1835, 470, 520, "confiante", e=-20, d=-165, halo="rgba(255,80,200,1)", z=6)
    lados = [("granny", 95, "estrela", 140, -140, "headset", "rgba(255,210,31,1)"), ("oops", 250, "espanto", 150, 20, None, "rgba(124,255,107,1)"),
             ("mia", 405, "feliz", 20, -150, None, "rgba(255,122,184,1)"),
             ("glitch", 2155, "gargalhada", 150, -150, None, "rgba(160,120,255,1)"), ("dad", 2310, "confiante", -10, -140, None, "rgba(255,170,60,1)"),
             ("mom", 2465, "serio", 10, -10, None, "rgba(255,90,80,1)")]
    corpo += "".join(boneco(q, x, 580, 360, ex, e, d, ch, halo, z=5) for q, x, ex, e, d, ch, halo in lados)
    robux = lambda x, y, w, r: f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px;z-index:4;transform:rotate({r}deg);filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))">{PC.ROBUX()}</div>'
    corpo += robux(920, 470, 90, -14) + robux(1560, 440, 80, 12) + robux(1000, 860, 70, 18) + robux(1480, 880, 74, -10)
    corpo += "".join(brilho(x, y, s) for x, y, s in ((880, 600, 44), (1700, 560, 40), (1120, 520, 30), (1420, 930, 30), (600, 520, 34), (1990, 520, 34)))
    return pagina(W, H, corpo)

def fotografar(html, W, H, saida):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f: f.write(html)
    subprocess.run([str(CHROME), "--headless", "--hide-scrollbars", "--force-device-scale-factor=1", f"--window-size={W},{H}",
                    "--virtual-time-budget=3000", f"--screenshot={saida}", Path(f.name).as_uri()], check=True, capture_output=True)

if __name__ == "__main__":
    pasta = Path(__file__).parent
    fotografar(perfil(), 800, 800, pasta / "perfil-v2.png")
    fotografar(banner(), 2560, 1440, pasta / "banner-v2.png")
    print("ok")
