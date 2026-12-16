# Cenários 2D da torre de lava (andar 1, doces, gelo, lasers, cozinha do jogo, escuro, topo), objetos (botão da lava,
# placa da regra, plataforma TEAM JUMP, seta roxa, bilhete, micro-ondas, tablet, espaguete...) e o HUD com a pista no canto.
import random, html as H
from pecas import *
from objetos_base import T_, LED, miolo, G_
L_ = f'stroke="{C}" stroke-linejoin="round" stroke-linecap="round"'
PAL = ("#FF5D5D", "#36C8FF", "#FFD21F", "#7CD957", "#FF8FC8", "#B58CE8")
ROXO_M = "#9B4DFF"

# ---------------- objetos
def BOTAO_L(rotulo="PAR", aceso=False):
    """O botão da lava. Embaixo, a etiqueta: "PAR" (derretida) ou "PARENT"."""
    pino = 96 if not aceso else 108
    etq = (f'<rect x="40" y="206" width="160" height="50" rx="8" fill="#FFF1C2" {L_} stroke-width="7"/>' + T_(120, 245, rotulo, 34, C, 0)
           + ('<path d="M150 206 Q 160 236 152 262 Q 170 250 176 268 Q 186 240 200 232 L 200 206 Z" fill="#FF6A1A" stroke="#2B2340" stroke-width="6"/>' if rotulo == "PAR" else ""))
    return svg(f'<rect x="20" y="130" width="200" height="70" rx="14" fill="#3A4256" {L_} stroke-width="9"/>'
               f'<ellipse cx="120" cy="{pino + 30}" rx="86" ry="34" fill="#8E0F0F" {L_} stroke-width="8"/><ellipse cx="120" cy="{pino}" rx="86" ry="38" fill="#FF2A2A" {L_} stroke-width="9"/>'
               f'<rect x="34" y="{pino}" width="172" height="{130 - pino}" fill="#FF2A2A"/><ellipse cx="96" cy="{pino - 14}" rx="30" ry="10" fill="#fff" opacity=".55"/>' + T_(120, pino + 14, "LAVA", 34, "#fff", 7) + etq, "0 0 240 280")
def REGRA():
    return svg(f'<rect x="8" y="8" width="484" height="300" rx="24" fill="#F4F2FA" {L_} stroke-width="12"/><path d="M14 86 V 32 Q 14 14 32 14 H 468 Q 486 14 486 32 V 86 Z" fill="#E8403A" {L_} stroke-width="8"/>'
               + T_(250, 68, "RULE #1", 54) + T_(250, 166, "NEVER PRESS", 66, C, 0) + T_(250, 248, "THE LAVA BUTTON", 52, "#FF6A1A", 0), "0 0 500 320")
def PAD(n=5, on=False):
    cor, luz = ("#FFC81F", '<ellipse cx="200" cy="120" rx="210" ry="80" fill="#FFF1A0" opacity=".55"/>') if on else ("#8A7A4A", "")
    return svg(luz + f'<ellipse cx="200" cy="150" rx="180" ry="56" fill="#5A4A2A" {L_} stroke-width="9"/><ellipse cx="200" cy="130" rx="180" ry="56" fill="{cor}" {L_} stroke-width="9"/>'
               + T_(200, 140, "TEAM JUMP", 46, "#fff", 9) + T_(200, 250, f"{n}/6", 80, "#FFD21F" if on else "#fff", 12), "0 0 400 280")
def SETA(): return svg(f'<path d="M20 10 L 20 150 L 56 118 L 82 176 L 108 164 L 82 108 L 128 108 Z" fill="{ROXO_M}" stroke="#fff" stroke-width="14" stroke-linejoin="round" paint-order="stroke"/>'
                       f'<path d="M20 10 L 20 150 L 56 118 L 82 176 L 108 164 L 82 108 L 128 108 Z" fill="none" {L_} stroke-width="4"/>', "0 0 150 190")
def NOTA_R(txt=("FIVE MORE", "MINUTES?")):
    return svg(f'<g transform="rotate(-5 150 140)"><rect x="20" y="20" width="260" height="240" fill="#C9A0FF" {L_} stroke-width="9"/><path d="M20 20 h 260 v 34 h -260 Z" fill="#B07CFF"/>'
               + T_(150, 130, txt[0], 40, C, 0) + T_(150, 186, txt[1], 44, "#7A1E9B", 0) + '</g>', "0 0 300 290")
