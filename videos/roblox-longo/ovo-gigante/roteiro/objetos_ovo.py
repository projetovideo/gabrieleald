# Objetos do vídeo do ovo (SVG). O OVO aberto=2 é o mesmo da miniatura: coral, pintas turquesa, o dinossauro espiando.
from objetos_base import *
import math, random
L_ = f'stroke="{C}" stroke-linejoin="round" stroke-linecap="round"'
CORAL, CORAL2, TURQ, VD, VD2, VDC = "#FF5A3C", "#D93A34", "#2FE0D0", "#7BE04A", "#3FA832", "#E9FFB0"
CASCA = "M150 8 C 232 8 290 130 290 232 C 290 324 230 374 150 374 C 70 374 10 324 10 232 C 10 130 68 8 150 8 Z"
PINTAS = ((74, 128, 24, TURQ), (226, 112, 18, "#FFD21F"), (250, 214, 26, TURQ), (46, 236, 20, "#FFD21F"), (120, 322, 24, TURQ), (214, 318, 22, "#FFD21F"), (150, 176, 14, TURQ), (172, 254, 16, "#FFF1C2"), (92, 206, 12, "#FFF1C2"))
def BOTAO_R(on=False, trava=True):
    """O botão REBIRTH: cinza até o nível 100."""
    return (f'<rect x="86" y="38" width="128" height="46" rx="20" fill="{"#39E07A" if on else "#A9A9BE"}" {L_} stroke-width="7"/><rect x="96" y="44" width="108" height="10" rx="5" fill="#fff" opacity=".5"/>'
            f'<text x="150" y="72" text-anchor="middle" font-family="Luckiest Guy" font-size="25" fill="#fff" stroke="{C}" stroke-width="6" paint-order="stroke fill">REBIRTH</text>')
BURACO = "M52 170 L 84 138 L 112 160 L 148 122 L 182 154 L 214 128 L 256 172 L 238 206 L 262 240 L 222 262 L 192 306 L 152 288 L 108 308 L 84 258 L 44 240 L 66 206 Z"
def _espia(olhar=0):
    """A cara do dinossauro no buraco da casca: dois olhos amarelos e os dentinhos."""
    d = olhar * 9
    o = f'<path d="M148 122 L 140 98 L 156 84 M256 172 L 274 160 M262 240 L 280 252 M44 240 L 26 252 M52 170 L 34 158 M108 308 L 96 330 L 104 346 M192 306 L 204 330" fill="none" {L_} stroke-width="8"/><path d="{BURACO}" fill="#FFF1C2" stroke="#FFF1C2" stroke-width="22" stroke-linejoin="round"/><path d="{BURACO}" fill="{VD}" {L_} stroke-width="9"/><path d="M62 206 Q 150 170 242 206 L 256 172 L 214 128 L 182 154 L 148 122 L 112 160 L 84 138 L 52 170 Z" fill="{VD2}" opacity=".55"/>'
    for x, s in ((108, 1), (196, -1)):
        o += (f'<circle cx="{x}" cy="196" r="32" fill="#FFF04A" {L_} stroke-width="8"/><ellipse cx="{x+d}" cy="200" rx="8" ry="22" fill="{C}"/><circle cx="{x+d-7}" cy="188" r="6" fill="#fff"/>'
              f'<path d="M{x-36*s} 152 L {x+30*s} 172" {L_} stroke-width="12"/>')
    return o + f'<path d="M96 242 Q 152 262 208 242 L 196 264 L 184 250 L 170 272 L 152 256 L 134 272 L 120 250 L 108 264 Z" fill="#FFFDF0" {L_} stroke-width="6"/>'
