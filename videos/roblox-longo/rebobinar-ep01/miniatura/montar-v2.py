# Miniatura v2 no padrão das 13 miniaturas analisadas (estilos/roblox-longo/estudo/miniaturas.md):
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

def adesivo(html, brilho="rgba(255,226,120,.95)"):
    return f'<div style="width:100%;height:100%;filter:url(#contorno) drop-shadow(0 0 28px {brilho}) drop-shadow(0 14px 10px rgba(0,0,0,.25))">{html}</div>'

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

v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.fachada(), zoom=0)
obj = lambda h, x, y, w, hh=None: c.objeto(h, 0, 1, x, y, w, h=hh, entrada="corte")
obj(f'<div style="width:100%;height:100%;filter:blur(6px) saturate(1.35)">{S16.fachada()}</div>', 960, 0, 1920, 1080)
DEFS = ('<svg width="0" height="0" style="position:absolute"><filter id="contorno" x="-20%" y="-20%" width="140%" height="140%">'
        '<feMorphology in="SourceAlpha" operator="dilate" radius="9" result="d"/><feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="b"/>'
        '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></svg>')
# fundo: raios saindo de trás do herói, clarão e vinheta
obj(DEFS + '<div style="position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 62%, rgba(255,255,255,.26) 0 6deg, rgba(255,255,255,0) 6deg 14deg)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 40% 50% at 50% 60%, rgba(255,246,200,.85), rgba(255,246,200,0) 70%)"></div>'
    '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 75% 75% at 50% 50%, rgba(0,0,0,0) 60%, rgba(20,30,90,.45))"></div>', 960, 0, 1920, 1080)
# cartão de interface (como o celular/TV/placar das referências): a TV com o ◄◄
obj('<div style="width:100%;height:100%;border-radius:26px;background:#1E2A5A;border:10px solid #fff;box-shadow:0 0 40px rgba(25,224,224,.8),0 12px 0 rgba(0,0,0,.25);transform:rotate(4deg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px">'
    '<div style="position:absolute;top:18px;right:22px;background:#E8403A;color:#fff;font:700 26px Fredoka;padding:2px 14px;border-radius:10px">● LIVE</div>'
    '<svg viewBox="0 0 200 100" style="width:62%;filter:drop-shadow(0 0 18px #19E0E0)"><path d="M100 10 L10 50 L100 90 Z M190 10 L100 50 L190 90 Z" fill="#19E0E0" stroke="#fff" stroke-width="7" stroke-linejoin="round"/></svg>'
    '<div style="font:400 52px Luckiest Guy;color:#fff;letter-spacing:3px">10 SECONDS</div></div>', 1600, 60, 520, 330)
# elenco reagindo (menor, atrás e à direita)
obj(adesivo(pose(P.boneco("granny", "mg", "estrela"), 145, -110)), 250, 520, 420, 600)
obj(adesivo(pose(P.boneco("mia", "mm", "feliz"), 110, -150)), 1580, 470, 410, 590)
obj(adesivo(pose(P.boneco("oops", "mo", "espanto"), 150, -100)), 1830, 600, 360, 520)
# herói: braços abertos para cima, susto com suor, cortado embaixo
obj(adesivo(pose(P.boneco("rewind", "mr", "susto"), 135, -135), "rgba(120,240,255,.95)"), 880, 260, 880, 1190)
# título no canto superior esquerdo
obj("<div style='transform:rotate(-3deg);transform-origin:left top'>"
    + titulo("REWIND", 120, "linear-gradient(#FFFFFF 10%, #D4F4FF 45%, #73CFFF 100%)", "#16306E", "#0D1B45")
    + "<div style='height:22px'></div>"
    + titulo("REAL LIFE?!", 186, "linear-gradient(#FFF8C2 5%, #FFD43B 45%, #F5960F 100%)", "#5B2A0A", "#3A1604") + "</div>", 470, 70, 900)
obj(''.join(brilho(x, y, s) for x, y, s in ((520, 470, 60), (1240, 330, 46), (1150, 820, 38), (330, 640, 34), (1540, 420, 40), (90, 590, 28), (1500, 960, 30))), 960, 0, 1920, 1080)
v.gravar(".")
