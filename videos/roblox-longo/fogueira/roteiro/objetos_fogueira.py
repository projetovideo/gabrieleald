# Objetos do vídeo da fogueira (SVG): fogueira por nº de toras, placa de madeira, Tiny, Kevin, Gary, boneco de neve, árvores...
from objetos_base import *
import math, random
L_ = f'stroke="{C}" stroke-linejoin="round" stroke-linecap="round"'

def CHAMA(s=1.0, azul=False):
    a, b, c = ("#3D7BE0", "#7FC8FF", "#E8F7FF") if azul else ("#FF6A1A", "#FFB02E", "#FFF1A0")
    return (f'<g transform="scale({s})"><path d="M0 -190 C 22 -140 78 -120 74 -50 C 72 0 40 22 0 22 C -40 22 -72 0 -74 -50 C -76 -92 -44 -104 -38 -146 C -24 -130 -12 -140 0 -190 Z" fill="{a}" {L_} stroke-width="{9/max(s,.35):.1f}"/>'
            f'<path d="M4 -120 C 14 -88 48 -74 46 -34 C 44 0 22 12 0 12 C -24 12 -44 -4 -44 -36 C -44 -62 -22 -70 -18 -92 C -8 -84 0 -94 4 -120 Z" fill="{b}"/><path d="M2 -62 C 8 -44 26 -34 24 -14 C 22 4 10 8 0 8 C -12 8 -24 2 -24 -14 C -24 -30 -8 -38 2 -62 Z" fill="{c}"/></g>')
def tora(x, y, ang, acesa=True):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-86" y="-17" width="172" height="34" rx="15" fill="#8A5A33" {L_} stroke-width="8"/><path d="M-50 -4 h 60 M-20 8 h 70" stroke="#5E3A20" stroke-width="5" stroke-linecap="round"/>'
            f'<ellipse cx="80" cy="0" rx="11" ry="17" fill="#E8BC82" {L_} stroke-width="6"/>' + (f'<rect x="-84" y="-13" width="34" height="26" rx="12" fill="#FF8A1F"/>' if acesa else "") + '</g>')
TORAS = ((0, 10, 0), (-34, -14, 22), (34, -14, -22), (-46, 12, 12), (46, 12, -12))
def FOGUEIRA(n=5, brilho=True):
    """n toras: a chama encolhe junto. 0 = apagada, só fumaça."""
    pedras = "".join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="22" fill="{"#9C9AAE" if k%2 else "#B9B7CC"}" {L_} stroke-width="7"/>' for k, (x, y) in enumerate(((-128, 40), (-84, 58), (-30, 66), (30, 66), (84, 58), (128, 40))))
    s = (0, .5, .72, .9, 1.1, 1.35)[n]
    o = f'<ellipse cx="0" cy="36" rx="118" ry="26" fill="#3A2F40"/>'
    if n and brilho:   # id novo a cada chamada: um degradê dentro de cena escondida não serve às outras
        FOGUEIRA.k = getattr(FOGUEIRA, "k", 0) + 1; g = f"lz{FOGUEIRA.k}"
        o = (f'<radialGradient id="{g}"><stop offset="0" stop-color="#FFD21F" stop-opacity=".5"/><stop offset=".45" stop-color="#FFB02E" stop-opacity=".24"/><stop offset="1" stop-color="#FFB02E" stop-opacity="0"/></radialGradient>'
             f'<circle cx="0" cy="-56" r="{170 + n * 50}" fill="url(#{g})"/>') + o
    o += "".join(tora(*TORAS[k], n > 0) for k in range(max(n, 1)))
    o += CHAMA(s) if n else '<path d="M-10 -20 q -40 -40 0 -80 q 40 -40 0 -84 M28 -10 q 34 -34 6 -64 q -24 -30 8 -56" fill="none" stroke="#C9C9D9" stroke-width="15" stroke-linecap="round" opacity=".8"/>'
    return svg(o + pedras, "-170 -270 340 370")
