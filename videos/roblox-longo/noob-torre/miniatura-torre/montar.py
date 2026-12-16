# Miniatura com a TORRE no centro (2026-12-12): herói apavorado embaixo, torre subindo em perspectiva, chefão no topo, LEVEL 1 → 100.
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
C2 = "#2B2340"
# fundo: noite roxa do topo da torre, raios saindo de trás do chefão, clarão no alto e escuro embaixo
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.25)">' + PC.torre_noite(seed=9) + '</div>'
    '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,150,255,.75),rgba(60,120,255,.35) 38%,rgba(0,0,0,0) 60%,rgba(214,35,60,.35))"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 64% 28%, rgba(255,240,200,.20) 0 6deg, rgba(255,240,200,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 34% 52% at 64% 28%, rgba(255,225,150,.95), rgba(255,120,80,.5) 50%, rgba(255,90,60,0) 85%)"></div>', 960, 0, 1920, 1080)

def torre():
    """Torre maciça de blocos: cada andar tem parede colorida, janelas acesas e beiral com pinos; mais larga embaixo."""
    cores = [("#7CD957", "#4FA83A"), ("#36C8FF", "#1B8FD0"), ("#FFD21F", "#E09A10"), ("#FF8A1F", "#D05F0A"), ("#FF4A4A", "#B81F3A")]
    h, y = "", 1120.0
    for i, (cor, par) in enumerate(cores):
        k = 1 - i * 0.12                        # cada andar mais alto é menor
        w, alt, vao = 300 * k, 40 * k, 130 * k
        y -= alt + vao
        h += f'<rect x="{-w*.84:.0f}" y="{y+alt-6:.0f}" width="{w*1.68:.0f}" height="{vao+12:.0f}" fill="{par}" stroke="{C2}" stroke-width="10"/>'
        h += f'<rect x="{w*.5:.0f}" y="{y+alt:.0f}" width="{w*.32:.0f}" height="{vao:.0f}" fill="{C2}" opacity=".22"/>'
        for j in (-1, 0, 1): h += f'<rect x="{j*w*.5-26*k:.0f}" y="{y+alt+28*k:.0f}" width="{52*k:.0f}" height="{66*k:.0f}" rx="{20*k:.0f}" fill="#FFF3A8" stroke="{C2}" stroke-width="8"/>'
        for p in range(6): h += f'<rect x="{-w + w*2*(p+.5)/6 - 26*k:.0f}" y="{y-17*k:.0f}" width="{52*k:.0f}" height="{24*k:.0f}" rx="6" fill="{cor}" stroke="{C2}" stroke-width="8"/>'
        h += f'<rect x="{-w:.0f}" y="{y:.0f}" width="{2*w:.0f}" height="{alt:.0f}" rx="12" fill="{cor}" stroke="{C2}" stroke-width="10"/>'
        h += f'<rect x="{-w+14:.0f}" y="{y+8:.0f}" width="{2*w-28:.0f}" height="{alt*.24:.0f}" rx="5" fill="#fff" opacity=".45"/>'
    return f'<svg viewBox="-400 0 800 1080" style="width:100%;height:100%;overflow:visible">{h}</svg>', y
svg, topo = torre()
TX = 1190
# chefão em cima da torre, atrás do último andar
olho = '<rect x="58" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/><rect x="108" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/>'
assert olho in PC.BANH("raiva")
obj(adesivo(PC.BANH("raiva").replace(olho, '<polygon points="56,66 94,82 94,94 56,94" fill="#FF3B3B"/><polygon points="106,82 144,66 144,94 106,94" fill="#FF3B3B"/>'), "rgba(255,60,60,1)"), TX, topo - 375, 480, 510)
obj(adesivo(svg, "rgba(255,205,60,.55)"), TX, 0, 800, 1080)
obj(adesivo(PC.SLIME("feliz"), "rgba(124,255,107,1)"), 1560, 850, 230, 230)
def medo(svg):
    """Boca de grito virada para baixo (arco em cima, base reta): lê como pavor, não como alegria."""
    a = 'M98 104 Q 120 98 142 104 Q 146 138 120 142 Q 94 138 98 104 Z'; b = 'M106 130 Q 120 124 134 130 Q 128 140 112 138 Z'
    assert a in svg and b in svg
    return svg.replace(a, 'M94 134 Q 98 98 120 98 Q 142 98 146 134 Q 146 146 120 146 Q 94 146 94 134 Z').replace(b, 'M104 140 Q 120 128 136 140 Q 130 145 110 145 Z')
# herói em close à esquerda
obj(adesivo(pose(medo(P.boneco("rewind_noob", "mr", "grito")), 150, -150), "rgba(255,240,120,1)"), 440, 130, 960, 1303)
HE, HK = 440, 960 / 1060
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HE} 130) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1185, 500, 2.2), (720, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
def nivel(n, grad, escuro, relevo, rot):
    return (f"<div style='transform:rotate({rot}deg)'>" + titulo("LEVEL", 110, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A")
            + "<div style='height:8px'></div>" + titulo(n, 230, grad, escuro, relevo) + "</div>")
obj(nivel("1", "linear-gradient(#FFFFFF 10%, #E4FFD0 45%, #7CD957 100%)", "#1A4A10", "#0E2E08", 5), 1690, 520, 400)
obj(nivel("100", "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604", 5), 1650, 50, 480)
v.gravar(".")