def ovo_g(aberto=0, botao=True, on=False, olhar=0, rosto=None):
    o = f'<path d="{CASCA}" fill="{CORAL}" {L_} stroke-width="11"/><path d="M290 232 C 290 324 230 374 150 374 C 70 374 10 324 10 232 C 40 330 210 350 268 130 C 284 170 290 200 290 232 Z" fill="{CORAL2}" opacity=".75"/>'
    o += "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {L_} stroke-width="5"/>' for x, y, r, c in PINTAS if not (rosto and 70 < x < 232 and 120 < y < 225)) + '<path d="M56 108 Q 78 54 112 34" fill="none" stroke="#fff" stroke-width="15" opacity=".75" stroke-linecap="round"/>'
    if aberto == 1: o += f'<path d="M96 150 L 124 176 L 110 206 L 146 226 L 132 258 L 166 282" fill="none" {L_} stroke-width="10"/><path d="M124 176 L 160 168 M146 226 L 182 214" fill="none" {L_} stroke-width="8"/>'
    if aberto == 2: o += _espia(olhar)
    if rosto == "ri": o += f'<path d="M84 150 q 20 -28 40 0 M176 150 q 20 -28 40 0 M112 178 q 38 44 76 0" fill="none" {L_} stroke-width="10"/>'
    if botao: o += BOTAO_R(on)
    return o
def OVO_C(aberto=0, botao=True, on=False, olhar=0, rosto=None): return svg(ovo_g(aberto, botao, on, olhar, rosto), "0 0 300 382")
def CASCAS(on=True): return svg(f'<path d="M10 232 C 10 324 70 374 150 374 C 230 374 290 324 290 232 L 256 250 L 230 218 L 196 252 L 160 216 L 126 252 L 92 218 L 56 252 Z" fill="{CORAL}" {L_} stroke-width="11"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {L_} stroke-width="5"/>' for x, y, r, c in ((60, 290, 18, TURQ), (150, 320, 24, "#FFD21F"), (236, 296, 18, TURQ))), "0 190 300 190")
def TAMPA(on=True): return svg(f'<path d="M20 190 C 24 100 80 8 150 8 C 220 8 276 100 280 190 L 246 164 L 214 198 L 182 162 L 150 198 L 116 162 L 84 198 L 52 164 Z" fill="{CORAL}" {L_} stroke-width="11"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {L_} stroke-width="5"/>' for x, y, r, c in ((74, 128, 20, TURQ), (226, 124, 17, "#FFD21F"))) + BOTAO_R(on), "0 0 300 205")
def OURO_O(derrete=False, mord=False):
    c = "#FFC81F"
    o = f'<path d="{CASCA}" fill="{c}" {L_} stroke-width="11"/><path d="M290 232 C 290 324 230 374 150 374 C 70 374 10 324 10 232 C 40 330 210 350 268 130 C 284 170 290 200 290 232 Z" fill="#E89A10" opacity=".7"/><path d="M56 118 Q 78 60 112 40" fill="none" stroke="#fff" stroke-width="18" opacity=".9" stroke-linecap="round"/><path d="M24 190 L 70 160 L 116 190 L 162 160 L 208 190 L 254 160 L 284 182" fill="none" stroke="#fff" stroke-width="12" opacity=".7"/>'
    if derrete: o += f'<path d="M14 250 C 20 330 78 374 150 374 C 222 374 280 330 286 250 Q 266 220 246 262 Q 240 320 218 280 Q 196 224 176 270 Q 160 330 138 282 Q 118 230 100 272 Q 84 310 66 270 Q 44 224 14 250 Z" fill="#7A4524" {L_} stroke-width="9"/><path d="M90 374 q -4 44 14 44 q 18 0 12 -40 M196 366 q 0 34 14 34 q 14 0 10 -42" fill="#7A4524" {L_} stroke-width="8"/><circle cx="84" cy="120" r="0"/>'
    return svg(o, "0 0 300 420" if derrete else "0 0 300 382")