def MICRO(ding=True):
    return svg(f'<rect x="10" y="20" width="380" height="230" rx="20" fill="#DADAE6" {L_} stroke-width="10"/><rect x="34" y="46" width="240" height="180" rx="12" fill="#2B2340" {L_} stroke-width="7"/>'
               f'<rect x="50" y="62" width="208" height="148" rx="8" fill="#{"FFE08A" if ding else "3A3458"}"/><ellipse cx="154" cy="176" rx="70" ry="18" fill="#fff" opacity=".6"/>'
               f'<rect x="292" y="46" width="78" height="40" rx="6" fill="#14122B"/>' + T_(331, 76, "0:00", 26, "#39E07A", 0)
               + "".join(f'<circle cx="{306 + (k % 2) * 50}" cy="{116 + (k // 2) * 40}" r="14" fill="#A9A9BE" {L_} stroke-width="5"/>' for k in range(6)), "0 0 400 270")
def TABLET(tela="torre"):
    t = (f'<rect x="56" y="56" width="488" height="288" fill="#5DB6FF"/>' + "".join(f'<rect x="{270 + (k % 2) * 40 - 40}" y="{310 - k * 30}" width="80" height="14" fill="{PAL[k % 6]}" {L_} stroke-width="3"/>' for k in range(9))
         + '<path d="M56 310 Q 300 290 544 310 L 544 344 L 56 344 Z" fill="#FF6A1A"/>') if tela == "torre" else f'<rect x="56" y="56" width="488" height="288" fill="{tela}"/>'
    return svg(f'<rect x="20" y="20" width="560" height="360" rx="36" fill="#1C1A26" {L_} stroke-width="10"/>{t}<circle cx="560" cy="200" r="8" fill="#555"/>', "0 0 600 400")
def ESPAG(): return svg(f'<ellipse cx="200" cy="170" rx="190" ry="70" fill="#fff" {L_} stroke-width="9"/><ellipse cx="200" cy="160" rx="140" ry="44" fill="#F2F2F8"/>'
                        + "".join(f'<path d="M{110 + k * 18} {150 - (k % 3) * 8} q 30 -50 60 0 t 60 0" fill="none" stroke="#F5C94A" stroke-width="10" stroke-linecap="round"/>' for k in range(8))
                        + f'<ellipse cx="200" cy="120" rx="66" ry="30" fill="#E8403A" {L_} stroke-width="6"/><circle cx="170" cy="112" r="14" fill="#8A3A1A" {L_} stroke-width="4"/><circle cx="226" cy="118" r="14" fill="#8A3A1A" {L_} stroke-width="4"/>'
                        + "".join(f'<path d="M{x} 70 q 10 -20 0 -40" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/>' for x in (160, 200, 240)), "0 0 400 250")
