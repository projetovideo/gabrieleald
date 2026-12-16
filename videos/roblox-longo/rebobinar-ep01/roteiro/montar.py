# Episódio 1 do formato longo (16:9): "What If You Could REWIND Real Life?" (canal RewindKid).
# Rode da pasta do vídeo:  PYTHONUTF8=1 python roteiro/montar.py
# Cada P(...) é um plano: começa na palavra dada e vai até o próximo plano. Peças: B boneco, R close, X close extremo,
# O objeto, REB rebobinar (motivo da premissa), DIA cartão, J janela, ON onomatopeia, e ações EX/CM/MV/TR/FL/RE.
import json, os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "estilos", "roblox-longo", "kit"))
from longo import VideoLongo, S16, K

T = json.load(open("roteiro/tempos.json", encoding="utf-8"))
F = {int(f["id"][1:]): f["palavras"] for f in T}
def W(n, k=0): return F[n][min(k, len(F[n]) - 1)]["t"] - 0.04
def S(n): return W(n, 0)
def E(n): return F[n][-1]["t"] + 0.45
FIM = round(json.load(open("roteiro/offsets.json"))["total"] + 1.1, 2)

# personagem extra só para a foto de 1985 (a Granny criança)
K.P.ELENCO["rewind_girl"] = dict(pele="#F3CBA8", camisa="#19C2C2", calca="#24304A", cabelo="#7A4A26", tipo="rabo", extras=["fone"], estampa="rewind")

