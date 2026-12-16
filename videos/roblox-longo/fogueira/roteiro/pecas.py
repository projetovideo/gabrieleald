# Peças do vídeo-teste "1 NOOB vs EVERY Roblox BOSS": cast novo, chefes e objetos em SVG, fundos de ilha flutuante
# (estilo do canal 2: céu azul saturado, ilhas de blocos, desfoque leve no fundo) e o HUD fixo.
import math, random, os, sys, html as H
sys.path[:0] = [os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "estilos", k, "kit") for k in ("roblox-longo", "roblox-e-se")]
import personagens as PG
import cenarios16 as S16

C = "#2B2340"
def svg(corpo, vb="0 0 200 200"): return f'<svg viewBox="{vb}" style="width:100%;height:100%;overflow:visible">{corpo}</svg>'

# ---------------- elenco novo (bonecos do kit)
PG.ELENCO["speedy"] = dict(pele="#F6D2B0", camisa="#E8403A", calca="#1C1A26", cabelo="#FFD21F", tipo="espetado", extras=["oculos_sol"], estampa="raio")
PG.ELENCO["king"] = dict(pele="#F0C49E", camisa="#FFC81F", calca="#B04A8A", cabelo="#5A3A24", tipo="curto", extras=["bigode", "colar", "capa"], estampa="botoes")
PG.ELENCO["pro1"] = dict(pele="#8C5A3C", camisa="#36C8FF", calca="#2C3E66", cabelo="#1E1410", tipo="espetado", extras=["oculos_sol"], estampa="raio")
PG.ELENCO["pro2"] = dict(pele="#F6D2B0", camisa="#FF5DB1", calca="#5C6BC0", cabelo="#E0A030", tipo="rabo", extras=[], estampa=None)
HERO = "rewind_noob"

# ---------------- rostos dos chefes (olhos e boca por expressão, no viewBox 200)
def _olhos(e, y=78, dx=34):
    l, r = 100 - dx, 100 + dx
    if e in ("feliz", "festa"): return "".join(f'<path d="M{x-16} {y+6} Q {x} {y-14} {x+16} {y+6}" fill="none" stroke="{C}" stroke-width="8" stroke-linecap="round"/>' for x in (l, r))
    if e == "chorando": return "".join(f'<path d="M{x-16} {y} Q {x} {y+12} {x+16} {y}" fill="none" stroke="{C}" stroke-width="8" stroke-linecap="round"/><path d="M{x} {y+8} L {x} {y+60}" stroke="#6EC8FF" stroke-width="12" stroke-linecap="round"/>' for x in (l, r))
    if e == "tonto": return "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="#fff" stroke="{C}" stroke-width="5"/><path d="M{x} {y} m -8 0 a 8 8 0 1 1 8 8 a 4 4 0 1 1 -4 -4" fill="none" stroke="{C}" stroke-width="4"/>' for x in (l, r))
    big = e == "espanto"
    o = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{20 if big else 17}" ry="{24 if big else 19}" fill="#fff" stroke="{C}" stroke-width="5"/>'
                f'<circle cx="{x+3}" cy="{y+3}" r="{6 if big else 9}" fill="{C}"/><circle cx="{x+6}" cy="{y-3}" r="3" fill="#fff"/>' for x in (l, r))
    if e == "raiva": o += f'<path d="M{l-22} {y-30} L {l+16} {y-16} M{r+22} {y-30} L {r-16} {y-16}" stroke="{C}" stroke-width="9" stroke-linecap="round"/>'
    return o
def _boca(e, y=128):
    if e in ("feliz", "festa"): return f'<path d="M72 {y-6} Q 100 {y+34} 128 {y-6} Z" fill="#7A1E2B" stroke="{C}" stroke-width="6" stroke-linejoin="round"/><ellipse cx="100" cy="{y+12}" rx="12" ry="6" fill="#FF8FA0"/>'
    if e == "espanto": return f'<ellipse cx="100" cy="{y+6}" rx="14" ry="18" fill="#7A1E2B" stroke="{C}" stroke-width="6"/><ellipse cx="100" cy="{y+14}" rx="8" ry="5" fill="#FF8FA0"/>'
    if e == "raiva": return f'<rect x="72" y="{y-6}" width="56" height="20" rx="4" fill="#fff" stroke="{C}" stroke-width="6"/><path d="M86 {y-6} V {y+14} M100 {y-6} V {y+14} M114 {y-6} V {y+14}" stroke="{C}" stroke-width="4"/>'
    if e == "chorando": return f'<path d="M74 {y+14} Q 100 {y-14} 126 {y+14}" fill="none" stroke="{C}" stroke-width="7" stroke-linecap="round"/>'
    return f'<path d="M78 {y} Q 100 {y+16} 122 {y}" fill="none" stroke="{C}" stroke-width="7" stroke-linecap="round"/>'