def PIRULITO(cor="#FF5DB1"): return svg(f'<rect x="92" y="110" width="16" height="170" fill="#fff" {L_} stroke-width="6"/><circle cx="100" cy="80" r="70" fill="{cor}" {L_} stroke-width="9"/><path d="M100 80 m -10 0 a 10 10 0 1 1 20 0 a 25 25 0 1 1 -50 0 a 40 40 0 1 1 80 0" fill="none" stroke="#fff" stroke-width="9"/>', "0 0 200 290")
def MEIAS(): return svg("".join(f'<g transform="translate({x} 0) rotate({r} 80 100)"><path d="M50 10 h 60 v 120 q 0 40 -40 40 h -40 q -30 0 -30 -26 q 0 -24 30 -24 h 20 Z" fill="#F4F2FA" {L_} stroke-width="9"/><path d="M50 30 h 60 M50 46 h 60" stroke="#19C2C2" stroke-width="9"/></g>' for x, r in ((0, -8), (110, 8))), "0 0 280 200")
def COLHER(): return svg(f'<rect x="88" y="120" width="24" height="200" rx="10" fill="#C98A4B" {L_} stroke-width="8"/><ellipse cx="100" cy="74" rx="50" ry="68" fill="#C98A4B" {L_} stroke-width="9"/><ellipse cx="100" cy="74" rx="30" ry="46" fill="#A0703F"/>', "0 0 200 330")
def LASERS(): return svg("".join(f'<path d="M{x} 0 L {x + d} 300" stroke="#FF2A2A" stroke-width="14" stroke-linecap="round"/><path d="M{x} 0 L {x + d} 300" stroke="#FFB0B0" stroke-width="4"/>' for x, d in ((40, 160), (200, -60), (300, 120), (480, -140))), "0 0 520 300")
def PISTA(k, txt, sub, cor):
    return (f'<div style="width:100%;height:100%;box-sizing:border-box;background:#FFF1C2;border:8px solid {C};border-radius:18px;transform:rotate({(-3, 2, -2, 3)[k % 4]}deg);box-shadow:0 10px 0 rgba(0,0,0,.3);'
            f'display:flex;flex-direction:column;align-items:center;justify-content:center;font:400 44px/1.05 Luckiest Guy;color:{cor};-webkit-text-stroke:2px {C};text-align:center;padding:10px">'
            f'<div style="font-size:70px;color:#fff;-webkit-text-stroke:8px {C};paint-order:stroke fill">{k + 1}</div>{H.escape(txt)}<div style="font:700 28px/1.1 Fredoka;color:{C};-webkit-text-stroke:0">{H.escape(sub)}</div></div>')

def BOTAO_W(aceso=False): return svg(f'<rect x="10" y="120" width="180" height="60" rx="12" fill="#3A4256" {L_} stroke-width="8"/><ellipse cx="100" cy="{116 if aceso else 100}" rx="76" ry="34" fill="{"#7CFF6B" if aceso else "#FFC81F"}" {L_} stroke-width="9"/><rect x="24" y="{116 if aceso else 100}" width="152" height="{4 if aceso else 20}" fill="{"#7CFF6B" if aceso else "#FFC81F"}"/>' + T_(100, 104 if not aceso else 122, "WIN", 36, "#fff", 7), "0 0 200 200")

# ---------------- cenários
def _lava(y=880): return (f'<path d="M-40 {y} Q 480 {y-30} 960 {y} T 1960 {y-10} L 1960 1100 L -40 1100 Z" fill="#FF6A1A" {L_} stroke-width="6"/>'
                          + "".join(f'<circle cx="{x}" cy="{y+r_+30}" r="{r_}" fill="#FFB02E" {L_} stroke-width="4"/>' for x, r_ in ((120, 26), (420, 20), (760, 30), (1100, 24), (1500, 28), (1800, 22))))
def _torre_sil(x=960, op=1.0):
    return f'<g opacity="{op}"><rect x="{x-24}" y="0" width="48" height="1080" fill="#8E9DAD" {L_} stroke-width="6"/>' + "".join(f'<rect x="{x + (60 if k % 2 else -260)}" y="{900 - k * 110}" width="200" height="26" rx="6" fill="{PAL[k % 6]}" {L_} stroke-width="5"/>' for k in range(9)) + '</g>'
def andar1(): return ilha_ceu("#8E9DAD", seed=21, chao=False, extra=f'<g style="filter:blur(2px)">{_torre_sil(1500, .9)}</g>' + _lava(900) + f'<path d="M-40 740 L 1300 740 L 1240 900 L -40 900 Z" fill="#A9B4C2" {L_} stroke-width="6"/>')
def doce(): return ilha_ceu("#FF8FC8", ("#FF8FC8", "#FFE0F0"), seed=22, chao=False, extra="".join(f'<g transform="translate({x} {y}) scale(.9)">{miolo(PIRULITO(c))}</g>' for x, y, c in ((120, 420, "#36C8FF"), (1500, 380, "#7CD957"), (1700, 460, "#FFD21F")))
                               + "".join(f'<rect x="{x}" y="{y}" width="220" height="90" rx="16" fill="{c}" {L_} stroke-width="7"/>' for x, y, c in ((60, 700, "#FF5DB1"), (420, 660, "#B58CE8"), (820, 690, "#FF8FC8"), (1240, 650, "#FF5DB1"), (1620, 700, "#B58CE8"))) + _lava(880))