# ---------------- objetos desenhados em código
C = "#2B2340"
def svg(corpo, vb="0 0 200 200"): return f'<svg viewBox="{vb}" style="width:100%;height:100%;overflow:visible">{corpo}</svg>'
COPO = svg(f'<path d="M50 30 L150 30 L135 190 L65 190 Z" fill="#FFFFFF" stroke="{C}" stroke-width="8"/><path d="M56 80 L144 80 L135 186 L65 186 Z" fill="#FF9A1F"/><rect x="118" y="0" width="14" height="70" rx="6" fill="#FF5DB1" stroke="{C}" stroke-width="5"/>')
POCA = svg(f'<path d="M10 120 Q 40 60 100 80 Q 170 50 190 110 Q 200 160 120 150 Q 60 175 10 120 Z" fill="#FF9A1F" stroke="{C}" stroke-width="7"/>', "0 40 200 140")
BANDEJA = svg(f'<rect x="10" y="80" width="180" height="40" rx="10" fill="#36C8FF" stroke="{C}" stroke-width="8"/><circle cx="70" cy="70" r="34" fill="#FF6B3B" stroke="{C}" stroke-width="7"/><path d="M45 62 Q 70 40 95 62" fill="none" stroke="#FFD21F" stroke-width="9"/>')
ESPAGUETE = svg("".join(f'<path d="M{20+k*16} 40 Q {30+k*16} 120 {10+k*18} 190" fill="none" stroke="#FFD86B" stroke-width="10" stroke-linecap="round"/>' for k in range(10)) + f'<circle cx="100" cy="40" r="26" fill="#E8403A" stroke="{C}" stroke-width="6"/>')
CAIXA = svg(f'<rect x="20" y="70" width="160" height="120" rx="8" fill="#FF5DB1" stroke="{C}" stroke-width="8"/><rect x="10" y="50" width="180" height="40" rx="8" fill="#FF8FC8" stroke="{C}" stroke-width="8"/><rect x="88" y="50" width="24" height="140" fill="#FFD21F" stroke="{C}" stroke-width="5"/>')
CONSOLE = svg(f'<rect x="10" y="60" width="180" height="90" rx="16" fill="#B9B9C9" stroke="{C}" stroke-width="8"/><rect x="30" y="80" width="80" height="20" rx="6" fill="#4B4B5E"/><circle cx="150" cy="105" r="22" fill="#19C2C2" stroke="{C}" stroke-width="6"/><text x="150" y="114" text-anchor="middle" font-family="Luckiest Guy" font-size="24" fill="{C}">◄◄</text>')
CONSOLE_PO = svg(f'<rect x="10" y="60" width="180" height="90" rx="16" fill="#9A9488" stroke="{C}" stroke-width="8"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#CFC6B4"/>' for x, y in ((40,80),(90,120),(140,75),(170,130),(60,135))) + f'<circle cx="150" cy="105" r="22" fill="#5E8C8C" stroke="{C}" stroke-width="6"/>')
CARTUCHO = svg(f'<rect x="40" y="20" width="120" height="160" rx="10" fill="#4B4B5E" stroke="{C}" stroke-width="8"/><rect x="58" y="40" width="84" height="80" rx="6" fill="#19C2C2" stroke="{C}" stroke-width="5"/><text x="100" y="95" text-anchor="middle" font-family="Luckiest Guy" font-size="40" fill="{C}">◄◄</text><rect x="60" y="150" width="80" height="20" fill="#FFD21F" stroke="{C}" stroke-width="4"/>')
CARTUCHO_INV = svg(f'<g transform="rotate(180 100 100)"><rect x="40" y="20" width="120" height="160" rx="10" fill="#4B4B5E" stroke="{C}" stroke-width="8"/><rect x="58" y="40" width="84" height="80" rx="6" fill="#D6239A" stroke="{C}" stroke-width="5"/><text x="100" y="95" text-anchor="middle" font-family="Luckiest Guy" font-size="40" fill="{C}">◄◄</text></g>')
TORRADA_Q = svg(f'<rect x="30" y="30" width="140" height="140" rx="30" fill="#4A3426" stroke="{C}" stroke-width="8"/><path d="M60 40 Q 70 10 80 40 M120 40 Q 130 0 140 40" fill="none" stroke="#9A9AB0" stroke-width="8"/>')
TORRADA = svg(f'<rect x="30" y="30" width="140" height="140" rx="30" fill="#F3B04B" stroke="{C}" stroke-width="8"/><rect x="50" y="50" width="100" height="100" rx="20" fill="#FFE29A"/>')
GATO = svg(f'<ellipse cx="100" cy="130" rx="80" ry="50" fill="#FF9A1F" stroke="{C}" stroke-width="8"/><circle cx="150" cy="80" r="40" fill="#FF9A1F" stroke="{C}" stroke-width="8"/><path d="M125 50 L130 20 L145 45 M160 45 L175 20 L178 55" fill="#FF9A1F" stroke="{C}" stroke-width="6"/><circle cx="140" cy="78" r="6" fill="{C}"/><circle cx="165" cy="78" r="6" fill="{C}"/>')
PROVA = svg(f'<rect x="30" y="10" width="140" height="180" rx="6" fill="#FFFFFF" stroke="{C}" stroke-width="8"/>' + "".join(f'<line x1="50" y1="{y}" x2="150" y2="{y}" stroke="#C9C9D9" stroke-width="6"/>' for y in range(60, 180, 24)) + f'<text x="100" y="60" text-anchor="middle" font-family="Luckiest Guy" font-size="56" fill="#E8403A">100</text>')
def SORVETE(n): return svg(f'<path d="M70 120 L130 120 L100 195 Z" fill="#E9A76B" stroke="{C}" stroke-width="7"/>' + "".join(f'<circle cx="100" cy="{100-k*42}" r="34" fill="{("#FF8FB8","#FFFFFF","#8A5A3C")[k%3]}" stroke="{C}" stroke-width="7"/>' for k in range(n)), "0 -60 200 260")
VULCAO = svg(f'<path d="M20 190 L80 70 L120 70 L180 190 Z" fill="#8A5A3C" stroke="{C}" stroke-width="8"/><path d="M80 70 Q 100 -10 120 70" fill="#FF3B3B" stroke="{C}" stroke-width="6"/>')
ONIBUS = svg(f'<rect x="10" y="40" width="380" height="140" rx="20" fill="#FFD21F" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="{30+k*80}" y="60" width="60" height="50" rx="6" fill="#9FDBFF" stroke="{C}" stroke-width="5"/>' for k in range(4)) + f'<circle cx="90" cy="185" r="26" fill="#2B2340"/><circle cx="310" cy="185" r="26" fill="#2B2340"/>', "0 0 400 220")
CONTROLE = svg(f'<path d="M30 80 Q 30 40 70 40 L130 40 Q 170 40 170 80 L175 140 Q 170 170 140 150 L120 130 L80 130 L60 150 Q 30 170 25 140 Z" fill="#FFD21F" stroke="{C}" stroke-width="8"/><circle cx="135" cy="80" r="10" fill="#E8403A"/><circle cx="155" cy="100" r="10" fill="#36C8FF"/><rect x="55" y="75" width="40" height="12" fill="{C}"/><rect x="69" y="61" width="12" height="40" fill="{C}"/>')
PIZZA = svg(f'<path d="M100 20 L180 170 Q 100 200 20 170 Z" fill="#F3B04B" stroke="{C}" stroke-width="8"/><path d="M100 50 L160 160 Q 100 180 40 160 Z" fill="#E8403A"/><circle cx="100" cy="120" r="14" fill="#B3261E"/><circle cx="80" cy="150" r="12" fill="#B3261E"/>')
GUARDANAPOS = svg(f'<rect x="40" y="60" width="120" height="100" fill="#FFFFFF" stroke="{C}" stroke-width="7"/><path d="M40 60 L100 30 L160 60" fill="#F2F2F7" stroke="{C}" stroke-width="6"/>')
LIXEIRA = svg(f'<path d="M40 50 L160 50 L145 195 L55 195 Z" fill="#7A8A99" stroke="{C}" stroke-width="8"/><rect x="25" y="30" width="150" height="26" rx="8" fill="#8E9DAD" stroke="{C}" stroke-width="7"/>' + "".join(f'<line x1="{x}" y1="70" x2="{x-4}" y2="180" stroke="{C}" stroke-width="5"/>' for x in (80, 100, 120)))
RAIO = svg(f'<path d="M120 0 L40 110 L95 110 L70 200 L160 80 L105 80 Z" fill="#FFF36B" stroke="{C}" stroke-width="7"/>')
FAISCA = svg(f'<path d="M100 0 L120 80 L200 100 L120 120 L100 200 L80 120 L0 100 L80 80 Z" fill="#FFF36B" stroke="{C}" stroke-width="6"/>')
TROFEU = svg(f'<path d="M50 20 L150 20 L140 100 Q 100 140 60 100 Z" fill="#FFD21F" stroke="{C}" stroke-width="8"/><rect x="85" y="120" width="30" height="40" fill="#FFD21F" stroke="{C}" stroke-width="7"/><rect x="55" y="160" width="90" height="30" rx="6" fill="#8A5A3C" stroke="{C}" stroke-width="7"/><g transform="translate(62 32) scale(.38)">{CONTROLE[CONTROLE.find(">")+1:-6]}</g>')
PARAFUSO = svg(f'<rect x="80" y="30" width="40" height="140" rx="6" fill="#B9B9C9" stroke="{C}" stroke-width="7"/><rect x="60" y="20" width="80" height="30" rx="6" fill="#D9D9E3" stroke="{C}" stroke-width="7"/>' + "".join(f'<line x1="80" y1="{y}" x2="120" y2="{y+10}" stroke="{C}" stroke-width="4"/>' for y in range(70, 170, 20)))
CADARCO = svg(f'<path d="M20 120 Q 60 60 100 120 T 180 120" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round"/><path d="M20 120 Q 60 60 100 120 T 180 120" fill="none" stroke="{C}" stroke-width="4" stroke-dasharray="2 14"/>')
CORACAO = svg(f'<path d="M100 180 Q 10 110 30 60 Q 60 10 100 60 Q 140 10 170 60 Q 190 110 100 180 Z" fill="#FF5DB1" stroke="{C}" stroke-width="8"/>')
def FOTO():
    return (f'<div style="width:100%;height:100%;background:#F4ECD8;border:6px solid {C};padding:22px 22px 70px;transform:rotate(-4deg);box-shadow:0 12px 0 rgba(0,0,0,.3)">'
            f'<div style="width:100%;height:100%;background:#9FDBFF;filter:sepia(.55);overflow:hidden">{K.P.rosto("rewind_girl", "fotog", "feliz", None, "tablet")}</div>'
            f'<div style="font:400 44px/1 Luckiest Guy;color:{C};text-align:center;margin-top:12px">1985</div></div>')
def CEL(): return K.celular(cor_tela="#36C8FF", like=False)

# ---------------- peças: cada uma devolve uma função que recebe a cena e a lista de elementos dela
def _t(c, dt): return W(*dt) if isinstance(dt, tuple) else c.t0 + dt
def B(quem, x=960, h=760, expr="normal", y=None, entrada="corte", **kw):
    return lambda c, els: els.append(c.boneco(quem, c.t0, c.t1, x=x, y=y or (1000 if h < 700 else 1060), h=h, expr=expr, entrada=entrada, **kw))
