# Cenários do vídeo do ovo (cada nível é um pedaço do jardim visto de muito perto) e o HUD de níveis.
import random
from objetos_ovo import *
CEU = '<rect width="1920" height="1080" fill="#4FB4FF"/><rect y="300" width="1920" height="260" fill="#8AD2FF"/><rect y="470" width="1920" height="250" fill="#C4ECFF"/><circle cx="1650" cy="150" r="92" fill="#FFF3A0"/><circle cx="1650" cy="150" r="66" fill="#FFE04A"/>'
NUV = lambda *ps: "".join(f'<g transform="translate({x} {y}) scale({k})" fill="#fff"><circle cx="0" cy="0" r="46"/><circle cx="56" cy="-22" r="56"/><circle cx="116" cy="0" r="44"/><rect x="0" y="0" width="116" height="44" rx="20"/></g>' for x, y, k in ps)
def _casa(x, y, k=1): return (f'<g transform="translate({x} {y}) scale({k})"><rect x="0" y="0" width="420" height="270" fill="#FFF1D0" {L_} stroke-width="9"/><path d="M-40 10 L 210 -150 L 460 10 Z" fill="#E8604C" {L_} stroke-width="10"/><rect x="170" y="110" width="84" height="160" rx="6" fill="#19A3B8" {L_} stroke-width="8"/><circle cx="236" cy="194" r="7" fill="#FFD21F"/>'
    + "".join(f'<rect x="{a}" y="90" width="92" height="84" rx="8" fill="#BFE8FF" {L_} stroke-width="8"/><path d="M{a+46} 90 v 84 M{a} 132 h 92" stroke="#fff" stroke-width="7"/>' for a in (40, 292)) + '</g>')
def _cerca(y, x0=0, x1=1920): return f'<rect x="{x0}" y="{y+26}" width="{x1-x0}" height="16" fill="#fff" {L_} stroke-width="6"/>' + "".join(f'<path d="M{x} {y+90} V {y+12} L {x+20} {y-8} L {x+40} {y+12} V {y+90} Z" fill="#fff" {L_} stroke-width="6"/>' for x in range(x0, x1, 96))
def _xadrez(x0, y0, x1, y1, esc, n=7, m=4, cor="#FF4A4A"):
    """Toalha xadrez em perspectiva (trapézio): y0 = fundo, y1 = frente; esc = estreitamento do fundo."""
    cx, L = (x0 + x1) / 2, x1 - x0
    px = lambda u, v: (cx + (u - .5) * L * (esc + (1 - esc) * v), y0 + (y1 - y0) * v ** 1.5)
    o = "M%d %d L %d %d L %d %d L %d %d Z" % (*px(0, 0), *px(1, 0), *px(1, 1), *px(0, 1))
    q = "".join("M%d %d L %d %d L %d %d L %d %d Z" % (*px(i/n, j/m), *px((i+1)/n, j/m), *px((i+1)/n, (j+1)/m), *px(i/n, (j+1)/m)) for j in range(m) for i in range(n) if (i + j) % 2)
    return f'<path d="{o}" fill="#FFF8F0" {L_} stroke-width="10"/><path d="{q}" fill="{cor}"/><path d="{o}" fill="none" {L_} stroke-width="10"/>'
def jardim(mesa=True, sapato=True, alto=False):
    """O piquenique inteiro, em tamanho normal: tudo o que depois vira 'mapa'."""
    o = CEU + NUV((240, 140, 1.1), (980, 110, 1.3)) + _cerca(500) + _casa(1240, 330, 1.05) + "".join(f'<g transform="translate({x} {y}) scale({k})"><rect x="-22" y="-10" width="44" height="150" fill="#8A5A33" {L_} stroke-width="8"/><circle cx="0" cy="-90" r="112" fill="#4CC35A" {L_} stroke-width="9"/><circle cx="-30" cy="-120" r="30" fill="#7FE07A"/></g>' for x, y, k in ((110, 460, 1.2), (1080, 480, .8)))
    o += f'<path d="M-10 590 Q 960 560 1930 590 V 1090 H -10 Z" fill="#6FD45A" {L_} stroke-width="8"/><ellipse cx="960" cy="980" rx="900" ry="200" fill="#85E56C"/>'
    r = random.Random(5); o += "".join(f'<path d="M{x} {y} l 8 -26 l 8 26 l 10 -20 l 4 20" fill="none" stroke="#3FA94A" stroke-width="6" stroke-linecap="round"/>' for x, y in ((r.randint(20, 1880), r.randint(640, 1050)) for _ in range(26)))
    if mesa: o += _xadrez(420, 690, 1500, 990, .72) + G_(BOLO(), 760, 520, 1.0) + G_(LIMONADA(), 1190, 620, .95) + G_(NUGGETS(), 520, 720, .8)
    if sapato: o += G_(SAPATO(), 1560, 800, .62)
    return S16._svg(o)