def _brilho(x, y, w, h): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)/2}" fill="#fff" opacity=".45"/>'
def _bochecha(): return '<circle cx="54" cy="112" r="11" fill="#FF7AA0" opacity=".45"/><circle cx="146" cy="112" r="11" fill="#FF7AA0" opacity=".45"/>'

def SLIME(e="raiva", chapeu=False):
    m = (f'<path d="M30 180 Q 10 180 16 140 Q 24 60 100 40 Q 176 60 184 140 Q 190 180 170 180 Z" fill="#5BE36B" stroke="{C}" stroke-width="8"/>'
         f'<path d="M40 150 Q 44 90 90 66" fill="none" stroke="#B6FFB8" stroke-width="12" stroke-linecap="round" opacity=".8"/>' + _bochecha() + _olhos(e, 96) + _boca(e, 140))
    if chapeu: m += f'<g transform="translate(70 -6) rotate(-8)"><rect x="0" y="0" width="56" height="52" rx="8" fill="#F4F2FA" stroke="{C}" stroke-width="6"/><rect x="0" y="6" width="56" height="10" fill="#E8403A"/><rect x="0" y="20" width="56" height="7" fill="#36C8FF"/><rect x="30" y="38" width="44" height="22" rx="8" fill="#F4F2FA" stroke="{C}" stroke-width="6"/></g>'
    return svg(m, "0 -20 200 210")
def MINI_SLIMES(n=8, seed=3):
    r = random.Random(seed); o = ""
    for k in range(n):
        x, y, s = r.randint(0, 300), r.randint(0, 70), r.uniform(0.55, 0.8)
        o += f'<g transform="translate({x} {y}) scale({s})">{SLIME(r.choice(["raiva", "espanto", "feliz"]))[SLIME().find(">")+1:-6]}</g>'
    return svg(o, "0 0 440 200")
def GOLEM(e="raiva"):
    m = (f'<rect x="10" y="110" width="40" height="70" rx="8" fill="#C9361A" stroke="{C}" stroke-width="7"/><rect x="150" y="110" width="40" height="70" rx="8" fill="#C9361A" stroke="{C}" stroke-width="7"/>'
         f'<rect x="40" y="20" width="120" height="170" rx="14" fill="#FF5A1F" stroke="{C}" stroke-width="8"/>'
         f'<path d="M60 150 L 80 130 L 74 110 M140 160 L 124 140 L 132 120 M100 186 L 104 168" stroke="#FFD21F" stroke-width="6" fill="none"/>'
         + _brilho(52, 30, 14, 60) + _olhos(e, 70, 28) + _boca(e, 112))
    return svg(m, "0 0 200 200")
def LAG(e="raiva"):
    blocos = "".join(f'<rect x="{x}" y="{y}" width="18" height="18" fill="#7A3CFF" stroke="{C}" stroke-width="3" opacity=".9"/>' for x, y in ((12, 60), (180, 90), (170, 40), (6, 130), (186, 150)))
    m = (blocos + f'<path d="M30 190 L 30 70 Q 30 30 100 30 Q 170 30 170 70 L 170 190 L 150 172 L 130 190 L 110 172 L 90 190 L 70 172 L 50 190 Z" fill="#5E3AB0" stroke="{C}" stroke-width="8"/>'
         f'<circle cx="100" cy="8" r="20" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="20 10"/>' + _olhos(e, 86, 30) + _boca(e, 130))
    return svg(m, "0 -20 200 220")