# ---------------- etiqueta: "IT ____ BIGGER EVERY LEVEL!" com mancha de café
def ETIQ(modo="cafe"):
    t = lambda y, s, tam, cor="#fff": T_(260, y, s, tam, cor, 13)
    m = f'<path d="M60 20 H 480 Q 500 20 500 40 V 380 Q 500 400 480 400 H 60 L 12 350 V 70 Z" fill="#FFF1C2" {L_} stroke-width="13"/><circle cx="60" cy="72" r="18" fill="#8A5A33" {L_} stroke-width="8"/><path d="M60 72 Q 10 20 -30 -30" fill="none" {L_} stroke-width="9"/>'
    if modo == "verso": return svg(m + t(150, "NEVER PRESS", 66, "#FF6B6B") + t(236, "REBIRTH", 84, "#39E07A") + t(336, "TWICE!", 92, "#FFD21F"), "-40 -40 560 460")
    m += t(112, "IT", 74) + (T_(260, 200, "LOOKS", 92, "#39E07A", 15) if modo == "limpa" else "") + t(288, "BIGGER", 84, "#FFD21F") + t(366, "EVERY LEVEL!", 54)
    if modo == "cafe": m += f'<path d="M104 160 Q 130 118 210 128 Q 300 106 372 134 Q 436 150 416 184 Q 430 218 350 222 Q 270 240 190 222 Q 96 222 104 160 Z" fill="#8A5230" {L_} stroke-width="8"/><ellipse cx="220" cy="160" rx="50" ry="12" fill="#B87A50"/><circle cx="454" cy="212" r="13" fill="#8A5230"/><circle cx="84" cy="220" r="10" fill="#8A5230"/>'
    return svg(m, "-40 -40 560 460")
def PRECO(v="1", cor="#39E07A"): return svg(f'<path d="M10 30 H 290 V 130 H 10 Z" fill="{cor}" {L_} stroke-width="10"/>{T_(150, 100, v, 58, "#fff", 12)}', "0 20 300 120")
def PINCA(): return svg(f'<path d="M40 0 Q 14 110 70 190 L 92 176 Q 56 100 72 0 Z M160 0 Q 186 110 130 190 L 108 176 Q 144 100 128 0 Z" fill="#C9D3DE" {L_} stroke-width="9"/><rect x="36" y="-14" width="128" height="26" rx="12" fill="#E8403A" {L_} stroke-width="8"/>', "0 -20 200 220")

# ---------------- bichos
def ABELHA(e="feliz"):
    ol = {"feliz": f'<circle cx="84" cy="150" r="26" fill="#fff" {L_} stroke-width="8"/><circle cx="78" cy="154" r="13" fill="{C}"/><circle cx="74" cy="148" r="5" fill="#fff"/><path d="M52 206 q 22 20 46 2" fill="none" {L_} stroke-width="8"/>',
          "brava": f'<circle cx="84" cy="150" r="26" fill="#fff" {L_} stroke-width="8"/><circle cx="76" cy="154" r="11" fill="#E8202A"/><path d="M50 118 L 112 138" {L_} stroke-width="13"/><path d="M54 214 q 20 -18 44 0" fill="none" {L_} stroke-width="8"/>',
          "lambe": f'<path d="M62 152 q 22 -24 44 0" fill="none" {L_} stroke-width="10"/><path d="M60 196 q -34 6 -50 40 q 26 22 48 -8 q 22 -10 30 -26 Z" fill="#FF7AA0" {L_} stroke-width="8"/>'}[e]
    return svg(f'<g opacity=".92"><ellipse cx="236" cy="56" rx="54" ry="88" transform="rotate(24 236 56)" fill="#DDF6FF" {L_} stroke-width="9"/><ellipse cx="300" cy="78" rx="42" ry="72" transform="rotate(48 300 78)" fill="#C2ECFF" {L_} stroke-width="9"/></g>'
               f'<path d="M392 178 L 462 192 L 392 208 Z" fill="{C}"/><rect x="28" y="92" width="376" height="180" rx="88" fill="#FFC81F" {L_} stroke-width="12"/><path d="M176 94 h 46 V 270 h -46 Z M266 94 h 46 V 270 h -46 Z" fill="{C}"/><path d="M356 110 q 44 24 44 72 q 0 48 -44 72 Z" fill="{C}"/>'
               f'<path d="M74 98 Q 50 46 22 52 M106 92 Q 98 40 74 30" fill="none" {L_} stroke-width="9"/><circle cx="22" cy="52" r="10" fill="{C}"/><circle cx="74" cy="30" r="10" fill="{C}"/><path d="M130 268 v 30 M196 272 v 30 M262 272 v 30" {L_} stroke-width="11"/><circle cx="130" cy="202" r="15" fill="#FF8FB8" opacity=".7"/>{ol}', "-10 -40 490 350")