def BT(quem, dt, x=960, h=760, expr="normal", entrada="pop", **kw):
    return lambda c, els: els.append(c.boneco(quem, _t(c, dt), c.t1, x=x, y=1000 if h < 700 else 1060, h=h, expr=expr, entrada=entrada, **kw))
def R(quem, expr="normal", x=960, h=900, **kw):
    return lambda c, els: els.append(c.rosto(quem, c.t0, c.t1, x=x, y=600, h=h, expr=expr, **kw))
def X(quem, expr="serio"):
    return lambda c, els: els.append(c.close_extremo(quem, c.t0, c.t1, expr=expr))
def O(obj, x, y, w, dt=0, entrada="pop", h=None, ate=None):
    return lambda c, els: els.append(c.objeto(obj() if callable(obj) else obj, _t(c, dt), _t(c, ate) if ate is not None else c.t1, x, y, w, h=h, entrada=entrada))
def REB(dt=0): return lambda c, els: c.rebobina(_t(c, dt))
def SP(x=960, y=420): return lambda c, els: c.spotlight(c.t0, x=x, y=y)
def DIA(txt, sub, ico, dt=0.4): return lambda c, els: c.cartao_dia(txt, sub, _t(c, dt), icone=ico, dur=max(1.2, c.t1 - _t(c, dt)))
def J(tit, txt, dt=0, tipo="sistema", botao=None, y=240): return lambda c, els: c.janela(tit, txt, _t(c, dt), c.t1, tipo=tipo, botao=botao, y=y)
def ON(txt, x, y, dt=0, cor="#FFD21F", tam=130, som="bonk"): return lambda c, els: c.onomatopeia(txt, _t(c, dt), x, y, cor=cor, tam=tam, som=som)
def NOME(txt, x=960, y=200): return lambda c, els: c.nome(txt, c.t0 + 0.15, c.t1, x, y)
def MULT(n=22, y0=880, y1=1080, seed=1): return lambda c, els: c.multidao(c.t0, c.t1, n=n, y0=y0, y1=y1, seed=seed, h0=220, h1=380)
def EX(i, dt, expr): return lambda c, els: c.expressao(els[i], _t(c, dt), expr)
def CM(i, dt=0.1): return lambda c, els: c.comemora(els[i], _t(c, dt))
def AC(i, dt=0.1): return lambda c, els: c.acenar(els[i], _t(c, dt))
def PU(i, dt=0.1): return lambda c, els: c.pula(els[i], _t(c, dt))
def BR(i, dt, lado, ang): return lambda c, els: c.braco(els[i], _t(c, dt), lado, ang)
def MV(i, dt, dur, ease="power2.inOut", **p): return lambda c, els: c.mover(els[i], _t(c, dt), dur, ease=ease, **p)
def CAI(i, dt): return lambda c, els: c.cai(els[i], _t(c, dt))
def TR(dt=0, dur=0.3): return lambda c, els: c.tremer(_t(c, dt), dur)
def FL(dt=0, cor="#FFFFFF"): return lambda c, els: c.flash(_t(c, dt), cor, 0.6)
def RE(dt=0.1): return lambda c, els: c.reacao(_t(c, dt))
def SOM(dt, nome, vol=0.7): return lambda c, els: c.som(_t(c, dt), nome, vol)

PL = []
def P(t, fundo, *pecas, zoom=0.03): PL.append((t, fundo, pecas, zoom))
def RW(t, desde): PL.append((t, "RW", desde, 0))

fa, co, rf, qn, qd = S16.fachada, S16.cozinha, S16.refeitorio, lambda: S16.quarto(True), lambda: S16.quarto(False)
pa, ar, ru, tv, sl, au, lv, pz = S16.palco, S16.arena, S16.rua, S16.tv, S16.sala, S16.sala_aula, S16.jogo_lava, S16.pizzaria
TEAL = lambda: S16.raios("#19C2C2", "#13A8A8")

# ═════════ 01 · What if you could rewind real life? (trailer)
P(S(1), fa, B("rewind", h=560))
P(W(1, 4), co, R("rewind", "confiante"), REB((1, 5)))
P(S(2), TEAL, O(lambda: f'<div style="transform:scale(1.6);transform-origin:50% 0">{K.relogio("0:10")}</div>', 960, 250, 300), SOM(0, "tique"))
P(W(2, 2), fa, B("rewind", h=760, expr="feliz", segura="celular"), CM(0, (2, 4)))
P(S(3), co, B("rewind", x=760, h=820, expr="espanto"), O(COPO, 1100, 520, 120, entrada="corte", ate=(4, 0)), MV(1, 0.1, 0.25, ease="power2.in", rotation=100, x=60, y=380),
  O(POCA, 1180, 930, 300, dt=0.35, entrada="corte", ate=(4, 0)), REB((4, 0)), O(COPO, 1100, 520, 120, dt=(4, 1), entrada="corte"), EX(0, (4, 0), "confiante"))
P(S(5), rf, B("rewind", x=700, h=820, expr="feliz"), B("mia", x=1220, h=800, espelhar=True), EX(1, (5, 3), "espanto"), EX(0, (5, 3), "triste"))
P(S(6), rf, R("rewind", "confiante"), REB(0))
P(S(7), co, R("mom", "raiva"), TR((7, 2)))
P(W(8, 0), co, R("mom", "raiva"), REB(0))
P(W(8, 1), co, R("mom", "espanto"), REB(0))
P(W(8, 2), co, R("mom", "tonto"), REB(0))
P(S(9), pa, B("rewind", x=640, h=700, expr="confiante", y=900), B("inverted", x=1280, h=700, expr="raiva", y=900, entrada="direita"))
P(W(9, 6), lambda: pa(5), B("rewind", h=620, expr="gargalhada", y=880), CM(0), O(TROFEU, 1250, 420, 200, dt=0.15), RE(0.1))
P(S(10), ar, B("granny", x=820, h=820, expr="estrela", chapeu="headset"), B("rewind", x=1260, h=760, expr="feliz"), CM(0, (10, 2)))
P(S(11), pz, B("oops", x=1300, h=620, expr="normal"), EX(0, (11, 7), "espanto"))
P(W(11, 8), lambda: pz(False), B("oops", x=1380, h=640, expr="grito"), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), MV(1, 0, 0.6, ease="power2.in", y=360, rotation=20), REB((11, 10)))
P(S(12), qn, B("rewind", x=1120, h=560, expr="triste", y=900), SP(1120, 650))
P(S(13), qn, R("rewind", "triste"))
P(S(14), qn, X("rewind", "serio"), zoom=0.0)
RW(E(14) + 0.05, "trailer")