def GHOST(e="raiva"):
    m = (f'<path d="M30 190 Q 30 30 100 30 Q 170 30 170 190 Q 150 170 135 190 Q 118 170 100 190 Q 82 170 65 190 Q 48 170 30 190 Z" fill="#F4F2FA" stroke="{C}" stroke-width="8"/>'
         + _brilho(46, 60, 14, 50) + _olhos(e, 90, 30) + _boca(e, 132)
         + f'<g transform="translate(130 -20)"><rect x="0" y="0" width="110" height="56" rx="16" fill="#fff" stroke="{C}" stroke-width="6"/><path d="M20 54 L 10 76 L 40 54" fill="#fff" stroke="{C}" stroke-width="6"/><text x="55" y="40" text-anchor="middle" font-family="Luckiest Guy" font-size="34" fill="{C}">####</text></g>')
    return svg(m, "0 -30 250 230")
def BANH(e="raiva"):
    m = (f'<rect x="60" y="150" width="80" height="50" rx="6" fill="#6B7A8A" stroke="{C}" stroke-width="7"/>'
         f'<rect x="30" y="30" width="140" height="120" rx="14" fill="#B9C4D0" stroke="{C}" stroke-width="8"/>'
         f'<rect x="44" y="56" width="112" height="56" rx="12" fill="#2B2340"/>'
         + (f'<rect x="58" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/><rect x="108" y="72" width="34" height="18" rx="6" fill="#FF3B3B"/>' if e == "raiva" else
            f'<circle cx="76" cy="84" r="16" fill="#7FF3FF"/><circle cx="124" cy="84" r="16" fill="#7FF3FF"/>' if e == "espanto" else
            f'<path d="M62 92 Q 76 70 90 92 M110 92 Q 124 70 138 92" fill="none" stroke="#7FF3FF" stroke-width="7"/>')
         + f'<rect x="80" y="122" width="40" height="12" rx="4" fill="#{"FF3B3B" if e == "raiva" else "7FF3FF"}"/>'
         f'<rect x="92" y="6" width="16" height="26" fill="#6B7A8A" stroke="{C}" stroke-width="5"/><circle cx="100" cy="6" r="10" fill="#FF3B3B" stroke="{C}" stroke-width="5"/>' + _brilho(40, 38, 60, 10))
    return svg(m, "0 -10 200 210")
def MARTELO(): return svg(f'<rect x="88" y="70" width="24" height="130" rx="6" fill="#8A5A33" stroke="{C}" stroke-width="7"/><rect x="20" y="10" width="160" height="80" rx="12" fill="#FFD21F" stroke="{C}" stroke-width="8"/><text x="100" y="66" text-anchor="middle" font-family="Luckiest Guy" font-size="44" fill="{C}">BAN</text>' + _brilho(30, 18, 70, 10))
def STEVE(e="feliz", rot=0):
    m = (f'<g transform="rotate({rot} 100 110)"><path d="M70 20 L 130 20 L 130 140 Q 130 150 140 150 L 180 150 Q 196 150 196 172 Q 196 194 176 194 L 84 194 Q 70 194 70 176 Z" fill="#F4F2FA" stroke="{C}" stroke-width="8" stroke-linejoin="round"/>'
         f'<rect x="70" y="20" width="60" height="22" fill="#E8403A" stroke="{C}" stroke-width="6"/><rect x="70" y="48" width="60" height="10" fill="#36C8FF"/>'
         f'<path d="M80 30 L 80 120" stroke="#fff" stroke-width="8" opacity=".7"/>'
         f'<g transform="translate(100 96) scale(.5) translate(-100 -100)">{_olhos(e, 80, 30)}{_boca(e, 126)}</g></g>')
    return svg(m, "0 0 210 210")
