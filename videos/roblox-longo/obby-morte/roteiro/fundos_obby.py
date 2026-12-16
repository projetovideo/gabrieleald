# Cenários 2D do obby (ilhas no céu, lava, pesadelo, plataforma do botão), objetos (OOF block, Kevin, camiseta,
# alavanca, barra, vidro, Guardião) e o HUD de mortes. Base: pecas.py (ilha_ceu) e o hud_ovo do vídeo do ovo.
import random, html as H
from pecas import *
from objetos_base import T_, LED
L_ = f'stroke="{C}" stroke-linejoin="round" stroke-linecap="round"'
PAL = ("#FF5D5D", "#36C8FF", "#FFD21F", "#7CD957", "#FF8FC8", "#B58CE8")

# ---------------- objetos
def oof_g(nome="OOPS", olhos="triste"):
    o = (f'<rect x="10" y="10" width="180" height="180" rx="14" fill="#A3A3B8" {L_} stroke-width="10"/><rect x="18" y="150" width="164" height="32" rx="8" fill="#8E8EA4"/>'
         f'<path d="M52 74 L 92 58 M148 74 L 108 58" {L_} stroke-width="10"/><circle cx="76" cy="96" r="12" fill="{C}"/><circle cx="124" cy="96" r="12" fill="{C}"/>'
         f'<path d="M72 142 Q 100 116 128 142" fill="none" {L_} stroke-width="10"/><ellipse cx="150" cy="122" rx="8" ry="14" fill="#7FD3FF"/>')
    return o + (T_(100, 182, nome, 34, "#fff", 7) if nome else "")
def OOF(nome="OOPS"): return svg(oof_g(nome))
def ESCADA_2D(n=8, gap=False):   # degraus cinzentos subindo da esquerda para a direita
    return svg("".join(f'<g transform="translate({k*100} {700-k*80}) scale(.5)">{oof_g("OOPS")}</g>' for k in range(n) if not (gap and k == n - 1)), f"-10 {600-(n-1)*80} {n*100+20} {(n-1)*80+220}")
def KEVIN(e="feliz"):
    boca = '<path d="M150 92 L 196 104 L 150 116 Z" fill="#FF8A1F" ' + L_ + ' stroke-width="7"/>' if e != "grito" else '<path d="M150 84 L 200 70 L 196 102 L 200 132 L 150 120 Z" fill="#FF8A1F" ' + L_ + ' stroke-width="7"/><path d="M156 100 L 196 102" stroke="#B0302A" stroke-width="8"/>'
    olho = '<circle cx="126" cy="76" r="14" fill="#fff" ' + L_ + ' stroke-width="6"/><circle cx="130" cy="78" r="6" fill="' + C + '"/>' if e != "x" else f'<path d="M116 66 L 136 86 M136 66 L 116 86" {L_} stroke-width="7"/>'
    return svg(f'<path d="M60 120 Q 40 190 100 196 Q 170 196 164 130 Q 160 96 140 64 Q 150 26 120 20 Q 92 18 96 56 Q 84 90 60 120 Z" fill="#FFD21F" {L_} stroke-width="9"/>'
               f'<path d="M104 26 Q 110 0 124 14 Q 134 -4 140 22" fill="#E8403A" {L_} stroke-width="6"/>{boca}{olho}<path d="M150 118 Q 160 136 148 146" fill="#E8403A" {L_} stroke-width="6"/>'
               f'<path d="M70 140 Q 96 128 112 150" fill="none" {L_} stroke-width="7"/><path d="M84 196 L 80 216 M116 196 L 120 216" {L_} stroke-width="8"/>', "0 -10 210 230")
def CAMISA(): return svg(f'<path d="M60 20 L 20 50 L 40 100 L 66 90 L 66 210 L 194 210 L 194 90 L 220 100 L 240 50 L 200 20 Q 130 56 60 20 Z" fill="#FF8FC8" {L_} stroke-width="10"/>'
                         + T_(130, 116, "I ♥", 40, "#fff", 8) + T_(130, 162, "REWIND", 38, "#E8403A", 8), "0 0 260 230")
def ALAVANCA(ang=-30): return svg(f'<rect x="40" y="150" width="120" height="44" rx="10" fill="#3A4256" {L_} stroke-width="9"/><g transform="rotate({ang} 100 156)"><rect x="92" y="40" width="16" height="118" fill="#C9C9D9" {L_} stroke-width="7"/><circle cx="100" cy="36" r="26" fill="#E8403A" {L_} stroke-width="9"/></g>'
                                + T_(100, 230, "DIFFICULTY", 26, "#FFD21F", 6), "0 0 200 240")
