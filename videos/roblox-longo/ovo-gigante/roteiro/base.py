# Atalhos da montagem (P, B, R, O, V3...) e a montagem final com zoom de fala. Base: noob-torre/roteiro/montar.py.
import json, os, sys, random
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(RAIZ, "estilos", "roblox-longo", "kit"), os.path.join(RAIZ, "estilos", "roblox-e-se", "kit")]
from longo import VideoLongo, S16, K
from fundos_ovo import *

T = json.load(open("roteiro/tempos.json", encoding="utf-8"))
F = {int(f["id"][1:]): f["palavras"] for f in T}
def W(n, k=0): return F[n][min(k, len(F[n]) - 1)]["t"] - 0.04
def S(n): return W(n, 0)
def E(n): return F[n][-1]["t"] + 0.45
FIM = round(json.load(open("roteiro/offsets.json"))["total"] + 1.1, 2)

def _t(c, dt): return W(*dt) if isinstance(dt, tuple) else c.t0 + dt
def B(quem, x=960, h=760, expr="normal", y=None, entrada="corte", **kw):
    return lambda c, els: els.append(c.boneco(quem, c.t0, c.t1, x=x, y=y or (1000 if h < 700 else 1060), h=h, expr=expr, entrada=entrada, **kw))
def R(quem, expr="normal", x=960, h=900, **kw): return lambda c, els: els.append(c.rosto(quem, c.t0, c.t1, x=x, y=600, h=h, expr=expr, **kw))
def X(quem, expr="serio"): return lambda c, els: els.append(c.close_extremo(quem, c.t0, c.t1, expr=expr))
def O(obj, x, y, w, dt=0, entrada="pop", h=None, ate=None):
    return lambda c, els: els.append(c.objeto(obj() if callable(obj) else obj, _t(c, dt), _t(c, ate) if ate is not None else c.t1, x, y, w, h=h, entrada=entrada))
def DIA(txt, sub, ico, dt=0.3): return lambda c, els: c.cartao_dia(txt, sub, _t(c, dt), icone=ico, dur=max(1.2, c.t1 - _t(c, dt)))
def J(tit, txt, dt=0, tipo="sistema", botao=None, y=240): return lambda c, els: c.janela(tit, txt, _t(c, dt), c.t1, tipo=tipo, botao=botao, y=y)
def ON(txt, x=960, y=300, dt=0, cor="#FFD21F", tam=150, som="bonk"): return lambda c, els: c.onomatopeia(txt, _t(c, dt), x, max(y, 320), cor=cor, tam=tam, som=som)
def NOME(txt, x=960, y=200): return lambda c, els: c.nome(txt, c.t0 + 0.1, c.t1, x, y)
def CNT(rot, de, para, dt=0.15, icone="moeda", y=200): return lambda c, els: c.contador(rot, de, para, c.t0, c.t1, t_conta=_t(c, dt), icone=icone, y=y)
def BARRA(rot, de, para, dt=0.15, direita="", y=220): return lambda c, els: c.barra(rot, de, para, c.t0, c.t1, t_conta=_t(c, dt), y=y, direita=direita)
def CHAT(linhas, comando=None, sistema=None, dt=0.2, y=150): return lambda c, els: c.chat(linhas, c.t0, c.t1, comando=comando, t_cmd=_t(c, dt), sistema=sistema, y=y)
def COM(palavra, dt=0.3): return lambda c, els: c.comentarios(palavra, c.t0, c.t1, t_digita=_t(c, dt), y=170, teclado=False)
def EX(i, dt, expr): return lambda c, els: c.expressao(els[i], _t(c, dt), expr)
def CM(i, dt=0.1): return lambda c, els: c.comemora(els[i], _t(c, dt))
def AC(i, dt=0.1): return lambda c, els: c.acenar(els[i], _t(c, dt))
def PU(i, dt=0.1): return lambda c, els: c.pula(els[i], _t(c, dt))
def BR(i, dt, lado, ang): return lambda c, els: c.braco(els[i], _t(c, dt), lado, ang)
def MV(i, dt, dur, ease="power2.inOut", **p): return lambda c, els: c.mover(els[i], _t(c, dt), dur, ease=ease, **p)
def TR(dt=0, dur=0.3): return lambda c, els: c.tremer(_t(c, dt), dur)
def FL(dt=0, cor="#FFFFFF"): return lambda c, els: c.flash(_t(c, dt), cor, 0.6)
def RE(dt=0.1): return lambda c, els: c.reacao(_t(c, dt))
def PZ(dt): return lambda c, els: c.pulo_zoom(_t(c, dt))
def SOM(dt, nome, vol=0.7): return lambda c, els: c.som(_t(c, dt), nome, vol)
# ---------------- cena 3D (clipes de ../jogo3d em assets/3d)
DUR3 = {'cresce': 8, 'abelha': 7, 'formigas': 7, 'rola': 7.5, 'mar': 7, 'chefe': 7.5, 'zoom': 7, 'volta': 7.5, 'dino': 8, 'come': 6.5, 'cortador': 8}
def V3(nome, ini=0.0, sync=None):
    def f(c, els):
        d = c.t1 - c.t0
        i = max(0.0, sync[0] - (sync[1] - c.t0)) if sync else ini
        i = min(i, max(0.0, DUR3[nome] - d))
        if i + d > DUR3[nome] + 0.01: print(f"AVISO 3D {nome}: plano de {d:.2f}s passa do clipe ({DUR3[nome]}s)")
        c.html.append(f'<video id="{c.id}-v3" class="clip" src="assets/3d/{nome}.mp4" muted playsinline data-start="0" data-duration="{round(d,3)}" '
                      f'data-track-index="9" data-media-start="{round(i,3)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2"></video>')
    return f
