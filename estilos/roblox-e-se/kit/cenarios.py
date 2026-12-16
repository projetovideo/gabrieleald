# Cenários em SVG, 1080×1920, no mesmo traço dos personagens (contorno #2B2340, cores chapadas).
# Uso: import cenarios as S; svg = S.sala()  (cada função devolve um <svg> que preenche o quadro).
import random
C = "#2B2340"

def _svg(corpo, extra_defs=""):
    return (f'<svg viewBox="0 0 1080 1920" preserveAspectRatio="xMidYMid slice" class="cenario">'
            f'<defs>{extra_defs}</defs>{corpo}</svg>')

def _grad(id, c1, c2, vertical=True):
    x2, y2 = ("0", "1") if vertical else ("1", "0")
    return f'<linearGradient id="{id}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'

def _nuvem(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 40 Q 0 0 40 6 Q 60 -20 96 0 Q 136 -6 136 30 Q 160 34 156 56 L 0 56 Q -20 56 0 40 Z" '
            f'fill="#fff" stroke="{C}" stroke-width="6" stroke-linejoin="round"/></g>')

def _janela(x, y, w, h, noite=False):
    ceu = "#3A3A8C" if noite else "#9ED8FF"
    lua = (f'<circle cx="{x+w*0.65}" cy="{y+h*0.3}" r="{w*0.12}" fill="#FFF3B0"/>'
           f'<circle cx="{x+w*0.70}" cy="{y+h*0.27}" r="{w*0.11}" fill="{ceu}"/>') if noite else \
          (f'<circle cx="{x+w*0.72}" cy="{y+h*0.28}" r="{w*0.11}" fill="#FFE066"/>' + _nuvem(x+w*0.12, y+h*0.45, w/520))
    estrelas = "".join(f'<circle cx="{x+w*a}" cy="{y+h*b}" r="4" fill="#fff"/>' for a, b in ((.2,.2),(.4,.35),(.3,.6),(.8,.6),(.55,.15))) if noite else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{ceu}" stroke="{C}" stroke-width="8"/>{estrelas}{lua}'
            f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="#fff" stroke-width="14"/><line x1="{x}" y1="{y+h/2}" x2="{x+w}" y2="{y+h/2}" stroke="#fff" stroke-width="14"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="none" stroke="{C}" stroke-width="8"/>'
            f'<rect x="{x-40}" y="{y-20}" width="70" height="{h+60}" rx="14" fill="{"#5B4FB0" if noite else "#FF8C7A"}" stroke="{C}" stroke-width="7"/>'
            f'<rect x="{x+w-30}" y="{y-20}" width="70" height="{h+60}" rx="14" fill="{"#5B4FB0" if noite else "#FF8C7A"}" stroke="{C}" stroke-width="7"/>')

def _quadro(x, y, w, h, cor):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#C98A4B" stroke="{C}" stroke-width="7"/>'
            f'<rect x="{x+16}" y="{y+16}" width="{w-32}" height="{h-32}" rx="4" fill="{cor}" stroke="{C}" stroke-width="5"/>'
            f'<rect x="{x+16}" y="{y+h*0.62}" width="{w-32}" height="{h*0.38-16}" fill="#6CD45A" stroke="{C}" stroke-width="5"/>')

def sala(noite=False):
    """Sala de estar: parede, janela, quadros, sofá roxo, tapete, piso de madeira."""
    parede = "#3E3780" if noite else "#FBE3B8"; faixa = "#2F7F86" if noite else "#5CC4B8"
    corpo = (f'<rect width="1080" height="1920" fill="{parede}"/>'
             + "".join(f'<circle cx="{40+(i%9)*130+(60 if (i//9)%2 else 0)}" cy="{40+(i//9)*120}" r="6" fill="{"#4A4290" if noite else "#F4D49C"}"/>' for i in range(9*9))
             + _janela(600, 170, 330, 380, noite) + _quadro(90, 210, 260, 200, "#9ED8FF") + _quadro(380, 300, 150, 190, "#FFB3C7")
             + f'<rect x="0" y="1000" width="1080" height="150" fill="{faixa}" stroke="{C}" stroke-width="8"/>'
             + f'<rect x="0" y="1150" width="1080" height="770" fill="{"#8A5A3C" if noite else "#E9A76B"}"/>'
             + "".join(f'<line x1="0" y1="{1150+k*90}" x2="1080" y2="{1150+k*90}" stroke="{C}" stroke-width="4" opacity=".35"/>' for k in range(1, 9))
             + f'<ellipse cx="540" cy="1560" rx="520" ry="150" fill="{"#2F7F86" if noite else "#4DB6AC"}" stroke="{C}" stroke-width="8"/>'
             + f'<ellipse cx="540" cy="1560" rx="440" ry="110" fill="none" stroke="#fff" stroke-width="6" stroke-dasharray="26 22" opacity=".8"/>'
             # sofá
             + f'<rect x="40" y="880" width="1000" height="260" rx="40" fill="#7A5CE0" stroke="{C}" stroke-width="9"/>'
             + f'<rect x="80" y="1040" width="920" height="130" rx="26" fill="#8E72F0" stroke="{C}" stroke-width="9"/>'
             + f'<rect x="10" y="960" width="110" height="250" rx="36" fill="#6A4CD0" stroke="{C}" stroke-width="9"/>'
             + f'<rect x="960" y="960" width="110" height="250" rx="36" fill="#6A4CD0" stroke="{C}" stroke-width="9"/>')
    return _svg(corpo)

