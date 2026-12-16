# Miniatura do vídeo-teste (estilo canal 2: uma ideia só, LV 1 x LV 100, herói no centro com a luz mais forte atrás).
import os, re, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "estilos", "roblox-longo", "kit")))
from longo import VideoLongo, S16, K
P = K.P

def pose(svg, e, d):
    """Braços girados no ombro (e: esquerdo, d: direito, em graus) + reflexo brilhante no braço."""
    for cls, so, ang in (("braco-e", "40 152", e), ("braco-d", "200 152", d)):
        svg = svg.replace(f'<g class="{cls}" data-svg-origin="{so}">', f'<g class="{cls}" transform="rotate({ang} {so})">', 1)
    svg = re.sub(r'(<rect x="(16|180)" y="146" width="44" height="104" rx="12"[^>]*/>)',
                 lambda m: m.group(1) + f'<rect x="{int(m.group(2))+9}" y="156" width="9" height="58" rx="4.5" fill="#fff" opacity=".35"/>', svg)
    return svg.replace('<svg ', '<svg style="overflow:visible;width:100%;height:100%" ', 1).replace('<ellipse cx="120" cy="336"', '<ellipse opacity="0" cx="120" cy="336"', 1)

def adesivo(html, brilho="rgba(255,205,60,1)"):
    return f'<div style="width:100%;height:100%;filter:url(#contorno) drop-shadow(0 0 6px #fff) drop-shadow(0 0 16px {brilho}) drop-shadow(0 0 34px {brilho}) drop-shadow(0 0 70px {brilho})">{html}</div>'

def titulo(txt, px, grad, escuro, relevo):
    base = f"position:absolute;left:0;top:0;white-space:nowrap;font:400 {px}px/1 'Luckiest Guy';letter-spacing:2px;"
    return (f"<div style='position:relative;height:{px*1.02}px'>"
            f"<div style=\"{base}color:{relevo};-webkit-text-stroke:{px*.36:.0f}px {relevo};transform:translateY({px*.09:.0f}px)\">{txt}</div>"
            f"<div style=\"{base}color:#fff;-webkit-text-stroke:{px*.34:.0f}px #fff\">{txt}</div>"
            f"<div style=\"{base}color:{escuro};-webkit-text-stroke:{px*.15:.0f}px {escuro}\">{txt}</div>"
            f"<div style=\"{base}background:{grad};-webkit-background-clip:text;background-clip:text;color:transparent\">{txt}</div></div>")

def brilho(x, y, s, c="#fff"):
    return (f'<svg viewBox="-10 -10 20 20" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;overflow:visible;filter:drop-shadow(0 0 8px {c})">'
            f'<path d="M0 -10 Q 1 -1 10 0 Q 1 1 0 10 Q -1 1 -10 0 Q -1 -1 0 -10 Z" fill="{c}"/></svg>')


def lingua(svg):
    """Boca de espanto do kit com uma língua (elipse rosa) dentro, para a boca não ficar vazia."""
    o = '<ellipse cx="120" cy="118" rx="10" ry="13" fill="#7A1F2B" stroke="#2B2340" stroke-width="5"/>'
    assert o in svg
    return svg.replace(o, o + '<ellipse cx="120" cy="124" rx="6" ry="4" fill="#FF7A8A"/>')   # o svg tem uma boca por expressão: troca todas

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "roteiro")))
import pecas as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%">'
        '<feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
# fundo dividido: metade verde (LV 1, fácil) e metade roxo-vermelha (LV 100, perigo), corte diagonal; a torre 3D desfocada por baixo
obj('<img src="assets/fundo.jpg" style="width:100%;height:100%;object-fit:cover;filter:blur(14px) saturate(1.3);transform:scale(1.15)">', 960, 0, 1920, 1080)
obj(DEFS + '<div style="position:absolute;inset:0;background:linear-gradient(135deg,rgba(124,217,87,.82),rgba(60,190,90,.55));clip-path:polygon(0 0,58% 0,42% 100%,0 100%)"></div>'
    '<div style="position:absolute;inset:0;background:linear-gradient(135deg,rgba(214,35,154,.75),rgba(110,20,60,.9));clip-path:polygon(58% 0,100% 0,100% 100%,42% 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 55%, rgba(255,250,225,.30) 0 6deg, rgba(255,250,225,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 30% 44% at 50% 55%, rgba(255,255,240,.95), rgba(255,236,160,.5) 45%, rgba(255,236,160,0) 78%)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 80% at 50% 50%, rgba(0,0,0,0) 68%, rgba(20,10,60,.4))"></div>', 960, 0, 1920, 1080)
# esquerda: slime pequeno e bobo; direita: Banhammer gigante e bravo com o martelo
obj(adesivo(PC.SLIME("feliz"), "rgba(124,255,107,1)"), 230, 720, 300, 300)
obj(adesivo(PC.BANH("raiva"), "rgba(255,60,60,1)"), 1600, 300, 600, 640)
obj("<div style='width:100%;height:100%;transform:rotate(-25deg)'>" + adesivo(PC.MARTELO(), "rgba(255,210,31,1)") + "</div>", 1260, 330, 340, 340)
# herói no centro (noob), susto de braços para cima, segurando a meia Steve na frente
obj(adesivo(pose(lingua(P.boneco("rewind_noob", "mr", "susto")), 135, -135), "rgba(255,240,120,1)"), 960, 250, 720, 980)
obj(adesivo(PC.STEVE("feliz", -12), "rgba(120,240,255,1)"), 560, 640, 400, 400)
# textos: um número de cada lado (a ideia inteira em 2 palavras)
obj("<div style='transform:rotate(-5deg)'>" + titulo("LV 1", 190, "linear-gradient(#FFFFFF 10%, #E4FFD0 45%, #7CD957 100%)", "#1A4A10", "#0E2E08") + "</div>", 310, 70, 520)
obj("<div style='transform:rotate(5deg)'>" + titulo("LV 100", 190, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 1560, 40, 700)
obj(''.join(brilho(x, y, s) for x, y, s in ((560, 470, 60), (1320, 560, 46), (1180, 900, 38), (240, 520, 34), (820, 140, 40), (90, 880, 28))), 960, 0, 1920, 1080)
v.gravar(".")
