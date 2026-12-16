# Cenários e HUD do vídeo do elevador. A cabine já mostra, desde o começo, a lâmpada que tapa "TOO LATE" na placa.
import random
from objetos_elevador import *

def _portinhola(est):
    """Portinhola do teto: fechada | aberta | olhos | piscou"""
    b = f'<rect x="790" y="22" width="340" height="104" rx="12" fill="#C9912A" stroke="{C}" stroke-width="8"/>'
    if est == "fechada": return b + f'<rect x="808" y="36" width="304" height="76" rx="8" fill="#E8B23A" stroke="{C}" stroke-width="6"/><circle cx="1080" cy="74" r="10" fill="{C}"/>'
    b += f'<rect x="808" y="36" width="304" height="76" rx="8" fill="#0F0B22" stroke="{C}" stroke-width="6"/><path d="M808 36 L 1112 36 L 1080 6 L 840 6 Z" fill="#E8B23A" stroke="{C}" stroke-width="6"/>'
    if est == "olhos": b += "".join(f'<circle cx="{x}" cy="74" r="25" fill="#fff"/><circle cx="{x+2}" cy="80" r="11" fill="{C}"/>' for x in (922, 998))
    if est == "piscou": b += "".join(f'<path d="M{x-22} 74 Q {x} 90 {x+22} 74" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>' for x in (922, 998))
    return b
def cabine(teto="fechada", conta="6"):
    par = "".join(r_(x, 150, 226, 640, "#E0A63E" if k % 2 else "#EDB850", 14) + r_(x + 26, 190, 174, 560, "#F7CE74", 10, 4) for k, x in enumerate(range(-20, 1920, 240)))
    num = "".join(f'<circle cx="{1598 + (k%3)*70}" cy="{330 + (k//3)*66}" r="25" fill="#FFF6C8" stroke="{C}" stroke-width="5"/>' for k in range(6))
    return S16._svg(f'<rect width="1920" height="1080" fill="#B87A22"/>{par}<rect x="-10" y="0" width="1940" height="150" fill="#D99A2E" stroke="{C}" stroke-width="7"/>'
        f'<ellipse cx="420" cy="140" rx="120" ry="20" fill="#FFF6C8" stroke="{C}" stroke-width="5"/><ellipse cx="1480" cy="140" rx="120" ry="20" fill="#FFF6C8" stroke="{C}" stroke-width="5"/>{_portinhola(teto)}'
        f'<g transform="translate(170 226) scale(.84)">{miolo(PLACA_REGRA())}</g>'
        + r_(1550, 226, 236, 480, "#8E9DAD", 22) + num + G_(BOTAO_V(), 1598, 526, .7)
        + r_(700, 190, 520, 128, "#14122B", 20) + T_(900, 274, "PASSENGERS", 54, "#FFD21F", 0) + T_(1150, 284, conta, 88, "#FF5D3A", 0)
        + f'<rect x="-10" y="640" width="1940" height="26" rx="10" fill="#C9C9D9" stroke="{C}" stroke-width="6"/>'
        f'<path d="M-10 830 H 1930 V 1090 H -10 Z" fill="#C9473F" stroke="{C}" stroke-width="7"/>' + "".join(f'<path d="M{x} 960 l 50 -40 l 50 40 l -50 40 Z" fill="#E8685A"/>' for x in range(20, 1920, 210)))
def cabine_vazia():
    """Só as paredes e o chão da cabine (fundo da miniatura)."""
    return S16._svg('<rect width="1920" height="1080" fill="#B87A22"/>' + "".join(r_(x, 150, 226, 640, "#E0A63E" if k % 2 else "#EDB850", 14) + r_(x + 26, 190, 174, 560, "#F7CE74", 10, 4) for k, x in enumerate(range(-20, 1920, 240)))
        + f'<rect x="-10" y="0" width="1940" height="150" fill="#D99A2E" stroke="{C}" stroke-width="7"/><path d="M-10 830 H 1930 V 1090 H -10 Z" fill="#C9473F" stroke="{C}" stroke-width="7"/>')
