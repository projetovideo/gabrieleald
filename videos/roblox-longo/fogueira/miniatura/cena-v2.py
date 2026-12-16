# Miniatura: herói em pânico à ESQUERDA (a do elevador era à direita), o Oops virando o balde na fogueira e a sombra gigante atrás.
# As funções de pose, adesivo, título e boca de pavor vêm do montar.py da miniatura do elevador (copiado aqui ao lado).
import sys, os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "montar.py"), encoding="utf-8").read()
exec(src[:src.index("sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), \"..\", \"roteiro\")))")])
a = src.index("def medo(svg)"); exec(src[a:src.index("obj(DEFS", a)])
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "roteiro")))
import fundos_fogueira as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
C2 = "#2B2340"
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/>'
        '<feComposite in2="d" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
FX = 880   # centro da fogueira
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.35)">' + PC.acamp(0, "noite", placa=False, fogo=False) + '</div>'
    f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse 46% 76% at 46% 84%, rgba(255,190,70,.95), rgba(255,110,40,.6) 45%, rgba(255,60,60,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 34% 60% at 80% 34%, rgba(196,90,255,.85), rgba(150,60,255,.4) 60%, rgba(120,40,255,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 46% 84%, rgba(255,240,200,.16) 0 6deg, rgba(255,240,200,0) 6deg 14deg)"></div>', 960, 0, 1920, 1080)
# o monstro: debruçado sobre o Oops, garras erguidas, olhos bravos e boca acesa (coordenadas da tela, 1920x1080)
def tela(m, brilho): obj(adesivo(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">{m}</svg>', brilho), 960, 0, 1920, 1080)
PRETO, ROXO = "#150D30", "#3B2A86"
def garra(x, y, ang, lado):
    dedos = "".join(f'<g transform="rotate({r})"><rect x="-25" y="-112" width="50" height="96" rx="24" fill="{PRETO}"/><path d="M-21 -98 Q -16 -166 6 -184 Q 24 -150 21 -98 Z" fill="#FFE9B8" stroke="{PRETO}" stroke-width="7" stroke-linejoin="round"/></g>' for r in (-40, -6, 30))
    return f'<g transform="translate({x} {y}) rotate({ang}) scale({lado} 1)"><rect x="-58" y="10" width="116" height="330" rx="50" fill="{PRETO}"/>{dedos}<circle r="68" fill="{PRETO}"/><path d="M-34 22 q 34 26 68 0" fill="none" stroke="{ROXO}" stroke-width="9" stroke-linecap="round"/></g>'
def monstro():
    pelo = "M1270 1090 L 1236 960 L 1274 930 L 1226 850 L 1272 810 L 1232 720 L 1282 690 L 1250 600 L 1296 560 Q 1270 150 1400 110 L 1418 70 L 1452 98 L 1480 50 L 1512 88 L 1550 34 L 1588 88 L 1620 50 L 1648 98 L 1682 70 L 1700 110 Q 1830 150 1804 560 L 1850 600 L 1818 690 L 1868 720 L 1828 810 L 1874 850 L 1826 930 L 1864 960 L 1830 1090 Z"
    chifre = "M1390 180 Q 1262 150 1262 8 Q 1330 72 1452 92 Z"
    olho = '<path d="M1322 176 L 1510 252 Q 1500 322 1424 318 Q 1330 306 1322 176 Z" fill="url(#ol)"/><path d="M1440 232 Q 1472 262 1450 306 Q 1418 276 1440 232 Z" fill="#150D30"/>'
    esp = lambda h: f'{h}<g transform="translate(3100 0) scale(-1 1)">{h}</g>'
    boca = "M1336 350 Q 1550 416 1764 350 Q 1740 520 1550 528 Q 1360 520 1336 350 Z"
    dentes = "".join(f"M{x} {y} L {x+29} {y+62-abs(k-3)*6} L {x+58} {y2} Z " for k, (x, y, y2) in enumerate(((1348, 356, 368), (1406, 368, 377), (1464, 377, 382), (1521, 382, 382), (1579, 382, 376), (1637, 376, 367), (1694, 367, 355))))
    return (f'<defs><linearGradient id="ol" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9A1F"/><stop offset=".55" stop-color="#FFE94A"/></linearGradient>'
            f'<radialGradient id="bo" cx=".5" cy="1" r=".9"><stop offset="0" stop-color="#FFD23F"/><stop offset=".5" stop-color="#FF6A1F"/><stop offset="1" stop-color="#B5123C"/></radialGradient>'
            f'<linearGradient id="co" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A1B62"/><stop offset=".5" stop-color="{PRETO}"/></linearGradient></defs>'
            + garra(1262, 226, -4, 1) + garra(1872, 250, 14, -1)
            + esp(f'<path d="{chifre}" fill="#FFE9B8" stroke="{PRETO}" stroke-width="14" stroke-linejoin="round"/><path d="M1296 92 q 34 2 52 -24 M1338 136 q 34 0 52 -32" fill="none" stroke="#D9A75C" stroke-width="10" stroke-linecap="round"/>')
            + f'<path d="{pelo}" fill="url(#co)" stroke="{PRETO}" stroke-width="14" stroke-linejoin="round"/>'
            + esp(f'<path d="M1316 620 l 22 34 l 16 -38 M1300 760 l 24 34 l 16 -38 M1466 130 l 20 30 l 16 -32" fill="none" stroke="{ROXO}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
            + esp(olho) + f'<path d="{boca}" fill="url(#bo)" stroke="{PRETO}" stroke-width="8"/><path d="{dentes}" fill="#FFFBEA" stroke="{PRETO}" stroke-width="5" stroke-linejoin="round"/>')
tela(monstro(), "rgba(200,90,255,1)")
# fogueira quase apagando
obj(adesivo(PC.FOGUEIRA(4, brilho=False), "rgba(255,150,40,1)"), FX, 500, 590, 642)
# Oops: percebeu a besteira tarde demais (dentes cerrados, sobrancelha de medo), maior e com o balde na mão
def ops(svg):
    svg = medo(svg); i = svg.index('<path d="M94 134 Q 98 98'); f = svg.index("/>", svg.index('M104 140 Q 120 128')) + 2
    dentes = f'<rect x="92" y="108" width="56" height="27" rx="11" fill="#fff" stroke="{C2}" stroke-width="5"/><path d="M94 121.500 H 146 M106 109 V 134 M120 109 V 134 M134 109 V 134" stroke="{C2}" stroke-width="3"/>'
    return svg[:i] + dentes + svg[f:]
OK_, OX, OY = 2.25, 1580, 396
oo = pose(ops(P.boneco("oops", "mo", "grito")), 0, -138).replace('<g class="braco-e" ', '<g class="braco-e" opacity="0" ', 1)
obj(adesivo(oo, "rgba(120,255,160,.35)"), OX, OY, 280 * OK_, 380 * OK_)
# balde virado: a BOCA aponta para o fogo e a água sai dela
tela(f'''<path d="M1150 566 Q 1046 560 1000 668 Q 972 742 900 800 Q 944 796 962 836 Q 992 790 1030 826 Q 1046 770 1092 786 Q 1096 716 1140 700 Q 1160 672 1204 668 Z" fill="#4FC3FF" stroke="{C2}" stroke-width="10" stroke-linejoin="round"/>
<path d="M1118 594 Q 1054 606 1026 684" fill="none" stroke="#E6F8FF" stroke-width="15" stroke-linecap="round"/>
<g transform="translate(1262 552) rotate(-118)"><path d="M-96 -92 Q -150 40 -20 66 Q 60 70 92 -92" fill="none" stroke="{C2}" stroke-width="24" stroke-linecap="round"/><path d="M-96 -92 Q -150 40 -20 66 Q 60 70 92 -92" fill="none" stroke="#DDE5EE" stroke-width="9" stroke-linecap="round"/>
<path d="M-100 -92 L -74 96 Q 0 124 74 96 L 100 -92 Z" fill="#8E9DAD" stroke="{C2}" stroke-width="11" stroke-linejoin="round"/><path d="M60 -60 L 46 84" stroke="#fff" stroke-width="13" opacity=".6" stroke-linecap="round"/><path d="M-88 -20 Q 0 12 88 -20" fill="none" stroke="#66748A" stroke-width="10"/>
<ellipse cx="0" cy="-92" rx="102" ry="36" fill="#2E86C8" stroke="{C2}" stroke-width="11"/></g>
<path d="M1150 528 Q 1084 560 1060 640 Q 1130 640 1196 694 Q 1226 690 1208 640 Q 1190 560 1150 528 Z" fill="#4FC3FF"/>
<g transform="translate(1452 766) rotate(121)"><rect x="-50" y="-16" width="100" height="226" rx="28" fill="#4CC35A" stroke="{C2}" stroke-width="12"/><rect x="-28" y="10" width="20" height="110" rx="10" fill="#fff" opacity=".35"/><rect x="-50" y="150" width="100" height="66" rx="24" fill="{P.ELENCO["oops"]["pele"]}" stroke="{C2}" stroke-width="12"/></g>'''
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4FC3FF" stroke="{C2}" stroke-width="7"/>' for x, y, r in ((1046, 530, 17), (886, 690, 15))), "rgba(120,220,255,.5)")
# herói em close à esquerda, uma mão esticada para o fogo ("NÃO!") e a outra na cabeça
HX, HK = 360, 1000 / 1060
obj(adesivo(pose(medo(P.boneco("rewind", "mr", "grito")), 150, -118), "rgba(120,235,255,.22)"), HX, 100, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HX} 100) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1192, 400, 2.2), (722, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-4deg)'>" + titulo("NIGHT", 118, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "<div style='height:8px'></div>"
    + "<div style='margin-left:36px'>" + titulo("99", 250, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div></div>", 960, 46, 420)
v.gravar(".")
