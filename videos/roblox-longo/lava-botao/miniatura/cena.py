# Miniatura da torre de lava: o herói à DIREITA (o obby tinha à esquerda) de braços soltos para cima, gritando;
# à esquerda o botão da lava gigante e a SETA ROXA enorme prestes a clicar (o mistério); a torre e a lava atrás; "WHO?!" no alto.
# Helpers (pose, medo, adesivo, titulo) vêm de base_mini.py.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, "base_mini.py"), encoding="utf-8").read()
exec(src[:src.index("sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), \"..\", \"roteiro\")))")])
a = src.index("def medo(svg)"); exec(src[a:src.index("obj(DEFS", a)])
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "roteiro")))
import fundos_lava as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
C2 = "#2B2340"
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/>'
        '<feComposite in2="d" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
def tela(m, brilho): obj(adesivo(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">{m}</svg>', brilho), 960, 0, 1920, 1080)
# fundo: a torre colorida e o céu, desfocados; clarão quente atrás do herói (direita)
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(3px) saturate(1.35)">' + PC.andar1() + '</div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 40% 70% at 72% 45%, rgba(255,246,150,.95), rgba(255,170,60,.6) 55%, rgba(255,120,60,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 72% 45%, rgba(255,255,255,.3) 0 6deg, rgba(255,255,255,0) 6deg 14deg)"></div>', 960, 0, 1920, 1080)
# o botão da lava gigante à esquerda e a seta roxa enorme em cima dele
obj('<div style="width:100%;height:100%;transform:rotate(-6deg)">' + adesivo(PC.BOTAO_L("", False).replace(">LAVA<", ">LAVA<"), "rgba(255,70,50,1)") + '</div>', 470, 330, 640, 747)
obj('<div style="width:100%;height:100%;transform:rotate(-14deg)">' + adesivo(PC.SETA(), "rgba(170,90,255,1)") + "</div>", 800, 380, 330, 418)
# lava subindo na frente
tela('<path d="M-40 900 Q 300 860 640 900 T 1320 890 T 1960 880 L 1960 1120 L -40 1120 Z" fill="#FF6A1A" stroke="#2B2340" stroke-width="12"/>'
     + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFB02E" stroke="#2B2340" stroke-width="7"/>' for x, y, r in ((180, 980, 30), (900, 1000, 24), (1260, 960, 34), (1700, 1010, 26))), "rgba(255,150,40,.9)")
# herói em close à direita, braços soltos do corpo, com vão
def braco(x, y, ang, comp):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale(.88)"><rect x="-76" y="-60" width="152" height="{comp}" rx="46" fill="{P.ELENCO["rewind"]["camisa"]}" stroke="{C2}" stroke-width="17"/><rect x="-44" y="-10" width="28" height="{comp - 180}" rx="14" fill="#fff" opacity=".35"/>'
            f'<rect x="-76" y="{comp - 160}" width="152" height="104" rx="38" fill="{P.ELENCO["rewind"]["pele"]}" stroke="{C2}" stroke-width="17"/></g>')
HX, HY = 1390, 250
he = pose(medo(P.boneco("rewind", "mr", "grito")), 0, 0)
for k in "ed": he = he.replace(f'<g class="braco-{k}" ', f'<g class="braco-{k}" opacity="0" ', 1)
tela(braco(HX - 318, HY + 650, 165, 370) + braco(HX + 322, HY + 650, -160, 370), "rgba(120,235,255,.22)")
obj(adesivo(he, "rgba(120,235,255,.22)"), HX, HY, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">' + "".join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((HX + 226, HY + 250, 2.3), (HX - 228, HY + 330, 1.9))) + '</svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(-4deg)'>" + titulo("WHO?!", 230, "linear-gradient(#F3E4FF 5%, #C9A0FF 45%, #8A3CFF 100%)", "#3A1460", "#22083F") + "</div>", 820, 10, 560)
v.gravar(".")