def OVO(): return svg(f'<path d="M100 10 Q 170 70 170 130 Q 170 194 100 194 Q 30 194 30 130 Q 30 70 100 10 Z" fill="#FFF1C2" stroke="{C}" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((80, 90, 14, "#FF7AB8"), (126, 120, 18, "#36C8FF"), (88, 150, 12, "#7CD957"), (120, 70, 9, "#FFD21F"))) + _brilho(52, 70, 12, 50))
def PEDRA(e="normal"): return svg(f'<path d="M20 170 Q 10 110 50 80 Q 80 40 130 56 Q 186 76 186 140 Q 186 186 130 186 L 50 186 Q 22 186 20 170 Z" fill="#9C9AAE" stroke="{C}" stroke-width="8"/>' + f'<g transform="translate(104 126) scale(.6) translate(-100 -100)">{_olhos(e, 80)}{_boca(e, 126)}</g>')
def TIJOLO(): return svg(f'<rect x="10" y="60" width="180" height="90" rx="8" fill="#FF3B3B" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="{x}" y="40" width="34" height="24" rx="6" fill="#FF6B6B" stroke="{C}" stroke-width="6"/>' for x in (26, 82, 138)) + _brilho(20, 70, 120, 10), "0 30 200 130")
def ESPADA(cor="#7FF3FF"): return svg(f'<path d="M100 0 L 124 30 L 124 140 L 76 140 L 76 30 Z" fill="{cor}" stroke="{C}" stroke-width="8"/><rect x="50" y="140" width="100" height="18" rx="6" fill="#FFD21F" stroke="{C}" stroke-width="6"/><rect x="88" y="156" width="24" height="40" rx="6" fill="#8A5A33" stroke="{C}" stroke-width="6"/>' + _brilho(84, 30, 8, 100))
def ASAS(): return svg("".join(f'<path d="M100 100 Q {100+s*60} 10 {100+s*96} 30 Q {100+s*80} 60 {100+s*96} 80 Q {100+s*70} 100 {100+s*90} 130 Q {100+s*50} 140 100 110 Z" fill="#FFD21F" stroke="{C}" stroke-width="7"/>' for s in (-1, 1)))
def FOGO(): return svg(f'<path d="M100 10 Q 160 70 150 130 Q 140 190 100 190 Q 50 190 46 136 Q 44 90 80 60 Q 76 100 96 110 Q 90 60 100 10 Z" fill="#FF8A1F" stroke="{C}" stroke-width="8"/><path d="M100 90 Q 130 130 120 160 Q 100 180 84 160 Q 76 130 100 90 Z" fill="#FFD21F"/>')
def BOTAS(): return svg("".join(f'<g transform="translate({dx} 0)"><rect x="20" y="40" width="50" height="100" rx="8" fill="#FF5DB1" stroke="{C}" stroke-width="7"/><path d="M20 130 L 96 130 Q 104 160 90 170 L 20 170 Z" fill="#FF5DB1" stroke="{C}" stroke-width="7"/><path d="M14 176 q 10 -10 20 0 q 10 10 20 0 q 10 -10 20 0 q 10 10 20 0" fill="none" stroke="#36C8FF" stroke-width="7"/></g>' for dx in (0, 90)))
def MOLA(cor="#E8403A"): return svg("".join(f'<ellipse cx="100" cy="{40+k*26}" rx="56" ry="16" fill="none" stroke="{C}" stroke-width="14"/><ellipse cx="100" cy="{40+k*26}" rx="56" ry="16" fill="none" stroke="{cor}" stroke-width="8"/>' for k in range(6)))
def ROBUX(n=""): return svg(f'<polygon points="100,8 180,54 180,146 100,192 20,146 20,54" fill="#3BE07A" stroke="#0F6A33" stroke-width="10"/><polygon points="100,34 156,66 156,134 100,166 44,134 44,66" fill="none" stroke="#B8FFD0" stroke-width="7"/><text x="100" y="124" text-anchor="middle" font-family="Luckiest Guy" font-size="56" fill="#0F6A33">R$</text>')
def BOTAO(txt="DON'T", cor="#FF2A2A"): return svg(f'<rect x="10" y="120" width="180" height="60" rx="12" fill="#3A4256" stroke="{C}" stroke-width="8"/><ellipse cx="100" cy="118" rx="70" ry="26" fill="#9E1010" stroke="{C}" stroke-width="7"/><ellipse cx="100" cy="100" rx="70" ry="30" fill="{cor}" stroke="{C}" stroke-width="7"/><ellipse cx="76" cy="92" rx="22" ry="8" fill="#fff" opacity=".5"/><text x="100" y="166" text-anchor="middle" font-family="Luckiest Guy" font-size="30" fill="#fff">{H.escape(txt)}</text>', "0 60 200 130")
def REW(rachado=False): return svg(f'<circle cx="100" cy="100" r="86" fill="#19C2C2" stroke="{C}" stroke-width="10"/><circle cx="100" cy="100" r="64" fill="#7FF3FF" stroke="{C}" stroke-width="6"/><path d="M98 70 V 130 L 54 100 Z M146 70 V 130 L 102 100 Z" fill="{C}" stroke="{C}" stroke-width="6" stroke-linejoin="round"/>' + (f'<path d="M60 26 L 92 84 L 70 110 L 112 176 M92 84 L 140 70" fill="none" stroke="{C}" stroke-width="9" stroke-linejoin="round"/>' if rachado else ""))
def ROTEADOR(): return svg(f'<rect x="20" y="100" width="160" height="70" rx="12" fill="#3A4256" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="{x}" y="30" width="12" height="76" rx="6" fill="#6B7A8A" stroke="{C}" stroke-width="5"/>' for x in (50, 138)) + "".join(f'<circle cx="{x}" cy="136" r="8" fill="{c}"/>' for x, c in ((60, "#3BE07A"), (90, "#3BE07A"), (120, "#FFD21F"))) + f'<path d="M170 150 Q 200 160 196 196" fill="none" stroke="{C}" stroke-width="9"/>')
def CASTELO(): return svg(f'<rect x="40" y="90" width="320" height="170" fill="#FFC81F" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="{x}" y="40" width="70" height="220" fill="#FFD95A" stroke="{C}" stroke-width="8"/><path d="M{x-6} 40 L {x+35} -10 L {x+76} 40 Z" fill="#E8403A" stroke="{C}" stroke-width="7"/>' for x in (20, 310)) + f'<path d="M160 260 L 160 180 Q 200 140 240 180 L 240 260 Z" fill="#8A5A33" stroke="{C}" stroke-width="7"/>' + "".join(f'<rect x="{x}" y="120" width="40" height="44" rx="6" fill="#9FDBFF" stroke="{C}" stroke-width="5"/>' for x in (120, 260)), "0 -20 400 290")
def PILHA_ROBUX(n=14, seed=2):
    """Pirâmide de moedas: fileiras de baixo para cima, cada uma com uma moeda a menos."""
    r = random.Random(seed); o = ""; base = max(2, int((2 * n) ** 0.5)); k = 0
    for fila in range(base):
        q = base - fila
        for j in range(q):
            if k >= n: break
            x = 200 + (j - (q - 1) / 2) * 52 + r.randint(-6, 6); y = 330 - fila * 44
            o += f'<g transform="translate({x-30} {y}) scale(.3)">{ROBUX()[ROBUX().find(">")+1:-6]}</g>'; k += 1
    return svg(o, "0 0 400 400")
