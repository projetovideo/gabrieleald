# Cenários (um com cor própria por noite) e HUD do vídeo da fogueira.
import random
from objetos_fogueira import *
_rd = S16._r
def _pinheiro(x, y, s, cor, sw=7): return f'<g transform="translate({x} {y}) scale({s})"><rect x="-13" y="-40" width="26" height="46" fill="#4A3050"/><path d="M0 -330 L 66 -210 H 38 L 88 -120 H 50 L 106 -30 H -106 L -50 -120 H -88 L -38 -210 H -66 Z" fill="{cor}" stroke="{C}" stroke-width="{sw/s:.1f}" stroke-linejoin="round"/></g>'
def _mata(y, seed, cores, n=14, s=(1.2, 2.0), sw=7):
    r = random.Random(seed); return "".join(_pinheiro(int(-60 + k * 2040 / (n - 1) + r.randint(-40, 40)), y + r.randint(-12, 12), round(r.uniform(*s), 2), cores[k % len(cores)], sw) for k in range(n))
def _estrelas(seed=3, n=34, ate=420): r = random.Random(seed); return "".join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,ate)}" r="{r.choice((2,3,3,5))}" fill="#FFF6C8" opacity="{r.uniform(.5,1):.2f}"/>' for _ in range(n))
TEMA = {"noite": ("#1B1450", "#4A35A8", "#2F7A63", "#3F9A78", "#25406E", "#1E2F5C"), "manha": ("#FF9E6B", "#FFD9A0", "#5BBF5E", "#74D46E", "#4E9A7A", "#3D8068"),
        "neve": ("#3D6FC2", "#A9D6F8", "#E6F3FF", "#F8FCFF", "#7FA8D0", "#6490BE"), "chuva": ("#141A33", "#34406A", "#2B5A5E", "#376E70", "#1D3350", "#172844"), "estranha": ("#2B0F4E", "#8A3FA0", "#4B7A4E", "#5E9460", "#3D2A6B", "#2F1F58")}
TENDAS = ((250, "#19C2C2"), (560, "#FF8A1F"), (1360, "#FFD45A"), (1670, "#4CC35A"))
def acamp(n=4, tema="noite", placa=True, tendas=True, fogo=True, olhos=None):
    """O acampamento: barracas ao fundo, fogueira no centro, placa velha à esquerda. olhos = distância do monstro (1 perto .. 5 longe)."""
    c1, c2, g1, g2, m1, m2 = TEMA[tema]; noite = tema not in ("manha",)
    o = f'<defs><linearGradient id="ceuF{tema}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#ceuF{tema})"/>'
    if tema in ("noite", "neve", "estranha"): o += _estrelas() + '<circle cx="1640" cy="170" r="74" fill="#FFF3B0"/><circle cx="1612" cy="156" r="14" fill="#F0DD8E"/><circle cx="1662" cy="196" r="10" fill="#F0DD8E"/>'
    if tema == "manha": o += '<circle cx="960" cy="520" r="210" fill="#FFF1A0" opacity=".9"/>'
    o += f'<g style="filter:blur(2px)">{_mata(690, 5, (m1, m2), 15, (1.5, 2.2))}</g>'
    if olhos:
        k = {5: .42, 4: .6, 3: .85, 2: 1.2, 1: 1.7}[olhos]; o += f'<g transform="translate({960 - 100*k} {430 - 60*k}) scale({k})"><ellipse cx="100" cy="90" rx="170" ry="150" fill="#0B0820" opacity=".8"/>{miolo(OLHOS_M())}</g>'
    o += f'<path d="M-10 690 Q 480 640 960 672 T 1930 680 V 1090 H -10 Z" fill="{g1}" stroke="{C}" stroke-width="8"/><ellipse cx="960" cy="850" rx="760" ry="170" fill="{g2}"/>'
    if tendas:
        for x, cor in TENDAS: o += G_(BARRACA(cor), x - 130, 470, 1.3)
    if tema == "neve": o += "".join(f'<ellipse cx="{x}" cy="{y}" rx="{w}" ry="26" fill="#fff" stroke="#BBD6EE" stroke-width="6"/>' for x, y, w in ((300, 740, 170), (1640, 745, 190), (900, 1040, 260)))
    if placa: o += G_(PLACA_T(), 44, 560, .62)
    if fogo: o += f'<g transform="translate(960 770) scale(1.15)">{miolo(FOGUEIRA(n))}</g>'
    if tema == "neve": r = random.Random(9); o += "".join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,1080)}" r="{r.randint(5,13)}" fill="#fff" opacity=".9"/>' for _ in range(60))
    if tema == "chuva": r = random.Random(8); o += "".join(f'<path d="M{x} {y} l -22 90" stroke="#9FD4FF" stroke-width="7" opacity=".6" stroke-linecap="round"/>' for x, y in ((r.randint(0, 1960), r.randint(-60, 1040)) for _ in range(90)))
    return S16._svg(o)