def formiga_g():
    return (f'<path d="M96 118 L 76 170 M130 120 L 126 172 M164 118 L 182 170" fill="none" {L_} stroke-width="10"/><ellipse cx="206" cy="92" rx="52" ry="38" fill="#B5402E" {L_} stroke-width="9"/><circle cx="132" cy="98" r="28" fill="#C94E38" {L_} stroke-width="9"/><circle cx="66" cy="84" r="40" fill="#D65A40" {L_} stroke-width="9"/>'
            f'<circle cx="54" cy="76" r="15" fill="#fff" {L_} stroke-width="5"/><circle cx="50" cy="78" r="7" fill="{C}"/><path d="M40 106 q 14 12 28 0" fill="none" {L_} stroke-width="6"/><path d="M50 46 Q 40 14 14 16 M78 46 Q 80 12 58 2" fill="none" {L_} stroke-width="7"/>')
def FORMIGA(): return svg(formiga_g(), "0 -6 264 184")
def FILA_F(n=5, seed=1, carga=""):
    r = random.Random(seed); return svg("".join(f'<g transform="translate({k*215} {r.randint(-8, 8)}) scale(.82)">{formiga_g()}</g>' for k in range(n)) + carga, f"0 -20 {n*215+20} 190")
def MULTIDAO(): # formigas em grade, para "one hundred ants"
    r = random.Random(4); return svg("".join(f'<g transform="translate({(k%7)*250+(k//7%2)*110} {(k//7)*150}) scale({.8+k//7*.06:.2f})">{formiga_g()}</g>' for k in range(21)), "0 -20 1880 520")