# ═════════ 02 · Everything goes wrong
P(S(15), fa, B("rewind", h=620, expr="feliz"), AC(0), NOME("REWIND KID", 960, 230))
P(S(16), fa, R("rewind", "confiante"))
P(S(17), rf, B("rewind", x=640, h=760), O(BANDEJA, 820, 640, 230, entrada="corte"), B("oops", x=1300, h=740, expr="feliz"))
P(W(17, 6), rf, B("rewind", x=640, h=760, expr="espanto"), B("oops", x=1300, h=740, expr="feliz"), BR(1, 0.3, "d", -120))
P(S(18), rf, R("oops", "espanto"))
P(S(19), rf, B("oops", h=760, expr="feliz"), NOME("OOPS", 960, 200))
P(W(19, 5), rf, B("oops", h=760, expr="grito"), MV(0, 0.1, 0.3, ease="power2.in", rotation=-70, x=-120, y=120), SOM(0.35, "bonk"))
P(W(19, 7), rf, O(BANDEJA, 500, 700, 260, entrada="corte"), MV(0, 0, 0.6, ease="power1.out", x=900, y=-520, rotation=540), SOM(0, "whoosh"))
P(W(19, 9), rf, R("rewind", "espanto"), O(ESPAGUETE, 960, 60, 300, entrada="cai"))
P(W(19, 10), rf, *[B(q, x=x, h=640, expr=e) for q, x, e in (("mia", 420, "espanto"), ("rewind", 820, "triste"), ("oops", 1220, "tonto"), ("glitch", 1580, "gargalhada"))],
  *[O(ESPAGUETE, x, 330, 170, dt=0.06 * k, entrada="cai") for k, x in enumerate((420, 820, 1220, 1580))])
P(S(20), au, B("oops", x=760, h=760, expr="feliz"), O(VULCAO, 1220, 560, 260), ON("BOOM!", 1220, 420, dt=(20, 6), cor="#FF6B3B", som="boom"), EX(0, (20, 6), "grito"), TR((20, 6)))
P(S(21), ru, O(ONIBUS, 900, 560, 700, entrada="corte"), B("oops", x=1320, h=700, expr="chorando"), BR(0, 0.2, "e", -90))
P(S(22), rf, R("mia", "serio"))
P(S(23), rf, B("mia", h=760, expr="normal"), NOME("MIA", 960, 200), O(CORACAO, 1300, 300, 120, dt=(23, 5)))
P(W(23, 5), rf, R("rewind", "feliz"), O(CORACAO, 1350, 200, 140, dt=0.2), O(CORACAO, 600, 260, 100, dt=0.35))
P(S(24), rf, B("rewind", x=700, h=800, expr="normal"), B("mia", x=1220, h=800, espelhar=True), ON("4", 960, 240, dt=(24, 6), cor="#36C8FF"))
P(S(25), rf, R("rewind", "espanto"), EX(0, (25, 1), "triste"), EX(0, (25, 3), "chorando"))
P(S(26), pa, B("inverted", h=760, expr="confiante", entrada="cai"), NOME("INVERTED REWIND", 960, 190))
P(S(27), pa, R("inverted", "confiante"))
P(S(28), pa, B("inverted", x=760, h=740, expr="confiante"), BT("glitch", 0.2, x=1220, h=700, expr="gargalhada"), NOME("GLITCH", 1220, 230))
P(S(29), pa, R("glitch", "gargalhada"), TR(0.3))

# ═════════ 03 · Granny's old console
P(S(30), sl, B("rewind", x=960, h=760, expr="feliz"), O(lambda: K.emoji("🎂", 180), 1350, 640, 200), SOM(0, "yay", 0.5))
P(S(31), sl, B("granny", x=760, h=780, expr="feliz"), O(CAIXA, 1150, 560, 240, dt=0.2))
P(W(31, 5), sl, O(CONSOLE_PO, 960, 320, 520, entrada="pop"), ON("?", 1300, 260, dt=0.5, cor="#FFFFFF", som=None))
P(S(32), sl, R("granny", "feliz"))
P(S(33), sl, X("granny", "confiante"), zoom=0.0)
P(S(34), qn, B("rewind", x=1100, h=600, expr="normal", y=960), O(FAISCA, 520, 300, 220, dt=(34, 4)), FL((34, 4), "#FFF36B"), ON("ZZAP!", 640, 220, dt=(34, 4), cor="#FFF36B", tam=120, som="boom"))
P(S(35), tv, zoom=0.05)
P(S(36), tv, J("◄◄ REWIND UNLOCKED", "Hold to go back 10 seconds", dt=0, botao="START"), REB((36, 1)), zoom=0.05)

# ═════════ 04 · It actually WORKS
P(S(37), co, B("rewind", h=700, expr="confiante", segura="celular"))
P(S(38), co, B("rewind", x=760, h=820, expr="confiante"), O(COPO, 1100, 520, 120, entrada="corte"), BR(0, (38, 4), "d", -60), MV(1, (38, 4), 0.3, ease="power2.in", rotation=110, x=80, y=380))
P(S(39), co, O(POCA, 960, 640, 520, entrada="corte"), ON("SPLASH!", 960, 380, cor="#FF9A1F"))
P(W(39, 2), co, X("rewind", "serio"), zoom=0.0)
P(S(40), co, B("rewind", x=760, h=820, expr="espanto"), O(POCA, 1180, 930, 300, entrada="corte", ate=(40, 4)), REB((40, 4)), RE((40, 5)))
P(S(41), co, O(COPO, 960, 260, 300, entrada="cai"))
P(S(42), co, R("rewind", "estrela"), RE(0.2), ON("IT WORKED!", 960, 200, dt=0.4, cor="#3BE03B", som="yay"))
P(S(43), co, B("dad", x=1100, h=800), O(TORRADA_Q, 700, 500, 220, dt=(43, 6)), REB((43, 7)))
P(W(43, 8), co, O(TORRADA, 960, 300, 360), B("dad", x=1400, h=760, expr="feliz"))
P(S(44), co, R("dad", "feliz"))
P(S(45), co, B("mom", x=760, h=800), O(GATO, 1150, 860, 220), EX(0, (45, 3), "espanto"), REB((45, 5)))
P(W(45, 6), co, B("mom", x=760, h=800, expr="feliz"), O(GATO, 1150, 860, 220), MV(1, 0.2, 0.4, x=500))
P(S(46), TEAL, R("rewind", "confiante", x=600), O(CONSOLE, 1350, 420, 360, dt=(46, 5)))
P(W(46, 8), fa, B("rewind", h=620), REB(0.1), ON("◄◄ 10s", 960, 230, dt=0.3, cor="#19E0E0", som=None))
P(S(47), rf, *[B(q, x=x, h=620, expr="normal") for q, x in (("mom", 380), ("dad", 760), ("mia", 1160), ("oops", 1540))], REB((47, 1)))
P(W(47, 2), rf, R("rewind", "confiante"))
P(S(48), rf, X("rewind", "serio"), zoom=0.0)
P(S(49), co, R("glitch", "tonto"), O(lambda: K.emoji("🥣", 160), 1400, 700, 200), RE((49, 2)))