def fogo_perto(n=4, tema="noite"):
    """Close da fogueira, do chão."""
    c1, c2, g1, g2, m1, m2 = TEMA[tema]
    return S16._svg(f'<rect width="1920" height="1080" fill="{c1}"/><circle cx="960" cy="540" r="640" fill="{c2}" opacity=".6"/><g style="filter:blur(4px)">{_mata(720, 8, (m1, m2), 9, (2, 2.8))}</g><path d="M-10 760 Q 960 690 1930 760 V 1090 H -10 Z" fill="{g1}" stroke="{C}" stroke-width="8"/><g transform="translate(960 820) scale({2.2})">{miolo(FOGUEIRA(n))}</g>')
def floresta(olhos=0, tema="noite", luz=False):
    """Só a mata fechada. olhos = escala do par de olhos (0 = nenhum); luz = a luzinha laranja da Granny lá no fundo."""
    c1, c2, g1, g2, m1, m2 = TEMA[tema]
    o = f'<rect width="1920" height="1080" fill="{c1}"/><ellipse cx="960" cy="520" rx="1000" ry="460" fill="{c2}" opacity=".55"/><g style="filter:blur(3px)">{_mata(760, 21, (m1, m2), 13, (1.9, 2.7))}</g>'
    if olhos: o += f'<g transform="translate({960-100*olhos} {470-60*olhos}) scale({olhos})"><ellipse cx="100" cy="80" rx="180" ry="150" fill="#0B0820" opacity=".85"/>{miolo(OLHOS_M())}</g>'
    if luz: o += f'<circle cx="960" cy="640" r="230" fill="#FFB02E" opacity=".22"/><circle cx="960" cy="640" r="110" fill="#FFD21F" opacity=".35"/><g transform="translate(960 676)">{CHAMA(.5)}</g>'
    return S16._svg(o + f'<path d="M-10 800 Q 900 750 1930 810 V 1090 H -10 Z" fill="{g1}" stroke="{C}" stroke-width="8"/>' + _pinheiro(60, 1100, 2.9, "#1E4A4A") + _pinheiro(1880, 1110, 3.0, "#1E4A4A"))
