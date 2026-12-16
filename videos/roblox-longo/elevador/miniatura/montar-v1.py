# Miniatura do elevador: botão vermelho gigante dentro do elevador, herói apavorado em close, olhos na portinhola. Base: noob-torre/miniatura-torre.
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
import fundos_elevador as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%">'
        '<feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
C2 = "#2B2340"
# fundo: cabine dourada do elevador, clarão vermelho saindo do botão
BX, BY = 1290, 560
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.2)">' + PC.cabine_vazia() + '</div>'
    '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(30,110,255,.8),rgba(60,90,255,.4) 36%,rgba(0,0,0,0) 58%,rgba(120,10,40,.45))"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 67% 54%, rgba(255,240,200,.28) 0 6deg, rgba(255,240,200,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 36% 60% at 67% 54%, rgba(255,90,60,.95), rgba(255,40,40,.45) 55%, rgba(255,40,40,0) 88%)"></div>', 960, 0, 1920, 1080)
# olhos na portinhola escura do teto
obj(adesivo(f'<svg viewBox="0 0 420 170" style="width:100%;height:100%;overflow:visible"><rect x="8" y="8" width="404" height="154" rx="22" fill="#0F0B22" stroke="#FFC81F" stroke-width="16"/>' + "".join(f'<circle cx="{x}" cy="88" r="46" fill="#fff"/><circle cx="{x-12}" cy="98" r="20" fill="{C2}"/>' for x in (140, 280)) + '</svg>', "rgba(140,90,255,.9)"), 1690, 40, 380, 154)
# botão gigante
obj(adesivo(PC.BOTAO_V(), "rgba(255,50,50,1)"), BX, 250, 700, 700)
def medo(svg):
    """Boca de grito virada para baixo (arco em cima, base reta): lê como pavor, não como alegria."""
    a = 'M98 104 Q 120 98 142 104 Q 146 138 120 142 Q 94 138 98 104 Z'; b = 'M106 130 Q 120 124 134 130 Q 128 140 112 138 Z'
    assert a in svg and b in svg
    return svg.replace(a, 'M94 134 Q 98 98 120 98 Q 142 98 146 134 Q 146 146 120 146 Q 94 146 94 134 Z').replace(b, 'M104 140 Q 120 128 136 140 Q 130 145 110 145 Z')
# herói em close à esquerda
obj(adesivo(pose(medo(P.boneco("rewind", "mr", "grito")), 150, -150), "rgba(255,240,120,1)"), 440, 60, 1060, 1439)
HE, HK = 440, 1060 / 1060
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HE} 60) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1185, 500, 2.2), (720, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-4deg)'>" + titulo("NEVER", 215, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "</div>", 1200, 40, 760)
obj("<div style='transform:rotate(-4deg)'>" + titulo("PRESS!", 265, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 1340, 735, 960)
v.gravar(".")