# ═════════ 05 · Day 1: Rewind everything
P(S(50), fa, B("rewind", h=620, expr="estrela"), DIA("DAY ONE", "REWIND EVERYTHING", "1", dt=0.35))
P(S(51), fa, R("rewind", "gargalhada"), REB((51, 1)))
P(S(52), au, B("rewind", x=700, h=800, expr="espanto"), O(PROVA, 1200, 440, 240, dt=(52, 3)), EX(0, (52, 4), "confiante"))
P(W(52, 7), au, B("rewind", x=700, h=800, expr="confiante"), REB(0), O(PROVA, 1200, 400, 260, dt=(52, 10)), ON("100", 1300, 340, dt=(52, 10), cor="#3BE03B", som="ding"))
P(S(53), ru, B("rewind", x=760, h=700, expr="triste"), B("oops", x=1200, h=700, expr="gargalhada"), REB((53, 6)))
P(W(53, 7), ru, B("rewind", x=760, h=700, expr="estrela"), CM(0, 0.1), B("oops", x=1200, h=700, expr="espanto"))
P(S(54), ru, B("rewind", x=860, h=760, expr="chorando"), O(SORVETE(1), 1250, 900, 140, dt=(54, 6)), REB((54, 8)))
P(W(54, 9), ru, O(SORVETE(1), 960, 380, 220, entrada="pop"))
P(W(54, 11), ru, O(SORVETE(2), 960, 300, 220, entrada="pop"))
P(W(54, 13), ru, O(SORVETE(3), 960, 220, 220, entrada="pop"), RE(0.1))
P(S(55), co, R("mom", "raiva"), TR((55, 2)))
P(S(56), qd, B("rewind", x=960, h=760, expr="confiante"), REB(0), O(CEL, 1300, 700, 150, dt=(56, 4), h=285, entrada="cai"))
P(S(57), qd, R("mom", "espanto"), EX(0, (57, 1), "feliz"))
P(S(58), rf, B("rewind", x=700, h=800, expr="feliz"), B("mia", x=1220, h=800, espelhar=True))
P(S(59), rf, R("mia", "espanto"), O(ESPAGUETE, 1300, 400, 140, dt=(59, 4)), REB((59, 5)))
P(S(60), rf, R("mia", "raiva"), ON("ATCHOO!", 960, 240, dt=(60, 3), cor="#7ED957"), REB((60, 6)))
P(S(61), rf, B("rewind", x=700, h=800, expr="confiante"), B("mia", x=1220, h=800, expr="feliz", espelhar=True), O(CORACAO, 1220, 240, 120, dt=(61, 3)))
P(S(62), rf, R("mia", "feliz"))
P(S(63), rf, R("rewind", "confiante"), ON("x10", 1350, 250, dt=(63, 2), cor="#19E0E0", som=None))
P(S(64), rf, B("glitch", x=960, h=760, expr="espanto"), O(lambda: K.emoji("🍴", 120), 1150, 600, 130, dt=(64, 4), entrada="cai"))
P(S(65), rf, R("glitch", "grito"), TR((65, 4)), RE((65, 4)))
P(S(66), rf, R("inverted", "serio"))

# ═════════ 06 · Day 2: Granny's big tournament
P(S(67), ar, B("granny", x=760, h=700, expr="feliz"), B("rewind", x=1160, h=660, expr="feliz"), DIA("DAY TWO", "GRANNY'S BIG TOURNAMENT", "2", dt=0.35))
P(S(68), ar, O(TROFEU, 960, 220, 420), ON("GOLDEN CONTROLLER CUP", 960, 160, dt=(68, 3), cor="#FFD21F", tam=80, som="fanfarra"))
P(S(69), ar, B("granny", x=760, h=780, expr="normal"), B("rewind", x=1160, h=740, expr="feliz"))
P(W(69, 5), ar, R("granny", "normal"), MULT(16, 960, 1080))
P(S(70), ar, B("inverted", x=760, h=760, expr="confiante"), B("glitch", x=1180, h=720, expr="gargalhada"))
P(S(71), ar, R("inverted", "confiante"))
P(S(72), ar, R("granny", "espanto"))
P(S(73), lv, B("granny", x=480, h=420, y=560, expr="grito"), MV(0, (73, 4), 0.5, ease="power2.in", y=420), REB((73, 7)))
P(S(74), lv, B("granny", x=880, h=420, y=520, expr="grito"), MV(0, (74, 4), 0.5, ease="power2.in", y=460), REB((74, 5)))
P(S(75), ar, R("rewind", "confiante"), ON("JUMP!", 1350, 260, dt=(75, 7), cor="#36C8FF", som="pop"))
P(S(76), lv, B("granny", x=1240, h=420, y=520, expr="feliz"), MULT(14, 980, 1080), EX(0, (76, 6), "serio"))
P(S(77), ar, R("granny", "serio"))
P(S(78), ar, B("rewind", h=760, expr="normal"), O(CONSOLE, 1250, 640, 200), ON("NO REWIND", 960, 220, dt=(78, 6), cor="#FF3B3B", tam=90, som=None))
P(S(79), ar, R("granny", "confiante", chapeu="headset"), ON("CRACK!", 1400, 300, dt=(79, 4), cor="#FFFFFF", tam=90))
P(S(80), lv, B("granny", x=480, h=420, y=520, expr="confiante", chapeu="headset"), MV(0, 0.1, 1.2, ease="none", x=1200, y=-60), SOM(0.1, "whoosh"))
P(W(80, 2), ar, O(lambda: K.relogio("0:11"), 960, 260, 300), FL(0))
P(S(81), ar, MULT(30, 700, 1080, seed=7), SP(960, 400))
P(S(82), ar, R("glitch", "estrela"), RE(0.1))
P(S(83), ar, R("granny", "feliz", chapeu="headset"), O(TROFEU, 1450, 420, 220, dt=0.3))
P(S(84), ar, R("rewind", "serio"))

