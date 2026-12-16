# Cenários 16:9 (1920×1080) no traço do kit: contorno #2B2340, cores chapadas, sombra em tom, luz de dia clara.
# Cada função devolve um <svg> que enche o quadro. Desenhados em código (sem imagem de terceiros).
import random

C = "#2B2340"
S = 6

LUZ = ('<linearGradient id="luz-v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/>'
       '<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#1A1440" stop-opacity=".16"/></linearGradient>'
       '<radialGradient id="luz-r" cx=".5" cy=".45" r=".75"><stop offset=".6" stop-color="#1A1440" stop-opacity="0"/><stop offset="1" stop-color="#1A1440" stop-opacity=".22"/></radialGradient>')

def _svg(corpo, defs="", luz=True):
    """luz: topo claro, base e cantos um pouco mais escuros (dá volume ao cenário chapado)."""
    sobre = '<rect width="1920" height="1080" fill="url(#luz-v)"/><rect width="1920" height="1080" fill="url(#luz-r)"/>' if luz else ""
    return (f'<svg viewBox="0 0 1920 1080" preserveAspectRatio="xMidYMid slice" class="cenario" '
            f'style="width:100%;height:100%;display:block"><defs>{LUZ if luz else ""}{defs}</defs>{corpo}{sobre}</svg>')