def loja():
    """A lojinha de ovos do pai."""
    o = CEU + NUV((120, 130, 1), (1500, 320, .8)) + _cerca(520) + f'<path d="M-10 620 H 1930 V 1090 H -10 Z" fill="#6FD45A" {L_} stroke-width="8"/>'
    fr = o; o = f'<rect x="420" y="250" width="1080" height="420" fill="#FFE3B0" {L_} stroke-width="11"/><path d="M420 380 H 1500 M420 520 H 1500" {L_} stroke-width="14"/>'
    cor = ("#FF8FB8", "#7FF3FF", "#B58CE8", "#FFA43A", "#7CD957", "#5DB6FF")
    o += "".join(f'<ellipse cx="{500+k*115}" cy="{y}" rx="36" ry="48" fill="{cor[(k+j)%6]}" {L_} stroke-width="8"/><circle cx="{488+k*115}" cy="{y-12}" r="8" fill="#fff" opacity=".8"/>' for j, y in enumerate((328, 468)) for k in range(9))
    o += "".join(f'<path d="M{380+k*145} 190 H {525+k*145} V 262 q -72 54 -145 0 Z" fill="{"#E8403A" if k%2 == 0 else "#fff"}" {L_} stroke-width="9"/>' for k in range(8))
    o += f'<rect x="640" y="52" width="640" height="128" rx="26" fill="#FFD21F" {L_} stroke-width="12"/>' + T_(960, 150, "DAD'S EGGS", 94, "#fff", 18) + f'<rect x="340" y="650" width="1240" height="440" fill="#C98A4B" {L_} stroke-width="12"/><rect x="310" y="628" width="1300" height="46" rx="14" fill="#E8B878" {L_} stroke-width="11"/>'
    return S16._svg(fr + f'<g transform="translate(0 78)">{o}</g>')
def _lamina(x, base, h, w, curva, cor): return f'<path d="M{x-w/2} {base} Q {x-w/3+curva*.3} {base-h*.6} {x+curva} {base-h} Q {x+w/2+curva*.3} {base-h*.5} {x+w/2} {base} Z" fill="{cor}" {L_} stroke-width="9"/><path d="M{x} {base-20} Q {x+curva*.16} {base-h*.5} {x+curva*.8} {base-h*.86}" fill="none" stroke="#fff" stroke-width="7" opacity=".28"/>'
def selva(giz=False, aberta=False):
    """A grama vista por quem é do tamanho de um dedo. giz = o giz de cera laranja lá atrás."""
    r = random.Random(11); o = CEU + NUV((420, 190, 1.2), (1100, 120, 1))
    o += "".join(_lamina(x, 860, r.randint(560, 760), 92, r.randint(-120, 120), ("#8FE07A", "#A4EA8C")[k % 2]) for k, x in enumerate(range(20, 1920, 118)))
    if giz: o += G_(GIZ(), 1170, 60, 1.16)
    o += f'<g transform="translate(330 300)"><path d="M0 0 Q 30 300 -10 620" fill="none" stroke="{C}" stroke-width="36"/><path d="M0 0 Q 30 300 -10 620" fill="none" stroke="#3FA94A" stroke-width="20"/>' + "".join(f'<ellipse cx="0" cy="-92" rx="34" ry="74" fill="#fff" {L_} stroke-width="8" transform="rotate({a})"/>' for a in range(0, 360, 45)) + f'<circle r="48" fill="#FFD21F" {L_} stroke-width="9"/></g>'
    o += f'<path d="M-10 830 Q 960 780 1930 830 V 1090 H -10 Z" fill="#5CC44E" {L_} stroke-width="9"/><ellipse cx="960" cy="980" rx="820" ry="110" fill="#79DB62"/>'
    if not aberta: o += "".join(_lamina(x, 1110, h, 170, c, cor) for x, h, c, cor in ((40, 1000, 120, "#3FB34A"), (190, 760, -90, "#58C95A"), (1740, 800, 110, "#58C95A"), (1890, 1020, -130, "#3FB34A")))
    return S16._svg(o + f'<circle cx="700" cy="880" r="30" fill="#BDEBFF" {L_} stroke-width="7"/><circle cx="1290" cy="910" r="22" fill="#BDEBFF" {L_} stroke-width="6"/>')