def DROPPER(): return svg(f'<rect x="40" y="10" width="120" height="70" rx="10" fill="#8E9DAD" stroke="{C}" stroke-width="7"/><rect x="80" y="78" width="40" height="30" fill="#6B7A8A" stroke="{C}" stroke-width="6"/><rect x="10" y="170" width="180" height="24" rx="6" fill="#3A4256" stroke="{C}" stroke-width="6"/>' + "".join(f'<g transform="translate({x} {y}) scale(.14)">{ROBUX()[ROBUX().find(">")+1:-6]}</g>' for x, y in ((86, 118), (40, 150), (120, 150))))
def ETIQUETA(txt="R$ 0"): return svg(f'<path d="M20 40 L 150 40 L 190 100 L 150 160 L 20 160 Z" fill="#FFF1C2" stroke="{C}" stroke-width="8"/><circle cx="150" cy="100" r="10" fill="#fff" stroke="{C}" stroke-width="5"/><text x="76" y="118" text-anchor="middle" font-family="Luckiest Guy" font-size="46" fill="{C}">{H.escape(txt)}</text>', "0 20 200 160")
def CARTAO(titulo, cor, rar, linhas, icone, fundo="#24306A"):
    """Carta de item/chefe no estilo carta de raridade: nome, ícone grande, barras de atributo."""
    lb = "".join(f'<div style="display:flex;justify-content:space-between;font:700 34px/1.25 Fredoka;color:#fff;-webkit-text-stroke:5px {C};paint-order:stroke fill"><span>{H.escape(a)}</span><span style="color:{c}">{H.escape(str(v))}</span></div>' for a, v, c in linhas)
    return (f'<div style="width:100%;height:100%;background:linear-gradient({fundo},#151C46);border:8px solid {cor};border-radius:30px;box-shadow:0 10px 0 rgba(0,0,0,.35),0 0 40px {cor};padding:22px 30px;box-sizing:border-box">'
            f'<div style="font:400 54px/1 Luckiest Guy;color:#fff;text-align:center;-webkit-text-stroke:8px {C};paint-order:stroke fill">{H.escape(titulo)}</div>'
            f'<div style="margin:6px auto;width:max-content;background:{cor};border:5px solid {C};border-radius:20px;padding:4px 22px;font:700 30px/1 Fredoka;color:#fff;-webkit-text-stroke:4px {C};paint-order:stroke fill">{H.escape(rar)}</div>'
            f'<div style="height:320px;margin:10px 50px">{icone}</div>{lb}</div>')