def porta_fora(abre=1.0, chao="#FFB8D4", parede="#FFD6E6"):
    """Elevador vazio visto de fora; abre 0 = fechado, 1 = todo aberto."""
    w = 40 + 260 * (1 - abre)
    return S16._svg(f'<rect width="1920" height="1080" fill="{parede}"/>' + "".join(f'<rect x="{x}" y="0" width="70" height="840" fill="#fff" opacity=".22"/>' for x in range(0, 1920, 160))
        + r_(610, 130, 700, 720, "#8E9DAD", 20) + r_(660, 190, 600, 650, "#E0A63E") + r_(720, 230, 480, 590, "#F7CE74", 6, 4) + G_(BOTAO_V(), 1110, 420, .42)
        + r_(660, 190, w, 650, "#C9D3E0") + r_(1260 - w, 190, w, 650, "#C9D3E0")
        + r_(780, 40, 360, 110, "#14122B", 18) + T_(960, 116, "▲ 40 ▲", 70, "#FF5D3A", 0)
        + f'<path d="M-10 840 H 1930 V 1090 H -10 Z" fill="{chao}" stroke="{C}" stroke-width="7"/>')
def cozinha_gigante():
    """Cozinha vista do chão, com os móveis enormes e a colher deitada ao lado."""
    az = "".join(f'<path d="M{x} 720 L {960+(x-960)*2.6:.0f} 1090 L {960+(x-810)*2.6:.0f} 1090 L {x+150} 720 Z" fill="{"#BFE8DC" if k%2 else "#FFF4E2"}"/>' for k, x in enumerate(range(-300, 2300, 150)))
    return S16._svg(f'<rect width="1920" height="1080" fill="#FFD9A8"/><g style="filter:blur(2px)">' + r_(-40, -20, 560, 700, "#7FB2F0", 20) + r_(1400, -20, 560, 700, "#7FB2F0", 20) + r_(200, 120, 120, 34, "#FFD21F", 14) + r_(1620, 120, 120, 34, "#FFD21F", 14)
        + r_(560, 200, 800, 46, "#A0703F", 8) + r_(640, 50, 110, 150, "#E8403A", 14) + r_(1100, 30, 130, 170, "#36C8FF", 14) + r_(-20, 660, 1960, 70, "#C98A4B") + f'</g>{az}'
        + f'<g transform="translate(60 800) rotate(-7) scale(1.2)">{miolo(COLHER())}</g>')
def loja_brinquedos():
    pr = random.Random(5); it = ""
    for y in (330, 620):
        it += r_(-20, y, 1960, 26, "#8A5A33"); x = 30
        while x < 1860:
            c = pr.choice(("#E8403A", "#FFD21F", "#36C8FF", "#7ED957", "#FF8FB8", "#B58CE8")); k = pr.randint(0, 2); w = pr.randint(100, 160)
            if k == 0: it += r_(x, y - w, w, w, c, 10, 6) + T_(x + w / 2, y - w * .28, pr.choice("ABC123"), w * .6, "#fff", 8)
            elif k == 1: it += f'<circle cx="{x+w/2}" cy="{y-w/2}" r="{w/2}" fill="{c}" stroke="{C}" stroke-width="6"/><path d="M{x+8} {y-w/2} h {w-16}" stroke="#fff" stroke-width="12"/>'
            else: it += G_(URSO(), x, y - w, w / 200)
            x += w + pr.randint(24, 60)
    return S16._svg(f'<rect width="1920" height="1080" fill="#3A2F7A"/><g style="filter:blur(1.5px)">{it}</g><path d="M860 0 L 1060 0 L 1500 1080 L 420 1080 Z" fill="#FFF6C8" opacity=".13"/><path d="M-10 800 H 1930 V 1090 H -10 Z" fill="#5B4AA8" stroke="{C}" stroke-width="7"/>'
        + "".join(f'<rect x="{x}" y="{y}" width="120" height="60" fill="#6E5CC0" opacity=".6"/>' for y, d in ((830, 0), (950, 120)) for x in range(d, 1920, 240)))
def riso(): return ilha_ceu("#FF8FB8", ("#FF8FB8", "#FFE9F1"), 21)
def teto_avesso():
    """A sala vista por quem está em pé no teto: o chão da sala fica lá em cima, com os móveis de cabeça para baixo."""
    mov = (r_(160, 560, 560, 150, "#36C8FF", 30) + r_(140, 480, 130, 230, "#2BA8E0", 26) + r_(610, 480, 130, 230, "#2BA8E0", 26) + r_(1180, 480, 24, 230, "#FFD21F", 8)
           + f'<path d="M1110 490 L 1274 490 L 1240 390 L 1144 390 Z" fill="#FFF1A8" stroke="{C}" stroke-width="6"/>' + r_(1440, 340, 330, 370, "#FFC81F", 14) + r_(1476, 376, 258, 334, "#F7CE74", 8))
    return S16._svg(f'<rect width="1920" height="1080" fill="#DCCBFF"/><g transform="rotate(180 960 410)"><rect x="-10" y="700" width="1940" height="130" fill="#A78CF5" stroke="{C}" stroke-width="7"/>{mov}</g><path d="M-10 830 H 1930 V 1090 H -10 Z" fill="#7A5AE0" stroke="{C}" stroke-width="7"/>'
        + "".join(f'<ellipse cx="{x}" cy="{y}" rx="60" ry="10" fill="#C9B8FF" opacity=".5"/>' for x, y in ((200, 900), (620, 1000), (1100, 890), (1500, 980), (1780, 900))))