def deserto(longe=True, cor="#FF4A4A"):
    """A toalha xadrez. Ao longe: a montanha rosa (bolo) e a torre amarela (jarra)."""
    o = CEU + NUV((300, 150, 1.2), (1260, 120, 1)) + f'<path d="M-10 560 Q 400 530 960 552 T 1930 548 V 640 H -10 Z" fill="#8FE07A" {L_} stroke-width="7"/>'
    if longe: o += G_(BOLO(), 1120, 330, .62) + G_(LIMONADA(), 560, 400, .66)
    return S16._svg(o + _xadrez(-900, 580, 2820, 1150, .42, 13, 6, cor))
def monte(alto=False):
    """Candy Mountain: a cobertura do bolo vista da base. alto = mais perto do topo."""
    conf = random.Random(8); cs = ("#FFD21F", "#36C8FF", "#39E07A", "#fff", "#B58CE8")
    o = CEU + NUV((160, 170, 1.1), (1420, 260, 1))
    o += _xadrez(-900, 760, 2820, 1150, .5, 13, 4) + f'<rect x="900" y="-40" width="120" height="330" rx="16" fill="#7FF3FF" {L_} stroke-width="12"/><path d="M906 70 L 1014 10 M906 180 L 1014 120" stroke="#fff" stroke-width="30"/><path d="M-60 1090 C 200 900 420 300 780 236 Q 960 200 1140 236 C 1500 300 1720 900 1980 1090 Z" fill="#FF8FC8" {L_} stroke-width="12"/><path d="M560 470 C 640 320 740 270 960 262 C 1180 270 1280 320 1360 470 Q 1280 560 1200 470 Q 1110 600 1020 480 Q 930 640 840 480 Q 740 590 690 470 Q 610 540 560 470 Z" fill="#FFB8DE"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="92" height="32" rx="16" fill="{cs[k%5]}" {L_} stroke-width="7" transform="rotate({conf.randint(-60, 60)} {x} {y})"/>' for k, (x, y) in enumerate(((420, 820), (640, 700), (1260, 720), (1480, 860), (860, 860), (1080, 640), (760, 560), (1150, 930), (300, 980), (1620, 1000), (560, 960))))
    return S16._svg(o)
def topo():
    """O alto do bolo: chão de glacê, a vela gigante e o jardim desfocado lá embaixo."""
    o = CEU + NUV((200, 260, 1.2), (1500, 340, 1)) + f'<path d="M-10 640 H 1930 V 800 H -10 Z" fill="#8FE07A"/><rect x="1380" y="-40" width="210" height="760" rx="24" fill="#7FF3FF" {L_} stroke-width="12"/><path d="M1386 160 L 1584 60 M1386 360 L 1584 260 M1386 560 L 1584 460" stroke="#fff" stroke-width="46"/>'
    o += f'<path d="M-10 720 Q 960 640 1930 720 V 1090 H -10 Z" fill="#FF8FC8" {L_} stroke-width="11"/><ellipse cx="900" cy="900" rx="860" ry="130" fill="#FFB8DE"/>'
    return S16._svg(o + "".join(f'<rect x="{x}" y="{y}" width="110" height="38" rx="19" fill="{c}" {L_} stroke-width="8" transform="rotate({a} {x} {y})"/>' for x, y, a, c in ((120, 860, 18, "#FFD21F"), (420, 1000, -24, "#36C8FF"), (1180, 1010, 12, "#39E07A"), (1660, 900, -30, "#fff"), (760, 830, 34, "#FFD21F"))))