def TORA(acesa=True): return svg(f'<g transform="translate(100 120) scale(1.02) rotate(-14)">{tora(0, 0, 0, acesa)}</g>' + (f'<g transform="translate(30 130)">{CHAMA(.42)}</g>' if acesa else ""))
def PLACA_T(regra2=False, zoom=False):
    """A placa velha. A letra é torta (quem escreveu tem 6 anos) e a assinatura é um T com uma pata."""
    pata = '<g transform="translate(396 330)" fill="#7A3CFF"><ellipse cx="0" cy="14" rx="26" ry="20"/><circle cx="-26" cy="-14" r="10"/><circle cx="0" cy="-22" r="11"/><circle cx="26" cy="-14" r="10"/></g>'
    m = (f'<rect x="226" y="380" width="48" height="220" fill="#6E4426" {L_} stroke-width="10"/><path d="M14 34 L 482 14 L 490 386 L 22 400 Z" fill="#C98A4B" {L_} stroke-width="13"/>'
         f'<path d="M30 130 L 480 118 M30 262 L 484 250" stroke="#9A6330" stroke-width="7"/><circle cx="40" cy="58" r="9" fill="#6B7A8A"/><circle cx="462" cy="40" r="9" fill="#6B7A8A"/>')
    if regra2: m += f'<g transform="rotate(-2 250 200)">{T_(250, 108, "RULE #2", 72, "#FFD21F", 14)}{T_(250, 206, "NEVER LET OOPS", 56, "#fff", 12)}{T_(250, 300, "CARRY WATER", 66, "#7FD8FF", 14)}</g>'
    else: m += f'<g transform="rotate(-2 250 200)">{T_(250, 102, "RULE #1", 62, "#FFD21F", 14)}{T_(250, 186, "NEVER LET THE", 60, "#fff", 12)}{T_(250, 276, "FIRE GO OUT", 74, "#FF8A4A", 14)}{T_(316, 362, "– T.", 72, "#fff", 12)}</g>{pata}'
    return svg(m, "0 0 500 600")

# ---------------- Tiny: o monstro. "sombra" = só a silhueta com olhos (o que todo mundo vê até a virada)
def TINY(e="feliz", urso=True):
    som = e == "sombra"; P1, P2, P3 = ("#120C28",) * 3 if som else ("#6A4FD8", "#8E78F0", "#B9A8FF")
    ch = "#120C28" if som else "#FFE3B0"; bl = "#120C28" if som else "#fff"
    tufos = "M60 190 Q 60 70 200 70 Q 340 70 340 190 L 366 214 L 344 236 L 372 266 L 348 290 L 374 326 L 348 346 L 352 452 Q 200 480 48 452 L 52 346 L 26 326 L 52 290 L 28 266 L 56 236 L 34 214 Z"
    o = (f'<path d="M96 100 Q 30 70 46 4 Q 70 44 128 62 Z M304 100 Q 370 70 354 4 Q 330 44 272 62 Z" fill="{ch}" {L_} stroke-width="10"/>'
         f'<rect x="84" y="430" width="96" height="62" rx="26" fill="{P1}" {L_} stroke-width="10"/><rect x="220" y="430" width="96" height="62" rx="26" fill="{P1}" {L_} stroke-width="10"/>'
         f'<path d="{tufos}" fill="{P1}" {L_} stroke-width="12"/>')
    if not som: o += f'<ellipse cx="200" cy="372" rx="96" ry="84" fill="{P3}"/><path d="M150 340 q 12 12 24 0 M226 340 q 12 12 24 0 M188 384 q 12 12 24 0 M140 400 q 12 12 24 0 M236 400 q 12 12 24 0" fill="none" stroke="{P2}" stroke-width="8" stroke-linecap="round"/>'
    if som:
        o += "".join(f'<ellipse cx="{x}" cy="178" rx="40" ry="42" fill="#FFF36B"/><ellipse cx="{x+4}" cy="184" rx="15" ry="18" fill="#120C28"/>' for x in (146, 254))
        return svg(o, "0 0 400 500")
    dy = {"medo": -14, "choro": -10}.get(e, 0)
    if e == "riso": o += "".join(f'<path d="M{x-34} 186 Q {x} 142 {x+34} 186" fill="none" {L_} stroke-width="14"/>' for x in (146, 254))
    else:
        o += "".join(f'<circle cx="{x}" cy="176" r="44" fill="#FFF8D0" {L_} stroke-width="9"/><circle cx="{x}" cy="182" r="{30 if e != "medo" else 17}" fill="{C}"/><circle cx="{x+11}" cy="168" r="11" fill="#fff"/><circle cx="{x-10}" cy="192" r="6" fill="#fff"/>' for x in (146, 254))
        if e in ("medo", "choro"): o += f'<path d="M98 130 L 158 108 M302 130 L 242 108" {L_} stroke-width="13" fill="none"/>'
    if e in ("feliz", "riso"): o += f'<path d="M130 238 Q 200 {330 if e == "riso" else 292} 270 238 Z" fill="#7A1E2B" {L_} stroke-width="9"/><path d="M150 242 l 10 24 l 14 -22 Z M226 242 l 14 24 l 12 -24 Z" fill="#fff"/>' + (f'<ellipse cx="200" cy="282" rx="34" ry="14" fill="#FF8FA0"/>' if e == "riso" else "")
    elif e == "choro": o += f'<path d="M136 276 Q 168 222 200 244 Q 232 222 264 276 Q 200 300 136 276 Z" fill="#7A1E2B" {L_} stroke-width="9"/>' + "".join(f'<path d="M{x} 214 q 26 44 0 62 q -26 -18 0 -62 Z" fill="#6EC8FF" {L_} stroke-width="7"/>' for x in (112, 288))
    else: o += f'<path d="M150 264 q 12 -16 25 0 q 12 16 25 0 q 12 -16 25 0 q 12 16 25 0" fill="none" {L_} stroke-width="11"/><path d="M160 266 l 8 20 l 12 -18 M222 268 l 10 18 l 10 -20" fill="#fff" {L_} stroke-width="6"/>'
    o += f'<circle cx="86" cy="226" r="17" fill="#FF7AA0" opacity=".5"/><circle cx="314" cy="226" r="17" fill="#FF7AA0" opacity=".5"/>'
    if urso: o += f'<g transform="translate(228 318) rotate(12) scale(.72)">{miolo(URSO())}</g><path d="M346 330 Q 372 396 300 416" fill="none" stroke="{C}" stroke-width="62" stroke-linecap="round"/><path d="M346 330 Q 372 396 300 416" fill="none" stroke="{P2}" stroke-width="44" stroke-linecap="round"/>'
    return svg(o, "0 0 400 500")