J3 = lambda: S16.tela("#000")
PL = []
def P(t, fundo, *pecas, zoom=0.04): PL.append((t, fundo, pecas, zoom))
def P3(t, *pecas): PL.append((t, J3, pecas, 0.0))
def RW(t): PL.append((t, "RW", None, 0))

def RAIOS(c1, c2): return lambda: S16.raios(c1, c2)
OURO, VERDE, ROSAR, AZUL, VERM, LARANJA, CIANO, ROXO, CINZA, TEAL = (RAIOS("#FFD21F", "#FFB000"), RAIOS("#7CD957", "#5BBE3E"), RAIOS("#FF8FB8", "#FF5DB1"),
    RAIOS("#5DB6FF", "#2F8BFF"), RAIOS("#FF6B6B", "#E8403A"), RAIOS("#FFA43A", "#FF7A12"), RAIOS("#7FF3FF", "#36C8FF"), RAIOS("#B58CE8", "#7A3CFF"), RAIOS("#C9C9D9", "#A9A9BE"), RAIOS("#19C2C2", "#13A8A8"))

T_abs = _t
def SPOT(dt=0.1): return lambda c, els: c.spotlight(_t(c, dt), y=520)
def BALAO(txt, x, y, dt=0.05): return lambda c, els: c.balao(txt, _t(c, dt), c.t1, x, y)
def breu(): return S16._svg('<rect width="1920" height="1080" fill="#2A1E5C"/><ellipse cx="960" cy="560" rx="900" ry="460" fill="#4B37A0" opacity=".8"/>', luz=False)
BREU = breu