def poeira(): return S16._svg('<rect width="1920" height="1080" fill="#7A5AE0"/>' + "".join(f'<ellipse cx="{(k*277)%1920}" cy="{(k*173)%1080}" rx="{60+(k*37)%90}" ry="{14+(k*11)%18}" fill="#A892F2" opacity=".55"/>' for k in range(34)))
def breu(): return S16._svg('<rect width="1920" height="1080" fill="#0B0820"/><ellipse cx="960" cy="560" rx="900" ry="460" fill="#1C1546" opacity=".8"/>', luz=False)
def topo(): return ilha_ceu("#FFC81F", ("#1B1450", "#8E6BE0"), 17, extra="".join(f'<circle cx="{random.Random(k).randint(0,1920)}" cy="{random.Random(k*3+1).randint(0,520)}" r="{3+k%4}" fill="#fff"/>' for k in range(50)))
def telhado():
    """Em cima do elevador, dentro do poço: cabos, portinhola acesa e andares ao fundo."""
    an = "".join(r_(-20, y, 1960, 40, c) for y, c in ((150, "#FF5DB1"), (470, "#36C8FF")))
    jan = "".join(r_(x, y, 130, 150, "#FFF1A8" if (x + y) % 3 else "#5A4BC0", 10, 6) for y in (230, 550) for x in (80, 330, 1460, 1710))
    return S16._svg(f'<rect width="1920" height="1080" fill="#2E2470"/><g style="filter:blur(2px)">{jan}{an}</g>' + "".join(r_(x, -20, 22, 880, "#DADAE6", 6, 5) for x in (560, 640, 1260, 1340, 1420))
        + f'<path d="M140 800 H 1780 L 1930 1090 H -10 Z" fill="#FFC81F" stroke="{C}" stroke-width="9"/><path d="M780 880 H 1140 L 1180 1000 H 740 Z" fill="#FFF6C8" stroke="{C}" stroke-width="8"/><path d="M780 880 L 740 1000 L 560 960 L 620 850 Z" fill="#E8403A" stroke="{C}" stroke-width="8"/>')
def saguao():
    return S16._svg('<rect width="1920" height="1080" fill="#BFE8FF"/>' + "".join(r_(x, 0, 70, 840, "#FFF6E0") for x in (90, 480, 1370, 1760)) + r_(640, 150, 640, 690, "#FFC81F", 18) + r_(700, 210, 260, 630, "#C9D3E0") + r_(960, 210, 260, 630, "#C9D3E0")
        + r_(780, 30, 360, 100, "#14122B", 18) + T_(960, 106, "LOBBY", 74, "#3BE07A", 0) + S16._planta(280, 840, 1.5) + S16._planta(1640, 840, 1.5)
        + f'<path d="M-10 840 H 1930 V 1090 H -10 Z" fill="#E9D7B0" stroke="{C}" stroke-width="7"/><ellipse cx="960" cy="960" rx="520" ry="80" fill="#E8403A" stroke="{C}" stroke-width="6"/><ellipse cx="960" cy="960" rx="440" ry="60" fill="none" stroke="#FFD21F" stroke-width="10"/>')