def OLHOS_M(piscou=False):
    if piscou: return svg('<path d="M14 60 Q 50 86 86 60 M114 60 Q 150 86 186 60" fill="none" stroke="#FFF36B" stroke-width="13" stroke-linecap="round"/>', "0 0 200 120")
    return svg("".join(f'<ellipse cx="{x}" cy="60" rx="40" ry="44" fill="#FFF36B"/><ellipse cx="{x+5}" cy="66" rx="15" ry="19" fill="#120C28"/>' for x in (50, 150)), "0 0 200 120")
def PATA_M():
    """A pata gigante que sai do escuro e para a bola com um dedo."""
    return svg(f'<path d="M-400 60 H 120 Q 190 60 190 110 Q 190 160 120 160 H -400 Z" fill="#120C28"/><path d="M150 78 H 300 Q 326 78 326 100 Q 326 122 300 122 H 150 Z" fill="#120C28"/><path d="M312 84 L 356 100 L 312 116 Z" fill="#FFE3B0" {L_} stroke-width="5"/>'
               '<path d="M140 150 q 40 30 62 4 M120 60 q 40 -34 70 -6" stroke="#120C28" stroke-width="42" fill="none" stroke-linecap="round"/>', "0 0 360 220")
def PEGADA_M(): return svg(f'<g fill="#3A2A4E" {L_} stroke-width="7"><ellipse cx="100" cy="128" rx="62" ry="54"/><ellipse cx="34" cy="60" rx="20" ry="28" transform="rotate(-24 34 60)"/><ellipse cx="82" cy="34" rx="20" ry="29"/><ellipse cx="130" cy="36" rx="20" ry="29"/><ellipse cx="172" cy="66" rx="19" ry="27" transform="rotate(24 172 66)"/></g><path d="M66 -2 l 14 -22 l 8 24 Z M126 -2 l 12 -22 l 10 24 Z M14 34 l -4 -26 l 20 16 Z M180 38 l 14 -22 l 4 28 Z" fill="#3A2A4E"/>')