def mar(gelo=0, torto=False):
    """A limonada. A 'parede' ao fundo é o vidro do copo; a ilha é a rodela de limão."""
    o = '<rect width="1920" height="1080" fill="#BDF0FF"/><rect y="250" width="1920" height="300" fill="#DDF8FF"/><path d="M-10 60 Q 960 -70 1930 60 V 130 Q 960 0 -10 130 Z" fill="#fff" opacity=".9"/><path d="M180 160 V 560 M300 140 V 560 M1620 140 V 560" stroke="#fff" stroke-width="34" opacity=".65" stroke-linecap="round"/>'
    o += f'<path d="M1180 566 A 210 210 0 0 1 1600 566 Z" fill="#FFF6A8" {L_} stroke-width="11"/><path d="M1210 566 A 180 180 0 0 1 1570 566 Z" fill="#FFE04A"/><path d="M1390 566 V 392 M1390 566 L 1260 446 M1390 566 L 1520 446" stroke="#FFF6A8" stroke-width="13"/>'
    if gelo: o += f'<g transform="translate({960-110*gelo} {600-150*gelo}) scale({gelo})">{miolo(GELO_C())}</g>'
    o += f'<path d="M-10 560 Q 60 536 130 560 T 410 560 T 690 560 T 970 560 T 1250 560 T 1530 560 T 1810 560 T 2090 560 V 1090 H -10 Z" fill="#FFD92E" {L_} stroke-width="9"/><path d="M-10 780 q 80 -28 160 0 t 320 0 t 320 0 t 320 0 t 320 0 t 320 0 t 320 0 V 1090 H -10 Z" fill="#FFC81F"/>'
    o += '<path d="M260 660 h 200 M760 700 h 140 M1180 650 h 240 M1580 730 h 150 M140 960 h 260 M1380 980 h 280" stroke="#FFF6B8" stroke-width="13" stroke-linecap="round"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="none" stroke="#FFF6B8" stroke-width="7"/>' for x, y, q in ((620, 880, 26), (680, 930, 14), (1240, 890, 22), (340, 820, 16), (1700, 880, 28)))
    return S16._svg(f'<g transform="rotate(-14 960 540) translate(-250 -160) scale(1.28)">{o}</g>' if torto else o)
def caverna():
    """Dentro do sapato do pai: pano azul com costura, a 'porta' redonda e o cheiro verde."""
    o = f'<rect width="1920" height="1080" fill="#3E7BE0"/><path d="M-10 -10 H 1930 V 260 Q 960 60 -10 260 Z" fill="#2C5FC0" {L_} stroke-width="9"/><path d="M-10 214 Q 960 14 1930 214" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="46 30"/><ellipse cx="1380" cy="470" rx="300" ry="330" fill="#C4ECFF" {L_} stroke-width="14"/><path d="M1100 560 Q 1380 520 1662 560 Q 1620 800 1380 800 Q 1140 800 1100 560 Z" fill="#8FE07A"/><ellipse cx="1380" cy="470" rx="332" ry="362" fill="none" stroke="#fff" stroke-width="9" stroke-dasharray="40 28"/>'
    o += f'<path d="M-10 800 Q 960 740 1930 800 V 1090 H -10 Z" fill="#7FB0FF" {L_} stroke-width="10"/><path d="M60 880 H 1860 M60 980 H 1860" stroke="#5B92F0" stroke-width="12" stroke-dasharray="70 40"/>'
    return S16._svg(o + "".join(f'<path d="M{x} {y} q -70 -60 0 -120 q 70 -60 0 -130 q -60 -50 0 -110" fill="none" stroke="#9BE23A" stroke-width="30" stroke-linecap="round" opacity=".8"/>' for x, y in ((200, 760), (520, 700), (840, 780), (1780, 720))))
def gigante(sombra=False):
    """Chão da toalha, câmera baixa: o palco do 'chefão'."""
    o = CEU + NUV((200, 200, 1.4), (1300, 150, 1.2)) + "".join(_lamina(x, 820, h, 100, c, "#8FE07A") for x, h, c in ((60, 420, 60), (200, 330, -50), (1720, 380, 60), (1860, 460, -60))) + _xadrez(-1200, 700, 3120, 1200, .5, 13, 4)
    return S16._svg(o + ('<rect width="1920" height="1080" fill="#1C1546" opacity=".38"/>' if sombra else ""))