def DINO(e="feliz", casca=True, corpo=True):
    """Nugget: T-rex bebê de frente. feliz · fome · aberta (bocona) · arroto · dorme"""
    o = ""
    if corpo:
        o += (f'<path d="M300 380 Q 404 372 398 270 Q 372 330 290 320 Z" fill="{VD2}" {L_} stroke-width="11"/><rect x="104" y="420" width="76" height="60" rx="24" fill="{VD2}" {L_} stroke-width="10"/><rect x="220" y="420" width="76" height="60" rx="24" fill="{VD2}" {L_} stroke-width="10"/>'
              f'<path d="M92 300 Q 84 440 200 446 Q 316 440 308 300 Z" fill="{VD}" {L_} stroke-width="11"/><ellipse cx="200" cy="380" rx="66" ry="54" fill="{VDC}"/><path d="M144 366 H 256 M140 390 H 260 M152 414 H 248" stroke="#C6E58A" stroke-width="7" stroke-linecap="round"/>'
              f'<path d="M100 330 q -30 6 -30 34 M300 330 q 30 6 30 34" fill="none" stroke="{C}" stroke-width="34" stroke-linecap="round"/><path d="M100 330 q -30 6 -30 34 M300 330 q 30 6 30 34" fill="none" stroke="{VD}" stroke-width="16" stroke-linecap="round"/>')
    o += f'<path d="M50 130 Q 50 60 200 60 Q 350 60 350 130 L 362 250 Q 356 326 200 326 Q 44 326 38 250 Z" fill="{VD}" {L_} stroke-width="12"/><path d="M60 112 Q 90 74 200 74 Q 310 74 340 112 Q 200 84 60 112 Z" fill="#B7FF7E"/>'
    o += f'<circle cx="176" cy="196" r="7" fill="{C}"/><circle cx="224" cy="196" r="7" fill="{C}"/><circle cx="70" cy="222" r="18" fill="#FF8FB8" opacity=".6"/><circle cx="330" cy="222" r="18" fill="#FF8FB8" opacity=".6"/>'
    dente = lambda xs, y, h, s=1: "".join(f'<path d="M{x-15} {y} L {x} {y+h*s} L {x+15} {y} Z" fill="#FFFDF0" {L_} stroke-width="6"/>' for x in xs)
    if e == "dorme": o += f'<path d="M86 150 q 32 26 64 0 M250 150 q 32 26 64 0" fill="none" {L_} stroke-width="12"/>'
    elif e in ("arroto", "sorri"): o += f'<path d="M84 158 q 34 -42 66 0 M250 158 q 34 -42 66 0" fill="none" {L_} stroke-width="13"/>'
    else:
        for x, s in ((116, 1), (284, -1)):
            o += f'<circle cx="{x}" cy="142" r="42" fill="#FFF04A" {L_} stroke-width="10"/><ellipse cx="{x+4*s}" cy="148" rx="{20 if e == "feliz" else 10}" ry="26" fill="{C}"/><circle cx="{x-6}" cy="132" r="9" fill="#fff"/>'
            if e != "feliz": o += f'<path d="M{x-48*s} 90 L {x+40*s} 114" {L_} stroke-width="14"/>'
    if e == "feliz": o += f'<path d="M110 236 Q 200 296 290 236" fill="none" {L_} stroke-width="10"/>' + dente((140, 180, 220, 260), 252, 24)
    elif e == "sorri": o += f'<path d="M96 226 Q 200 248 304 226 Q 290 306 200 306 Q 110 306 96 226 Z" fill="#7A1E2B" {L_} stroke-width="10"/><ellipse cx="200" cy="284" rx="48" ry="16" fill="#FF8FA0"/>' + dente((134, 178, 222, 266), 238, 22)
    elif e == "fome": o += f'<path d="M84 232 Q 200 214 316 232 L 304 290 Q 200 312 96 290 Z" fill="#7A1E2B" {L_} stroke-width="10"/>' + dente((112, 150, 200, 250, 288), 230, 28) + '<path d="M276 296 q 4 46 16 46 q 14 0 8 -48 Z" fill="#BDEBFF" ' + L_ + ' stroke-width="6"/>'
    elif e == "arroto": o += f'<ellipse cx="200" cy="256" rx="44" ry="36" fill="#7A1E2B" {L_} stroke-width="10"/><ellipse cx="200" cy="274" rx="24" ry="12" fill="#FF8FA0"/>'
    elif e == "dorme": o += f'<path d="M168 246 q 32 26 64 0" fill="none" {L_} stroke-width="10"/>'
    elif e == "aberta": o += f'<path d="M66 206 Q 200 178 334 206 Q 362 340 290 392 Q 200 424 110 392 Q 38 340 66 206 Z" fill="#A80C3A" {L_} stroke-width="13"/><path d="M120 384 Q 130 312 200 312 Q 270 312 280 384 Q 200 414 120 384 Z" fill="#FF7A90" {L_} stroke-width="7"/>' + dente((98, 140, 182, 224, 266, 304), 202, 44) + dente((120, 160, 240, 280), 392, 30, -1)
    if casca: o += f'<path d="M96 78 C 104 -20 160 -60 200 -60 C 240 -60 296 -20 304 78 L 270 54 L 238 84 L 206 52 L 170 84 L 132 54 Z" fill="{CORAL}" {L_} stroke-width="11"/><circle cx="158" cy="10" r="17" fill="{TURQ}" {L_} stroke-width="5"/><circle cx="236" cy="0" r="15" fill="#FFD21F" {L_} stroke-width="5"/>'
    return svg(o, "0 -70 410 560")
def OLHO_D(): return svg(f'<rect x="-40" y="-40" width="480" height="280" fill="{VD}"/><path d="M-40 -40 H 440 V 30 Q 200 -40 -40 30 Z" fill="{VD2}"/><circle cx="200" cy="112" r="104" fill="#FFF04A" {L_} stroke-width="13"/><circle cx="200" cy="112" r="74" fill="#FFC81F"/><ellipse cx="200" cy="112" rx="23" ry="76" fill="{C}"/><circle cx="166" cy="70" r="20" fill="#fff"/><path d="M30 20 Q 200 -50 370 20" fill="none" {L_} stroke-width="20"/>', "0 0 400 220")