def quarto(noite=True):
    """Quarto: parede escura à noite, janela com lua, cama, pôster de obby, abajur."""
    parede = "#3B3480" if noite else "#BFE3FF"
    corpo = (f'<rect width="1080" height="1920" fill="{parede}"/>' + _janela(560, 180, 360, 420, noite)
             + f'<g transform="rotate(-4 200 330)"><rect x="80" y="210" width="240" height="300" rx="10" fill="#7CC8FF" stroke="{C}" stroke-width="8"/>'
             + f'<text x="200" y="290" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="56" fill="#FFD21F" stroke="{C}" stroke-width="5" paint-order="stroke">OBBY</text>'
             + f'<text x="200" y="350" text-anchor="middle" font-family="Fredoka" font-weight="700" font-size="44" fill="#fff" stroke="{C}" stroke-width="5" paint-order="stroke">RUSH!</text>'
             + f'<rect x="120" y="390" width="70" height="26" fill="#6CD45A" stroke="{C}" stroke-width="5"/><rect x="220" y="430" width="70" height="26" fill="#FF7A1A" stroke="{C}" stroke-width="5"/></g>'
             + f'<rect x="0" y="1180" width="1080" height="740" fill="{"#4B3F8F" if noite else "#E9A76B"}"/>'
             + f'<ellipse cx="540" cy="1720" rx="560" ry="160" fill="#8E3FA8" stroke="{C}" stroke-width="8"/>'
             # cama
             + f'<rect x="60" y="900" width="960" height="120" rx="30" fill="#5A3E8C" stroke="{C}" stroke-width="9"/>'
             + f'<rect x="40" y="1000" width="1000" height="300" rx="30" fill="#2FA39A" stroke="{C}" stroke-width="9"/>'
             + "".join(f'<rect x="{40+k*125}" y="1000" width="62" height="300" fill="#38B8AE" opacity=".8"/>' for k in range(8))
             + f'<rect x="40" y="1000" width="1000" height="300" rx="30" fill="none" stroke="{C}" stroke-width="9"/>'
             + f'<rect x="40" y="1280" width="1000" height="70" rx="20" fill="#5A3E8C" stroke="{C}" stroke-width="9"/>')
    return _svg(corpo)

