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
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 44% 80% at 81% 34%, rgba(255,70,120,1), rgba(255,40,110,.75) 55%, rgba(255,40,140,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 46% 84%, rgba(255,240,200,.16) 0 6deg, rgba(255,240,200,0) 6deg 14deg)"></div>', 960, 0, 1920, 1080)
# o monstro: cabeça gigante com a boca aberta e acesa em volta do Oops (coordenadas da tela, 1920x1080)
def tela(m, brilho): obj(adesivo(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">{m}</svg>', brilho), 960, 0, 1920, 1080)
PRETO = "#1A0B3D"
def monstro():
    esp = lambda h: f'{h}<g transform="translate(3140 0) scale(-1 1)">{h}</g>'   # espelha em x=1570
    lado = [(1570, 22), (1534, 78), (1496, 34), (1468, 92), (1420, 56), (1398, 118), (1336, 110), (1322, 176), (1254, 196), (1266, 262), (1200, 306), (1230, 366), (1172, 428), (1214, 486), (1160, 566), (1208, 622), (1158, 712), (1210, 764), (1168, 860), (1220, 910), (1190, 1100)]
    pelo = "M" + " L ".join(f"{x} {y}" for x, y in lado + [(3140 - x, y) for x, y in lado[::-1]]) + " Z"
    chifre = "M1300 196 Q 1168 150 1190 -10 Q 1260 78 1404 92 Z"
    olho = ('<path d="M1268 150 L 1530 262 Q 1512 356 1412 350 Q 1284 336 1268 150 Z" fill="#FFF04A" stroke="#1A0B3D" stroke-width="13" stroke-linejoin="round"/>'
            '<path d="M1268 150 L 1530 262 L 1522 290 L 1278 206 Z" fill="#FF8A1F"/><ellipse cx="1436" cy="288" rx="19" ry="50" fill="#1A0B3D"/><circle cx="1376" cy="272" r="13" fill="#fff"/>'
            '<path d="M1244 128 L 1546 250" stroke="#1A0B3D" stroke-width="34" stroke-linecap="round"/>')
    boca = "M1252 408 Q 1570 446 1888 408 Q 1936 700 1812 900 Q 1700 1010 1570 1010 Q 1440 1010 1328 900 Q 1204 700 1252 408 Z"
    cima = esp("".join(f'<path d="M{x} {y} L {x+l/2} {y+h} L {x+l} {y+6} Z" fill="#FFFDF0" stroke="{PRETO}" stroke-width="8" stroke-linejoin="round"/>' for x, y, l, h in ((1262, 408, 78, 112), (1340, 416, 86, 168), (1426, 424, 72, 92), (1498, 428, 72, 72))))
    return (f'<defs><radialGradient id="bo" gradientUnits="userSpaceOnUse" cx="1570" cy="690" r="400"><stop offset="0" stop-color="#FFF3A0"/><stop offset=".4" stop-color="#FFB01F"/><stop offset=".75" stop-color="#FF4A1F"/><stop offset="1" stop-color="#A80C3A"/></radialGradient>'
            f'<linearGradient id="co" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7A35FF"/><stop offset=".4" stop-color="#4A1BC0"/><stop offset="1" stop-color="{PRETO}"/></linearGradient></defs>'
            + esp(f'<path d="{chifre}" fill="#FFE9B8" stroke="{PRETO}" stroke-width="15" stroke-linejoin="round"/><path d="M1206 78 q 34 4 48 -22 M1246 138 q 38 0 56 -38" fill="none" stroke="#E0A04C" stroke-width="12" stroke-linecap="round"/>')
            + f'<path d="{pelo}" fill="url(#co)" stroke="{PRETO}" stroke-width="16" stroke-linejoin="round"/>'
            + esp('<path d="M1500 128 l 22 36 l 18 -38 M1410 150 l 20 30 l 18 -32" fill="none" stroke="#B48CFF" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>')
            + esp(olho) + f'<path d="{boca}" fill="url(#bo)" stroke="{PRETO}" stroke-width="16"/>' + cima)
tela(monstro(), "rgba(255,220,90,.9)")
# fogueira quase apagando
obj(adesivo(PC.FOGUEIRA(4, brilho=False), "rgba(255,150,40,1)"), FX, 500, 590, 642)
# Oops: percebeu a besteira tarde demais (dentes cerrados, sobrancelha de medo), maior e com o balde na mão
def ops(svg):
    svg = medo(svg); i = svg.index('<path d="M94 134 Q 98 98'); f = svg.index("/>", svg.index('M104 140 Q 120 128')) + 2
    dentes = f'<rect x="92" y="108" width="56" height="27" rx="11" fill="#fff" stroke="{C2}" stroke-width="5"/><path d="M94 121.500 H 146 M106 109 V 134 M120 109 V 134 M134 109 V 134" stroke="{C2}" stroke-width="3"/>'
    return svg[:i] + dentes + svg[f:]
OK_, OX, OY = 2.25, 1580, 396
def braco(x, y, ang, comp):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-48" y="-40" width="96" height="{comp}" rx="30" fill="#4CC35A" stroke="{C2}" stroke-width="12"/><rect x="-28" y="-10" width="18" height="{comp - 110}" rx="9" fill="#fff" opacity=".35"/>'
            f'<rect x="-48" y="{comp - 96}" width="96" height="66" rx="24" fill="{P.ELENCO["oops"]["pele"]}" stroke="{C2}" stroke-width="12"/></g>')
oo = pose(ops(P.boneco("oops", "mo", "grito")), 0, 0)
for k in "ed": oo = oo.replace(f'<g class="braco-{k}" ', f'<g class="braco-{k}" opacity="0" ', 1)
tela(braco(1688, 826, -142, 262), "rgba(120,255,160,.2)")   # o de trás, erguido de susto, sai de trás do tronco
# balde virado: a BOCA aponta para o fogo e a água sai dela
tela(f'''<path d="M1150 566 Q 1046 560 1000 668 Q 972 742 900 800 Q 944 796 962 836 Q 992 790 1030 826 Q 1046 770 1092 786 Q 1096 716 1140 700 Q 1160 672 1204 668 Z" fill="#4FC3FF" stroke="{C2}" stroke-width="10" stroke-linejoin="round"/>
<path d="M1118 594 Q 1054 606 1026 684" fill="none" stroke="#E6F8FF" stroke-width="15" stroke-linecap="round"/>
<g transform="translate(1262 552) rotate(-118)"><path d="M-96 -92 Q -150 40 -20 66 Q 60 70 92 -92" fill="none" stroke="{C2}" stroke-width="24" stroke-linecap="round"/><path d="M-96 -92 Q -150 40 -20 66 Q 60 70 92 -92" fill="none" stroke="#DDE5EE" stroke-width="9" stroke-linecap="round"/>
<path d="M-100 -92 L -74 96 Q 0 124 74 96 L 100 -92 Z" fill="#8E9DAD" stroke="{C2}" stroke-width="11" stroke-linejoin="round"/><path d="M60 -60 L 46 84" stroke="#fff" stroke-width="13" opacity=".6" stroke-linecap="round"/><path d="M-88 -20 Q 0 12 88 -20" fill="none" stroke="#66748A" stroke-width="10"/>
<ellipse cx="0" cy="-92" rx="102" ry="36" fill="#2E86C8" stroke="{C2}" stroke-width="11"/></g>
<path d="M1150 528 Q 1084 560 1060 640 Q 1130 640 1196 694 Q 1226 690 1208 640 Q 1190 560 1150 528 Z" fill="#4FC3FF"/>
{braco(1440, 826, 127, 262)}'''
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4FC3FF" stroke="{C2}" stroke-width="7"/>' for x, y, r in ((1046, 530, 17), (886, 690, 15))), "rgba(120,220,255,.5)")
# o Oops por último: os dois braços ficam atrás do corpo
obj(adesivo(oo, "rgba(120,255,160,.2)"), OX, OY, 280 * OK_, 380 * OK_)
# herói em close à esquerda, uma mão esticada para o fogo ("NÃO!") e a outra na cabeça
HX, HK = 360, 1000 / 1060
obj(adesivo(pose(medo(P.boneco("rewind", "mr", "grito")), 150, -118), "rgba(120,235,255,.22)"), HX, 100, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HX} 100) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1192, 400, 2.2), (722, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-4deg)'>" + titulo("NIGHT", 118, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "<div style='height:8px'></div>"
    + "<div style='margin-left:36px'>" + titulo("99", 250, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div></div>", 960, 46, 420)
v.gravar(".")