# ---------------- coisas do jardim
def BOLO(vela=True, pegadas=False, esc=1):
    o = f'<ellipse cx="200" cy="300" rx="196" ry="34" fill="#E6E2F2" {L_} stroke-width="9"/><path d="M44 150 V 286 Q 200 336 356 286 V 150 Z" fill="#F6C98A" {L_} stroke-width="10"/><path d="M44 216 Q 200 262 356 216" fill="none" stroke="#FFF6F0" stroke-width="18"/>'
    o += f'<path d="M34 140 Q 34 92 200 92 Q 366 92 366 140 V 168 Q 350 206 330 172 Q 306 224 280 180 Q 252 236 224 184 Q 196 226 170 184 Q 140 236 116 178 Q 92 216 72 172 Q 46 204 34 168 Z" fill="#FF8FC8" {L_} stroke-width="10"/><ellipse cx="200" cy="132" rx="150" ry="26" fill="#FFB0DA"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="22" height="9" rx="4" fill="{c}" transform="rotate({a} {x} {y})"/>' for x, y, a, c in ((90, 124, 20, "#FFD21F"), (140, 142, -30, "#36C8FF"), (250, 120, 40, "#39E07A"), (300, 138, -20, "#FFD21F"), (70, 176, 60, "#fff"), (150, 178, 10, "#FFD21F"), (240, 186, -40, "#36C8FF"), (330, 160, 30, "#fff")))
    if vela: o += f'<rect x="186" y="26" width="28" height="104" rx="8" fill="#7FF3FF" {L_} stroke-width="8"/><path d="M188 60 L 212 46 M188 90 L 212 76" stroke="#fff" stroke-width="9"/><path d="M200 -40 Q 226 -6 216 14 Q 200 30 184 14 Q 174 -6 200 -40 Z" fill="#FFB02E" {L_} stroke-width="7"/>'
    if pegadas: o += "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="8" fill="#B5306E" transform="rotate({a} {x} {y})"/>' for x, y, a in ((64, 262, 20), (82, 250, 20), (76, 234, -10), (96, 222, 20), (92, 204, 0), (112, 190, 20), (112, 168, 0), (130, 156, 30), (148, 150, 50), (166, 140, 60), (182, 132, 70)))
    return svg(o, "0 -44 400 384")