def PLACA(txt, cor="#FFD21F", tam=64): return (f'<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;background:{cor};border:8px solid {C};border-radius:22px;box-shadow:0 10px 0 rgba(0,0,0,.35);'
                                              f'font:400 {tam}px/1.05 Luckiest Guy;color:#fff;-webkit-text-stroke:9px {C};paint-order:stroke fill;text-align:center;padding:0 20px">{H.escape(txt)}</div>')
def SELO(txt, cor="#E8403A"): return (f'<div style="width:100%;height:100%;display:flex;align-items:center;justify-content:center;border:12px solid {cor};border-radius:24px;transform:rotate(-12deg);'
                                      f'font:400 110px/1 Luckiest Guy;color:{cor};background:rgba(255,255,255,.85);-webkit-text-stroke:3px {C};paint-order:stroke fill">{H.escape(txt)}</div>')

# ---------------- fundos de jogo (ilhas flutuantes de blocos, céu azul forte)
def _ilha(x, y, w, topo, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L {w} 0 L {w*0.8} 60 L {w*0.6} 120 L {w*0.42} 70 L {w*0.2} 54 Z" fill="#8A5A33" stroke="{C}" stroke-width="6"/>'
            f'<rect x="-10" y="-34" width="{w+20}" height="40" rx="10" fill="{topo}" stroke="{C}" stroke-width="6"/>'
            + "".join(f'<rect x="{k}" y="-46" width="26" height="14" rx="5" fill="{topo}" stroke="{C}" stroke-width="4"/>' for k in range(10, int(w) - 20, 46)) + '</g>')