def _r(x, y, w, h, cor, rx=0, sw=S, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{cor}" stroke="{C}" stroke-width="{sw}" {extra}/>'

def _nuvem(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="#FFFFFF" stroke="{C}" stroke-width="{S}">'
            f'<path d="M0 60 Q 0 20 40 22 Q 55 -10 95 8 Q 130 -6 150 28 Q 190 28 186 60 Z"/></g>')

def _janela(x, y, w, h, noite=False, cortina="#F6A6B8"):
    ceu = "#2C2A6B" if noite else "#9FDBFF"
    out = _r(x, y, w, h, ceu, 8)
    if noite:
        out += f'<circle cx="{x+w*0.7}" cy="{y+h*0.3}" r="{min(w,h)*0.12}" fill="#FFF3B0" stroke="{C}" stroke-width="4"/>'
        out += "".join(f'<circle cx="{x+w*fx}" cy="{y+h*fy}" r="4" fill="#FFF"/>' for fx, fy in ((.2,.2),(.4,.5),(.15,.7),(.55,.25)))
    else:
        out += f'<path d="M{x} {y+h*0.75} Q {x+w*0.3} {y+h*0.55} {x+w*0.6} {y+h*0.72} T {x+w} {y+h*0.68} L {x+w} {y+h} L {x} {y+h} Z" fill="#8FD889" stroke="{C}" stroke-width="4"/>'
    out += f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{C}" stroke-width="{S}"/>'
    out += f'<line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="{C}" stroke-width="{S}"/>'
    out += (f'<path d="M{x-20} {y-20} L {x+w*0.22} {y-20} Q {x+w*0.12} {y+h*0.5} {x+w*0.2} {y+h+10} L {x-20} {y+h+10} Z" fill="{cortina}" stroke="{C}" stroke-width="5"/>'
            f'<path d="M{x+w+20} {y-20} L {x+w*0.78} {y-20} Q {x+w*0.88} {y+h*0.5} {x+w*0.8} {y+h+10} L {x+w+20} {y+h+10} Z" fill="{cortina}" stroke="{C}" stroke-width="5"/>')
    return out

def _azulejos(x0, y0, x1, y1, cor="#E3F4EC", linha="#C2E2D3", passo=60):
    out = f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{cor}"/>'
    out += "".join(f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" stroke="{linha}" stroke-width="3"/>' for x in range(x0, x1, passo))
    out += "".join(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="{linha}" stroke-width="3"/>' for y in range(y0, y1, passo))
    return out

def _piso(y0, cor1="#F0C89A", cor2="#E2B482"):
    out = f'<rect x="0" y="{y0}" width="1920" height="{1080-y0}" fill="{cor1}"/>'
    out += "".join(f'<rect x="{x}" y="{y0}" width="160" height="{1080-y0}" fill="{cor2}" opacity=".5"/>' for x in range(0, 1920, 320))
    return out + f'<line x1="0" y1="{y0}" x2="1920" y2="{y0}" stroke="{C}" stroke-width="{S}"/>'

# ---------- detalhes de cenário (a referência enche o fundo de objetos pequenos, sem competir com os personagens)
def _planta(x, y, s=1.0):
    """Vaso com folhas; (x, y) = base do vaso."""
    f = "".join(f'<ellipse cx="{x+dx*s}" cy="{y-110*s+dy*s}" rx="{26*s}" ry="{50*s}" transform="rotate({r} {x+dx*s} {y-110*s+dy*s})" fill="{c}" stroke="{C}" stroke-width="4"/>'
                for dx, dy, r, c in ((-30, 10, -35, "#3FAF55"), (30, 10, 35, "#3FAF55"), (0, -20, 0, "#4FBF5A"), (-14, 20, -12, "#5ACB66"), (16, 22, 14, "#5ACB66")))
    return (f + f'<path d="M{x-40*s} {y-70*s} L {x+40*s} {y-70*s} L {x+30*s} {y} L {x-30*s} {y} Z" fill="#E07B4F" stroke="{C}" stroke-width="5" stroke-linejoin="round"/>'
              + f'<rect x="{x-44*s}" y="{y-82*s}" width="{88*s}" height="{18*s}" rx="6" fill="#F08F60" stroke="{C}" stroke-width="5"/>')

def _quadro(x, y, w, h, moldura="#A0703F", fundo="#BFE8FF", tema="monte"):
    out = _r(x, y, w, h, moldura, 6, 5) + f'<rect x="{x+12}" y="{y+12}" width="{w-24}" height="{h-24}" fill="{fundo}" stroke="{C}" stroke-width="3"/>'
    if tema == "monte":
        out += (f'<path d="M{x+12} {y+h-12} L {x+w*0.38} {y+h*0.42} L {x+w*0.6} {y+h*0.66} L {x+w*0.75} {y+h*0.5} L {x+w-12} {y+h-12} Z" fill="#7ED957" stroke="{C}" stroke-width="3"/>'
                f'<circle cx="{x+w*0.74}" cy="{y+h*0.3}" r="{h*0.09}" fill="#FFD21F"/>')
    elif tema == "coracao":
        out += f'<path d="M{x+w/2} {y+h*0.75} C {x+w*0.1} {y+h*0.45} {x+w*0.3} {y+h*0.15} {x+w/2} {y+h*0.38} C {x+w*0.7} {y+h*0.15} {x+w*0.9} {y+h*0.45} {x+w/2} {y+h*0.75} Z" fill="#FF6B8B" stroke="{C}" stroke-width="3"/>'
    elif tema == "foto":   # família de bloquinhos
        out += "".join(f'<rect x="{x+w*fx-14}" y="{y+h*0.3}" width="28" height="28" rx="6" fill="{c}" stroke="{C}" stroke-width="3"/>'
                       f'<rect x="{x+w*fx-16}" y="{y+h*0.3+30}" width="32" height="{h*0.3}" rx="4" fill="{d}" stroke="{C}" stroke-width="3"/>'
                       for fx, c, d in ((0.3, "#F6D2B0", "#19C2C2"), (0.5, "#E8B88F", "#2E4A7A"), (0.7, "#F3CBA8", "#D98C5F")))
    return out

def _estante(x, y, w, h, n=3, seed=1):
    r = random.Random(seed); out = _r(x, y, w, h, "#B07A45", 6)
    for k in range(n):
        yy = y + (k + 1) * h / n
        out += _r(x, yy - 12, w, 12, "#8A5A3C", 2, 4)
        xx = x + 14
        while xx < x + w - 34:
            if r.random() < 0.15: xx += 26; continue
            bw = r.randint(18, 30); bh = r.randint(int(h/n*0.5), int(h/n*0.78))
            out += _r(xx, yy - 12 - bh, bw, bh, r.choice(("#E8403A", "#3D7BE0", "#FFD21F", "#4FBF5A", "#B58CE8", "#FF8FB8", "#36C8FF")), 3, 3); xx += bw + 3
    return out

def _relogio(x, y, rr=56):
    return (f'<circle cx="{x}" cy="{y}" r="{rr}" fill="#fff" stroke="{C}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="{rr*0.82}" fill="none" stroke="#E8403A" stroke-width="4"/>'
            f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-rr*0.6}" stroke="{C}" stroke-width="6" stroke-linecap="round"/><line x1="{x}" y1="{y}" x2="{x+rr*0.45}" y2="{y+rr*0.1}" stroke="{C}" stroke-width="6" stroke-linecap="round"/>')

def _feixe(x, y, w, h, y_chao):
    """Luz de janela caindo no chão (faixa clara inclinada)."""
    return f'<path d="M{x} {y} L {x+w} {y} L {x+w+260} {y_chao} L {x+200} {y_chao} Z" fill="#FFFBE0" opacity=".16"/>'

def _tapete(cx, cy, rx, ry, cor="#FF8FB8", borda="#FFD45A"):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{cor}" stroke="{C}" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*0.78}" ry="{ry*0.7}" fill="none" stroke="{borda}" stroke-width="8" stroke-dasharray="18 12"/>')

def _arvore(x, y, s=1.0):
    return (_r(x - 16*s, y - 120*s, 32*s, 120*s, "#8A5A3C", 4, 5)
            + "".join(f'<circle cx="{x+dx*s}" cy="{y-150*s+dy*s}" r="{rr*s}" fill="{c}" stroke="{C}" stroke-width="5"/>'
                      for dx, dy, rr, c in ((-55, 10, 64, "#43B04F"), (55, 10, 64, "#43B04F"), (0, -50, 80, "#4FBF5A")))
            + "".join(f'<circle cx="{x+dx*s}" cy="{y-150*s+dy*s}" r="{9*s}" fill="#FF6B6B" stroke="{C}" stroke-width="3"/>' for dx, dy in ((-60, -6), (30, -70), (55, 16), (-10, -30))))

def _arbusto(x, y, s=1.0, flor="#FF7AB8"):
    return ("".join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{rr*s}" fill="#4FBF5A" stroke="{C}" stroke-width="5"/>' for dx, dy, rr in ((-40, 0, 40), (40, 0, 40), (0, -22, 48)))
            + "".join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{8*s}" fill="{flor}" stroke="{C}" stroke-width="2.5"/>' for dx, dy in ((-40, -12), (10, -44), (44, -4), (-6, -6))))

def _poste(x, y_base, h=380):
    return (_r(x - 10, y_base - h, 20, h, "#3B3F58", 4, 4) + f'<circle cx="{x}" cy="{y_base-h-20}" r="80" fill="#FFF3B0" opacity=".3"/>'
            + f'<rect x="{x-24}" y="{y_base-h-44}" width="48" height="48" rx="12" fill="#FFF3B0" stroke="{C}" stroke-width="5"/>')

def _cerca(y, x0=0, x1=1920, h=80):
    return (f'<rect x="{x0}" y="{y-h*0.6}" width="{x1-x0}" height="12" fill="#fff" stroke="{C}" stroke-width="3"/>'
            + "".join(f'<path d="M{x} {y} L {x} {y-h} L {x+11} {y-h-14} L {x+22} {y-h} L {x+22} {y} Z" fill="#fff" stroke="{C}" stroke-width="3"/>' for x in range(x0, x1, 38)))

def _hidrante(x, y):
    return (_r(x - 22, y - 70, 44, 70, "#E8403A", 8, 5) + f'<rect x="{x-32}" y="{y-56}" width="64" height="16" rx="6" fill="#C8302B" stroke="{C}" stroke-width="4"/>'
            + f'<path d="M{x-24} {y-70} Q {x} {y-100} {x+24} {y-70} Z" fill="#E8403A" stroke="{C}" stroke-width="5"/>')

def _banco(x, y):
    return (_r(x, y - 60, 220, 22, "#C98B5A", 6, 5) + _r(x, y - 100, 220, 22, "#C98B5A", 6, 5)
            + _r(x + 16, y - 40, 16, 40, "#3B3F58", 3, 4) + _r(x + 188, y - 40, 16, 40, "#3B3F58", 3, 4))

def _bandeirinhas(y, x0=0, x1=1920, n=14):
    cores = ("#E8403A", "#FFD21F", "#36C8FF", "#7ED957", "#B58CE8")
    passo = (x1 - x0) / n
    return (f'<path d="M{x0} {y} Q {(x0+x1)/2} {y+100} {x1} {y}" fill="none" stroke="{C}" stroke-width="4"/>'
            + "".join(f'<path d="M{x0+k*passo+10} {y+200*((k+.5)/n)*(1-(k+.5)/n)} l {passo-20} 0 l {-(passo-20)/2} 46 Z" fill="{cores[k%5]}" stroke="{C}" stroke-width="3"/>' for k in range(n)))

def cozinha():
    corpo = (_azulejos(0, 0, 1920, 1080)
             + f'<rect x="0" y="0" width="1920" height="70" fill="#FFE9A8" stroke="{C}" stroke-width="{S}"/>'
             # armários de cima
             + "".join(_r(60 + k*190, 110, 170, 230, "#7FB2F0", 10) + f'<rect x="{130+k*190}" y="300" width="30" height="10" rx="5" fill="{C}"/>' for k in range(3))
             + _janela(700, 130, 520, 300)
             + "".join(_r(1300 + k*190, 110, 170, 230, "#7FB2F0", 10) + f'<rect x="{1370+k*190}" y="300" width="30" height="10" rx="5" fill="{C}"/>' for k in range(3))
             + _r(90, 440, 460, 16, "#B07A45", 3, 5) + "".join(_r(110 + k*70, 386, 44, 54, c, 8, 4) for k, c in enumerate(("#E8403A", "#FFD21F", "#7ED957", "#B58CE8", "#36C8FF", "#FF8FB8")))
             + _relogio(1720, 450, 58) + _quadro(1380, 380, 170, 140, tema="coracao")
             # bancada
             + _r(-10, 600, 1940, 50, "#E9A76B")
             + "".join(_r(20 + k*240, 650, 220, 300, "#7FB2F0", 8) + f'<rect x="{110+k*240}" y="680" width="40" height="10" rx="5" fill="#FFD21F" stroke="{C}" stroke-width="3"/>' for k in range(8))
             + _r(860, 500, 200, 100, "#C9D3E0", 10) + f'<path d="M960 500 Q 960 440 1010 440" fill="none" stroke="{C}" stroke-width="10"/>'
             + _r(1500, 520, 120, 80, "#FFFFFF", 14) + "".join(f'<circle cx="{1530+k*30}" cy="560" r="14" fill="{c}" stroke="{C}" stroke-width="3"/>' for k, c in enumerate(("#FF6B6B", "#FFD21F", "#7ED957")))
             + _planta(300, 600, 0.9) + f'<ellipse cx="700" cy="590" rx="80" ry="22" fill="#FFFFFF" stroke="{C}" stroke-width="5"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{c}" stroke="{C}" stroke-width="4"/>' for x, y, rr, c in ((670, 566, 24, "#E8403A"), (712, 560, 26, "#FFD21F"), (746, 572, 20, "#7ED957")))
             + _r(1200, 520, 70, 80, "#C9D3E0", 10, 5) + "".join(f'<line x1="{1215+k*18}" y1="520" x2="{1210+k*22}" y2="{470-k*8}" stroke="{C}" stroke-width="7" stroke-linecap="round"/>' for k in range(3))
             + _r(1340, 530, 120, 70, "#E8403A", 16, 5) + f'<rect x="1360" y="520" width="34" height="14" rx="4" fill="#D9C8B0" stroke="{C}" stroke-width="3"/><rect x="1404" y="520" width="34" height="14" rx="4" fill="#D9C8B0" stroke="{C}" stroke-width="3"/>'
             + _piso(950) + _feixe(760, 430, 400, 0, 1080))
    return _svg(corpo)

def fachada():
    corpo = (f'<rect width="1920" height="1080" fill="#9FDBFF"/>' + f'<circle cx="1760" cy="120" r="150" fill="#FFF6C8" opacity=".5"/><circle cx="1760" cy="120" r="64" fill="#FFE46B" stroke="#F5B21E" stroke-width="7"/>'
             + _nuvem(150, 90, 1.3) + _nuvem(1500, 60, 1.1)
             + _r(-40, 470, 300, 320, "#FFC6D9") + f'<path d="M-70 474 L 110 330 L 290 474 Z" fill="#C2477A" stroke="{C}" stroke-width="{S}"/>' + _r(40, 540, 90, 80, "#BFE8FF", 6, 4)
             + _r(1660, 470, 300, 320, "#B9F0C8") + f'<path d="M1630 474 L 1810 330 L 1990 474 Z" fill="#2E9E6B" stroke="{C}" stroke-width="{S}"/>' + _r(1760, 540, 90, 80, "#BFE8FF", 6, 4)
             + _cerca(790, 0, 300) + _cerca(790, 1620, 1920)
             + f'<rect x="0" y="780" width="1920" height="300" fill="#7ED957" stroke="{C}" stroke-width="{S}"/>'
             + _r(360, 260, 1200, 560, "#8FA8E8")
             + "".join(f'<line x1="360" y1="{y}" x2="1560" y2="{y}" stroke="#7690D6" stroke-width="5"/>' for y in range(300, 800, 40))
             + f'<path d="M300 270 L 960 40 L 1620 270 Z" fill="#5B5FA8" stroke="{C}" stroke-width="{S}"/>'
             + _janela(450, 340, 230, 170, cortina="#FFFFFF") + _janela(1240, 340, 230, 170, cortina="#FFFFFF")
             + _janela(450, 560, 230, 170, cortina="#FFFFFF") + _janela(1240, 560, 230, 170, cortina="#FFFFFF")
             + _r(870, 520, 180, 290, "#E8403A", 8) + f'<circle cx="1020" cy="670" r="10" fill="#FFD21F" stroke="{C}" stroke-width="3"/>'
             + _r(780, 800, 360, 40, "#C9B8A0") + _r(820, 840, 280, 40, "#D9C8B0")
             + "".join(f'<circle cx="{x}" cy="790" r="{r}" fill="#4FBF5A" stroke="{C}" stroke-width="{S}"/>' for x, r in ((380,70),(500,60),(1420,60),(1540,70)))
             + _r(1650, 690, 24, 120, "#8A5A3C", 0) + _r(1610, 650, 104, 60, "#3D7BE0", 10)
             + _arvore(230, 900, 1.2) + _poste(1800, 900) + "".join(_arbusto(x, 860, 0.6, c) for x, c in ((560, "#FF7AB8"), (1360, "#FFD21F")))
             + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{c}" stroke="{C}" stroke-width="2.5"/>' for x, y, c in ((420, 960, "#FF7AB8"), (680, 1000, "#FFD21F"), (1250, 980, "#B58CE8"), (1500, 940, "#FF6B6B"), (100, 1020, "#FFD21F"), (1700, 1010, "#FF7AB8"))))
    return _svg(corpo)

def refeitorio():
    corpo = (f'<rect width="1920" height="1080" fill="#FFE29A"/>'
             + f'<rect x="0" y="0" width="1920" height="90" fill="#FFB347" stroke="{C}" stroke-width="{S}"/>'
             + "".join(_janela(140 + k*620, 170, 380, 260, cortina="#7FB2F0") for k in range(3))
             + _r(0, 470, 1920, 26, "#FFB347")
             # cartazes
             + _r(620, 180, 120, 160, "#FFFFFF", 6, extra='transform="rotate(-4 680 260)"') + f'<path d="M640 300 L 680 230 L 720 300 Z" fill="#7ED957" stroke="{C}" stroke-width="4"/>'
             + _r(1250, 190, 120, 150, "#FF8FB8", 6, extra='transform="rotate(3 1310 265)"') + f'<circle cx="1310" cy="260" r="34" fill="#FFD21F" stroke="{C}" stroke-width="4"/>'
             + _bandeirinhas(96) + _relogio(960, 470, 46)
             + _piso(640, "#BFD8F0", "#A9C8E6")
             # mesas compridas
             + _r(80, 720, 760, 40, "#E9A76B", 8) + _r(120, 760, 26, 200, "#8A5A3C") + _r(774, 760, 26, 200, "#8A5A3C")
             + _r(1080, 720, 760, 40, "#E9A76B", 8) + _r(1120, 760, 26, 200, "#8A5A3C") + _r(1774, 760, 26, 200, "#8A5A3C")
             + _r(60, 880, 800, 30, "#7FB2F0", 8) + _r(1060, 880, 800, 30, "#7FB2F0", 8)
             + "".join(_r(x, 700, 90, 22, "#36C8FF", 6, 4) + f'<circle cx="{x+30}" cy="696" r="12" fill="#E8403A" stroke="{C}" stroke-width="3"/>' + _r(x + 52, 672, 22, 30, "#fff", 3, 3) for x in (180, 520, 1180, 1520))
             + _planta(40, 720, 0.8) + _planta(1880, 720, 0.8) + _r(930, 560, 70, 90, "#7ED957", 8, 5) + f'<rect x="922" y="552" width="86" height="16" rx="6" fill="#5ACB66" stroke="{C}" stroke-width="4"/>')
    return _svg(corpo)

def quarto(noite=True):
    parede = "#4B3F8F" if noite else "#B9E3FF"
    corpo = (f'<rect width="1920" height="1080" fill="{parede}"/>'
             + "".join(f'<rect x="{x}" y="0" width="60" height="760" fill="#FFFFFF" opacity=".05"/>' for x in range(0, 1920, 160))
             + _janela(1280, 150, 420, 340, noite, "#8E6CFF")
             + _r(160, 140, 260, 170, "#FFD21F", 8) + f'<text x="290" y="245" text-anchor="middle" font-family="Luckiest Guy" font-size="64" fill="{C}">◄◄</text>'
             + _quadro(480, 120, 150, 190, "#E8403A", "#1E2140", "monte") + _estante(880, 170, 300, 300, 3, 5)
             + ("".join(f'<path d="M{x} {y} l 6 14 l 15 1 l -12 9 l 5 15 l -14 -9 l -14 9 l 5 -15 l -12 -9 l 15 -1 Z" fill="#FFF3B0" opacity=".8"/>' for x, y in ((90, 80), (700, 60), (1220, 110), (1800, 90), (60, 420), (1840, 560))) if noite else "")
             + _piso(760, "#6A4FA0" if noite else "#E9A76B", "#5D4490" if noite else "#D9975B")
             + _tapete(960, 960, 330, 70, "#2C8FC0" if noite else "#36C8FF")
             # escrivaninha com console velho e TV de tubo
             + _r(220, 560, 640, 34, "#A0703F") + _r(250, 594, 30, 300, "#8A5A3C") + _r(800, 594, 30, 300, "#8A5A3C")
             + _r(330, 330, 380, 230, "#9A9AB0", 26) + _r(360, 355, 320, 180, "#1E2140", 18)
             + _r(470, 520, 240, 50, "#C9C9D9", 10) + f'<circle cx="510" cy="545" r="9" fill="#FF3B3B" stroke="{C}" stroke-width="3"/>'
             # cama
             + _r(1080, 640, 720, 170, "#36C8FF", 20) + _r(1080, 600, 200, 80, "#FFFFFF", 30) + _r(1040, 560, 40, 330, "#A0703F", 8)
             + "".join(f'<rect x="{x}" y="652" width="40" height="150" fill="#fff" opacity=".22"/>' for x in range(1320, 1780, 110))
             + _r(250, 500, 60, 60, "#FFD45A", 10, 5) + f'<path d="M232 500 L 328 500 L 300 450 L 260 450 Z" fill="#FF8FB8" stroke="{C}" stroke-width="5"/>'
             + _r(900, 820, 110, 120, "#E8403A", 24, 5) + _r(920, 860, 70, 50, "#C8302B", 12, 4))
    return _svg(corpo)

def palco(seed=2):
    r = random.Random(seed)
    cabecas = "".join(f'<rect x="{x}" y="{y}" width="70" height="70" rx="14" fill="{r.choice(("#F6D2B0","#D9A57B","#8C5A3C","#F0C49E"))}" stroke="{C}" stroke-width="5"/>'
                      for x in range(-20, 1940, 82) for y in (960 + r.randint(-14, 10),))
    corpo = (f'<rect width="1920" height="1080" fill="#2A1E4A"/>'
             + f'<path d="M0 0 L 380 0 Q 300 400 360 900 L 0 900 Z" fill="#C8302B" stroke="{C}" stroke-width="{S}"/>'
             + f'<path d="M1920 0 L 1540 0 Q 1620 400 1560 900 L 1920 900 Z" fill="#C8302B" stroke="{C}" stroke-width="{S}"/>'
             + f'<rect x="0" y="0" width="1920" height="80" fill="#E8403A" stroke="{C}" stroke-width="{S}"/>'
             + f'<path d="M760 0 L 1160 0 L 1400 820 L 520 820 Z" fill="#FFF6C8" opacity=".22"/>'
             + _r(-10, 760, 1940, 80, "#A0703F") + _r(-10, 840, 1940, 260, "#1E1838", 0)
             + cabecas)
    return _svg(corpo)

def arena(seed=4):
    r = random.Random(seed)
    corpo = (f'<rect width="1920" height="1080" fill="#1E2140"/>'
             + "".join(f'<rect x="{x}" y="0" width="12" height="1080" fill="#8E6CFF" opacity=".25"/>' for x in range(0, 1920, 240))
             + _r(460, 90, 1000, 520, "#0F1230", 20) + _r(490, 120, 940, 460, "#6B4CFF", 10)
             + f'<text x="960" y="380" text-anchor="middle" font-family="Luckiest Guy" font-size="120" fill="#FFD21F" stroke="{C}" stroke-width="8" paint-order="stroke">FINAL</text>'
             + _r(-10, 700, 1940, 400, "#2C2F5A", 0)
             + "".join(_r(120 + k*440, 660, 300, 60, "#36C8FF", 12) + _r(150 + k*440, 590, 240, 70, "#1E2140", 10) for k in range(4))
             + "".join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,80)}" r="{r.randint(6,14)}" fill="#FF5DB1" opacity=".8"/>' for _ in range(16)))
    return _svg(corpo)

def rua():
    corpo = (f'<rect width="1920" height="1080" fill="#9FDBFF"/>' + _nuvem(1300, 60, 1.2)
             + _r(80, 160, 700, 640, "#FF9A6B") + _r(840, 220, 560, 580, "#7ED9C0") + _r(1460, 140, 520, 660, "#B48CFF")
             + "".join(_janela(140 + k*220, 240, 140, 140, cortina="#FFFFFF") for k in range(3))
             + "".join(_janela(900 + k*230, 300, 140, 140, cortina="#FFFFFF") for k in range(2))
             + _r(150, 560, 560, 240, "#9FDBFF", 6) + _r(120, 470, 620, 70, "#E8403A", 8)
             # placa pendurada (a que vai cair)
             + f'<line x1="1030" y1="470" x2="1030" y2="530" stroke="{C}" stroke-width="6"/><line x1="1230" y1="470" x2="1230" y2="530" stroke="{C}" stroke-width="6"/>'
             + _r(980, 530, 300, 120, "#FFD21F", 14) + f'<text x="1130" y="612" text-anchor="middle" font-family="Luckiest Guy" font-size="64" fill="{C}">PIZZA</text>'
             + "".join(_r(130 + k*220, 382, 180, 26, "#7ED957", 6, 4) + "".join(f'<circle cx="{150+k*220+j*36}" cy="378" r="10" fill="{c}" stroke="{C}" stroke-width="3"/>' for j, c in enumerate(("#FF7AB8", "#FFD21F", "#E8403A", "#FF7AB8", "#B58CE8"))) for k in range(3))
             + "".join(f'<path d="M{120+k*62} 470 l 62 0 l 0 70 l -62 0 Z" fill="{("#E8403A", "#FFFFFF")[k%2]}" stroke="{C}" stroke-width="3"/>' for k in range(10))
             + f'<rect x="0" y="800" width="1920" height="280" fill="#C9C9D9" stroke="{C}" stroke-width="{S}"/>'
             + "".join(f'<line x1="{x}" y1="800" x2="{x-50}" y2="880" stroke="#AFAFC2" stroke-width="4"/>' for x in range(120, 1920, 200))
             + f'<rect x="0" y="880" width="1920" height="200" fill="#6C7390"/>'
             + "".join(f'<rect x="{x}" y="970" width="140" height="18" rx="9" fill="#FFD21F"/>' for x in range(40, 1920, 300))
             + _arvore(800, 820, 0.95) + _arvore(1430, 820, 0.95) + _poste(60, 820) + _poste(1880, 820)
             + _hidrante(1600, 830) + _arbusto(1730, 800, 0.8))
    return _svg(corpo)

def raios(c1="#FFD21F", c2="#FFB000", n=24):
    fat = "".join(f'<path d="M960 540 L {960+2400*__import__("math").cos(k*6.2832/n)} {540+2400*__import__("math").sin(k*6.2832/n)} '
                  f'L {960+2400*__import__("math").cos((k+0.5)*6.2832/n)} {540+2400*__import__("math").sin((k+0.5)*6.2832/n)} Z" fill="{c2}"/>' for k in range(n))
    return _svg(f'<rect width="1920" height="1080" fill="{c1}"/>{fat}')

def tela(cor="#1E2140"):
    return _svg(f'<rect width="1920" height="1080" fill="{cor}"/>', luz=False)

def tv():
    """Close da TV de tubo velha (tela escura no meio, para janelas de sistema por cima)."""
    corpo = (f'<rect width="1920" height="1080" fill="#3A2F6E"/>'
             + _r(200, 40, 1520, 1000, "#9A9AB0", 70) + _r(290, 110, 1180, 860, "#11142E", 60)
             + f'<path d="M330 160 Q 600 120 900 150" fill="none" stroke="#FFFFFF" stroke-width="14" opacity=".12" stroke-linecap="round"/>'
             + "".join(f'<circle cx="1590" cy="{y}" r="44" fill="#C9C9D9" stroke="{C}" stroke-width="{S}"/>' for y in (260, 420))
             + "".join(f'<rect x="1540" y="{y}" width="100" height="14" rx="7" fill="{C}" opacity=".5"/>' for y in range(600, 900, 40)))
    return _svg(corpo)

PLACA_PIZZA = (f'<svg viewBox="0 0 360 360" style="width:100%;height:100%;overflow:visible">'
               f'<circle cx="180" cy="180" r="170" fill="#F3B04B" stroke="{C}" stroke-width="10"/>'
               f'<circle cx="180" cy="180" r="140" fill="#E8403A" stroke="{C}" stroke-width="6"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#B3261E" stroke="{C}" stroke-width="5"/>' for x, y in ((120,120),(240,110),(180,190),(110,240),(250,240),(190,280)))
               + f'<path d="M30 180 L330 180 M180 30 L180 330 M75 75 L285 285 M285 75 L75 285" stroke="#F3B04B" stroke-width="8"/>'
               + f'<rect x="60" y="150" width="240" height="64" rx="14" fill="#FFFFFF" stroke="{C}" stroke-width="6"/>'
               + f'<text x="180" y="198" text-anchor="middle" font-family="Luckiest Guy" font-size="46" fill="{C}">BIG SLICE</text></svg>')

def pizzaria(placa=True):
    """Fachada da pizzaria; a placa gigante fica num poste em x≈1380 (placa=False para animá-la à parte)."""
    corpo = (f'<rect width="1920" height="1080" fill="#9FDBFF"/>' + _nuvem(200, 70, 1.1) + _nuvem(1600, 50, 0.9)
             + _r(120, 200, 1100, 620, "#FFB347") + _r(120, 200, 1100, 90, "#E8403A")
             + "".join(_r(150 + k*90, 200, 45, 90, "#FFFFFF", 0, 3) for k in range(12))
             + _r(200, 380, 380, 300, "#9FDBFF", 8) + _r(760, 380, 380, 300, "#9FDBFF", 8)
             + _r(600, 430, 140, 390, "#8A5A3C", 8)
             + _r(1350, 380, 34, 440, "#8C8CA0")
             + (f'<g transform="translate(1187 140) scale(1.1)">{PLACA_PIZZA[PLACA_PIZZA.find(">")+1:-6]}</g>' if placa else "")
             + _arvore(1720, 820, 1.1) + _poste(1880, 820)
             + _r(300, 480, 180, 120, "#2F5D46", 8, 5) + f'<text x="390" y="530" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="34" fill="#fff">MENU</text><text x="390" y="575" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="26" fill="#FFD21F">$3 SLICE</text>'
             + f'<rect x="0" y="820" width="1920" height="260" fill="#C9C9D9" stroke="{C}" stroke-width="{S}"/>'
             + "".join(f'<line x1="{x}" y1="820" x2="{x-60}" y2="1080" stroke="#AFAFC2" stroke-width="5"/>' for x in range(160, 1920, 240))
             + _arbusto(540, 820, 0.7) + _arbusto(800, 820, 0.7, "#FFD21F") + _banco(1460, 840) + _hidrante(60, 850))
    return _svg(corpo)

def sala():
    corpo = (f'<rect width="1920" height="1080" fill="#FFD9A8"/>'
             + "".join(f'<rect x="{x}" y="0" width="40" height="720" fill="#FFFFFF" opacity=".18"/>' for x in range(0, 1920, 120))
             + _janela(120, 140, 380, 300) + _r(700, 160, 520, 320, "#1E2140", 18) + _r(730, 185, 460, 270, "#36C8FF", 10)
             + f'<path d="M760 420 L 900 300 L 1000 380 L 1080 320 L 1160 420 Z" fill="#7ED957" stroke="{C}" stroke-width="5"/>'
             + _r(880, 480, 160, 40, "#8A5A3C")
             + _r(1460, 150, 160, 200, "#FFFFFF", 8) + f'<circle cx="1540" cy="240" r="50" fill="#FF8FB8" stroke="{C}" stroke-width="5"/>'
             + _quadro(1290, 180, 130, 110, tema="foto") + _quadro(560, 200, 100, 120, tema="coracao") + _estante(1680, 200, 220, 520, 4, 9)
             + _piso(720, "#C98B5A", "#B87B4C") + _tapete(960, 990, 640, 70, "#E8403A", "#FFD45A") + _feixe(150, 440, 320, 0, 760)
             + _r(380, 640, 1160, 220, "#5B7BE0", 40) + _r(340, 600, 120, 300, "#4A68C8", 40) + _r(1460, 600, 120, 300, "#4A68C8", 40)
             + _r(420, 560, 1080, 120, "#6E8CF0", 40)
             + _r(470, 610, 150, 110, "#FFD45A", 30, 5) + _r(1300, 610, 150, 110, "#FF8FB8", 30, 5)
             + _r(214, 440, 12, 460, "#3B3F58", 3, 3) + f'<path d="M160 440 L 280 440 L 250 360 L 190 360 Z" fill="#FFE29A" stroke="{C}" stroke-width="5"/><ellipse cx="220" cy="470" rx="110" ry="60" fill="#FFF6C8" opacity=".25"/>'
             + _planta(1660, 960, 1.1))
    return _svg(corpo)

def sala_aula():
    corpo = (f'<rect width="1920" height="1080" fill="#CFEFD8"/>'
             + _r(360, 110, 1200, 420, "#2F5D46", 14) + _r(340, 520, 1240, 26, "#A0703F")
             + f'<text x="960" y="300" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="90" fill="#FFFFFF" opacity=".9">POP QUIZ!</text>'
             + f'<text x="960" y="420" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="60" fill="#FFFFFF" opacity=".7">7 x 8 = ?</text>'
             + _r(60, 160, 220, 300, "#FFFFFF", 8) + f'<circle cx="170" cy="300" r="80" fill="#36C8FF" stroke="{C}" stroke-width="5"/>'
             + _r(1650, 180, 200, 200, "#FFFFFF", 100) + f'<line x1="1750" y1="280" x2="1750" y2="210" stroke="{C}" stroke-width="8"/><line x1="1750" y1="280" x2="1800" y2="300" stroke="{C}" stroke-width="8"/>'
             + "".join(f'<rect x="{40+k*72}" y="22" width="62" height="62" rx="8" fill="{("#E8403A","#FFD21F","#36C8FF","#7ED957")[k%4]}" stroke="{C}" stroke-width="4"/><text x="{71+k*72}" y="70" text-anchor="middle" font-family="Luckiest Guy" font-size="44" fill="#fff" stroke="{C}" stroke-width="3" paint-order="stroke">{"ABCDEFGHIJKLMNOPQRSTUVWXYZ"[k]}</text>' for k in range(26))
             + _estante(1620, 420, 260, 280, 2, 3) + _r(80, 520, 170, 16, "#8A5A3C", 3, 4)
             + f'<circle cx="160" cy="470" r="46" fill="#36C8FF" stroke="{C}" stroke-width="5"/><path d="M130 450 Q 160 430 175 460 Q 190 490 160 500 Z" fill="#7ED957" stroke="{C}" stroke-width="3"/>'
             + _piso(700, "#E9C99A", "#DDBB8A") + _planta(60, 820, 0.9)
             + "".join(_r(100 + k*460, 820, 340, 40, "#E9A76B", 8) + _r(130 + k*460, 860, 24, 180, "#8A5A3C") + _r(406 + k*460, 860, 24, 180, "#8A5A3C") for k in range(4)))
    return _svg(corpo)

def jogo_lava(seed=6):
    """Tela de jogo: obby de blocos flutuando sobre lava (para o torneio)."""
    r = random.Random(seed)
    blocos = "".join(_r(x, y, 160, 60, r.choice(("#36C8FF", "#7ED957", "#FFD21F", "#B48CFF")), 6) for x, y in ((120, 620), (480, 560), (820, 600), (1160, 520), (1500, 580)))
    corpo = (f'<rect width="1920" height="1080" fill="#FFB0C8"/>' + _nuvem(300, 120, 1.4) + _nuvem(1400, 200, 1.1)
             + f'<path d="M0 760 Q 300 720 600 760 T 1200 760 T 1920 750 L 1920 1080 L 0 1080 Z" fill="#FF6B1F" stroke="{C}" stroke-width="{S}"/>'
             + "".join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(800,1060)}" r="{r.randint(14,34)}" fill="#FFD21F" stroke="{C}" stroke-width="5"/>' for _ in range(16))
             + blocos + _r(1700, 380, 80, 200, "#FFFFFF", 6) + f'<path d="M1780 390 L 1880 420 L 1780 450 Z" fill="#E8403A" stroke="{C}" stroke-width="5"/>')
    return _svg(corpo)