def BISCOITO(mord=False): return svg(f'<circle cx="100" cy="100" r="84" fill="#E0A35A" {L_} stroke-width="10"/><circle cx="84" cy="84" r="58" fill="#EBB871" opacity=".7"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="#5B3A20" {L_} stroke-width="5"/>' for x, y, q in ((66, 66, 13), (118, 58, 12), (146, 104, 13), (100, 108, 14), (60, 124, 12), (112, 150, 13))) + (f'<circle cx="172" cy="46" r="36" fill="#1C1546"/>' if mord else ""))
def MIGALHAS(): return svg("".join(f'<path d="M{x} {y} l {a} -{a} l {a} {a*.6:.0f} l -{a*.4:.0f} {a} Z" fill="{"#E0A35A" if k%3 else "#5B3A20"}" {L_} stroke-width="6"/>' for k, (x, y, a) in enumerate(((10, 110, 26), (70, 140, 18), (110, 100, 30), (190, 130, 22), (240, 100, 28), (310, 134, 18), (340, 96, 24), (150, 60, 16), (280, 60, 14)))), "0 30 400 150")
def SACO(): return svg(f'<path d="M36 60 L 164 60 L 178 190 H 22 Z" fill="#FF8FB8" {L_} stroke-width="9"/><path d="M36 60 l 16 -20 l 16 20 l 16 -20 l 16 20 l 16 -20 l 16 20 l 16 -20 l 16 20" fill="#FFB8D4" {L_} stroke-width="8"/><g transform="translate(56 84) scale(.46)">{miolo(BISCOITO())}</g><g transform="translate(60 -2) scale(.36)">{miolo(BISCOITO())}</g>')
def BALDE(): return svg(f'<path d="M50 70 Q 100 -20 150 70" fill="none" {L_} stroke-width="10"/><path d="M30 66 H 170 L 154 186 H 46 Z" fill="#8E9DAD" {L_} stroke-width="9"/><ellipse cx="100" cy="68" rx="70" ry="20" fill="#36C8FF" {L_} stroke-width="8"/><path d="M52 96 L 62 170" stroke="#fff" stroke-width="9" opacity=".6" stroke-linecap="round"/>')
def AGUA(): return svg(f'<path d="M4 60 Q 120 -30 260 40 Q 330 10 396 70 Q 340 90 352 130 Q 290 100 250 150 Q 220 110 160 150 Q 120 100 60 130 Q 70 90 4 60 Z" fill="#4FC3FF" {L_} stroke-width="9"/><path d="M60 62 Q 150 10 250 64" fill="none" stroke="#D8F5FF" stroke-width="12" stroke-linecap="round"/>', "0 0 400 170")
def GOTA(): return svg(f'<path d="M100 4 Q 176 96 168 140 Q 158 196 100 196 Q 42 196 32 140 Q 24 96 100 4 Z" fill="#5CC4FF" {L_} stroke-width="9"/><path d="M62 130 Q 64 166 92 174" fill="none" stroke="#E6F8FF" stroke-width="11" stroke-linecap="round"/>')
def MARSH(): return svg(f'<rect x="44" y="50" width="112" height="104" rx="30" fill="#FFF6F0" {L_} stroke-width="9"/><ellipse cx="100" cy="66" rx="48" ry="16" fill="#FFFFFF" {L_} stroke-width="6"/><path d="M56 130 q 44 20 88 0" stroke="#F2C9A8" stroke-width="9" fill="none"/>')
def BARRACA(cor="#E8403A", aberta=False): return svg(f'<path d="M100 14 L 196 186 H 4 Z" fill="{cor}" {L_} stroke-width="9"/><path d="M100 14 L {150 if aberta else 128} 186 H {50 if aberta else 72} Z" fill="{"#1C1546" if aberta else "#fff"}" opacity="{1 if aberta else .35}" {L_} stroke-width="7"/><path d="M100 14 V -6" {L_} stroke-width="9"/>', "0 -10 200 200")
def MAO(cinza=True): return svg(f'<rect x="54" y="-60" width="92" height="140" rx="22" fill="#D98C5F" {L_} stroke-width="9"/><rect x="50" y="70" width="100" height="84" rx="26" fill="#F3CBA8" {L_} stroke-width="9"/>' + "".join(f'<rect x="{52+k*25}" y="130" width="24" height="58" rx="12" fill="#F3CBA8" {L_} stroke-width="7"/>' for k in range(4)) + ("".join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="#3A3644" opacity=".85"/>' for x, y, a, b in ((64, 176, 11, 13), (89, 178, 11, 12), (114, 174, 11, 14), (139, 178, 10, 11), (92, 116, 26, 13), (126, 100, 12, 8))) if cinza else ""), "0 -20 200 220")
def CHINELO(): return svg(f'<path d="M16 130 Q 10 96 60 92 Q 96 60 150 84 Q 196 104 190 140 Q 190 164 160 164 H 40 Q 18 164 16 130 Z" fill="#FF8FB8" {L_} stroke-width="9"/><path d="M14 150 H 192 V 168 Q 188 178 170 178 H 36 Q 16 176 14 150 Z" fill="#FFE3F0" {L_} stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#fff" {L_} stroke-width="6"/>' for x, y in ((66, 96), (92, 82), (120, 78), (146, 88))))
def OCULOS(): return svg("".join(f'<circle cx="{x}" cy="60" r="46" fill="#CFE9FF" opacity=".95" stroke="{C}" stroke-width="24"/><circle cx="{x}" cy="60" r="46" fill="none" stroke="#8E6CFF" stroke-width="12"/><path d="M{x-22} 44 l 22 -14" stroke="#fff" stroke-width="10" stroke-linecap="round"/>' for x in (64, 196)) + f'<path d="M108 56 q 22 -20 44 0" fill="none" stroke="{C}" stroke-width="20"/><path d="M108 56 q 22 -20 44 0" fill="none" stroke="#8E6CFF" stroke-width="9"/>', "0 0 260 120")
def GUARDA_CHUVA(): return svg(f'<path d="M100 60 V 176 q 0 20 18 20 q 16 0 16 -16" fill="none" {L_} stroke-width="10"/><path d="M8 100 Q 14 14 100 14 Q 186 14 192 100 Q 168 82 146 100 Q 122 82 100 100 Q 78 82 54 100 Q 32 82 8 100 Z" fill="#E8403A" {L_} stroke-width="9"/><path d="M54 100 Q 60 40 100 14 Q 140 40 146 100" fill="none" {L_} stroke-width="6"/>')

# ---------------- lago
def BARCO(fatia=False):
    if fatia: return svg(f'<path d="M20 60 L 180 60 L 100 170 Z" fill="#FFC85A" {L_} stroke-width="10"/><path d="M8 34 H 192 V 64 H 8 Z" fill="#D98A3C" {L_} stroke-width="9"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#E8403A" {L_} stroke-width="6"/>' for x, y in ((66, 86), (124, 84), (98, 124))), "0 20 200 160")
    return svg(f'<path d="M10 40 H 590 L 530 170 H 70 Z" fill="#E8BC82" {L_} stroke-width="12"/><path d="M100 40 V 170 M300 40 V 170 M500 40 V 170" stroke="#B07A45" stroke-width="7"/>' + "".join(f'<circle cx="{x}" cy="106" r="46" fill="#FFC85A" {L_} stroke-width="8"/><circle cx="{x-14}" cy="96" r="10" fill="#E8403A"/><circle cx="{x+16}" cy="102" r="10" fill="#E8403A"/><circle cx="{x-2}" cy="126" r="10" fill="#E8403A"/>' for x in (200, 400)) + T_(300, 66, "PIZZA", 44, "#E8403A", 9, "#fff"), "0 20 600 170")