def BOTAO_W(aceso=False): return svg(f'<rect x="10" y="120" width="180" height="60" rx="12" fill="#3A4256" {L_} stroke-width="8"/><ellipse cx="100" cy="{116 if aceso else 100}" rx="76" ry="34" fill="{"#7CFF6B" if aceso else "#FFC81F"}" {L_} stroke-width="9"/><rect x="24" y="{116 if aceso else 100}" width="152" height="{4 if aceso else 20}" fill="{"#7CFF6B" if aceso else "#FFC81F"}"/>' + T_(100, 104 if not aceso else 122, "WIN", 36, "#fff", 7), "0 0 200 200")
def PLACA_O(modo="die"):
    a, b = ("EVERY TIME YOU DIE", "#E8403A") if modo == "die" else ("EVERY TIME YOU WIN", "#7A3CFF")
    return svg(f'<rect x="96" y="200" width="28" height="140" fill="#8A5A33" {L_} stroke-width="8"/><rect x="10" y="10" width="420" height="210" rx="14" fill="#FFF1C2" {L_} stroke-width="12"/>'
               + T_(220, 74, "THIS OBBY GETS", 42, "#2B2340", 0) + T_(220, 136, "HARDER", 66, b, 9) + T_(220, 192, a, 32, "#2B2340", 0), "0 0 440 340")
def BARRA_G(): return svg(f'<rect x="0" y="40" width="600" height="44" rx="10" fill="#E8403A" {L_} stroke-width="10"/>' + "".join(f'<rect x="{x}" y="40" width="40" height="44" fill="#fff"/>' for x in range(40, 600, 110)) + f'<rect x="0" y="40" width="600" height="44" rx="10" fill="none" {L_} stroke-width="10"/><rect x="270" y="20" width="60" height="84" rx="10" fill="#3A4256" {L_} stroke-width="9"/>', "0 0 600 124")
def VIDRO(rachado=False, quebra=False):
    if quebra: return svg("".join(f'<path d="M{x} {y} l 40 -20 l 20 40 l -46 14 Z" fill="#9FE8FF" opacity=".8" {L_} stroke-width="6" transform="rotate({a} {x} {y})"/>' for x, y, a in ((40, 90, -20), (110, 60, 30), (160, 120, 60), (70, 150, -50), (130, 170, 10))))
    return svg(f'<rect x="10" y="60" width="180" height="80" rx="8" fill="#9FE8FF" fill-opacity=".75" {L_} stroke-width="9"/><path d="M30 76 L 70 76 M30 92 L 50 92" stroke="#fff" stroke-width="8"/>' + (f'<path d="M120 62 L 110 92 L 132 104 L 118 138" fill="none" {L_} stroke-width="6"/>' if rachado else ""))
def MOLA_G(cor="#FFC81F"): return MOLA(cor)
def CARACOL(): return svg(f'<path d="M20 170 Q 20 140 60 140 L 170 140 Q 196 140 196 170 Z" fill="#B6F24A" {L_} stroke-width="9"/><circle cx="110" cy="104" r="56" fill="#FF8A1F" {L_} stroke-width="9"/><path d="M110 104 m -10 0 a 10 10 0 1 1 20 0 a 22 22 0 1 1 -44 0 a 34 34 0 1 1 68 0" fill="none" {L_} stroke-width="8"/><path d="M40 140 L 30 92 M52 140 L 56 96" {L_} stroke-width="7"/><circle cx="30" cy="88" r="8" fill="{C}"/><circle cx="56" cy="92" r="8" fill="{C}"/>')
def MOEDA_B(): return svg("".join(f'<rect x="{x}" y="{y}" width="34" height="14" rx="4" fill="{c}" {L_} stroke-width="5"/>' for x, y, c in ((10, 120, "#FF5D5D"), (80, 90, "#36C8FF"), (150, 130, "#FFD21F"), (60, 160, "#7CD957"), (130, 60, "#FF8FC8"))))
def GUARD(e="raiva"):
    olhos = {"raiva": f'<path d="M60 112 L 150 150 M340 112 L 250 150" {L_} stroke-width="22"/><circle cx="130" cy="186" r="34" fill="#FF2A2A" {L_} stroke-width="10"/><circle cx="270" cy="186" r="34" fill="#FF2A2A" {L_} stroke-width="10"/><circle cx="130" cy="186" r="12" fill="#FFF1A0"/><circle cx="270" cy="186" r="12" fill="#FFF1A0"/>',
             "espanto": f'<circle cx="130" cy="180" r="48" fill="#fff" {L_} stroke-width="10"/><circle cx="270" cy="180" r="48" fill="#fff" {L_} stroke-width="10"/><circle cx="136" cy="186" r="18" fill="{C}"/><circle cx="276" cy="186" r="18" fill="{C}"/>',
             "feliz": f'<path d="M90 190 Q 130 140 170 190 M230 190 Q 270 140 310 190" fill="none" {L_} stroke-width="16"/>',
             "espirro": f'<path d="M90 170 L 160 196 L 90 220 M310 170 L 240 196 L 310 220" fill="none" {L_} stroke-width="16"/>'}[e]
    boca = {"raiva": f'<path d="M120 300 Q 200 250 280 300 L 280 320 L 120 320 Z" fill="#7A1E2B" {L_} stroke-width="12"/><path d="M140 300 h 120" stroke="#fff" stroke-width="12"/>',
            "espanto": f'<ellipse cx="200" cy="300" rx="40" ry="46" fill="#7A1E2B" {L_} stroke-width="12"/>',
            "feliz": f'<path d="M120 270 Q 200 360 280 270 Z" fill="#7A1E2B" {L_} stroke-width="12"/>',
            "espirro": f'<ellipse cx="200" cy="300" rx="80" ry="40" fill="#7A1E2B" {L_} stroke-width="12"/>'}[e]
    return svg(f'<rect x="10" y="20" width="380" height="380" rx="26" fill="#8E9DAD" {L_} stroke-width="14"/><rect x="24" y="340" width="352" height="46" rx="12" fill="#7A8A9C"/><path d="M40 60 h 60 M300 60 h 60 M60 380 v -20" stroke="#B9C4D0" stroke-width="12"/>{olhos}{boca}', "0 0 400 420")
