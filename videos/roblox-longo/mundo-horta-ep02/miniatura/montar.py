# Miniatura do episódio 2 (padrão v3 aprovado; fundo = quadro da cena 3D da cidade-horta). Base: rebobinar-ep01/miniatura. v2 no padrão das 13 miniaturas analisadas (estilos/roblox-longo/estudo/miniaturas.md):
# título em 2 linhas (azul claro + dourado) com contorno escuro, borda branca e relevo; herói grande de braços
# abertos com contorno branco de adesivo e brilho; elenco menor reagindo; cartão de interface; brilhos; raios.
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


def rua():
    C = "#2B2340"
    r = lambda x, y, w, h, f, rx=6, sw=5: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{C}" stroke-width="{sw}"/>'
    def casa(x, y, w, h, parede, telhado, porta="#E8403A"):
        jan = "".join(r(x + w*fx - 34, y + h*0.22, 68, 58, "#BFE8FF", 6, 4) + f'<line x1="{x+w*fx}" y1="{y+h*0.22}" x2="{x+w*fx}" y2="{y+h*0.22+58}" stroke="{C}" stroke-width="3"/>' for fx in (0.22, 0.78))
        return (r(x, y, w, h, parede, 4) + f'<path d="M{x-24} {y+4} L {x+w/2} {y-h*0.55} L {x+w+24} {y+4} Z" fill="{telhado}" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
                + jan + r(x + w/2 - 30, y + h - 96, 60, 96, porta, 4, 4))
    def arvore(x, y, s):
        return (r(x - 14*s, y, 28*s, 110*s, "#8A5A3C", 4) + "".join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{rr*s}" fill="#4FBF5A" stroke="{C}" stroke-width="5"/>' for dx, dy, rr in ((-50,-10,62),(50,-10,62),(0,-60,76)))
                + "".join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{9*s}" fill="#FF6B6B" stroke="{C}" stroke-width="3"/>' for dx, dy in ((-60,-20),(30,-80),(55,0),(-10,-30))))
    def poste(x):
        return r(x - 9, 470, 18, 360, "#3B3F58", 4, 4) + f'<circle cx="{x}" cy="462" r="26" fill="#FFF3B0" stroke="{C}" stroke-width="5"/><circle cx="{x}" cy="462" r="60" fill="#FFF3B0" opacity=".35"/>'
    cerca = "".join(f'<path d="M{x} 760 L {x} 690 L {x+11} 676 L {x+22} 690 L {x+22} 760 Z" fill="#fff" stroke="{C}" stroke-width="3"/>' for x in range(0, 1920, 38))
    flores = "".join(f'<circle cx="{x}" cy="{745 + (x*7)%20}" r="9" fill="{c}" stroke="{C}" stroke-width="2.5"/>' for x, c in zip(range(30, 1920, 67), ["#FF7AB8", "#FFD21F", "#FF6B6B", "#B58CE8"]*30))
    o = ('<defs><linearGradient id="ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58B8FF"/><stop offset="1" stop-color="#D4F1FF"/></linearGradient></defs>'
         '<rect width="1920" height="1080" fill="url(#ceu)"/>'
         '<circle cx="1180" cy="170" r="210" fill="#FFF6C8" opacity=".45"/><circle cx="1180" cy="170" r="90" fill="#FFE46B" stroke="#F5B21E" stroke-width="8"/>'
         + "".join(f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="90" ry="40" fill="#fff"/><circle cx="-40" cy="-20" r="40" fill="#fff"/><circle cx="30" cy="-34" r="50" fill="#fff"/></g>' for x, y, k in ((240, 120, 1.2), (760, 80, .9), (1600, 130, 1.1)))
         + casa(-40, 430, 300, 260, "#FFC6D9", "#C2477A") + casa(300, 470, 240, 220, "#FFE08A", "#E07B2E", "#3D7BE0")
         + casa(1390, 470, 240, 220, "#B9F0C8", "#2E9E6B", "#FFD21F") + casa(1680, 420, 300, 270, "#C9D4FF", "#5B5FA8")
         + casa(640, 330, 640, 360, "#8FA8E8", "#5B5FA8")
         + arvore(560, 560, 1.0) + arvore(1340, 560, 1.0) + arvore(120, 610, .8) + arvore(1840, 600, .8)
         + f'<rect x="0" y="690" width="1920" height="110" fill="#7ED957"/>' + cerca + flores
         + poste(250) + poste(1690)
         + f'<rect x="0" y="790" width="1920" height="70" fill="#E9E1D2" stroke="{C}" stroke-width="5"/>'
         + f'<rect x="0" y="858" width="1920" height="230" fill="#5E6680"/>'
         + "".join(f'<rect x="{x}" y="960" width="150" height="20" rx="6" fill="#FFD21F"/>' for x in range(-40, 1920, 300))
         + "".join(f'<rect x="{x}" y="880" width="40" height="190" fill="#fff" opacity=".9"/>' for x in range(1500, 1900, 80))
         + r(1550, 650, 30, 140, "#8A5A3C", 0, 4) + r(1520, 620, 90, 54, "#E8403A", 10, 4))
    return f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%">{o}</svg>'


def lingua(svg):
    """Boca de espanto do kit com uma língua (elipse rosa) dentro, para a boca não ficar vazia."""
    o = '<ellipse cx="120" cy="118" rx="10" ry="13" fill="#7A1F2B" stroke="#2B2340" stroke-width="5"/>'
    assert o in svg
    return svg.replace(o, o + '<ellipse cx="120" cy="124" rx="6" ry="4" fill="#FF7A8A"/>')   # o svg tem uma boca por expressão: troca todas

v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.fachada(), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
obj('<img src="assets/fundo.jpg" style="width:100%;height:100%;object-fit:cover;filter:blur(4px) saturate(1.3) brightness(1.08);transform:scale(1.2);transform-origin:30% 100%">', 960, 0, 1920, 1080)
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%">'
        '<feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
# fundo: raios saindo de trás do herói, clarão e vinheta
obj(DEFS + '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 62%, rgba(255,250,225,.36) 0 7deg, rgba(255,250,225,0) 7deg 15deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 34% 46% at 47% 58%, rgba(255,255,240,.8), rgba(255,236,160,.4) 45%, rgba(255,236,160,0) 75%)"></div>'
    '<div style="position:absolute;left:880px;top:0;width:220px;height:1080px;background:linear-gradient(90deg, rgba(255,255,230,0), rgba(255,255,230,.55), rgba(255,255,230,0));filter:blur(14px)"></div>'
    '<div style="position:absolute;left:1500px;top:0;width:500px;height:440px;background:radial-gradient(closest-side, rgba(255,210,31,.55), rgba(25,224,224,0))"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 80% 80% at 50% 50%, rgba(0,0,0,0) 70%, rgba(20,30,90,.28))"></div>'
    + ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{d}px;height:{d}px;border-radius:50%;background:rgba(255,255,255,.35);filter:blur(2px)"></div>' for x, y, d in ((300,300,40),(1450,520,30),(700,180,24),(1250,700,36),(160,820,28),(1720,820,40))), 960, 0, 1920, 1080)
# cartão de interface: placar de moedas com a maçã dourada
obj('<div style="width:100%;height:100%;border-radius:26px;background:#1E2A5A;border:10px solid #fff;box-shadow:0 0 40px rgba(255,210,31,.9),0 12px 0 rgba(0,0,0,.25);transform:rotate(4deg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px">'
    '<svg viewBox="0 0 200 200" style="width:46%;filter:drop-shadow(0 0 22px #FFD21F)"><path d="M100 60 Q 40 30 30 100 Q 30 180 100 190 Q 170 180 170 100 Q 160 30 100 60 Z" fill="#FFC81F" stroke="#8A5A00" stroke-width="8"/><path d="M100 60 Q 104 30 118 18" stroke="#8A5A33" stroke-width="9" fill="none"/><path d="M110 40 Q 150 20 160 44 Q 130 56 110 40 Z" fill="#3FB34A" stroke="#2B2340" stroke-width="5"/><ellipse cx="70" cy="100" rx="14" ry="28" fill="#FFF3B0"/></svg>'
    '<div style="font:400 58px Luckiest Guy;color:#FFD21F;letter-spacing:2px">1,000,000</div></div>', 1600, 60, 500, 330)
# cenoura gigante atrás do herói (o objeto-símbolo)
obj(adesivo('<svg viewBox="0 0 200 200" style="width:100%;height:100%;overflow:visible"><path d="M60 60 L140 60 L104 196 Q 100 200 96 196 Z" fill="#FF8A1F" stroke="#2B2340" stroke-width="8"/><path d="M80 60 L70 10 M100 60 L100 0 M120 60 L132 12" stroke="#3FB34A" stroke-width="14" stroke-linecap="round"/><path d="M75 100 L95 100 M90 140 L106 140" stroke="#2B2340" stroke-width="5"/></svg>', "rgba(255,160,40,1)"), 1330, 250, 330, 410)
# elenco reagindo (menor, atrás e à direita)
obj(adesivo(pose(P.boneco("granny", "mg", "estrela"), 145, -110)), 250, 520, 420, 600)
obj(adesivo(pose(P.boneco("mia", "mm", "feliz"), 110, -150)), 1580, 470, 410, 590)
obj(adesivo(pose(P.boneco("oops", "mo", "espanto"), 150, -100)), 1830, 600, 360, 520)
# herói: braços abertos para cima, susto com suor, cortado embaixo
obj(adesivo(pose(lingua(P.boneco("rewind", "mr", "susto")), 135, -135), "rgba(120,240,255,.95)"), 880, 260, 880, 1190)
# título no canto superior esquerdo
obj("<div style='transform:rotate(-3deg);transform-origin:left top'>"
    + titulo("WHOLE WORLD BECAME", 88, "linear-gradient(#FFFFFF 10%, #D4F4FF 45%, #73CFFF 100%)", "#16306E", "#0D1B45")
    + "<div style='height:10px'></div>"
    + titulo("GROW A GARDEN", 120, "linear-gradient(#FFFFFF 10%, #E4FFD0 45%, #7CD957 100%)", "#1A4A10", "#0E2E08")
    + "<div style='height:14px'></div>"
    + titulo("IN ROBLOX?!", 170, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 470, 70, 900)
obj(''.join(brilho(x, y, s) for x, y, s in ((520, 470, 60), (1240, 330, 46), (1150, 820, 38), (330, 640, 34), (1540, 420, 40), (90, 590, 28), (1500, 960, 30))), 960, 0, 1920, 1080)
v.gravar(".")