def gelo(): return ilha_ceu("#9FE8FF", ("#5DB6FF", "#E0F6FF"), seed=23, chao=False, extra=f'<path d="M-40 730 L 1960 730 L 1960 880 L -40 880 Z" fill="#9FE8FF" {L_} stroke-width="7"/>' + "".join(f'<path d="M{x} 760 l 90 0" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' for x in range(60, 1900, 260)) + _lava(930))
def lasers_f(): return S16._svg(f'<rect width="1920" height="1080" fill="#241A4A"/><ellipse cx="960" cy="520" rx="900" ry="420" fill="#3A2C70"/>' + "".join(f'<path d="M{x} -20 L {x + d} 1100" stroke="#FF2A2A" stroke-width="10" opacity=".85"/>' for x, d in ((200, 400), (700, -300), (1100, 500), (1500, -400), (1800, 200)))
                                + f'<path d="M-40 760 L 1960 760 L 1960 1100 L -40 1100 Z" fill="#2A2C5A" {L_} stroke-width="6"/>', luz=False)
def cozinha_j(): return ilha_ceu("#FFF1C2", ("#FFB000", "#FFF1C2"), seed=24, chao=False, extra=f'<rect x="80" y="160" width="360" height="620" rx="30" fill="#F4F2FA" {L_} stroke-width="10"/><path d="M80 420 h 360" {L_} stroke-width="8"/><rect x="390" y="260" width="20" height="100" rx="8" fill="#A9A9BE"/>'
                                 + f'<rect x="1460" y="420" width="400" height="360" rx="20" fill="#3A4256" {L_} stroke-width="10"/>' + "".join(f'<ellipse cx="{1560 + k * 200}" cy="440" rx="70" ry="20" fill="#E8403A" {L_} stroke-width="6"/>' for k in range(2))
                                 + f'<rect x="520" y="660" width="880" height="60" rx="12" fill="#C98A4B" {L_} stroke-width="9"/><g transform="translate(760 480) scale(1)">{miolo(ESPAG())}</g>' + _lava(900))
def escuro(): return S16._svg(f'<rect width="1920" height="1080" fill="#0E0A1E"/><ellipse cx="960" cy="1080" rx="1200" ry="380" fill="#FF6A1A" opacity=".35"/><ellipse cx="960" cy="1080" rx="800" ry="200" fill="#FF8A1F" opacity=".5"/>', luz=False)
def topo(): return ilha_ceu("#FFD21F", ("#2F8BFF", "#9FDBFF"), seed=25, chao=False, extra=f'<path d="M-40 740 L 1960 740 L 1960 900 L -40 900 Z" fill="#FFD21F" {L_} stroke-width="7"/>'
                            + f'<g transform="translate(1440 560) scale(1.1)"><rect x="0" y="80" width="220" height="70" rx="12" fill="#3A4256" {L_} stroke-width="8"/><ellipse cx="110" cy="80" rx="96" ry="40" fill="#39E07A" {L_} stroke-width="9"/>{T_(110, 96, "WIN", 44)}</g>' + _lava(960))
COZ = S16.cozinha
SALA = S16.sala