def lago(fundo=False):
    o = '<rect width="1920" height="1080" fill="#123A66"/><rect width="1920" height="470" fill="#1F5C8F"/>' + _estrelas(6, 40, 260) + '<circle cx="380" cy="150" r="70" fill="#FFF3B0"/><g style="filter:blur(2px)">' + _mata(480, 13, ("#1C4A5E", "#17405A"), 17, (.8, 1.3)) + '</g>'
    o += f'<path d="M-10 470 Q 60 450 130 470 T 410 470 T 690 470 T 970 470 T 1250 470 T 1530 470 T 1810 470 T 2090 470 V 1090 H -10 Z" fill="#19A3B8" stroke="{C}" stroke-width="8"/><path d="M-10 690 q 80 -24 160 0 t 320 0 t 320 0 t 320 0 t 320 0 t 320 0 t 320 0 V 1090 H -10 Z" fill="#128AA6"/>'
    o += '<path d="M300 560 h 180 M700 620 h 120 M1180 560 h 220 M1560 650 h 140 M330 520 h 90 M120 900 h 240 M1400 920 h 260 M820 860 h 180" stroke="#8FF0F0" stroke-width="11" stroke-linecap="round" opacity=".6"/>'
    if fundo: o += '<ellipse cx="960" cy="800" rx="620" ry="180" fill="#0A3A58" opacity=".85"/><path d="M1100 690 L 1180 540 L 1240 690 Z" fill="#0A3A58" opacity=".95"/>'
    return S16._svg(o)
def margem():
    """Beira do lago, com a outra margem cheia de lenha ao longe."""
    return S16._svg('<rect width="1920" height="1080" fill="#1F5C8F"/>' + _estrelas(6, 40, 260) + '<g style="filter:blur(2px)">' + _mata(420, 13, ("#1C4A5E", "#17405A"), 17, (.8, 1.2)) + f'</g><rect x="-10" y="420" width="1940" height="340" fill="#19A3B8" stroke="{C}" stroke-width="8"/><path d="M200 520 h 180 M700 600 h 200 M1200 510 h 220 M1500 640 h 200 M420 690 h 160" stroke="#8FF0F0" stroke-width="11" stroke-linecap="round" opacity=".6"/>'
        + f'<path d="M-10 760 Q 500 720 960 752 T 1930 742 V 1090 H -10 Z" fill="#E9C98A" stroke="{C}" stroke-width="8"/>' + G_(TORA(False), 880, 300, .6) + G_(TORA(False), 960, 290, .6) + G_(TORA(False), 1040, 300, .6))
def colina():
    """Ladeira de neve: a bola desce da esquerda para a direita."""
    return S16._svg('<rect width="1920" height="1080" fill="#3D6FC2"/><rect width="1920" height="620" fill="#7FB4EA" opacity=".5"/><g style="filter:blur(2px)">' + _mata(560, 4, ("#7FA8D0", "#6490BE"), 14, (1.3, 2)) + f'</g><path d="M-10 480 L 1930 900 V 1090 H -10 Z" fill="#F4FAFF" stroke="{C}" stroke-width="9"/><path d="M60 560 l 320 70 M700 740 l 260 56 M1200 830 l 300 66" stroke="#BBD6EE" stroke-width="13" stroke-linecap="round"/>')
def caverna():
    r = random.Random(6); cr = "".join(f'<path d="M{x} {y} l {w*.5} {-h} l {w*.5} {h} Z" fill="{c}" stroke="{C}" stroke-width="7" stroke-linejoin="round"/>' for x, y, w, h, c in ((160, 830, 90, 190, "#7FF3FF"), (240, 840, 70, 120, "#36C8FF"), (1600, 830, 100, 220, "#FF8FD0"), (1700, 840, 70, 130, "#FF5DB1"), (1480, 836, 60, 90, "#7FF3FF")))
    est = "".join(f'<path d="M{x} -10 L {x+w/2} {h} L {x+w} -10 Z" fill="#4B2F86" stroke="{C}" stroke-width="7"/>' for x, w, h in ((40, 130, 260), (260, 90, 150), (430, 120, 210), (1340, 110, 190), (1500, 140, 270), (1740, 120, 180)))
    return S16._svg(f'<rect width="1920" height="1080" fill="#3A2270"/><path d="M220 840 Q 300 200 960 180 Q 1620 200 1700 840 Z" fill="#241452"/><ellipse cx="960" cy="560" rx="520" ry="330" fill="#1A0E40"/>{est}<path d="M-10 830 Q 960 780 1930 830 V 1090 H -10 Z" fill="#6A4AB0" stroke="{C}" stroke-width="8"/>{cr}')