# ═════════ 07 · Day 3: The reaction battle
P(S(85), pa, B("rewind", x=640, h=700, expr="normal", y=900), B("inverted", x=1280, h=700, expr="confiante", y=900), DIA("DAY THREE", "THE REACTION BATTLE", "3", dt=0.35))
P(S(86), pa, B("inverted", h=760, expr="confiante"), MULT(26, 960, 1080, seed=3))
P(S(87), pa, R("inverted", "confiante"), ON("NOOB", 1400, 300, dt=(87, 5), cor="#F5CD30", tam=110))
P(S(88), tv, ON("3", 960, 540, dt=(88, 5), cor="#FFFFFF", tam=240, som="tique"), zoom=0.05)
P(W(88, 6), tv, ON("2", 960, 540, cor="#FFFFFF", tam=240, som="tique"), zoom=0.05)
P(W(88, 7), tv, ON("1", 960, 540, cor="#FF3B3B", tam=240, som="tique"), zoom=0.05)
P(S(89), pa, B("inverted", x=1100, h=760, expr="gargalhada"), CM(0), B("rewind", x=600, h=700, expr="triste"), REB((89, 2)))
P(S(90), pa, B("inverted", x=1100, h=760, expr="gargalhada"), CM(0), B("rewind", x=600, h=700, expr="raiva"), REB((90, 3)))
P(S(91), pa, X("inverted", "serio"), zoom=0.0)
P(W(91, 6), pa, X("inverted", "dormindo"), zoom=0.0)
P(S(92), pa, R("rewind", "confiante"), ON("TRY 47", 1400, 260, cor="#19E0E0", tam=90, som=None), RE((92, 5)), FL((92, 5)))
P(S(93), pa, B("rewind", h=700, expr="gargalhada", y=900), CM(0), MULT(30, 920, 1080, seed=5), SOM(0, "yay"))
P(W(93, 4), pa, B("inverted_noob", h=760, expr="chorando"), ON("NOOB!", 960, 200, dt=0.3, cor="#F5CD30"))
P(S(94), pa, R("inverted_noob", "raiva"))
P(S(95), pa, R("glitch", "grito"), TR(0.1), ON("47!", 1400, 260, dt=(95, 4), cor="#FF3B3B", tam=150))
P(S(96), pa, B("glitch", x=960, h=700, expr="chorando", y=900), MULT(26, 920, 1080, seed=8), SP(960, 500))

# ═════════ 08 · Forty-seven tries
P(S(97), qn, B("rewind", x=1120, h=560, expr="serio", y=900), SP(1120, 650))
P(S(98), rf, B("oops", x=960, h=760, expr="gargalhada"), O(lambda: K.emoji("😐", 140), 1400, 300, 160, dt=0.6))
P(S(99), rf, R("mia", "gargalhada"), ON("x12", 1400, 260, dt=(99, 6), cor="#19E0E0", som=None))
P(S(100), sl, B("dad", x=700, h=800, expr="feliz"), B("rewind", x=1220, h=780, expr="confiante"), O(CONTROLE, 960, 760, 140), REB((100, 7)))
P(S(101), sl, B("dad", x=700, h=800, expr="dormindo"), B("rewind", x=1220, h=780, expr="espanto"), ON("WINNER!", 700, 200, dt=(101, 3), cor="#FFD21F", som="fanfarra"))
P(S(102), sl, R("dad", "feliz"))
P(S(103), sl, B("dad", x=700, h=800, expr="gargalhada"), CM(0, 0.2), B("rewind", x=1220, h=780, expr="serio"))
P(W(103, 9), sl, R("rewind", "serio"))
P(S(104), qn, R("mia", "serio", x=600), O(CEL, 1350, 300, 260, h=494))
P(S(105), qn, X("rewind", "triste"), zoom=0.0)

# ═════════ 09 · Day 4: Pizza day
P(S(106), pz, *[B(q, x=x, h=560, expr="feliz") for q, x in (("mom", 300), ("dad", 560), ("granny", 820), ("rewind", 1080), ("mia", 1560))], DIA("DAY FOUR", "PIZZA DAY", "4", dt=0.35))
P(S(107), pz, *[B(q, x=x, h=600, expr="feliz") for q, x in (("mom", 260), ("dad", 520), ("granny", 780), ("rewind", 1040), ("mia", 1560))], BT("oops", (107, 8), x=1760, h=600, expr="feliz"))
P(S(108), pz, O(S16.PLACA_PIZZA, 1380, 120, 420, entrada="corte"), MV(0, 0, 1.5, ease="sine.inOut", rotation=6), SOM((108, 5), "alarme", 0.3))
P(S(109), pz, R("oops", "feliz"), O(GUARDANAPOS, 1400, 620, 200))
P(S(110), lambda: pz(False), O(S16.PLACA_PIZZA, 1380, 120, 380, entrada="corte"), B("oops", x=1300, h=620, expr="feliz"), MV(1, 0.2, 0.3, rotation=10))
P(S(111), pz, O(PARAFUSO, 960, 280, 300, entrada="corte"), MV(0, (111, 1), 0.5, ease="power2.in", y=500, rotation=180), ON("CREAK!", 960, 200, cor="#FF9A1F", som="bonk"))
P(S(112), lambda: pz(False), B("oops", x=1380, h=640, expr="feliz"), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), MV(1, (112, 3), 0.7, ease="power2.in", y=360, rotation=20), EX(0, (112, 5), "grito"))
P(S(113), pz, X("rewind", "grito"), REB(0.15), TR(0.1), zoom=0.0)