def KEVIN(e="normal"):
    oi = {"normal": f'<circle cx="150" cy="130" r="26" fill="#fff" {L_} stroke-width="8"/><circle cx="156" cy="132" r="12" fill="{C}"/>', "coca": f'<circle cx="150" cy="130" r="26" fill="#fff" {L_} stroke-width="8"/><circle cx="136" cy="120" r="11" fill="{C}"/>', "feliz": f'<path d="M122 138 Q 150 104 178 138" fill="none" {L_} stroke-width="11"/>', "espirro": f'<path d="M124 118 L 174 132 L 124 148" fill="none" {L_} stroke-width="11"/>'}[e]
    boca = f'<path d="M30 218 Q 140 300 290 214 L 270 262 Q 140 330 52 262 Z" fill="#7A1E2B" {L_} stroke-width="9"/>' + "".join(f'<path d="M{x} {y} l 15 30 l 15 -30 Z" fill="#fff" {L_} stroke-width="4"/>' for x, y in ((56, 234), (96, 250), (136, 256), (176, 252), (216, 240))) if e != "coca" else f'<path d="M60 236 Q 150 262 250 226" fill="none" {L_} stroke-width="10"/>'
    return svg(f'<path d="M300 60 L 350 -50 L 410 80 Z" fill="#4E7FA8" {L_} stroke-width="11"/><path d="M20 190 Q 40 60 260 60 Q 460 60 560 170 L 660 90 L 640 200 L 670 300 L 556 240 Q 470 330 260 330 Q 40 320 20 190 Z" fill="#6BA3D0" {L_} stroke-width="12"/><path d="M30 214 Q 150 290 300 214 Q 420 260 540 236 Q 460 322 260 322 Q 50 314 30 214 Z" fill="#E6F2FA"/>'
               f'<path d="M310 250 L 290 390 L 400 290 Z" fill="#4E7FA8" {L_} stroke-width="10"/><path d="M330 150 v 46 M356 150 v 46 M382 150 v 46" stroke="#4E7FA8" stroke-width="10" stroke-linecap="round"/><circle cx="52" cy="142" r="9" fill="{C}"/><circle cx="80" cy="130" r="9" fill="{C}"/>{oi}{boca}', "0 -60 690 460")
