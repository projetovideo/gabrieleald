# Miniatura: o ovo gigante de nível 100 rachando à ESQUERDA, o dinossauro espiando, e o herói à DIREITA segurando a casca.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, "montar.py"), encoding="utf-8").read()
exec(src[:src.index("sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), \"..\", \"roteiro\")))")])
a = src.index("def medo(svg)"); exec(src[a:src.index("obj(DEFS", a)])
sys.path.insert(0, os.path.abspath(os.path.join(AQUI, "..", "roteiro")))
import fundos_ovo as PC
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.tela("#000"), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
C2 = "#2B2340"
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%"><feMorphology in="SourceAlpha" operator="dilate" radius="10" result="d"/><feFlood flood-color="#fff"/>'
        '<feComposite in2="d" operator="in" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
def tela(m, brilho): obj(adesivo(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">{m}</svg>', brilho), 960, 0, 1920, 1080)
obj(DEFS + '<div style="position:absolute;inset:0;filter:blur(4px) saturate(1.3)">' + PC.selva(aberta=True) + '</div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 52% 80% at 33% 50%, rgba(255,246,150,1), rgba(255,214,60,.75) 55%, rgba(255,214,60,0) 100%)"></div>'
    '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 33% 50%, rgba(255,255,255,.4) 0 6deg, rgba(255,255,255,0) 6deg 14deg)"></div>', 960, 0, 1920, 1080)
# o ovo: o mesmo desenho do vídeo, maior que o quadro; o dinossauro olha para o herói
tela(f'<g transform="translate(50 -62) scale(3.5)">{PC.ovo_g(2, botao=False, olhar=1)}</g>'
     + "".join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0 L 62 18 L 34 66 Z" fill="#FF5A3C" stroke="{C2}" stroke-width="10" stroke-linejoin="round"/>' for x, y, r in ((1030, 250, 20), (130, 230, -60), (1080, 420, 70))), "rgba(255,240,120,.95)")
def braco(x, y, ang, comp):
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale(.88)"><rect x="-76" y="-60" width="152" height="{comp}" rx="46" fill="{P.ELENCO["rewind"]["camisa"]}" stroke="{C2}" stroke-width="17"/><rect x="-44" y="-10" width="28" height="{comp - 180}" rx="14" fill="#fff" opacity=".35"/>'
            f'<rect x="-76" y="{comp - 160}" width="152" height="104" rx="38" fill="{P.ELENCO["rewind"]["pele"]}" stroke="{C2}" stroke-width="17"/></g>')
HX, HY = 1456, 286
he = pose(medo(P.boneco("rewind", "mr", "grito")), 0, 0)
for k in "ed": he = he.replace(f'<g class="braco-{k}" ', f'<g class="braco-{k}" opacity="0" ', 1)
tela(braco(HX - 318, HY + 650, 146, 370) + braco(HX + 322, HY + 650, -163, 370), "rgba(120,235,255,.22)")   # soltos do corpo, com vão (pedido do usuário)
obj(adesivo(he, "rgba(120,235,255,.22)"), HX, HY, 1000, 1357)
obj(f'<svg viewBox="0 0 1920 1080" style="width:100%;height:100%;overflow:visible">' + "".join(f'<path transform="translate({x} {y}) scale({k})" d="M0 0 q 14 24 0 38 q -14 -14 0 -38 Z" fill="#6EC8FF" stroke="{C2}" stroke-width="5"/>' for x, y, k in ((HX + 226, HY + 250, 2.3), (HX - 228, HY + 330, 1.9))) + '</svg>', 960, 0, 1920, 1080)
obj("<div style='transform:rotate(3deg)'><div style='margin-left:14px'>" + titulo("LEVEL", 116, "linear-gradient(#FFFFFF 15%, #E9E9F5 100%)", "#2B2340", "#160F2A") + "</div><div style='height:0px'></div>"
    + titulo("100", 212, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 1570, 14, 400)
v.gravar(".")