def lobby(seed=3, multidao=0):
    """Praça do jogo: céu, nuvens, prédios em blocos, plataforma de spawn. multidao: nº de figurantes de fundo."""
    r = random.Random(seed)
    defs = _grad("ceu", "#7CC8FF", "#CDEBFF")
    pr = ""
    cores = ["#3D7BE0", "#FF7A8A", "#FFC83D", "#6CD45A", "#B48CFF", "#FF9A1F"]
    for k, (x, w, h) in enumerate(((20, 220, 380), (250, 260, 560), (520, 230, 420), (760, 300, 500))):
        c = cores[k % len(cores)]; y = 900 - h
        pr += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{c}" stroke="{C}" stroke-width="8"/>'
        pr += f'<rect x="{x-10}" y="{y-24}" width="{w+20}" height="34" rx="8" fill="{c}" stroke="{C}" stroke-width="7" opacity=".95"/>'
        for i in range(3):
            for j in range(int(h/110)):
                pr += f'<rect x="{x+22+i*(w-40)/3}" y="{y+40+j*100}" width="{(w-40)/3-24}" height="60" rx="6" fill="#DFF3FF" stroke="{C}" stroke-width="5"/>'
    fig = ""
    corpo = (f'<rect width="1080" height="1920" fill="url(#ceu)"/>' + _nuvem(90, 160, 1.4) + _nuvem(700, 110, 1.1) + _nuvem(440, 260, 0.8)
             + f'<path d="M0 820 Q 270 700 540 800 Q 800 700 1080 790 L 1080 920 L 0 920 Z" fill="#8FD889" stroke="{C}" stroke-width="7"/>'
             + pr
             + f'<rect x="0" y="900" width="1080" height="1020" fill="#F3E7CF"/>'
             + "".join(f'<line x1="{-400+k*160}" y1="1920" x2="{540+(k-4)*40}" y2="900" stroke="#E3D3B4" stroke-width="5"/>' for k in range(13))
             + "".join(f'<line x1="0" y1="{900+k*k*14}" x2="1080" y2="{900+k*k*14}" stroke="#E3D3B4" stroke-width="5"/>' for k in range(1, 12))
             + f'<line x1="0" y1="900" x2="1080" y2="900" stroke="{C}" stroke-width="8"/>'
             + f'<ellipse cx="540" cy="1420" rx="430" ry="150" fill="none" stroke="#D2BE95" stroke-width="12"/>'
             # plataforma de spawn
             + f'<path d="M370 1430 L 710 1430 L 740 1500 L 340 1500 Z" fill="#E9EEF6" stroke="{C}" stroke-width="8" stroke-linejoin="round"/>'
             + f'<path d="M340 1500 L 740 1500 L 740 1540 L 340 1540 Z" fill="#C5CFDD" stroke="{C}" stroke-width="8"/>'
             + f'<ellipse cx="540" cy="1465" rx="110" ry="24" fill="#3D9BFF" stroke="{C}" stroke-width="6"/><ellipse cx="540" cy="1465" rx="60" ry="12" fill="#BFE3FF"/>')
    return _svg(corpo, defs)

def lava(seed=5):
    """Obby de lava: céu alaranjado, lava, plataformas coloridas flutuando."""
    r = random.Random(seed)
    defs = _grad("cl", "#FFB45A", "#FFE1A8") + _grad("lv", "#FF9A1F", "#FF5A1A")
    plats = ""
    for k in range(7):
        x = r.randint(60, 820); y = 980 + k * 130; w = r.randint(150, 240); c = r.choice(["#6CD45A", "#3D9BFF", "#FF7AB8", "#FFD21F", "#B48CFF"])
        plats += (f'<path d="M{x} {y} l {w} 0 l -20 46 l {-w+40} 0 Z" fill="{c}" stroke="{C}" stroke-width="7" stroke-linejoin="round"/>'
                  f'<rect x="{x+20}" y="{y+46}" width="{w-40}" height="26" fill="#8A6A55" stroke="{C}" stroke-width="6"/>')
    bolhas = "".join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(1000,1900)}" r="{r.randint(10,30)}" fill="#FFD21F" stroke="{C}" stroke-width="5" opacity=".9"/>' for _ in range(14))
    corpo = (f'<rect width="1080" height="1920" fill="url(#cl)"/>' + _nuvem(80, 200, 1.2) + _nuvem(720, 300, 0.9)
             + f'<path d="M0 880 Q 270 840 540 880 Q 800 920 1080 870 L 1080 1920 L 0 1920 Z" fill="url(#lv)" stroke="{C}" stroke-width="8"/>'
             + bolhas + plats)
    return _svg(corpo, defs)

def raios(c1="#FFD21F", c2="#FFB000", n=18):
    """Fundo de raios de sol (objeto em destaque, CTA, vitória)."""
    import math
    cx, cy = 540, 860; fat = ""
    for k in range(n):
        a0 = 2*math.pi*k/n; a1 = a0 + math.pi/n
        fat += f'<path d="M{cx} {cy} L {cx+3000*math.cos(a0)} {cy+3000*math.sin(a0)} L {cx+3000*math.cos(a1)} {cy+3000*math.sin(a1)} Z" fill="{c2}"/>'
    return _svg(f'<rect width="1080" height="1920" fill="{c1}"/>{fat}'
                f'<circle cx="{cx}" cy="{cy}" r="420" fill="{c1}" opacity=".55"/>')

def ceu_aberto():
    defs = _grad("ca", "#5FB8FF", "#CDEBFF")
    return _svg(f'<rect width="1080" height="1920" fill="url(#ca)"/>' + _nuvem(60, 300, 1.6) + _nuvem(640, 180, 1.2) + _nuvem(300, 1300, 2.0) + _nuvem(760, 1500, 1.4))

def tela_cheia(cor="#1E2140"):
    return _svg(f'<rect width="1080" height="1920" fill="{cor}"/>')