def mapa(dest=None):
    """O jardim visto de cima, com o caminho da turma. dest = peça que ganha o círculo (0 grama, 1 toalha, 2 bolo, 3 jarra, 4 sapato)."""
    pts = ((250, 800), (700, 830), (830, 470), (1210, 480), (1600, 720))
    o = '<rect width="1920" height="1080" fill="#79DB62"/>' + "".join(f'<path d="M{x} {y} l 10 -34 l 10 34 l 12 -26 l 6 26" fill="none" stroke="#3FA94A" stroke-width="8" stroke-linecap="round"/>' for x, y in ((120, 200), (300, 420), (160, 620), (90, 940), (340, 1000), (420, 160), (1700, 200), (1820, 480), (1500, 980), (1780, 1000), (240, 760)))
    o += "".join(f'<rect x="{470+i*125}" y="{170+j*125}" width="125" height="125" fill="{"#FF4A4A" if (i+j)%2 else "#FFF8F0"}"/>' for i in range(8) for j in range(6)) + f'<rect x="470" y="170" width="1000" height="750" rx="10" fill="none" {L_} stroke-width="12"/>' + G_(BOLO(), 640, 290, 1) + G_(LIMONADA(), 1100, 360, 1.1) + G_(SAPATO(), 1500, 620, .72)
    o += '<path d="M250 830 L 700 860 L 830 620 L 1180 640 L 1560 800" fill="none" stroke="#2B2340" stroke-width="22" stroke-dasharray="4 44" stroke-linecap="round"/>'
    if dest is not None: x, y = pts[dest]; o += f'<circle cx="{x}" cy="{y}" r="210" fill="none" stroke="{C}" stroke-width="34"/><circle cx="{x}" cy="{y}" r="210" fill="none" stroke="#FFD21F" stroke-width="18"/>'
    return S16._svg(o)
def ceu_alto(): return S16._svg(CEU + NUV((200, 320, 1.8), (900, 220, 1.5), (1440, 600, 2), (420, 860, 2.2), (1180, 940, 1.6)))
def branco(): return S16._svg('<rect width="1920" height="1080" fill="#FFFDF0"/><circle cx="960" cy="540" r="520" fill="#FFF3A0" opacity=".7"/>', luz=False)