def ilha_ceu(topo="#62C24A", ceu=("#2F8BFF", "#9FDBFF"), seed=1, chao=True, desfoque=2.5, extra=""):
    r = random.Random(seed)
    ilhas = "".join(_ilha(r.randint(-80, 1800), r.randint(160, 520), r.randint(160, 320), r.choice(("#62C24A", "#FFD21F", "#FF7AB8", "#36C8FF", "#B58CE8")), r.uniform(0.45, 0.9)) for _ in range(7))
    nuv = "".join(S16._nuvem(r.randint(-100, 1800), r.randint(20, 300), r.uniform(0.8, 1.6)) for _ in range(6))
    piso = ""
    if chao:
        piso = (f'<path d="M-40 760 L 1960 760 L 1960 1100 L -40 1100 Z" fill="{topo}" stroke="{C}" stroke-width="6"/>'
                + "".join(f'<ellipse cx="{x + (y-800)*0.0}" cy="{y}" rx="{22 + (y-780)*0.08}" ry="{8 + (y-780)*0.03}" fill="#fff" opacity=".22"/>' for y in range(790, 1080, 60) for x in range(30 + (y // 60 % 2) * 50, 1920, 100)))
    corpo = (f'<defs><linearGradient id="ceu{seed}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ceu[0]}"/><stop offset="1" stop-color="{ceu[1]}"/></linearGradient></defs>'
             f'<rect width="1920" height="1080" fill="url(#ceu{seed})"/>'
             f'<circle cx="1560" cy="170" r="90" fill="#FFF6C8" opacity=".9"/><circle cx="1560" cy="170" r="160" fill="#FFF6C8" opacity=".25"/>'
             f'<g style="filter:blur({desfoque}px)">{nuv}{ilhas}</g>{extra}{piso}')
    return S16._svg(corpo)
def torre_noite(seed=7): return ilha_ceu("#2B2340", ("#2A1660", "#B06AE8"), seed, extra="".join(f'<circle cx="{random.Random(seed+k).randint(0,1920)}" cy="{random.Random(seed*3+k).randint(0,500)}" r="4" fill="#fff"/>' for k in range(40)))
def sala_lava(fria=False):
    chao = "#8A8290" if fria else "#FF6A1A"
    bolhas = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{"#9C94A2" if fria else "#FFB02E"}" stroke="{C}" stroke-width="4"/>' for x, y, r in ((120, 900, 30), (420, 980, 22), (760, 880, 34), (1100, 960, 26), (1500, 900, 30), (1800, 1000, 24), (300, 1040, 18), (1320, 1050, 20)))
    corpo = (f'<rect width="1920" height="1080" fill="#FFD6A8"/>' + S16._janela(200, 160, 300, 240) + S16._quadro(1300, 170, 260, 200)
             + f'<rect x="0" y="560" width="1920" height="40" fill="#E9B98A" stroke="{C}" stroke-width="6"/>'
             + f'<path d="M0 820 Q 480 780 960 820 T 1920 810 L 1920 1080 L 0 1080 Z" fill="{chao}" stroke="{C}" stroke-width="6"/>{bolhas}'
             + S16._r(80, 640, 420, 150, "#36C8FF", 30) + S16._r(60, 600, 120, 190, "#2BA8E0", 24) + S16._r(400, 600, 120, 190, "#2BA8E0", 24)
             + S16._r(820, 420, 26, 380, "#FFD21F", 10) + f'<path d="M760 420 L 900 420 L 870 340 L 790 340 Z" fill="#FFF1C2" stroke="{C}" stroke-width="6"/>'
             + S16._estante(1500, 380, 300, 420) + S16._r(1100, 660, 300, 30, "#C98A4B", 8) + S16._r(1120, 690, 24, 110, "#A0703F", 4) + S16._r(1356, 690, 24, 110, "#A0703F", 4))
    return S16._svg(corpo)
def loja_ouro(): return ilha_ceu("#FFD21F", ("#FFB000", "#FFF1C2"), 5, extra=f'<g transform="translate(560 140) scale(2)">{CASTELO()[CASTELO().find(">")+1:-6]}</g>')
def carregando(): return S16._svg(f'<rect width="1920" height="1080" fill="#151632"/>' + "".join(f'<rect x="{x}" y="{y}" width="60" height="60" fill="#2A2C5A" opacity=".6"/>' for x in range(0, 1920, 120) for y in range(0, 1080, 120) if (x + y) // 120 % 3 == 0), luz=False)
def chat_fundo(): return ilha_ceu("#B58CE8", ("#5E2AD6", "#C9A8FF"), 11)

# ---------------- HUD fixo (o vídeo todo é um jogo): cartão do chefe, 8 bolinhas de chefes, barra de itens
ITENS = [("sock", "Old Sock", STEVE), ("boots", "Bouncy Boots", BOTAS), ("speed", "Speed Coil", lambda: MOLA("#E8403A")),
         ("grav", "Gravity Coil", lambda: MOLA("#7A3CFF")), ("robux", "1 Robux", ROBUX), ("rew", "Rewind", REW)]
def hud_html(fim, chefes, vitorias, ganhos, banidos, desbanir, rewind_quebra, some):
    """chefes: [(t, 'NOME', 'LV n')]; vitorias: [t] (8); ganhos: {id: t}; banidos: {id: t}; desbanir: t; some: [(a,b)] em que o HUD sai (3D, closes extremos)."""
    js = []
    def _card(k, nome, lv, av):
        return (f'<div id="hud-c{k}" style="position:absolute;left:28px;top:24px;opacity:0;display:flex;align-items:center;gap:14px;background:linear-gradient(#24306A,#151C46);'
                f'border:5px solid #fff;border-radius:22px;padding:8px 22px 8px 10px;box-shadow:0 6px 0 rgba(0,0,0,.35)">'
                f'<div style="width:66px;height:66px;border-radius:14px;background:#FFD21F;border:4px solid {C};overflow:hidden">{av}</div>'
                f'<div><div style="font:400 34px/1 Luckiest Guy;color:#fff;-webkit-text-stroke:6px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(nome)}</div>'
                f'<div style="font:700 24px/1.2 Fredoka;color:#FFD21F;-webkit-text-stroke:4px {C};paint-order:stroke fill;white-space:nowrap">{H.escape(lv)}</div></div></div>')
    card = "".join(_card(k, n, lv, av) for k, (_, n, lv, av) in enumerate(chefes))
    bol = "".join(f'<div id="hud-b{k}" style="width:46px;height:46px;border-radius:50%;background:#3A4278;border:4px solid #fff;display:flex;align-items:center;justify-content:center;font:400 28px/1 Luckiest Guy;color:#fff">?</div>' for k in range(8))
    cont = (f'<div style="position:absolute;left:50%;top:22px;transform:translateX(-50%);background:linear-gradient(#24306A,#151C46);border:5px solid #fff;border-radius:40px;padding:8px 18px;box-shadow:0 6px 0 rgba(0,0,0,.35)">'
            f'<div style="position:absolute;left:50%;top:-20px;transform:translateX(-50%);background:#FFD21F;border:4px solid {C};border-radius:12px;padding:2px 14px;font:400 24px/1 Luckiest Guy;color:{C};white-space:nowrap">BOSSES</div>'
            f'<div style="display:flex;gap:10px">{bol}</div></div>')
    slots = "".join(f'<div id="hud-s{k}" style="position:relative;width:96px;height:96px;border-radius:18px;background:rgba(21,28,70,.85);border:5px solid #fff;box-shadow:0 5px 0 rgba(0,0,0,.35)">'
                    f'<div id="hud-i{k}" style="position:absolute;inset:10px;opacity:0">{f()}</div>' + (f'<div id="hud-q" style="position:absolute;inset:10px;opacity:0">{REW(True)}</div>' if i == "rew" else "") +
                    f'<div style="position:absolute;left:6px;top:2px;font:700 20px/1 Fredoka;color:#fff;-webkit-text-stroke:3px {C};paint-order:stroke fill">{k+1}</div>'
                    f'<div id="hud-x{k}" style="position:absolute;inset:-6px;opacity:0;display:flex;align-items:center;justify-content:center;font:400 22px/1 Luckiest Guy;color:#fff;background:rgba(232,64,58,.75);border-radius:18px;-webkit-text-stroke:4px {C};paint-order:stroke fill;transform:rotate(-10deg)">BANNED</div></div>'
                    for k, (i, _, f) in enumerate(ITENS))
    barra = f'<div id="hud-barra" style="position:absolute;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:12px">{slots}</div>'
    for k, (tc, _, _, _) in enumerate(chefes):
        if k: js.append(f'tl.set("#hud-c{k-1}",{{opacity:0}},{tc});')
        js.append(f'tl.set("#hud-c{k}",{{opacity:1}},{tc});tl.fromTo("#hud-c{k}",{{scale:1.25}},{{scale:1,duration:0.25,ease:"back.out(3)",transformOrigin:"0% 0%"}},{tc});')
    for k, t in enumerate(vitorias):
        js.append(f'tl.set("#hud-b{k}",{{backgroundColor:"#3BE07A",textContent:"✓"}},{t});tl.fromTo("#hud-b{k}",{{scale:1.8}},{{scale:1,duration:0.3,ease:"back.out(3)"}},{t});')
    ids = [i for i, _, _ in ITENS]
    for i, t in ganhos.items():
        k = ids.index(i); js.append(f'tl.set("#hud-i{k}",{{opacity:1}},{t});tl.fromTo("#hud-s{k}",{{scale:1.6,borderColor:"#FFD21F"}},{{scale:1,borderColor:"#fff",duration:0.35,ease:"back.out(3)"}},{t});')
    for i, t in banidos.items():
        k = ids.index(i); js.append(f'tl.set("#hud-x{k}",{{opacity:1}},{t});tl.fromTo("#hud-x{k}",{{scale:2}},{{scale:1,duration:0.2,ease:"power2.out"}},{t});')
        js.append(f'tl.set("#hud-x{k}",{{opacity:0}},{desbanir});')
    k = ids.index("rew"); js.append(f'tl.set("#hud-i{k}",{{opacity:1}},0);tl.set("#hud-q",{{opacity:1}},{rewind_quebra});tl.fromTo("#hud-s{k}",{{x:-8}},{{x:8,duration:0.05,yoyo:true,repeat:5}},{rewind_quebra});')
    for a, b in some: js.append(f'tl.set("#hud",{{opacity:0}},{a});tl.set("#hud",{{opacity:1}},{b});')
    return (f'<template><style>#hud {{ position:absolute; inset:0; pointer-events:none; }}</style>'
            f'<div id="hud" data-composition-id="hud" data-width="1920" data-height="1080">{card}{cont}{barra}</div>'
            f'<script>(function(){{const tl = gsap.timeline({{ paused: true }});{"".join(js)}tl.set({{}},{{}},{fim});window.__timelines = window.__timelines || {{}};window.__timelines["hud"] = tl;}})();</script></template>')