# ═════════ 10 · The sign
P(S(114), lambda: pz(False), B("rewind", x=700, h=700, expr="grito"), B("oops", x=1380, h=640, expr="espanto"), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"))
P(S(115), lambda: pz(False), B("oops", x=1380, h=640, expr="espanto"), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), MV(0, (115, 2), 0.3, ease="power2.in", rotation=-40, y=80), O(CADARCO, 1380, 960, 200, dt=(115, 3)))
P(S(116), lambda: pz(False), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), MV(0, 0, 0.5, ease="power2.in", y=420, rotation=20), REB((116, 3)))
P(S(117), lambda: pz(False), B("rewind", x=500, h=700, expr="grito"), MV(0, (117, 1), 0.8, ease="power1.in", x=500), B("oops", x=1380, h=640, expr="espanto"), REB((117, 3)))
P(W(118, 1), lambda: pz(False), B("rewind", x=1150, h=700, expr="grito"), B("oops", x=1380, h=640, expr="espanto"), O(GUARDANAPOS, 1400, 860, 160, dt=(118, 7), entrada="cai"), REB((118, 12)))
P(S(119), lambda: pz(False), R("rewind", "raiva"), REB(0))
P(W(119, 1), lambda: pz(False), R("rewind", "chorando"), REB(0))
P(W(119, 2), lambda: pz(False), X("rewind", "grito"), REB(0), zoom=0.0)
P(S(120), pz, O(S16.PLACA_PIZZA, 1380, 120, 420, entrada="corte"), MV(0, 0, 0.4, ease="sine.inOut", rotation=14), TR((120, 5)))
P(S(121), pz, R("mom", "grito"))
P(W(121, 2), pz, R("mia", "chorando"))
P(W(121, 6), pz, B("dad", h=760, expr="espanto"), O(PIZZA, 1200, 560, 160, entrada="corte"), MV(1, 0.1, 0.4, ease="power2.in", y=420, rotation=90))
P(S(122), pz, X("rewind", "chorando"), zoom=0.0)
P(S(123), pz, O(CONSOLE, 960, 300, 600, entrada="corte"), SOM((123, 7), "alarme"), TR((123, 7)))
P(S(124), tv, J("BATTERY 1%", "Last rewind today", dt=0, tipo="alerta"), zoom=0.05)
P(S(125), pz, R("rewind", "serio"), SP(960, 450))

# ═════════ 11 · The last rewind
P(S(126), pz, X("rewind", "dormindo"), zoom=0.0)
P(W(126, 4), TEAL, *[O(S16.PLACA_PIZZA, 260 + k * 350, 380, 240, dt=0.06 * k) for k in range(5)], ON("x9", 960, 200, dt=0.4, cor="#FFFFFF", som=None))
P(S(127), ru, O(PARAFUSO, 600, 320, 260, entrada="corte"), O(ONIBUS, 1300, 560, 600, dt=(127, 4), entrada="esquerda"), SOM((127, 5), "alarme", 0.4))
P(S(128), lambda: pz(False), O(CADARCO, 960, 500, 600, entrada="corte"), ON("LEFT", 960, 260, dt=(128, 7), cor="#36C8FF", som=None))
P(S(129), lambda: pz(False), O(lambda: K.relogio("0:03"), 960, 260, 300), ON("NAPKINS", 960, 760, dt=(129, 8), cor="#FFFFFF", tam=90, som=None))
P(S(130), pz, R("rewind", "confiante"), REB((130, 1)))
P(S(131), lambda: pz(False), B("oops", x=1380, h=640, expr="feliz"), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), O(GUARDANAPOS, 1550, 620, 140))
P(S(132), lambda: pz(False), O(CADARCO, 960, 520, 500, entrada="corte"), ON("3", 400, 300, cor="#FFD21F", tam=200, som="tique"), B("rewind", x=1350, h=700, expr="confiante"))
P(S(133), lambda: pz(False), ON("2", 400, 300, cor="#FFD21F", tam=200, som="tique"), B("oops", x=1380, h=640, expr="grito"), MV(0, 0.2, 0.6, ease="power2.out", x=-620, rotation=-20), SOM(0.2, "whoosh"))
P(S(134), lambda: pz(False), ON("1", 400, 300, cor="#FF3B3B", tam=200, som="tique"), B("dad", x=760, h=760, expr="espanto"), BT("oops", 0.3, x=860, h=600, expr="tonto", entrada="esquerda"))
P(S(135), lambda: pz(False), O(S16.PLACA_PIZZA, 1380, 100, 330, entrada="corte"), MV(0, 0, 0.45, ease="power3.in", y=560, rotation=30), ON("CRASH!", 1380, 300, dt=0.45, cor="#FF3B3B", som="boom"), TR(0.45, 0.4))
P(S(136), lambda: pz(False), *[B(q, x=x, h=580, expr="espanto") for q, x in (("mom", 300), ("dad", 560), ("oops", 760), ("granny", 1020), ("mia", 1260))], B("rewind", x=1520, h=580, expr="serio"))
P(S(137), pz, R("mom", "chorando"))
P(S(138), pz, R("rewind", "serio", x=700), O(CONSOLE, 1350, 600, 300, dt=(138, 4)), ON("0", 1350, 420, dt=(138, 11), cor="#FF3B3B", som="plim"))
P(S(139), pz, B("oops", x=900, h=780, expr="chorando"), B("rewind", x=1100, h=780, expr="tonto"), O(CORACAO, 1000, 200, 140, dt=0.3))
P(S(140), pz, R("oops", "chorando"))
P(S(141), pz, X("rewind", "serio"), zoom=0.0)
P(W(141, 10), pz, R("oops", "feliz"), ON("0", 1400, 260, dt=0.2, cor="#3BE03B", som=None))