def hud_ovo(fim, niveis, tamanhos, voce, on, some, trilha=(1, 10, 25, 40, 50, 75, 90, 99, 100)):
    """niveis: [(t, n, 'ÁREA')]; tamanhos: [(t, 'TXT')]; voce: t em que EGG vira YOU; on: t em que o REBIRTH acende; some: [(a, b)]."""
    js = []; cx = "background:linear-gradient(#24306A,#151C46);border:5px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)"
    card = "".join(f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 24px 8px 10px">'
                   f'<div style="min-width:74px;height:66px;box-sizing:border-box;padding:0 8px;border-radius:14px;background:#FF5A3C;border:4px solid #FFC81F;display:flex;align-items:center;justify-content:center;font:400 42px/1 Luckiest Guy;color:#fff;-webkit-text-stroke:6px {C};paint-order:stroke fill">{n}</div>'
                   f'<div><div style="font:700 24px/1.1 Fredoka;color:#FFD21F">LEVEL</div><div style="font:400 32px/1.1 Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(s)}</div></div></div>' for k, (_, n, s) in enumerate(niveis))
    bol = "".join(f'<div id="hud-b{k}" style="width:52px;height:46px;border-radius:14px;background:#3A4278;border:4px solid #fff;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font:400 22px/1 Luckiest Guy;color:#fff">{n}</div>' for k, n in enumerate(trilha))
    cont = (f'<div style="position:absolute;left:50%;top:26px;transform:translateX(-50%);{cx};border-radius:26px;padding:16px 16px 12px"><div style="position:absolute;left:50%;top:-20px;transform:translateX(-50%);background:#FFD21F;border:4px solid {C};border-radius:12px;padding:2px 14px;font:400 24px/1 Luckiest Guy;color:{C};white-space:nowrap">EGG LEVEL</div><div style="display:flex;gap:7px">{bol}</div>'
            f'<div style="position:absolute;left:50%;bottom:-30px;transform:translateX(-50%);width:190px;height:34px"><div id="hud-r0" style="position:absolute;inset:0;background:#8A8AA0;border:4px solid {C};border-radius:12px;text-align:center;font:400 20px/28px Luckiest Guy;color:#fff">REBIRTH: LOCKED</div><div id="hud-r1" style="position:absolute;inset:0;opacity:0;background:#39E07A;border:4px solid {C};border-radius:12px;text-align:center;font:400 22px/28px Luckiest Guy;color:{C}">REBIRTH!</div></div></div>')
    pas = (f'<div id="hud-p" style="position:absolute;right:28px;top:24px;display:flex;align-items:center;gap:12px;{cx};border-radius:22px;padding:8px 18px;transform-origin:100% 0%"><div style="position:relative;width:54px;height:66px"><div id="hud-e0" style="position:absolute;inset:0">{OVO_C(botao=False)}</div><div id="hud-e1" style="position:absolute;inset:-4px;opacity:0;font:400 30px/74px Luckiest Guy;color:#7FF3FF;text-align:center">YOU</div></div>'
           f'<div style="position:relative;width:216px;height:66px"><div style="font:700 22px/1 Fredoka;color:#FFD21F;text-align:center">AS BIG AS</div>' + "".join(f'<div id="hud-n{k}" style="position:absolute;left:0;right:0;top:22px;opacity:0;text-align:center;white-space:nowrap;font:400 {40 if len(n) < 9 else 33}px/44px Luckiest Guy;color:#fff">{H.escape(n)}</div>' for k, (_, n) in enumerate(tamanhos)) + '</div></div>')
    for k, (t, n, _) in enumerate(niveis):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{t});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{immediateRender:false,scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{t});')
        q = int(n)
        for j, m in enumerate(trilha): js.append(f'tl.set("#hud-b{j}",{{backgroundColor:"{"#FF5A3C" if m == q else "#3BE07A" if m < q else "#3A4278"}"}},{t});')
        if q in trilha: js.append(f'tl.fromTo("#hud-b{trilha.index(q)}",{{scale:1.7}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for k, (t, _) in enumerate(tamanhos):
        if k: js.append(f'tl.set("#hud-n{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-n{k}",{{opacity:1}},{t});tl.fromTo("#hud-p",{{scale:1.3}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    js.append(f'tl.set("#hud-e0",{{opacity:0}},{voce});tl.set("#hud-e1",{{opacity:1}},{voce});tl.set("#hud-r0",{{opacity:0}},{on});tl.set("#hud-r1",{{opacity:1}},{on});')
    for a, b in sorted(some): js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style><div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{cont}{pas}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')

if __name__ == "__main__":   # folha de prova: python roteiro/fundos_ovo.py → prova.html
    fs = [jardim(), loja(), selva(), selva(True), deserto(), monte(), topo(), mar(), mar(2.2), mar(torto=True), caverna(), gigante(), gigante(True), mapa(), mapa(2), ceu_alto()]
    ob = [OVO_C(), OVO_C(1), OVO_C(2), OVO_C(rosto="ri"), OVO_C(on=True), CASCAS(), TAMPA(), OURO_O(), OURO_O(True), ETIQ(), ETIQ("limpa"), ETIQ("verso"), PINCA(), ABELHA(), ABELHA("brava"), ABELHA("lambe"), FORMIGA(), FILA_F(), MULTIDAO(), DINO(), DINO("fome"), DINO("aberta"), DINO("sorri"), DINO("arroto"), OLHO_D(), BOLO(), BOLO(pegadas=True), LIMONADA(), SAPATO(), CORTADOR(), KETCHUP(), NUGGETS(), GIZ(), CADERNO(("NO BRANCHES", "SOFT DESERT")), GELO_C(), ESPATULA(), PERNA(), COROA_F(), PRECO("1 ROBUX"), MANCHA_K()]
    css = '@font-face{font-family:"Luckiest Guy";src:url(assets/fonts/luckiest-guy-latin-400-normal.woff2)}body{margin:0;background:#9ab;width:1920px}.f{display:inline-block;width:470px;height:265px;overflow:hidden;margin:3px;position:relative}.f>*{width:100%!important;height:100%!important}.o{display:inline-block;width:190px;height:190px;margin:16px 20px;vertical-align:top}'
    open("prova.html", "w", encoding="utf-8").write(f"<meta charset=utf8><style>{css}</style>" + "".join(f"<div class=f>{x}</div>" for x in fs) + "<br>" + "".join(f'<div class="o">{x}</div>' for x in ob))
