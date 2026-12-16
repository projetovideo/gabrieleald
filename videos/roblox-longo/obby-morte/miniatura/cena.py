# Miniatura do obby: herói à ESQUERDA caindo na lava (braços soltos para cima), o Guardião gigante à DIREITA saindo
# da lava, blocos OOF de cara triste boiando, "DEATH 100" no alto. Helpers (pose, medo, adesivo, titulo) vêm de base_mini.py.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, "base_mini.py"), encoding="utf-8").read()
exec(src[:src.index("sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), \"..\", \"roteiro\")))")])
a = src.index("def medo(svg)"); exec(src[a:src.index("obj(DEFS", a)])
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "roteiro")))
import fundos_obby as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
C2 = "#2B2340"
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/>'
        '<feComposite in2="d" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
def tela(m, brilho): obj(adesivo(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">{m}</svg>', brilho), 960, 0, 1920, 1080)
# fundo: céu de pesadelo e lava; clarão quente atrás do herói
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.35)">' + PC.pesadelo() + '</div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 40% 70% at 28% 45%, rgba(255,246,150,.95), rgba(255,170,60,.6) 55%, rgba(255,120,60,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 28% 45%, rgba(255,255,255,.32) 0 6deg, rgba(255,255,255,0) 6deg 14deg)"></div>', 960, 0, 1920, 1080)
# o Guardião: gigante, bravo, saindo da lava à direita, sem texto
obj('<div style="width:100%;height:100%;transform:rotate(-7deg)">' + adesivo(PC.GUARD("raiva"), "rgba(255,60,60,1)") + '</div>', 1500, 150, 860, 903)
# lava na frente da base do Guardião e do herói
tela('<path d="M-40 880 Q 300 840 640 880 T 1320 870 T 1960 860 L 1960 1120 L -40 1120 Z" fill="#FF6A1A" stroke="#2B2340" stroke-width="12"/>'
     + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFB02E" stroke="#2B2340" stroke-width="7"/>' for x, y, r in ((180, 960, 30), (900, 990, 24), (1260, 950, 34), (1700, 1000, 26))), "rgba(255,150,40,.9)")
# blocos OOF boiando (a pista do vídeo), pequenos
for x, y, w, r in ((1000, 800, 170, -12), (1290, 880, 130, 14)):
    obj(f'<div style="width:100%;height:100%;transform:rotate({r}deg)">' + adesivo(PC.OOF(), "rgba(200,200,255,.6)") + '</div>', x, y, w, w)
# herói em close à esquerda, braços SOLTOS do corpo, com vão (pedido do usuário)
def braco(x, y, ang, comp):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale(.88)"><rect x="-76" y="-60" width="152" height="{comp}" rx="46" fill="{P.ELENCO["rewind"]["camisa"]}" stroke="{C2}" stroke-width="17"/><rect x="-44" y="-10" width="28" height="{comp - 180}" rx="14" fill="#fff" opacity=".35"/>'
            f'<rect x="-76" y="{comp - 160}" width="152" height="104" rx="38" fill="{P.ELENCO["rewind"]["pele"]}" stroke="{C2}" stroke-width="17"/></g>')
HX, HY = 500, 250
he = pose(medo(P.boneco("rewind", "mr", "grito")), 0, 0)
for k in "ed": he = he.replace(f'<g class="braco-{k}" ', f'<g class="braco-{k}" opacity="0" ', 1)
tela(braco(HX - 318, HY + 650, 160, 370) + braco(HX + 322, HY + 650, -150, 370), "rgba(120,235,255,.22)")
obj(adesivo(he, "rgba(120,235,255,.22)"), HX, HY, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">' + "".join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((HX + 226, HY + 250, 2.3), (HX - 228, HY + 330, 1.9))) + '</svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-3deg)'><div style='margin-left:8px'>" + titulo("DEATH", 112, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "</div>"
    + titulo("100", 212, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 1010, 10, 400)
v.gravar(".")