def hud_elevador(fim, andares, estouros, reinicio, conta, some):
    """andares: [(t,'7','SUBTÍTULO')]; estouros: [(t, índice 0-4)]; reinicio: [t] cabos inteiros de novo; conta: [(t,'6')]; some: [(a,b)]."""
    js = []; cx = f"background:linear-gradient(#24306A,#151C46);border:5px solid #fff;box-shadow:0 6px 0 rgba(0,0,0,.35)"
    card = "".join(f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 24px 8px 10px">'
                   f'<div style="min-width:74px;height:66px;box-sizing:border-box;padding:0 8px;border-radius:14px;background:#14122B;border:4px solid #FFC81F;display:flex;align-items:center;justify-content:center;font:400 44px/1 Luckiest Guy;color:#FF5D3A">{n}</div>'
                   f'<div><div style="font:700 24px/1.1 Fredoka;color:#FFD21F">{"FLOOR" if n.isdigit() else "ELEVATOR"}</div><div style="font:400 32px/1.1 Luckiest Guy;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(s)}</div></div></div>' for k, (_, n, s) in enumerate(andares))
    cab = "".join(f'<div style="position:relative;width:46px;height:54px"><div id="hud-b{k}" style="position:absolute;left:11px;top:0;width:24px;height:54px;box-sizing:border-box;border-radius:8px;background:repeating-linear-gradient(160deg,#F4F2FA 0 7px,#A9A9BE 7px 12px);border:4px solid {C}"></div>'
                  f'<div id="hud-x{k}" style="position:absolute;left:0;top:0;width:46px;text-align:center;font:400 58px/1 Luckiest Guy;color:#FF4A4A;-webkit-text-stroke:7px {C};paint-order:stroke fill;opacity:0">X</div></div>' for k in range(5))
    cont = (f'<div style="position:absolute;left:50%;top:26px;transform:translateX(-50%);{cx};border-radius:26px;padding:14px 22px 8px">'
            f'<div style="position:absolute;left:50%;top:-20px;transform:translateX(-50%);background:#FFD21F;border:4px solid {C};border-radius:12px;padding:2px 14px;font:400 24px/1 Luckiest Guy;color:{C};white-space:nowrap">CABLES</div><div style="display:flex">{cab}</div></div>')
    pas = (f'<div id="hud-p" style="position:absolute;right:28px;top:24px;display:flex;align-items:center;gap:16px;{cx};border-radius:22px;padding:8px 22px;transform-origin:100% 0%"><div style="font:400 32px/1 Luckiest Guy;color:#FFD21F">PASSENGERS</div><div style="position:relative;width:52px;height:66px">'
           + "".join(f'<div id="hud-n{k}" style="position:absolute;inset:0;opacity:0;text-align:center;font:400 66px/1 Luckiest Guy;color:#FF5D3A">{n}</div>' for k, (_, n) in enumerate(conta)) + '</div></div>')
    for k, (t, _, _) in enumerate(andares):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{t});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{t});')
    for t, k in estouros: js.append(f'tl.set("#hud-b{k}",{{opacity:0.25}},{t});tl.set("#hud-x{k}",{{opacity:1}},{t});tl.fromTo("#hud-x{k}",{{scale:2.6}},{{scale:1,duration:0.25,ease:"back.out(2)"}},{t});')
    for t in reinicio:
        for k in range(5): js.append(f'tl.set("#hud-b{k}",{{opacity:1}},{t});tl.set("#hud-x{k}",{{opacity:0}},{t});')
    for k, (t, _) in enumerate(conta):
        if k: js.append(f'tl.set("#hud-n{k-1}",{{opacity:0}},{t});')
        js.append(f'tl.set("#hud-n{k}",{{opacity:1}},{t});tl.fromTo("#hud-p",{{scale:1.3}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    for a, b in sorted(some): js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style><div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{cont}{pas}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')

if __name__ == "__main__":   # folha de prova: python roteiro/fundos_elevador.py → prova.html
    fs = [cabine(), cabine("olhos"), porta_fora(1), porta_fora(0), cozinha_gigante(), loja_brinquedos(), riso(), teto_avesso(), poeira(), breu(), topo(), telhado(), saguao()]
    ob = [PLACA_REGRA(), PLACA_REGRA(False), CABOS(3), VOTOS(), BOTAO_V(), LED("23"), GATO(), GATO("doce"), GATO("feliz"), PATA(), LA(), SANDUICHE(), COLHER(), TORRADEIRA(), MANTEIGA(), SEEKER(), SEEKER("feliz"), SEEKER("bravo"), NOTA(), CAIXA(True), CAIXA_PLANA(), URSO(), CUPULA(), CORTINA(), BANANA(), MELANCIA(), DENTADURA(), PEGADA(), PEGADA(True), TENIS(), TENIS_CORDA(), CORDA(), TROFEU(), OLHOS(), OLHOS("fechado"), OLHOS(lente="#8E6CFF"), CANETA()]
    css = '@font-face{font-family:"Luckiest Guy";src:url(assets/fonts/LG)}body{margin:0;background:#9ab}.f{display:inline-block;width:470px;height:265px;overflow:hidden;margin:3px;position:relative}.f>*{width:100%!important;height:100%!important}.o{display:inline-block;width:140px;height:150px;margin:16px;vertical-align:top;overflow:hidden}.v{width:400px;height:360px;display:inline-block;margin:20px;vertical-align:top}'
    open("prova.html", "w", encoding="utf-8").write(f"<meta charset=utf8><style>{css}</style>" + "".join(f"<div class=f>{x}</div>" for x in fs) + "<br>" + "".join(f'<div class="{"v" if k < 4 else "o"}">{x}</div>' for k, x in enumerate(ob)))
