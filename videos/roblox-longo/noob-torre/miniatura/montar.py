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
# fundo v2: cenário de jogo desenhado e detalhado (ilhas de dia à esquerda, torre de noite à direita), corte diagonal, luz forte atrás do herói
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.2)">'
    '<div style="position:absolute;inset:0;clip-path:polygon(0 0,58% 0,42% 100%,0 100%)">' + PC.ilha_ceu(seed=3, desfoque=0) + '</div>'
    '<div style="position:absolute;inset:0;clip-path:polygon(58% 0,100% 0,100% 100%,42% 100%)">' + PC.torre_noite(seed=9) + '</div></div>'
    '<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(124,217,87,.25),rgba(0,0,0,0) 40%,rgba(0,0,0,0) 60%,rgba(214,35,60,.35))"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 45%, rgba(255,250,225,.22) 0 6deg, rgba(255,250,225,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 34% 48% at 50% 45%, rgba(255,255,240,.95), rgba(255,236,160,.55) 45%, rgba(255,236,160,0) 80%)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 85% 85% at 50% 50%, rgba(0,0,0,0) 65%, rgba(20,10,60,.45))"></div>', 960, 0, 1920, 1080)
# raios de perigo atrás do robô
obj(''.join(f'<svg viewBox="0 0 60 160" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w*2.7:.0f}px;filter:drop-shadow(0 0 14px #FFE14A)"><path d="M34 0 L 6 86 L 28 86 L 16 160 L 56 60 L 32 60 L 46 0 Z" fill="#FFE14A" stroke="#2B2340" stroke-width="5" stroke-linejoin="round"/></svg>' for x, y, w in ((1290, 330, 70), (1850, 560, 60))), 960, 0, 1920, 1080)
# moedas e Robux voando (detalhe de jogo)
obj(''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{w}px;transform:rotate({r}deg);filter:drop-shadow(0 6px 8px rgba(0,0,0,.35))">{PC.ROBUX()}</div>' for x, y, w, r in ((120, 360, 110, -15), (560, 120, 80, 12), (1210, 900, 90, 20), (40, 640, 70, 8))), 960, 0, 1920, 1080)
# direita: Banhammer gigante e bravo (sem placa escrita), cortado pela borda
olho = '<rect x="58" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/><rect x="108" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/>'
assert olho in PC.BANH("raiva")
obj(adesivo(PC.BANH("raiva").replace(olho, '<polygon points="56,66 94,82 94,94 56,94" fill="#FF3B3B" style="filter:drop-shadow(0 0 6px #FF3B3B)"/><polygon points="106,82 144,66 144,94 106,94" fill="#FF3B3B" style="filter:drop-shadow(0 0 6px #FF3B3B)"/>'), "rgba(255,60,60,1)"), 1640, 280, 680, 720)
# esquerda embaixo: slime e a meia Steve
obj(adesivo(PC.SLIME("feliz"), "rgba(124,255,107,1)"), 190, 800, 330, 330)
obj(adesivo(PC.STEVE("feliz", -12), "rgba(120,240,255,1)"), 330, 520, 340, 340)
def medo(svg):
    """Boca de grito virada para baixo (arco em cima, base reta): lê como pavor, não como alegria."""
    a = 'M98 104 Q 120 98 142 104 Q 146 138 120 142 Q 94 138 98 104 Z'; b = 'M106 130 Q 120 124 134 130 Q 128 140 112 138 Z'
    assert a in svg and b in svg
    return svg.replace(a, 'M94 134 Q 98 98 120 98 Q 142 98 146 134 Q 146 146 120 146 Q 94 146 94 134 Z').replace(b, 'M104 140 Q 120 128 136 140 Q 130 145 110 145 Z')
# herói em close: cabeça enorme, gritando, mãos para cima perto da cabeça, pernas cortadas pela borda
obj(adesivo(pose(medo(P.boneco("rewind_noob", "mr", "grito")), 150, -150), "rgba(255,240,120,1)"), 960, 150, 1060, 1440)
obj('<svg viewBox="-100 -100 200 200" style="width:100%;height:100%;overflow:visible">' + ''.join(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="9" stroke-linecap="round" style="filter:drop-shadow(0 0 4px #2B2340)"/>' for x1, y1, x2, y2 in ((-62, -60, -84, -86), (-30, -80, -38, -100), (62, -60, 84, -86), (30, -80, 38, -100))) + '</svg>', 960, 70, 560, 400)
C2 = "#2B2340"
gota = lambda x, y, k: f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>'
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + gota(1185, 500, 2.2) + gota(720, 530, 1.7) + gota(1230, 640, 1.3) + '</svg>', 960, 0, 1920, 1080)
# textos: LEVEL por extenso, empilhado (palavra menor em cima, número grande embaixo)
def nivel(n, grad, escuro, relevo, rot):
    return (f"<div style='transform:rotate({rot}deg)'>" + titulo("LEVEL", 110, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A")
            + "<div style='height:8px'></div>" + titulo(n, 230, grad, escuro, relevo) + "</div>")
obj(nivel("1", "linear-gradient(#FFFFFF 10%, #E4FFD0 45%, #7CD957 100%)", "#1A4A10", "#0E2E08", -6), 300, 40, 420)
obj(nivel("100", "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604", 6), 1600, 30, 560)
obj(''.join(brilho(x, y, s) for x, y, s in ((640, 470, 54), (1330, 600, 46), (1180, 960, 38), (90, 560, 34), (760, 120, 40), (1450, 160, 32))), 960, 0, 1920, 1080)
v.gravar(".")