def breu(): return S16._svg('<rect width="1920" height="1080" fill="#0B0820"/><ellipse cx="960" cy="560" rx="900" ry="460" fill="#1C1546" opacity=".8"/>', luz=False)
def clareira():
    """Onde o Tiny mora: clareira roxa no meio da mata, com a luz da tora."""
    c1, c2, g1, g2, m1, m2 = TEMA["estranha"]
    return S16._svg(f'<rect width="1920" height="1080" fill="#22104A"/><circle cx="960" cy="560" r="760" fill="#FF8A1F" opacity=".2"/><circle cx="960" cy="640" r="480" fill="#FFB02E" opacity=".25"/><g style="filter:blur(2px)">{_mata(760, 31, ("#3D2A6B", "#2F1F58"), 13, (1.9, 2.6))}</g><path d="M-10 800 Q 960 750 1930 800 V 1090 H -10 Z" fill="#5A3F9A" stroke="{C}" stroke-width="8"/><ellipse cx="960" cy="930" rx="700" ry="110" fill="#7A58C0"/>')
def enchente():
    return S16._svg('<rect width="1920" height="1080" fill="#141A33"/><g style="filter:blur(2px)">' + _mata(620, 5, ("#1D3350", "#172844"), 14, (1.5, 2.2)) + f'</g><path d="M-10 610 q 60 -44 120 0 t 240 0 t 240 0 t 240 0 t 240 0 t 240 0 t 240 0 t 240 0 t 240 0 V 1090 H -10 Z" fill="#3D9BE0" stroke="{C}" stroke-width="9"/><path d="M100 720 h 240 M620 800 h 300 M1200 730 h 240 M1500 860 h 220 M300 920 h 260" stroke="#BDEBFF" stroke-width="13" stroke-linecap="round" opacity=".8"/>')

def hud_fogueira(fim, noites, estouros, reinicio, dist, some):
    """noites: [(t,'7','SUBTÍTULO')]; estouros: [(t, índice 0-4)] tora some; reinicio: [(t, quantas toras voltam)]; dist: [(t,'400 FT')]; some: [(a,b)]."""
    js = []; cx = f"background:linear-gradient(#24306A,#151C46);border:5px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)"
    card = "".join(f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 24px 8px 10px">'
                   f'<div style="min-width:74px;height:66px;box-sizing:border-box;padding:0 8px;border-radius:14px;background:#14122B;border:4px solid #FFC81F;display:flex;align-items:center;justify-content:center;font:400 44px/1 Luckiest Guy;color:#7FF3FF">{n}</div>'
                   f'<div><div style="font:700 24px/1.1 Fredoka;color:#FFD21F">NIGHT</div><div style="font:400 32px/1.1 Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(s)}</div></div></div>' for k, (_, n, s) in enumerate(noites))
    tr = "".join(f'<div style="position:relative;width:58px;height:54px"><div id="hud-b{k}" style="position:absolute;left:1px;top:-6px;width:56px;height:62px"><svg viewBox="-90 -200 180 250" style="width:100%;height:100%;overflow:visible">{tora(0, 22, 0, False)}{CHAMA(.95)}</svg></div>'
                 f'<div id="hud-x{k}" style="position:absolute;left:0;top:2px;width:58px;text-align:center;font:400 54px/1 Luckiest Guy;color:#FF4A4A;-webkit-text-stroke:7px {C};paint-order:stroke fill;opacity:0">X</div></div>' for k in range(5))
    cont = (f'<div style="position:absolute;left:50%;top:26px;transform:translateX(-50%);{cx};border-radius:26px;padding:18px 22px 8px">'
            f'<div style="position:absolute;left:50%;top:-20px;transform:translateX(-50%);background:#FFD21F;border:4px solid {C};border-radius:12px;padding:2px 14px;font:400 24px/1 Luckiest Guy;color:{C};white-space:nowrap">FIRE</div><div style="display:flex">{tr}</div></div>')
    pas = (f'<div id="hud-p" style="position:absolute;right:28px;top:24px;display:flex;align-items:center;gap:14px;{cx};border-radius:22px;padding:8px 20px;transform-origin:100% 0%"><div style="width:92px;height:56px;background:#0B0820;border-radius:12px;border:4px solid #FFC81F;padding:4px;box-sizing:border-box">{OLHOS_M()}</div><div style="position:relative;width:196px;height:66px">'
           + "".join(f'<div id="hud-n{k}" style="position:absolute;inset:0;opacity:0;text-align:center;white-space:nowrap;font:400 {54 if len(n) < 7 else 42}px/66px Luckiest Guy;color:#FF5D3A">{H.escape(n)}</div>' for k, (_, n) in enumerate(dist)) + '</div></div>')
    for k, (t, _, _) in enumerate(noites):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{t});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{t});')
    ev = sorted([(t, "x", k) for t, k in estouros] + [(t, "r", q) for t, q in reinicio])
    for t, tp, k in ev:
        if tp == "x": js.append(f'tl.set("#hud-b{k}",{{opacity:0.2}},{t});tl.set("#hud-x{k}",{{opacity:1}},{t});tl.fromTo("#hud-x{k}",{{scale:2.6}},{{scale:1,duration:0.25,ease:"back.out(2)"}},{t});')
        else:
            for j in range(5): js.append(f'tl.set("#hud-b{j}",{{opacity:{1 if j < k else .2}}},{t});tl.set("#hud-x{j}",{{opacity:{0 if j < k else 1}}},{t});')
    for k, (t, _) in enumerate(dist):
        if k: js.append(f'tl.set("#hud-n{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-n{k}",{{opacity:1}},{t});tl.fromTo("#hud-p",{{scale:1.3}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for a, b in sorted(some): js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style><div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{cont}{pas}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')