def LIMONADA(): return svg(f'<path d="M150 60 Q 214 60 208 120 Q 204 168 146 166" fill="none" stroke="{C}" stroke-width="34"/><path d="M150 60 Q 214 60 208 120 Q 204 168 146 166" fill="none" stroke="#DDF6FF" stroke-width="16"/><path d="M20 10 H 160 L 150 206 H 30 Z" fill="#E8FBFF" {L_} stroke-width="9"/><path d="M25 62 H 156 L 148 200 H 34 Z" fill="#FFE23B"/><rect x="48" y="52" width="38" height="38" rx="7" fill="#DDF6FF" {L_} stroke-width="6" transform="rotate(-12 66 70)"/><rect x="98" y="62" width="34" height="34" rx="7" fill="#DDF6FF" {L_} stroke-width="6" transform="rotate(16 114 78)"/><circle cx="92" cy="140" r="26" fill="#FFF6A8" stroke="#E8B800" stroke-width="7"/><path d="M92 116 V 164 M70 128 L 114 152 M114 128 L 70 152" stroke="#E8B800" stroke-width="5"/>', "0 0 230 216")
def SAPATO(): return svg(f'<path d="M20 60 Q 60 30 120 46 Q 150 110 250 128 Q 372 140 378 214 H 20 Q 8 130 20 60 Z" fill="#3E8BFF" {L_} stroke-width="11"/><path d="M14 210 H 384 V 240 Q 380 254 360 254 H 34 Q 12 250 14 210 Z" fill="#fff" {L_} stroke-width="10"/><path d="M20 60 Q 60 30 120 46 L 126 70 Q 70 56 26 88 Z" fill="#1F4FA8" {L_} stroke-width="8"/><path d="M140 96 L 190 70 M170 116 L 222 88 M206 130 L 254 102" {L_} stroke-width="20"/><path d="M140 96 L 190 70 M170 116 L 222 88 M206 130 L 254 102" stroke="#fff" stroke-width="10" stroke-linecap="round"/><path d="M70 30 q -16 -20 0 -40 q 16 -18 0 -38 M110 22 q -16 -20 0 -40 q 14 -16 2 -32" fill="none" stroke="#7CC23A" stroke-width="11" stroke-linecap="round"/>', "0 -56 400 320")
def CORTADOR(): return svg(f'<path d="M230 130 L 350 -50 H 388" fill="none" {L_} stroke-width="26"/><path d="M230 130 L 350 -50 H 388" fill="none" stroke="#C9D3DE" stroke-width="11"/><path d="M30 120 Q 40 80 100 80 H 220 Q 262 80 270 130 V 190 H 30 Z" fill="#E8403A" {L_} stroke-width="11"/><rect x="90" y="40" width="96" height="50" rx="12" fill="#3A3F58" {L_} stroke-width="9"/><path d="M20 190 H 284 L 270 212 L 254 192 L 236 214 L 218 192 L 200 214 L 182 192 L 164 214 L 146 192 L 128 214 L 110 192 L 92 214 L 74 192 L 56 214 L 38 192 Z" fill="#DDE5EE" {L_} stroke-width="7"/><circle cx="66" cy="196" r="36" fill="#2B2340" {L_} stroke-width="8"/><circle cx="66" cy="196" r="15" fill="#FFD21F"/><circle cx="240" cy="196" r="36" fill="#2B2340" {L_} stroke-width="8"/><circle cx="240" cy="196" r="15" fill="#FFD21F"/>', "0 -70 400 310")
def KETCHUP(): return svg(f'<path d="M84 10 H 116 L 122 50 H 78 Z" fill="#fff" {L_} stroke-width="8"/><path d="M52 60 Q 52 48 70 48 H 130 Q 148 48 148 60 L 154 190 Q 150 200 138 200 H 62 Q 50 200 46 190 Z" fill="#E8202A" {L_} stroke-width="10"/><rect x="58" y="96" width="84" height="58" rx="10" fill="#fff" {L_} stroke-width="7"/><path d="M100 104 Q 126 124 100 146 Q 74 124 100 104 Z" fill="#E8403A"/>', "0 0 200 210")
def NUGGETS(): return svg(f'<path d="M20 70 H 180 L 168 196 H 32 Z" fill="#FFD21F" {L_} stroke-width="9"/>' + "".join(f'<g transform="translate({x} {y}) rotate({a}) scale(.9)"><path d="M0 40 Q 0 16 24 16 Q 26 -10 52 -8 Q 72 -4 66 14 H 46 Q 48 40 34 44 V 60 H 24 V 46 H 14 V 60 H 4 Z" fill="#E0A35A" {L_} stroke-width="7"/><circle cx="52" cy="2" r="4" fill="{C}"/></g>' for x, y, a in ((34, 22, -10), (86, 14, 6), (124, 30, 14))) + T_(100, 150, "DINO", 46, "#E8403A", 10), "0 -10 200 214")
def GIZ(): return svg(f'<g transform="rotate(14 100 300)"><rect x="60" y="120" width="90" height="620" fill="#FF8A1F" {L_} stroke-width="12"/><path d="M66 120 L 92 10 H 118 L 144 120 Z" fill="#FFA84A" {L_} stroke-width="12"/><rect x="60" y="210" width="90" height="44" fill="#C95A00"/><rect x="60" y="270" width="90" height="14" fill="#C95A00"/></g>', "0 0 240 700")
def CADERNO(itens=()):
    o = f'<rect x="20" y="20" width="460" height="560" rx="24" fill="#FF8FB8" {L_} stroke-width="13"/><rect x="60" y="44" width="400" height="512" rx="12" fill="#FFFDF0" {L_} stroke-width="8"/>' + "".join(f'<circle cx="42" cy="{y}" r="12" fill="#fff" {L_} stroke-width="6"/>' for y in range(80, 560, 60))
    o += T_(262, 112, "WEIRD THINGS", 46, "#FF5DB1", 9)
    for k, s in enumerate(itens): o += f'<text x="86" y="{186+k*74}" font-family="Luckiest Guy" font-size="42" fill="{C}">{k+1}. {s}</text>'
    return svg(o, "0 0 500 600")