def PIZZA(): return svg(f'<path d="M14 40 Q 100 0 186 40 L 100 194 Z" fill="#FFC85A" {L_} stroke-width="9"/><path d="M8 44 Q 100 -6 192 44 L 182 66 Q 100 26 18 66 Z" fill="#D98A3C" {L_} stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="17" fill="#E8403A" {L_} stroke-width="6"/>' for x, y in ((76, 78), (126, 82), (100, 126))))
# ---------------- neve
def NEVINHO(e="feliz", rot=0): return svg(f'<g transform="rotate({rot} 100 200)"><circle cx="100" cy="206" r="74" fill="#F4F8FF" {L_} stroke-width="9"/><circle cx="100" cy="92" r="54" fill="#fff" {L_} stroke-width="9"/><path d="M40 178 L -14 130 M160 178 L 214 130" {L_} stroke-width="11"/><rect x="52" y="24" width="96" height="18" rx="6" fill="{C}"/><rect x="66" y="-28" width="68" height="56" rx="6" fill="{C}"/><rect x="66" y="10" width="68" height="13" fill="#E8403A"/>'
               f'<circle cx="80" cy="84" r="8" fill="{C}"/><circle cx="122" cy="84" r="8" fill="{C}"/><path d="M100 98 L 150 108 L 100 114 Z" fill="#FF8A1F" {L_} stroke-width="5"/><path d="M78 124 q 22 14 42 0" fill="none" {L_} stroke-width="6"/><circle cx="100" cy="180" r="8" fill="{C}"/><circle cx="100" cy="212" r="8" fill="{C}"/></g>', "-20 -36 240 320")
def BOLA_NEVE(gente=False):
    o = f'<circle cx="200" cy="200" r="186" fill="#F4F8FF" {L_} stroke-width="12"/><path d="M60 170 Q 110 60 220 50 M90 300 Q 190 370 320 280 M150 130 q 60 -30 110 10 M120 230 q 90 50 190 -10" fill="none" stroke="#C4DCF2" stroke-width="13" stroke-linecap="round"/>'
    if gente:
        mini = lambda q, x, y, r: f'<g transform="rotate({r} {x+60} {y+60})"><foreignObject x="{x}" y="{y}" width="130" height="142" style="overflow:visible"><div xmlns="http://www.w3.org/1999/xhtml" style="width:130px;height:142px">{PG.rosto(q, f"bn{q}", "grito")}</div></foreignObject></g>'
        o += mini("mia", 40, 70, -30) + mini("glitch", 230, 40, 20) + f'<g transform="translate(250 250) rotate(130) scale(.8)">{ARV_MINI}</g>'
    return svg(o, "0 0 400 400")
