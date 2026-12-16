# Miniatura do elevador (v2): elevador caindo torto com a turma, sombra nº 6 no teto, herói apertando o botão. v1 (só o botão) em montar-v1.py.
import math, os, re, sys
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
def medo(svg):
    """Boca de grito virada para baixo (arco em cima, base reta): lê como pavor, não como alegria."""
    a = 'M98 104 Q 120 98 142 104 Q 146 138 120 142 Q 94 138 98 104 Z'; b = 'M106 130 Q 120 124 134 130 Q 128 140 112 138 Z'
    assert a in svg and b in svg
    return svg.replace(a, 'M94 134 Q 98 98 120 98 Q 142 98 146 134 Q 146 146 120 146 Q 94 146 94 134 Z').replace(b, 'M104 140 Q 120 128 136 140 Q 130 145 110 145 Z')
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.3)">' + PC.S16._svg(
    '<rect width="1920" height="1080" fill="#2E2470"/>'
    + "".join(PC.r_(x, y, 150, 190, "#FFF1A8" if (x + y) % 3 else "#5A4BC0", 12, 6) for y in (70, 420, 770) for x in (40, 900, 1110, 1330, 1740))
    + "".join(PC.r_(-20, y, 1960, 46, k) for y, k in ((300, "#FF5DB1"), (650, "#36C8FF"), (1000, "#7CD957")))) + '</div>'
    '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(90,40,255,.25),rgba(255,60,120,.25) 45%,rgba(30,140,255,.7))"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 24% 46%, rgba(255,240,200,.22) 0 6deg, rgba(255,240,200,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 36% 64% at 24% 40%, rgba(255,225,120,.98), rgba(255,110,60,.6) 55%, rgba(255,60,60,0) 90%)"></div>', 960, 0, 1920, 1080)
# riscos de queda
obj('<svg viewBox="0 0 1920 1080" style="width:100%;height:100%">' + "".join(f'<rect x="{x}" y="{y}" width="12" height="{h}" rx="6" fill="#fff" opacity=".75"/>' for x, y, h in ((40, 60, 260), (120, 560, 200), (820, 480, 150), (700, 20, 130), (1130, 560, 130))) + '</svg>', 960, 0, 1920, 1080)

def elevador():
    """Cabine aberta vista de frente: cabos arrebentados, turma gritando dentro, sombra espiando por cima do teto."""
    mini = lambda q, x, y, w, i: (f'<foreignObject x="{x}" y="{y}" width="{w}" height="{w*1.36:.0f}" style="overflow:visible"><div xmlns="http://www.w3.org/1999/xhtml" style="width:{w}px;height:{w*1.36:.0f}px">'
                                  + pose(medo(P.boneco(q, f"t{i}", "grito")), 150, -150) + '</div></foreignObject>')
    cabo = lambda d: f'<path d="{d}" fill="none" stroke="{C2}" stroke-width="32" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#E6E6F2" stroke-width="17" stroke-linecap="round"/>'
    return ('<svg viewBox="0 0 700 760" style="width:100%;height:100%;overflow:visible">'
        + cabo("M90 100 V 20 q 8 -46 -34 -62") + cabo("M610 100 V 10 q -6 -50 40 -70")
        + PC.r_(20, 90, 660, 640, "#D99A2E", 24, 14) + PC.r_(66, 140, 568, 520, "#7A4A12", 8, 10) + PC.r_(76, 150, 548, 500, "#F7CE74", 6, 0)
        + "".join(f'<rect x="{x}" y="150" width="10" height="500" fill="#D99A2E"/>' for x in (205, 345, 485))
        + '<clipPath id="dentro"><rect x="72" y="146" width="556" height="508"/></clipPath><g clip-path="url(#dentro)">'
        + mini("granny", 60, 170, 290, 0) + mini("glitch", 350, 170, 290, 1) + mini("oops", 28, 375, 300, 2) + mini("mia", 268, 360, 300, 3) + '</g>'
        + PC.r_(0, 74, 700, 70, "#FFC81F", 18, 13) + PC.r_(0, 652, 700, 92, "#FFC81F", 18, 13) + f'<rect x="20" y="88" width="660" height="14" rx="7" fill="#fff" opacity=".5"/>'
        + '</svg>')
def sombra():
    """Sexto passageiro: só a silhueta da cabeça, com olhos acesos."""
    return (f'<svg viewBox="0 0 300 240" style="width:100%;height:100%;overflow:visible"><path d="M40 260 V 90 L 34 40 L 74 66 L 96 14 L 130 58 L 152 0 L 176 58 L 210 14 L 228 66 L 266 40 L 260 90 V 260 Z" fill="#120C28" stroke="#120C28" stroke-width="12" stroke-linejoin="round"/>'
            '<ellipse cx="105" cy="140" rx="34" ry="36" fill="#FFF36B"/><ellipse cx="195" cy="140" rx="34" ry="36" fill="#FFF36B"/><circle cx="114" cy="150" r="14" fill="#120C28"/><circle cx="204" cy="150" r="14" fill="#120C28"/></svg>')
EX = 405
obj('<div style="width:100%;height:100%;transform:rotate(-9deg)">' + adesivo(sombra(), "rgba(190,90,255,1)") + '</div>', EX - 62, 22, 330, 264)
obj('<div style="width:100%;height:100%;transform:rotate(-9deg)">' + adesivo(elevador(), "rgba(255,205,60,.35)") + '</div>', EX, 180, 750, 814)
# botão apertado pela mão do herói
obj('<svg viewBox="-100 -100 200 200" style="width:100%;height:100%;overflow:visible"><polygon fill="#FFF36B" stroke="#fff" stroke-width="5" points="' + " ".join(f"{(98 if k%2 else 66)*math.cos(k*math.pi/14):.0f},{(98 if k%2 else 66)*math.sin(k*math.pi/14):.0f}" for k in range(28)) + '"/></svg>', 850, 605, 540, 540)
obj(adesivo(PC.BOTAO_V(), "rgba(255,50,50,1)"), 850, 675, 395, 395)
# herói em close à direita: uma mão no botão, a outra para o alto
HX, HK = 1570, 1000 / 1060
obj(adesivo(pose(medo(P.boneco("rewind", "mr", "grito")), 80, -150), "rgba(120,235,255,.16)"), HX, 90, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HX} 90) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1185, 500, 2.2), (720, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(4deg)'>" + titulo("FLOOR", 110, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "<div style='height:8px'></div>"
    + titulo("100", 215, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 1030, 50, 450)
v.gravar(".")