# ---------------- monta: cada plano vai até o próximo
CORES = {**{w: "vermelho" for w in ("RUN!", "DOWN!", "FINAL", "BOSS!", "BOOM.", "CRUNCH!", "ICEBERG!", "KETCHUP?!", "ketchup", "ketchup.", "Ketchup.", "VROOOOM!", "missing", "teeth.", "hungry.", "STOP!", "crack.", "fire.", "twice.")},
         **{w: "amarelo" for w in ("Robux.", "Robux!", "Robux...", "egg", "egg.", "egg...", "egg!", "gold.", "golden", "LEVEL", "level", "Level", "yellow", "LEMONADE!", "Lemonade!", "chocolate.", "Chocolate", "bee!", "bee.", "BEE!", "bee", "hundred.", "hundred!", "hundred?", "TEN!", "BIG!", "bigger", "bigger.")},
         **{w: "ciano" for w in ("Rewind", "Rewind.", "Rewind's", "back!", "LOOKS", "smaller.", "SHRINKING", "Rebirth", "Rebirth.", "REBIRTH", "tag.", "tag", "SMALL?")},
         **{w: "verde" for w in ("jungle.", "jungle", "JUNGLE!", "GRASS!", "grass", "dinosaur.", "DINOSAUR!", "DINO...", "Unlocked.", "UP!", "MAP!", "map!")},
         **{w: "rosa" for w in ("Nugget", "Nugget!", "Nugget.", "Nugget?", "NUGGET!", "NUGGET.", "nugget.", "NUGGEEEET!", "mountain.", "mountain", "mountain...", "mountain!", "CAKE!", "cake.", "cake?!", "Mom.", "DINNER...", "Dinner!", "dinner.", "dinner?", "frosting!")}}
def montar(titulo):
    global v
    PL.sort(key=lambda p: p[0])
    v = VideoLongo(titulo, FIM, T)
    cenas, sem_hud, PUNCH = [], [], []
    for k, (t0, fundo, pecas, zoom) in enumerate(PL):
        t1 = PL[k + 1][0] if k + 1 < len(PL) else FIM
        if t1 - t0 < 0.15: print("plano curto pulado", round(t0, 2)); continue
        if fundo == "RW":
            cenas.append(v.rewind_cena(f"rw{k}", t0, t1 - t0, list(cenas[-26:]))); sem_hud.append((t0, t1)); continue
        if fundo is J3: sem_hud.append((t0, t1))
        c = v.cena(f"p{k:03d}", t0, t1, fundo(), zoom=zoom); els = []
        for p in pecas: p(c, els)
        cenas.append(c)
        # punch-in do canal 2: plano longo ganha cortes de enquadramento (mais fechado e volta) presos a palavras, ~1 a cada 1,4 s
        if fundo is not J3 and t1 - t0 > 2.4:
            pal = [w["t"] - 0.04 for f in T for w in f["palavras"] if t0 + 1.0 < w["t"] < t1 - 0.7]
            alvo, k, ult = t0 + 1.4, 0, t0
            for p in pal:
                if p >= alvo and p - ult >= 1.0:
                    k += 1; ult = p; alvo = p + 1.4
                    esc, ox = (1.16, ("50%", "45%", "35%", "65%")[k % 4]) if k % 2 else (1.0, "50%")
                    c.js.append(f'tl.set("#{c.id}-pulo",{{scale:{esc},transformOrigin:"{ox} 45%"}},{c.L(p)});'); PUNCH.append(p)

    v.legendas_auto(cores=CORES, fortes=("Poke.", "Ding!", "Tap.", "POP!", "BOOM.", "Punch!", "Kick!", "Bite!", "Gulp.", "Click.", "One.", "Two.", "Three!", "Oops.", "RUN!", "RUUUN!", "VROOOOM!", "CRUNCH!", "ICEBERG!"))
    print("fim", FIM, "· planos", len(cenas), "· punch-ins", len(PUNCH), "· trocas por min", round((len(cenas) + len(PUNCH)) / FIM * 60, 1))
    return PUNCH, sem_hud
def gravar(hud):
    v.gravar(".")
    open("compositions/hud.html", "w", encoding="utf-8").write(hud)
    idx = open("index.html", encoding="utf-8").read()
    host = f'<div id="hudhost" data-composition-id="hud" data-composition-src="compositions/hud.html" data-start="0" data-duration="{FIM}" data-track-index="7" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:35"></div>\n'
    if 'id="hudhost"' not in idx: idx = idx.replace('<div id="legendas"', host + '<div id="legendas"', 1)
    open("index.html", "w", encoding="utf-8").write(idx)