ARV_MINI = f'<rect x="-12" y="0" width="24" height="60" fill="#8A5A33" {L_} stroke-width="7"/><path d="M0 -130 L 62 6 H -62 Z" fill="#3FAF6A" {L_} stroke-width="9"/>'
def GELO(): return f'<div style="width:100%;height:100%;box-sizing:border-box;background:linear-gradient(120deg,rgba(220,248,255,.75),rgba(120,210,255,.42) 45%,rgba(220,248,255,.65));border:12px solid #E9FBFF;outline:8px solid {C};border-radius:34px"></div>'
def COBERTOR(): return svg("".join(f'<rect x="{6+k*3}" y="{14+k*28}" width="{188-k*6}" height="40" rx="18" fill="{c}" {L_} stroke-width="8"/>' for k, c in enumerate(("#E8403A", "#FFD21F", "#36C8FF", "#7CD957", "#B58CE8", "#FF8A1F"))))
# ---------------- caverna e árvores
def GARY(e="normal"):
    ol = "".join(f'<circle cx="{x}" cy="92" r="24" fill="#fff" {L_} stroke-width="7"/><circle cx="{x+2}" cy="96" r="11" fill="{C}"/><circle cx="{x+7}" cy="89" r="5" fill="#fff"/>' for x in (102, 158)) if e != "choro" else "".join(f'<path d="M{x-20} 90 Q {x} 106 {x+20} 90" fill="none" {L_} stroke-width="8"/><path d="M{x} 102 q 14 26 0 38 q -14 -12 0 -38 Z" fill="#6EC8FF" {L_} stroke-width="5"/>' for x in (102, 158))
    return svg(f'<path d="M70 110 Q 20 50 -30 70 Q -10 100 -26 130 Q 4 124 12 152 Q 40 134 72 160 Z M190 110 Q 240 50 290 70 Q 270 100 286 130 Q 256 124 248 152 Q 220 134 188 160 Z" fill="#5E3AB0" {L_} stroke-width="9"/><path d="M76 60 L 70 -6 L 116 34 Z M184 60 L 190 -6 L 144 34 Z" fill="#8E6BE0" {L_} stroke-width="9"/><rect x="64" y="28" width="132" height="150" rx="58" fill="#8E6BE0" {L_} stroke-width="10"/>{ol}'
               f'<path d="M108 136 Q 130 {"122" if e == "choro" else "160"} 152 136" fill="none" {L_} stroke-width="8"/><path d="M116 142 l 6 14 l 7 -12 M136 144 l 6 12 l 6 -14" fill="#fff" {L_} stroke-width="4"/><g transform="translate(188 132) rotate(24)"><rect x="-9" y="10" width="18" height="60" rx="6" fill="#3A4256" {L_} stroke-width="6"/><circle cx="0" cy="0" r="19" fill="#C9C9D9" {L_} stroke-width="7"/></g>', "-40 -16 340 220")
def MICRO(): return svg(f'<rect x="78" y="86" width="44" height="112" rx="14" fill="#3A4256" {L_} stroke-width="9"/><circle cx="100" cy="56" r="50" fill="#C9C9D9" {L_} stroke-width="10"/><path d="M58 44 H 142 M54 66 H 146 M80 12 V 100 M120 12 V 100" stroke="#8E9DAD" stroke-width="6"/><rect x="70" y="92" width="60" height="18" rx="7" fill="#FFD21F" {L_} stroke-width="7"/>')
def ARVORE_V(e="olha"):
    """Árvore viva: olha | dorme | chora | parada (sem rosto)."""
    cx = (104, 156)
    ol = {"olha": "".join(f'<circle cx="{x}" cy="206" r="25" fill="#FFF8D0" {L_} stroke-width="8"/><circle cx="{x}" cy="210" r="10" fill="{C}"/>' for x in cx), "parada": "",
          "dorme": "".join(f'<path d="M{x-20} 206 Q {x} 222 {x+20} 206" fill="none" {L_} stroke-width="9"/>' for x in cx),
          "chora": "".join(f'<circle cx="{x}" cy="206" r="25" fill="#FFF8D0" {L_} stroke-width="8"/><circle cx="{x}" cy="198" r="11" fill="{C}"/><path d="M{x} 226 q 16 30 0 42 q -16 -12 0 -42 Z" fill="#6EC8FF" {L_} stroke-width="5"/>' for x in cx)}[e]
    b = "" if e == "parada" else (f'<path d="M108 262 Q 130 240 152 262" fill="none" {L_} stroke-width="9"/>' if e == "chora" else f'<rect x="108" y="248" width="44" height="13" rx="6" fill="{C}"/>')
    gal = "" if e == "parada" else f'<path d="M84 250 Q 30 240 10 {150 if e == "chora" else 290} M176 250 Q 230 240 250 {150 if e == "chora" else 290}" fill="none" stroke="{C}" stroke-width="34" stroke-linecap="round"/><path d="M84 250 Q 30 240 10 {150 if e == "chora" else 290} M176 250 Q 230 240 250 {150 if e == "chora" else 290}" fill="none" stroke="#8A5A33" stroke-width="18" stroke-linecap="round"/>'
    return svg(f'{gal}<path d="M84 160 H 176 L 186 350 Q 210 372 224 378 H 36 Q 52 372 74 350 Z" fill="#8A5A33" {L_} stroke-width="11"/><path d="M130 -40 L 214 70 H 186 L 250 172 H 10 L 74 70 H 46 Z" fill="#2E8A5A" {L_} stroke-width="12"/><path d="M96 60 L 130 10" stroke="#5CC48A" stroke-width="12" stroke-linecap="round"/>{ol}{b}', "0 -50 260 440")