if __name__ == "__main__":   # folha de prova: python roteiro/fundos_fogueira.py → prova.html
    fs = [acamp(5, olhos=5), acamp(3, "manha"), acamp(2, "neve"), acamp(0, "chuva", olhos=1), acamp(1, "estranha"), fogo_perto(4), fogo_perto(0, "chuva"), floresta(1), floresta(luz=True), lago(), lago(True), margem(), colina(), caverna(), clareira(), enchente()]
    ob = [TINY(e) for e in ("sombra", "feliz", "medo", "choro", "riso")] + [PLACA_T(), PLACA_T(True), TORA(), OLHOS_M(), PATA_M(), PEGADA_M(), BISCOITO(), MIGALHAS(), SACO(), BALDE(), AGUA(), GOTA(), MARSH(), BARRACA(), MAO(), CHINELO(), OCULOS(), GUARDA_CHUVA(), BARCO(), BARCO(True), KEVIN(), KEVIN("coca"), KEVIN("espirro"), KEVIN("feliz"), PIZZA(), NEVINHO(), BOLA_NEVE(True), COBERTOR(), GARY(), GARY("choro"), MICRO(), ARVORE_V(), ARVORE_V("chora"), ARVORE_V("dorme"), ARVORE_V("parada"), CADEIRA(), FOTO("1"), PILHA_FOTOS(), MOITA(), SOL(), URSO()]
    css = '@font-face{font-family:"Luckiest Guy";src:url(assets/fonts/luckiest-guy-latin-400-normal.woff2)}body{margin:0;background:#9ab;width:1920px}.f{display:inline-block;width:470px;height:265px;overflow:hidden;margin:3px;position:relative}.f>*{width:100%!important;height:100%!important}.o{display:inline-block;width:170px;height:170px;margin:16px 30px;vertical-align:top}'
    open("prova.html", "w", encoding="utf-8").write(f"<meta charset=utf8><style>{css}</style>" + "".join(f"<div class=f>{x}</div>" for x in fs) + "<br>" + "".join(f'<div class="o">{x}</div>' for x in ob))
