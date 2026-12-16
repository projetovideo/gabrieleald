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
# a sombra gigante, curvada por cima do acampamento, com as garras de fora
def monstro():
    g = "".join(f'<path d="M{x} {y} q -26 60 -6 96 q 34 -30 34 -92 Z" fill="#FFE3B0" stroke="{C2}" stroke-width="6"/>' for x, y in ((-6, 356), (36, 372), (78, 376)))
    return ('<svg viewBox="-60 -10 520 560" style="width:100%;height:100%;overflow:visible">'
            f'<path d="M70 220 Q -50 220 -20 360 Q 30 410 110 380 Z" fill="#120C28" stroke="#120C28" stroke-width="14"/>{g}{PC.miolo(PC.TINY("sombra"))}'
            '<path d="M140 232 Q 200 300 262 232 L 250 254 L 236 238 L 220 266 L 200 242 L 182 268 L 166 240 L 152 256 Z" fill="#FFF36B"/></svg>')
obj(adesivo(monstro(), "rgba(200,90,255,1)"), 1480, 24, 980, 1055)
# fogueira quase apagando, com a água caindo em cima
obj(adesivo(PC.FOGUEIRA(4, brilho=False), "rgba(255,150,40,1)"), FX, 500, 590, 642)
# Oops virando o balde
obj(adesivo(pose(P.boneco("oops", "mo", "feliz"), 120, -35), "rgba(120,235,255,.3)"), 1560, 590, 390, 529)
obj('<svg viewBox="0 0 560 420" style="width:100%;height:100%;overflow:visible;filter:url(#contorno)">'
    f'<path d="M420 70 Q 300 40 200 150 Q 140 220 96 330 Q 130 316 150 350 Q 176 300 214 334 Q 226 270 284 290 Q 300 220 372 222 Q 400 170 450 160 Z" fill="#4FC3FF" stroke="{C2}" stroke-width="10" stroke-linejoin="round"/>'
    '<path d="M392 92 Q 290 80 214 180" fill="none" stroke="#E6F8FF" stroke-width="15" stroke-linecap="round"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4FC3FF" stroke="{C2}" stroke-width="7"/>' for x, y, r in ((70, 250, 17), (30, 330, 12), (150, 110, 14)))
    + f'<g transform="translate(560 20) rotate(112) scale(1.15)">{PC.miolo(PC.BALDE())}</g></svg>', 1125, 440, 560, 420)
# herói em close à esquerda, uma mão esticada para o fogo ("NÃO!") e a outra na cabeça
HX, HK = 360, 1000 / 1060
obj(adesivo(pose(medo(P.boneco("rewind", "mr", "grito")), 150, -118), "rgba(120,235,255,.22)"), HX, 100, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible"><g transform="translate({HX} 100) scale({HK}) translate(-960 -150)"><g stroke="{C2}" stroke-width="17" stroke-linecap="round" fill="none"><path d="M808 522 Q 860 516 912 494"/><path d="M1102 522 Q 1050 516 998 494"/></g>'
    + ''.join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((1192, 400, 2.2), (722, 530, 1.7))) + '</g></svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-4deg)'>" + titulo("NIGHT", 118, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "<div style='height:8px'></div>"
    + "<div style='margin-left:36px'>" + titulo("99", 250, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div></div>", 960, 46, 420)
v.gravar(".")