def CADEIRA(): return svg(f'<path d="M36 10 V 190 M164 10 V 190" {L_} stroke-width="26"/><path d="M36 10 V 190 M164 10 V 190" stroke="#A0703F" stroke-width="13" stroke-linecap="round"/><rect x="26" y="20" width="148" height="76" rx="14" fill="#FF8FB8" {L_} stroke-width="9"/><rect x="18" y="112" width="164" height="32" rx="12" fill="#FFB8D4" {L_} stroke-width="9"/>')
def FOTO(quem=None, cor="#9FDBFF"):
    g = f'<foreignObject x="46" y="30" width="108" height="118"><div xmlns="http://www.w3.org/1999/xhtml" style="width:108px;height:118px">{PG.rosto("granny", "ft" + (quem or "x"), "feliz")}</div></foreignObject>' if quem else ""
    return svg(f'<rect x="10" y="6" width="180" height="188" rx="6" fill="#fff" {L_} stroke-width="8"/><rect x="24" y="20" width="152" height="130" fill="{cor}" {L_} stroke-width="5"/><circle cx="150" cy="44" r="15" fill="#FFD21F"/><path d="M26 118 Q 60 104 100 118 T 174 116 V 148 H 26 Z" fill="#FFE3A0"/>{g}')
def PILHA_FOTOS(n=14, seed=4):
    r = random.Random(seed); return svg("".join(f'<g transform="translate({r.randint(0, 560)} {r.randint(0, 260)}) rotate({r.randint(-24, 24)} 100 100) scale(.95)">{miolo(FOTO(str(k) if k % 3 else None, r.choice(("#9FDBFF", "#FFB8D4", "#BFE8DC"))))}</g>' for k in range(n)), "-20 0 800 470")
def MOITA(olhos=True):
    return svg("".join(f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}" {L_} stroke-width="10"/>' for x, y, q, c in ((70, 150, 66, "#2E9A5C"), (330, 150, 66, "#2E9A5C"), (140, 110, 78, "#3FB36C"), (260, 110, 78, "#3FB36C"), (200, 150, 92, "#48C27A")))
               + ("".join(f'<circle cx="{x}" cy="130" r="25" fill="#fff" {L_} stroke-width="7"/><circle cx="{x+4}" cy="134" r="11" fill="{C}"/>' for x in (168, 232)) if olhos else ""), "0 20 400 220")
def SOL(): return svg("".join(f'<rect x="92" y="-6" width="16" height="44" rx="8" fill="#FFB000" {L_} stroke-width="5" transform="rotate({k*30} 100 100)"/>' for k in range(12)) + f'<circle cx="100" cy="100" r="56" fill="#FFD21F" {L_} stroke-width="9"/><circle cx="84" cy="94" r="7" fill="{C}"/><circle cx="116" cy="94" r="7" fill="{C}"/><path d="M80 112 Q 100 132 120 112" fill="none" {L_} stroke-width="7"/>')