# ═════════ 12 · Day 5: Let it play
P(S(142), qd, B("rewind", h=620, expr="serio"), DIA("DAY FIVE", "LET IT PLAY", "5", dt=0.35))
P(S(143), qd, O(CONSOLE, 960, 300, 600, entrada="corte"), ON("100%", 960, 200, dt=(143, 5), cor="#3BE03B", som="plim"))
P(S(144), qd, R("rewind", "triste"))
P(S(145), lambda: pz(False), *[O(S16.PLACA_PIZZA, 260 + k * 350, 380, 240, dt=0.05 * k) for k in range(5)], SP(960, 500))
P(S(146), rf, *[O(CORACAO, 200 + k * 190, 300 + (k % 2) * 160, 120, dt=0.04 * k) for k in range(9)], ON("x100", 960, 760, dt=0.4, cor="#19E0E0", som=None))
P(S(147), sl, B("rewind", x=700, h=760, expr="serio", entrada="esquerda"), B("granny", x=1250, h=780, expr="feliz"))
P(S(148), sl, R("rewind", "triste"))
P(S(149), sl, R("granny", "feliz", x=600), O(FOTO, 1350, 220, 420, dt=(149, 3), h=560))
P(W(149, 6), sl, O(FOTO, 960, 140, 640, entrada="corte", h=820))
P(S(150), sl, R("granny", "confiante"), ON("1985", 1400, 260, dt=0.2, cor="#FFD21F", som=None))
P(S(151), sl, R("granny", "feliz"), O(CORACAO, 1400, 260, 120, dt=(151, 4)), ON("x30", 1400, 480, dt=(151, 9), cor="#19E0E0", som=None))
P(S(152), sl, X("granny", "feliz"), zoom=0.0)
P(S(153), sl, R("rewind", "serio"), EX(0, (153, 5), "feliz"))
P(S(154), qd, O(CONSOLE, 960, 300, 600, entrada="corte"), ON("EJECT", 960, 200, dt=(154, 7), cor="#FFFFFF", tam=110, som="plim"))
P(S(155), tv, J("ARE YOU SURE?", "This cannot be rewound.", dt=0, tipo="alerta", botao="YES"), zoom=0.05)
P(S(156), qd, X("rewind", "confiante"), zoom=0.0)
P(S(157), qd, O(CARTUCHO, 960, 600, 260, entrada="corte"), MV(0, 0, 0.3, ease="back.out(2)", y=-320), ON("CLICK!", 1300, 260, cor="#FFFFFF", som="clique"))
P(W(157, 5), qd, B("rewind", h=700, expr="feliz"), SP(960, 400))

# ═════════ 13 · The real first time
P(S(158), rf, B("rewind", x=700, h=800, expr="normal"), B("mia", x=1220, h=800, espelhar=True))
P(W(158, 5), rf, O(CONSOLE, 960, 300, 400, entrada="corte"), ON("NO REWINDS", 960, 200, dt=0.2, cor="#FF3B3B", tam=90, som=None))
P(S(159), rf, R("rewind", "feliz"), EX(0, (159, 3), "espanto"))
P(S(160), rf, X("rewind", "triste"), zoom=0.0)
P(S(161), rf, R("mia", "gargalhada"), O(CORACAO, 1400, 260, 140, dt=(161, 3)), RE((161, 3)))
P(W(161, 7), rf, R("rewind", "estrela"))
P(S(162), rf, R("mia", "feliz"))
P(W(162, 3), rf, *[B(q, x=x, h=620, expr="feliz") for q, x in (("mia", 520), ("oops", 860), ("rewind", 1220))], CM(2, 0.2))
P(S(163), rf, B("rewind", x=760, h=760, expr="feliz"), B("mia", x=1180, h=740, expr="gargalhada", espelhar=True))
P(S(164), qd, R("mom", "raiva"), TR((164, 2)))
P(S(165), qd, B("rewind", h=760, expr="feliz"), O(CEL, 1250, 760, 150, h=285, dt=(165, 6), entrada="cai"), EX(0, (165, 6), "gargalhada"))
P(S(166), TEAL, R("rewind", "confiante", x=560), J("COMMENTS", "REWIND ◄◄", dt=0.3, tipo="sistema", y=320))

# ═════════ 14 · The next morning
P(S(167), fa, O(LIXEIRA, 1300, 640, 260), B("glitch", x=760, h=760, expr="espanto"))
P(S(168), fa, R("glitch", "estrela"), O(CARTUCHO, 1400, 380, 220, dt=(168, 4)))
P(S(169), pa, R("inverted", "confiante", x=700), O(CARTUCHO, 1350, 380, 260))
P(W(169, 6), pa, O(CARTUCHO_INV, 960, 300, 420, entrada="corte"), MV(0, 0, 0.3, rotation=180), SOM(0, "whoosh"))
P(S(170), tv, FL(0.2, "#D6239A"), zoom=0.05)
P(S(171), tv, J("►► FAST FORWARD UNLOCKED", "Hold to skip ahead", dt=0, botao="START"), zoom=0.05)
P(S(172), pa, R("inverted", "gargalhada"), TR((172, 3)), FL((172, 3), "#D6239A"))
RW(E(172) + 0.05, "fim")

# ---------------- monta as cenas: cada plano vai até o próximo
v = VideoLongo("What If You Could REWIND Real Life?", FIM, T)
cenas = []
for k, (t0, fundo, pecas, zoom) in enumerate(PL):
    t1 = PL[k + 1][0] if k + 1 < len(PL) else FIM
    if t1 - t0 < 0.15: continue          # plano curto demais (palavras coladas): pula
    if fundo == "RW":
        alvo = cenas if pecas == "trailer" else cenas[-26:]
        cenas.append(v.rewind_cena(f"rw{k}", t0, t1 - t0, list(alvo)))
        if pecas == "trailer": cenas_trailer_fim = len(cenas)
        continue
    c = v.cena(f"p{k:03d}", t0, t1, fundo(), zoom=zoom); els = []
    for p in pecas: p(c, els)
    cenas.append(c)

v.legendas_auto(cores={"rewind": "ciano", "rewind.": "ciano", "rewind!": "ciano", "rewind,": "ciano", "REWIND!": "ciano", "REWIND": "ciano",
                       "NOW.": "vermelho", "Mia": "rosa", "Mia?": "rosa", "Mia.": "rosa", "Granny": "roxo", "Granny's": "roxo", "Granny.": "roxo", "Granny,": "roxo",
                       "five,": "amarelo", "never": "vermelho", "Spaghetti.": "laranja", "spaghetti": "laranja", "unlocked.": "verde",
                       "one.": "amarelo", "two.": "amarelo", "three.": "amarelo", "four.": "amarelo", "five.": "amarelo",
                       "Oops": "verde", "Oops...": "verde", "Glitch": "roxo", "Glitch.": "roxo", "Glitch,": "roxo", "LEGEND!": "amarelo",
                       "NOOB": "amarelo", "forty-seven,": "ciano", "FORTY-SEVEN": "ciano", "sign": "laranja", "napkins!": "verde",
                       "Eject.": "vermelho", "zero.": "vermelho", "Yes.": "verde", "INVERTED!": "rosa", "Ten": "amarelo", "Crash.": "vermelho"},
                fortes=("NOW.", "never", "Spaghetti.", "unlocked.", "REWIND!", "LEGEND!", "TWICE!", "INVERTED!", "Crash.", "Eject."))
v.gravar(".")