# ---------------- HUD: andar à esquerda, distância da lava no meio (só diminui), "PRESSED BY" à direita e a seta roxa no canto
def hud_lava(fim, degraus, lavas, suspeitos, cliques, some):
    js = []; cx = "background:linear-gradient(#24306A,#151C46);border:5px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)"
    est = f"-webkit-text-stroke:6px {C};paint-order:stroke fill"
    card = "".join(f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 24px 8px 10px">'
                   f'<div style="min-width:74px;height:66px;box-sizing:border-box;padding:0 8px;border-radius:14px;background:#FF6A1A;border:4px solid #fff;display:flex;align-items:center;justify-content:center;font:400 42px/1 Luckiest Guy;color:#fff;{est}">{n}</div>'
                   f'<div><div style="font:700 24px/1.1 Fredoka;color:#FFB070">FLOOR</div><div style="font:400 32px/1.1 Luckiest Guy;color:#fff;{est};white-space:nowrap">{H.escape(s)}</div></div></div>' for k, (_, n, s) in enumerate(degraus))
    lav = (f'<div id="hud-l" style="position:absolute;left:50%;top:24px;transform:translateX(-50%);{cx};border-radius:24px;padding:6px 26px 8px;text-align:center;transform-origin:50% 0%">'
           f'<div style="font:700 22px/1.2 Fredoka;color:#FF8A3A">🌋 LAVA IS</div><div style="position:relative;width:250px;height:52px">'
           + "".join(f'<div id="hud-v{k}" style="position:absolute;inset:0;opacity:0;font:400 46px/52px Luckiest Guy;color:{("#7CFF6B" if v >= 8 else "#FFD21F" if v >= 4 else "#FF5D5D") if isinstance(v, int) else ("#7CFF6B" if "SAFE" in v else "#FF5D5D")};{est};white-space:nowrap">{H.escape(str(v) + " FLOORS" if isinstance(v, int) else v)}</div>' for k, (_, v) in enumerate(lavas))
           + f'</div><div style="font:700 22px/1 Fredoka;color:#fff">BELOW YOU</div></div>')
    sus = (f'<div id="hud-p" style="position:absolute;right:28px;top:24px;{cx};border-radius:22px;padding:8px 22px;text-align:center;transform-origin:100% 0%"><div style="font:700 22px/1.2 Fredoka;color:#FFD21F">🔴 PRESSED BY</div><div style="position:relative;width:240px;height:54px">'
           + "".join(f'<div id="hud-s{k}" style="position:absolute;inset:0;opacity:0;font:400 {44 if len(n) < 9 else 34}px/54px Luckiest Guy;color:{c};{est};white-space:nowrap">{H.escape(n)}</div>' for k, (_, n, c) in enumerate(suspeitos)) + '</div></div>')
    seta = f'<div id="hud-a" style="position:absolute;right:46px;bottom:40px;width:44px;height:56px;transform-origin:10% 5%">{SETA()}</div>'
    for k, (t, _, _) in enumerate(degraus):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{t});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{immediateRender:false,scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{t});')
    for k, (t, _) in enumerate(lavas):
        if k: js.append(f'tl.set("#hud-v{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-v{k}",{{opacity:1}},{t});tl.fromTo("#hud-l",{{scale:1.25}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for k, (t, _, _) in enumerate(suspeitos):
        if k: js.append(f'tl.set("#hud-s{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-s{k}",{{opacity:1}},{t});tl.fromTo("#hud-p",{{scale:1.3}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for t in cliques: js.append(f'tl.fromTo("#hud-a",{{scale:0.75}},{{immediateRender:false,scale:1,duration:0.25,ease:"back.out(4)"}},{t});')
    for a, b in sorted(some): js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style><div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{lav}{sus}{seta}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')

if __name__ == "__main__":   # folha de prova: python roteiro/fundos_lava.py → prova.html
    fs = [andar1(), doce(), gelo(), lasers_f(), cozinha_j(), escuro(), topo(), COZ(), SALA()]
    ob = [BOTAO_L(), BOTAO_L("PARENT", True), REGRA(), PAD(), PAD(6, True), SETA(), NOTA_R(), MICRO(), TABLET(), ESPAG(), PIRULITO(), MEIAS(), COLHER(), LASERS(), LED("0:59", "LAVA IN"), PISTA(0, "PURPLE ARROW", "in the corner", "#9B4DFF")]
    css = '@font-face{font-family:"Luckiest Guy";src:url(assets/fonts/luckiest-guy-latin-400-normal.woff2)}@font-face{font-family:Fredoka;src:url(assets/fonts/fredoka-latin-700-normal.woff2)}body{margin:0;background:#9ab;width:1920px}.f{display:inline-block;width:470px;height:265px;overflow:hidden;margin:3px;position:relative}.f>*{width:100%!important;height:100%!important}.o{display:inline-block;width:190px;height:190px;margin:16px 20px;vertical-align:top}'
    open("prova.html", "w", encoding="utf-8").write(f"<meta charset=utf8><style>{css}</style>" + "".join(f"<div class=f>{x}</div>" for x in fs) + "<br>" + "".join(f'<div class="o">{x}</div>' for x in ob))