def FOGOS(): return svg("".join(f'<g transform="translate({x} {y})">' + "".join(f'<path d="M0 0 L {60*__import__("math").cos(a/8*6.283):.0f} {60*__import__("math").sin(a/8*6.283):.0f}" stroke="{c}" stroke-width="12" stroke-linecap="round"/>' for a in range(8)) + '</g>' for x, y, c in ((80, 80, "#FFD21F"), (230, 60, "#FF5DB1"), (160, 170, "#36C8FF"))), "0 0 300 240")

# ---------------- cenários
def _pulos(seed=2, y0=650, lava=False):
    r = random.Random(seed)
    return "".join(f'<g transform="translate({x} {y})"><path d="M0 0 h 170 l -20 40 h -150 Z" fill="#7A8A9C" opacity=".5"/><rect x="0" y="-36" width="170" height="40" rx="8" fill="{PAL[k%6]}" {L_} stroke-width="6"/></g>'
                   for k, (x, y) in enumerate((r.randint(40 + i * 300, 160 + i * 300), y0 - i * 40 - r.randint(0, 60)) for i in range(6)))
def _lava(y=820): return (f'<path d="M-40 {y} Q 480 {y-30} 960 {y} T 1960 {y-10} L 1960 1100 L -40 1100 Z" fill="#FF6A1A" {L_} stroke-width="6"/>'
                          + "".join(f'<circle cx="{x}" cy="{y+r_+40}" r="{r_}" fill="#FFB02E" {L_} stroke-width="4"/>' for x, r_ in ((120, 30), (420, 22), (760, 34), (1100, 26), (1500, 30), (1800, 24)))
                          + "".join(f'<ellipse cx="{x}" cy="{y+150}" rx="90" ry="20" fill="#FFD04A" opacity=".55"/>' for x in (300, 900, 1500)))
def partida(): return ilha_ceu("#62C24A", seed=3, extra=_pulos(3))
def lava_f(pulos=True): return ilha_ceu("#62C24A", seed=4, chao=False, extra=(_pulos(5, 700) if pulos else "") + _lava())
def pesadelo(): return ilha_ceu("#62C24A", ("#FF5D8A", "#FFC0A0"), seed=6, chao=False, extra=_pulos(8, 720) + _lava(840))
def topo_b(): return ilha_ceu("#FFD21F", ("#2F8BFF", "#9FDBFF"), seed=9, extra='<g transform="translate(860 560) scale(1)">' + BOTAO_W()[BOTAO_W().find(">") + 1:-6] + '</g>')
def ceu_g(): return ilha_ceu("#62C24A", seed=12, chao=False)