def GELO_C(): return svg(f'<path d="M30 70 L 110 20 L 190 60 V 160 L 110 200 L 30 160 Z" fill="#CFF3FF" {L_} stroke-width="10"/><path d="M30 70 L 110 108 L 190 60 M110 108 V 200" fill="none" {L_} stroke-width="8"/><path d="M110 20 L 190 60 L 110 108 L 30 70 Z" fill="#F2FDFF" {L_} stroke-width="9"/><path d="M50 100 V 146 M66 112 V 130" stroke="#fff" stroke-width="10" stroke-linecap="round"/>', "10 4 200 210")
def ESPATULA(): return svg(f'<rect x="84" y="150" width="32" height="200" rx="14" fill="#2B2340" {L_} stroke-width="9"/><path d="M30 20 H 170 L 156 160 H 44 Z" fill="#C9D3DE" {L_} stroke-width="11"/><path d="M66 46 V 132 M100 46 V 136 M134 46 V 132" stroke="{C}" stroke-width="12" stroke-linecap="round"/>', "0 0 200 360")
def PERNA(barra="#2E4A7A"):
    """A perna do 'chefão': calça azul e tamanco rosa (o da mãe)."""
    return svg(f'<rect x="60" y="-600" width="180" height="880" fill="{barra}" {L_} stroke-width="13"/><path d="M200 -600 H 240 V 280 H 200 Z" fill="#1F2A44" opacity=".5"/><rect x="74" y="270" width="152" height="60" fill="#E8B88F" {L_} stroke-width="11"/><path d="M20 400 Q 20 310 120 310 H 250 Q 300 316 300 400 Z" fill="#FF5DB1" {L_} stroke-width="13"/><path d="M10 396 H 310 V 430 H 10 Z" fill="#fff" {L_} stroke-width="11"/><circle cx="90" cy="356" r="13" fill="#fff"/><circle cx="140" cy="344" r="13" fill="#fff"/><circle cx="190" cy="352" r="13" fill="#fff"/>', "0 -300 320 740")
def COROA_F(): return svg(f'<path d="M20 160 L 8 50 L 60 100 L 100 24 L 140 100 L 192 50 L 180 160 Z" fill="#FFD21F" {L_} stroke-width="10"/><circle cx="100" cy="130" r="13" fill="#E8403A" {L_} stroke-width="5"/>', "0 10 200 160")
def PEGADINHAS(): return svg("".join(f'<ellipse cx="{20+k*34}" cy="{40+(k%2)*26}" rx="11" ry="7" fill="#B5306E"/>' for k in range(10)), "0 0 350 110")
def GOTA_G(): return svg(f'<path d="M100 4 Q 176 96 168 140 Q 158 196 100 196 Q 42 196 32 140 Q 24 96 100 4 Z" fill="#5CC4FF" {L_} stroke-width="9"/><path d="M62 130 Q 64 166 92 174" fill="none" stroke="#E6F8FF" stroke-width="11" stroke-linecap="round"/>')
def MANCHA_K(): return svg(f'<path d="M30 40 Q 80 -10 160 20 Q 260 0 280 70 Q 330 110 270 150 Q 200 190 130 160 Q 40 180 20 110 Q -6 70 30 40 Z" fill="#E8202A" {L_} stroke-width="8"/><ellipse cx="110" cy="56" rx="40" ry="11" fill="#FF7A70"/>', "0 0 320 190")