# ---------------- HUD de mortes (card do degrau à esquerda, trilha de mortes no meio, dificuldade à direita)
def hud_obby(fim, degraus, difs, ganha, some, trilha=(0, 1, 5, 10, 25, 50, 75, 99, 100)):
    js = []; cx = "background:linear-gradient(#24306A,#151C46);border:5px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)"
    card = "".join(f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 24px 8px 10px">'
                   f'<div style="min-width:74px;height:66px;box-sizing:border-box;padding:0 8px;border-radius:14px;background:#8E8EA4;border:4px solid #fff;display:flex;align-items:center;justify-content:center;font:400 42px/1 Luckiest Guy;color:#fff;-webkit-text-stroke:6px {C};paint-order:stroke fill">{n}</div>'
                   f'<div><div style="font:700 24px/1.1 Fredoka;color:#FF8A8A">DEATH</div><div style="font:400 32px/1.1 Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(s)}</div></div></div>' for k, (_, n, s) in enumerate(degraus))
    bol = "".join(f'<div id="hud-b{k}" style="width:56px;height:46px;border-radius:14px;background:#3A4278;border:4px solid #fff;box-sizing:border-box;display:flex;align-items:center;justify-content:center;font:400 22px/1 Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill">{n}</div>' for k, n in enumerate(trilha))
    cont = (f'<div style="position:absolute;left:50%;top:26px;transform:translateX(-50%);{cx};border-radius:26px;padding:16px 16px 12px"><div style="position:absolute;left:50%;top:-20px;transform:translateX(-50%);background:#FF5D5D;border:4px solid {C};border-radius:12px;padding:2px 14px;font:400 24px/1 Luckiest Guy;color:#fff;white-space:nowrap">💀 DEATHS</div><div style="display:flex;gap:7px">{bol}</div>'
            f'<div style="position:absolute;left:50%;bottom:-30px;transform:translateX(-50%);width:170px;height:34px"><div id="hud-r0" style="position:absolute;inset:0;background:#8A8AA0;border:4px solid {C};border-radius:12px;text-align:center;font:400 20px/28px Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill">WIN: LOCKED</div><div id="hud-r1" style="position:absolute;inset:0;opacity:0;background:#39E07A;border:4px solid {C};border-radius:12px;text-align:center;font:400 22px/28px Luckiest Guy;color:{C}">YOU WIN!</div></div></div>')
    pas = (f'<div id="hud-p" style="position:absolute;right:28px;top:24px;display:flex;align-items:center;gap:12px;{cx};border-radius:22px;padding:8px 18px;transform-origin:100% 0%"><div style="width:58px;height:66px">{OOF("")}</div>'
           f'<div style="position:relative;width:236px;height:66px"><div style="font:700 22px/1 Fredoka;color:#FFD21F;text-align:center">DIFFICULTY</div>' + "".join(f'<div id="hud-n{k}" style="position:absolute;left:0;right:0;top:22px;opacity:0;text-align:center;white-space:nowrap;font:400 {40 if len(n) < 9 else 32}px/44px Luckiest Guy;color:{c}">{H.escape(n)}</div>' for k, (_, n, c) in enumerate(difs)) + '</div></div>')
    for k, (t, n, _) in enumerate(degraus):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{t});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{immediateRender:false,scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{t});')
        q = int(n)
        for j, m in enumerate(trilha): js.append(f'tl.set("#hud-b{j}",{{backgroundColor:"{"#FF5D5D" if m == q else "#8E8EA4" if m < q else "#3A4278"}"}},{t});')
        if q in trilha: js.append(f'tl.fromTo("#hud-b{trilha.index(q)}",{{scale:1.7}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for k, (t, _, _) in enumerate(difs):
        if k: js.append(f'tl.set("#hud-n{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-n{k}",{{opacity:1}},{t});tl.fromTo("#hud-p",{{scale:1.3}},{{immediateRender:false,scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    js.append(f'tl.set("#hud-r0",{{opacity:0}},{ganha});tl.set("#hud-r1",{{opacity:1}},{ganha});')
    for a, b in sorted(some): js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style><div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{cont}{pas}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')

if __name__ == "__main__":   # folha de prova: python roteiro/fundos_obby.py → prova.html
    fs = [partida(), lava_f(), pesadelo(), topo_b(), ceu_g(), S16.raios("#FFD21F", "#FFB000")]
    ob = [OOF(), ESCADA_2D(8, True), KEVIN(), KEVIN("grito"), KEVIN("x"), CAMISA(), ALAVANCA(), ALAVANCA(40), BOTAO_W(), BOTAO_W(True), PLACA_O(), PLACA_O("win"), BARRA_G(), VIDRO(), VIDRO(True), VIDRO(quebra=True), MOLA_G(), CARACOL(), MOEDA_B(), GUARD(), GUARD("espanto"), GUARD("feliz"), GUARD("espirro"), FOGOS(), LED("5:00", "MINUTES")]
    css = '@font-face{font-family:"Luckiest Guy";src:url(assets/fonts/luckiest-guy-latin-400-normal.woff2)}body{margin:0;background:#9ab;width:1920px}.f{display:inline-block;width:470px;height:265px;overflow:hidden;margin:3px;position:relative}.f>*{width:100%!important;height:100%!important}.o{display:inline-block;width:190px;height:190px;margin:16px 20px;vertical-align:top}'
    open("prova.html", "w", encoding="utf-8").write(f"<meta charset=utf8><style>{css}</style>" + "".join(f"<div class=f>{x}</div>" for x in fs) + "<br>" + "".join(f'<div class="o">{x}</div>' for x in ob))
