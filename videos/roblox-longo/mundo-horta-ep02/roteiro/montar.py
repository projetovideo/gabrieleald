# Episódio 2 do formato longo (16:9): "What If The WHOLE WORLD Became GROW A GARDEN?" (canal RewindKid).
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
C = "#2B2340"
def svg(corpo, vb="0 0 200 200"): return f'<svg viewBox="{vb}" style="width:100%;height:100%;overflow:visible">{corpo}</svg>'
CONTROLE = svg(f'<path d="M30 80 Q 30 40 70 40 L130 40 Q 170 40 170 80 L175 140 Q 170 170 140 150 L120 130 L80 130 L60 150 Q 30 170 25 140 Z" fill="#FFD21F" stroke="{C}" stroke-width="8"/><circle cx="135" cy="80" r="10" fill="#E8403A"/><circle cx="155" cy="100" r="10" fill="#36C8FF"/><rect x="55" y="75" width="40" height="12" fill="{C}"/><rect x="69" y="61" width="12" height="40" fill="{C}"/>')
LIXEIRA = svg(f'<path d="M40 50 L160 50 L145 195 L55 195 Z" fill="#7A8A99" stroke="{C}" stroke-width="8"/><rect x="25" y="30" width="150" height="26" rx="8" fill="#8E9DAD" stroke="{C}" stroke-width="7"/>' + "".join(f'<line x1="{x}" y1="70" x2="{x-4}" y2="180" stroke="{C}" stroke-width="5"/>' for x in (80, 100, 120)))
FAISCA = svg(f'<path d="M100 0 L120 80 L200 100 L120 120 L100 200 L80 120 L0 100 L80 80 Z" fill="#FFF36B" stroke="{C}" stroke-width="6"/>')
CORACAO = svg(f'<path d="M100 180 Q 10 110 30 60 Q 60 10 100 60 Q 140 10 170 60 Q 190 110 100 180 Z" fill="#FF5DB1" stroke="{C}" stroke-width="8"/>')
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

# ---------------- objetos do episódio (desenhados em código)
import math
SEMENTE = svg(f'<rect x="40" y="20" width="120" height="165" rx="8" fill="#FFE29A" stroke="{C}" stroke-width="8"/><rect x="40" y="20" width="120" height="30" fill="#F3B04B" stroke="{C}" stroke-width="6"/><circle cx="100" cy="110" r="38" fill="#7CD957" stroke="{C}" stroke-width="6"/><path d="M100 140 L100 95 M100 105 Q 80 85 70 100 M100 100 Q 120 80 132 95" fill="none" stroke="{C}" stroke-width="6"/>')
SEMENTE_MUNDO = svg(f'<rect x="40" y="20" width="120" height="165" rx="8" fill="#2B2340" stroke="#FFD21F" stroke-width="8"/><circle cx="100" cy="105" r="45" fill="#36C8FF" stroke="#FFD21F" stroke-width="6"/><path d="M70 90 Q 90 70 110 90 T 140 100 M65 120 Q 95 105 120 125" fill="none" stroke="#7CD957" stroke-width="12" stroke-linecap="round"/><text x="100" y="175" text-anchor="middle" font-family="Luckiest Guy" font-size="22" fill="#FFD21F">WORLD</text>')
SEMENTE_REW = svg(f'<rect x="40" y="20" width="120" height="165" rx="8" fill="#19C2C2" stroke="{C}" stroke-width="8"/><circle cx="100" cy="100" r="45" fill="#FFFFFF" stroke="{C}" stroke-width="6"/><text x="100" y="118" text-anchor="middle" font-family="Luckiest Guy" font-size="48" fill="{C}">◄◄</text><text x="100" y="175" text-anchor="middle" font-family="Luckiest Guy" font-size="22" fill="{C}">REWIND</text>')
TERRA = svg(f'<rect x="10" y="60" width="380" height="110" rx="14" fill="#7A4E2D" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="30" y="{y}" width="340" height="12" rx="6" fill="#5E3A20"/>' for y in (82, 112, 142)), "0 40 400 150")
TERRA_OURO = svg(f'<rect x="10" y="60" width="380" height="110" rx="14" fill="#E0A800" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="30" y="{y}" width="340" height="12" rx="6" fill="#B07A00"/>' for y in (82, 112, 142)), "0 40 400 150")
GIRASSOL_P = svg(f'<path d="M100 190 L100 120" stroke="#2E9A3C" stroke-width="10"/><path d="M100 160 Q 70 150 66 132 Q 88 134 100 150" fill="#3FB34A" stroke="{C}" stroke-width="5"/>' + "".join(f'<circle cx="{100+22*math.cos(a/6*6.283):.1f}" cy="{110+22*math.sin(a/6*6.283):.1f}" r="12" fill="#FFD21F" stroke="{C}" stroke-width="4"/>' for a in range(6)) + f'<circle cx="100" cy="110" r="14" fill="#8A5A33" stroke="{C}" stroke-width="4"/>')
GIRASSOL_G = svg(f'<path d="M100 200 L100 110" stroke="#2E9A3C" stroke-width="12"/><path d="M100 170 Q 50 160 40 130 Q 80 130 100 160" fill="#3FB34A" stroke="{C}" stroke-width="5"/><path d="M100 150 Q 150 140 160 110 Q 120 110 100 140" fill="#3FB34A" stroke="{C}" stroke-width="5"/>' + "".join(f'<ellipse cx="{100+52*math.cos(a/12*6.283):.1f}" cy="{70+52*math.sin(a/12*6.283):.1f}" rx="20" ry="11" transform="rotate({a*30} {100+52*math.cos(a/12*6.283):.1f} {70+52*math.sin(a/12*6.283):.1f})" fill="#FFD21F" stroke="{C}" stroke-width="4"/>' for a in range(12)) + f'<circle cx="100" cy="70" r="38" fill="#8A5A33" stroke="{C}" stroke-width="6"/>', "0 -10 200 210")
CENOURA = svg(f'<path d="M60 60 L140 60 L104 196 Q 100 200 96 196 Z" fill="#FF8A1F" stroke="{C}" stroke-width="8"/><path d="M80 60 L70 10 M100 60 L100 0 M120 60 L132 12" stroke="#3FB34A" stroke-width="14" stroke-linecap="round"/><path d="M75 100 L95 100 M90 140 L106 140" stroke="{C}" stroke-width="5"/>')
TOMATE = svg(f'<circle cx="100" cy="115" r="72" fill="#F2453D" stroke="{C}" stroke-width="8"/><path d="M70 50 L100 70 L130 50 L120 80 L80 80 Z" fill="#3FB34A" stroke="{C}" stroke-width="5"/><ellipse cx="70" cy="95" rx="14" ry="22" fill="#FF9A8F"/>')
MELANCIA = svg(f'<ellipse cx="100" cy="110" rx="92" ry="66" fill="#3FA34A" stroke="{C}" stroke-width="8"/>' + "".join(f'<path d="M{x} 50 Q {x+10} 110 {x} 172" fill="none" stroke="#21702E" stroke-width="12"/>' for x in (50, 85, 120, 155)))
ABACAXI = svg(f'<rect x="55" y="80" width="90" height="120" rx="30" fill="#F4C430" stroke="{C}" stroke-width="8"/><path d="M60 100 L140 180 M60 140 L110 195 M140 100 L60 180 M140 140 L90 195" stroke="#B4801A" stroke-width="5"/><path d="M100 82 L80 10 L100 50 L120 0 L112 60 L145 20 L118 82 Z" fill="#3FB34A" stroke="{C}" stroke-width="6"/>')
ABOBORA = svg(f'<ellipse cx="100" cy="120" rx="88" ry="68" fill="#FF8A1F" stroke="{C}" stroke-width="8"/><path d="M100 55 Q 70 120 100 188 M100 55 Q 130 120 100 188" fill="none" stroke="{C}" stroke-width="6"/><rect x="92" y="30" width="16" height="30" fill="#3FB34A" stroke="{C}" stroke-width="5"/>')
ABOBORA_CARRO = svg(f'<ellipse cx="200" cy="110" rx="170" ry="80" fill="#FF8A1F" stroke="{C}" stroke-width="8"/><path d="M120 50 Q 100 110 120 175 M280 50 Q 300 110 280 175 M200 32 L200 190" fill="none" stroke="{C}" stroke-width="6"/><rect x="150" y="60" width="100" height="50" rx="12" fill="#9FDBFF" stroke="{C}" stroke-width="6"/><circle cx="110" cy="190" r="28" fill="#3FB34A" stroke="{C}" stroke-width="7"/><circle cx="290" cy="190" r="28" fill="#3FB34A" stroke="{C}" stroke-width="7"/>', "0 0 400 230")
BROCOLIS = svg(f'<rect x="85" y="110" width="30" height="80" rx="10" fill="#9BD86B" stroke="{C}" stroke-width="7"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="34" fill="#3FA34A" stroke="{C}" stroke-width="7"/>' for x, y in ((65, 90), (135, 90), (100, 60))))
REGADOR = svg(f'<rect x="50" y="80" width="100" height="100" rx="14" fill="#36C8FF" stroke="{C}" stroke-width="8"/><path d="M150 110 L195 60" stroke="#36C8FF" stroke-width="18"/><path d="M60 80 Q 100 20 140 80" fill="none" stroke="{C}" stroke-width="10"/>')
FOLHA = svg(f'<path d="M20 120 Q 100 0 190 90 Q 110 200 20 120 Z" fill="#4FC458" stroke="{C}" stroke-width="8"/><path d="M30 118 Q 110 90 180 92" fill="none" stroke="#2E9A3C" stroke-width="6"/>')
SAPATO = svg(f'<path d="M20 120 L20 70 Q 60 60 90 90 L170 110 Q 195 120 190 160 L20 160 Z" fill="#E8403A" stroke="{C}" stroke-width="8"/><rect x="18" y="150" width="175" height="24" rx="8" fill="#FFFFFF" stroke="{C}" stroke-width="7"/>')
ARVORE_SAPATO = svg(f'<rect x="88" y="80" width="24" height="100" fill="#8A5A33" stroke="{C}" stroke-width="6"/><circle cx="100" cy="60" r="60" fill="#3FB34A" stroke="{C}" stroke-width="8"/><g transform="translate(40 150) scale(.6)">{SAPATO[SAPATO.find(">")+1:-6]}</g>', "0 -10 200 230")
MOEDA = svg(f'<circle cx="100" cy="100" r="80" fill="#FFD21F" stroke="#8A5A00" stroke-width="10"/><circle cx="100" cy="100" r="56" fill="none" stroke="#E0A800" stroke-width="8"/><text x="100" y="126" text-anchor="middle" font-family="Luckiest Guy" font-size="76" fill="#8A5A00">$</text>')
LOJA = svg(f'<rect x="30" y="110" width="340" height="150" rx="10" fill="#C98A4B" stroke="{C}" stroke-width="8"/><path d="M10 110 L40 30 L360 30 L390 110 Z" fill="#FF5D5D" stroke="{C}" stroke-width="8"/><text x="200" y="85" text-anchor="middle" font-family="Luckiest Guy" font-size="44" fill="#FFFFFF" stroke="{C}" stroke-width="3">SEEDS</text>' + "".join(f'<rect x="{60+k*80}" y="140" width="56" height="74" rx="6" fill="{c}" stroke="{C}" stroke-width="5"/>' for k, c in enumerate(("#FFE29A", "#7CD957", "#FF8FB8", "#9FDBFF"))), "0 0 400 270")
MACA_OURO = svg(f'<path d="M100 60 Q 40 30 30 100 Q 30 180 100 190 Q 170 180 170 100 Q 160 30 100 60 Z" fill="#FFC81F" stroke="#8A5A00" stroke-width="8"/><path d="M100 60 Q 104 30 118 18" stroke="#8A5A33" stroke-width="9" fill="none"/><path d="M110 40 Q 150 20 160 44 Q 130 56 110 40 Z" fill="#3FB34A" stroke="{C}" stroke-width="5"/><ellipse cx="70" cy="100" rx="14" ry="28" fill="#FFF3B0"/>')
MACA = svg(f'<path d="M100 60 Q 40 30 30 100 Q 30 180 100 190 Q 170 180 170 100 Q 160 30 100 60 Z" fill="#E8403A" stroke="{C}" stroke-width="8"/><path d="M100 60 Q 104 30 118 18" stroke="#8A5A33" stroke-width="9" fill="none"/>')
BOLO = svg(f'<rect x="30" y="100" width="140" height="80" rx="10" fill="#FF8FB8" stroke="{C}" stroke-width="8"/><rect x="45" y="60" width="110" height="44" rx="10" fill="#FFF1C2" stroke="{C}" stroke-width="8"/>' + "".join(f'<rect x="{x}" y="28" width="10" height="34" fill="#36C8FF" stroke="{C}" stroke-width="4"/><path d="M{x+5} 14 q 8 8 0 14 q -8 -6 0 -14" fill="#FFD21F"/>' for x in (70, 95, 120)))
ASPERSOR = svg(f'<rect x="80" y="120" width="40" height="70" fill="#8E9DAD" stroke="{C}" stroke-width="7"/><rect x="60" y="100" width="80" height="26" rx="8" fill="#B9B9C9" stroke="{C}" stroke-width="7"/>' + "".join(f'<path d="M100 98 Q {100+dx} 20 {100+dx*1.6} 0" fill="none" stroke="#6EC8FF" stroke-width="8" stroke-linecap="round"/>' for dx in (-50, 0, 50)))
AGUA = svg("".join(f'<path d="M{x} 20 q 14 26 0 40 q -14 -14 0 -40" fill="#6EC8FF" stroke="{C}" stroke-width="4"/>' for x in range(20, 200, 30)) + "".join(f'<path d="M{x} 100 q 14 26 0 40 q -14 -14 0 -40" fill="#6EC8FF" stroke="{C}" stroke-width="4"/>' for x in range(35, 200, 30)))
FEIJAO = svg(f'<path d="M60 60 Q 20 120 70 170 Q 130 200 150 140 Q 160 100 120 80 Q 100 40 60 60 Z" fill="#7CD957" stroke="{C}" stroke-width="8"/><ellipse cx="80" cy="100" rx="10" ry="20" fill="#C6F3A8"/>')
FEIJAO_OURO = svg(f'<path d="M60 60 Q 20 120 70 170 Q 130 200 150 140 Q 160 100 120 80 Q 100 40 60 60 Z" fill="#FFC81F" stroke="#8A5A00" stroke-width="8"/><ellipse cx="80" cy="100" rx="10" ry="20" fill="#FFF3B0"/>')
PLANTA_ELE = svg(f'<circle cx="100" cy="110" r="72" fill="#7FF3FF" stroke="{C}" stroke-width="8"/><path d="M70 50 L100 70 L130 50 L120 80 L80 80 Z" fill="#3FB34A" stroke="{C}" stroke-width="5"/><path d="M40 40 L60 80 L45 80 L65 120" fill="none" stroke="#FFF36B" stroke-width="8"/><path d="M160 60 L140 100 L155 100 L135 140" fill="none" stroke="#FFF36B" stroke-width="8"/>')
CASA = svg(f'<rect x="40" y="90" width="160" height="110" fill="#FFD6E0" stroke="{C}" stroke-width="8"/><path d="M20 95 L120 15 L220 95 Z" fill="#B04A8A" stroke="{C}" stroke-width="8"/><rect x="105" y="140" width="34" height="60" fill="#8A5A33" stroke="{C}" stroke-width="6"/><rect x="58" y="115" width="34" height="34" fill="#9FDBFF" stroke="{C}" stroke-width="5"/><rect x="150" y="115" width="34" height="34" fill="#9FDBFF" stroke="{C}" stroke-width="5"/>', "0 0 240 210")
CARRO = svg(f'<rect x="20" y="80" width="360" height="90" rx="22" fill="#36C8FF" stroke="{C}" stroke-width="8"/><path d="M90 80 L130 30 L270 30 L310 80 Z" fill="#9FDBFF" stroke="{C}" stroke-width="8"/><circle cx="100" cy="175" r="30" fill="{C}"/><circle cx="300" cy="175" r="30" fill="{C}"/>', "0 0 400 210")
NUVEM = svg(f'<path d="M40 150 Q 10 150 20 115 Q 30 80 70 95 Q 85 50 130 65 Q 175 55 180 105 Q 200 150 160 150 Z" fill="#FFFFFF" stroke="{C}" stroke-width="7"/>', "0 40 200 120")

# ---------------- cena 3D "dentro do jogo": clipes de ../jogo3d copiados para assets/3d
DUR3 = {"horta": 9, "cidade": 8, "dourada": 7.5, "tempestade": 9, "cresce": 7, "escalada": 10, "flor": 7}
def V3(nome, ini=0.0, sync=None):
    """sync=(t_do_clipe, t_absoluto): escolhe o início para esse momento do clipe cair na palavra."""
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
def P(t, fundo, *pecas, zoom=0.03): PL.append((t, fundo, pecas, zoom))
def P3(t, *pecas): PL.append((t, J3, pecas, 0.0))
def RW(t, desde): PL.append((t, "RW", desde, 0))
fa, co, qn, qd = S16.fachada, S16.cozinha, lambda: S16.quarto(True), lambda: S16.quarto(False)
ru, tv, sl, au = S16.rua, S16.tv, S16.sala, S16.sala_aula
TEAL = lambda: S16.raios("#19C2C2", "#13A8A8")
VERDE = lambda: S16.raios("#7CD957", "#5BBE3E")
OURO = lambda: S16.raios("#FFD21F", "#FFB000")
CEU = lambda: S16.raios("#9FDBFF", "#7CC8FF")
ROXO = lambda: S16.raios("#7A3CFF", "#5E2AD6")
NOITE = lambda: S16.tela("#151632")

# ═════════ 01 · trailer
P3(S(1), V3("cidade", 0.5))
P(S(2), fa, B("rewind", x=760, h=720, expr="feliz"), O(SEMENTE, 1250, 420, 200, dt=(2, 3)))
P3(S(3), V3("horta", sync=(5.1, W(4, 3))))
P(S(5), fa, R("rewind", "espanto"), RE(0.1))
P(S(6), co, B("mom", x=700, h=760, expr="espanto"), *[O(ABOBORA, x, y, 220, dt=0.15 * k) for k, (x, y) in enumerate(((1200, 560), (1450, 640), (1300, 780)))])
P(S(7), au, B("oops", x=640, h=700, expr="feliz"), *[O(o, x, 600, 200, dt=0.12 * k) for k, (o, x) in enumerate(((TOMATE, 1050), (CENOURA, 1300), (MELANCIA, 1560)))])
P3(S(8), V3("cidade", 2.0))
P3(S(9), V3("dourada", sync=(3.35, W(9, 4))))
P3(S(10), V3("tempestade", sync=(1.6, W(10, 4))))
P3(S(11), V3("cresce", sync=(1.4, W(11, 3))))
P(S(12), qd, R("rewind", "serio"))
P(S(13), qd, X("rewind", "serio"), zoom=0.0)
P(S(14), fa, O(GIRASSOL_P, 960, 420, 260), SP(960, 560))
RW(E(14) + 0.05, "trailer")

# ═════════ 02 · Just dirt
P(S(15), fa, B("rewind", h=640, expr="feliz"), AC(0), NOME("REWIND KID", 960, 230))
P(S(16), qd, B("rewind", h=720, expr="feliz", segura="tablet"))
P(S(17), VERDE, R("rewind", "confiante", segura="tablet"), ON("PLANT!", 1450, 260, dt=(17, 0), cor="#7CD957", som="pop"), ON("POP!", 1500, 450, dt=(17, 1), som="pop"), ON("$$$", 1450, 640, dt=(17, 3), cor="#FFD21F", som="moedas"))
P(S(18), fa, B("rewind", x=700, h=700, expr="serio"))
P(S(19), fa, O(TERRA, 960, 640, 700))
P(S(20), fa, O(TERRA, 960, 700, 700), O(GIRASSOL_P, 960, 520, 160, dt=0.1))
P(S(21), fa, B("granny", x=700, h=740, expr="feliz"), O(GIRASSOL_P, 1250, 700, 140), NOME("GRANNY", 700, 200), ON("40 DAYS", 1300, 320, dt=(21, 3), cor="#FFFFFF", tam=90, som=None))
P(S(22), fa, O(GIRASSOL_P, 960, 300, 520), ON("TINY", 1400, 260, dt=(22, 4), cor="#FFD21F", som=None), zoom=0.06)
P(S(23), fa, R("granny", "feliz"))
P(S(24), fa, R("rewind", "triste"))
P(S(25), co, R("mom", "raiva"), O(BROCOLIS, 1450, 520, 240, dt=(25, 1)), TR((25, 3)))
P(S(26), co, R("rewind", "tonto"), O(BROCOLIS, 1450, 520, 240))
P(S(27), fa, B("mia", x=760, h=740, expr="feliz"), NOME("MIA", 760, 200), O(REGADOR, 1250, 560, 220, dt=(27, 4)))
P(S(28), fa, R("mia", "estrela"), O(FOLHA, 1450, 300, 200, dt=(28, 1)))
P(S(29), fa, O(FOLHA, 960, 420, 240), ON("7 DAYS", 1350, 260, dt=(29, 2), cor="#FFFFFF", tam=90, som=None))
P(S(30), fa, B("oops", h=720, expr="feliz"), NOME("OOPS", 960, 200))
P(S(31), fa, R("oops", "gargalhada"), O(SAPATO, 1450, 640, 260, dt=(31, 5)))
P(S(32), fa, B("mia", x=600, h=700, expr="tonto"), B("rewind", x=1000, h=700, expr="tonto"), O(SAPATO, 1400, 820, 200), ON("STINK!", 1400, 560, dt=(32, 3), cor="#9BD86B", som="bonk"))

# ═════════ 03 · The World Seed
P(S(33), qn, B("rewind", h=720, expr="normal", segura="tablet"))
P(S(34), TEAL, O(lambda: f'<div style="transform:scale(1.6);transform-origin:50% 0">{K.relogio("11:59")}</div>', 960, 250, 300), SOM(0, "tique"))
P(S(35), tv, J("SEED SHOP", "NEW ITEM: ???", dt=0.05), zoom=0.05)
P(S(36), ROXO, O(SEMENTE_MUNDO, 960, 300, 380), ON("WORLD SEED", 960, 160, dt=0.3, cor="#FFD21F", tam=110, som="plim"))
P(S(37), tv, J("WORLD SEED", "Price: 0 coins", dt=0.05, botao="BUY"), zoom=0.05)
P(S(38), qn, R("rewind", "confiante", segura="tablet"))
P(S(39), qn, R("rewind", "espanto", segura="tablet"))
P(S(40), tv, J("PLANT IN:", "THE WHOLE WORLD?", dt=0.05, tipo="alerta", botao="YES"), zoom=0.05)
P(S(41), qn, R("rewind", "susto", segura="tablet"))
P(S(42), qn, B("rewind", h=720, expr="espanto", segura="tablet"), FL(0.05, "#7CD957"), TR(0.1))
P(S(43), NOITE, SOM(0, "bonk", 0.4), zoom=0.0)

# ═════════ 04 · It actually WORKS
P(S(44), fa, B("rewind", h=720, expr="espanto"))
P3(S(45), V3("horta", 0.2))
P(S(46), ru, O(LOJA, 960, 430, 640))
P(S(47), ru, O(LOJA, 760, 470, 520), J("SEED SHOP", "Restock in 5:00", dt=0.05, y=200))
P(S(48), fa, B("rewind", x=760, h=720, expr="feliz"), O(SEMENTE, 1250, 520, 180))
P(S(49), fa, O(TERRA, 960, 700, 700), O(SEMENTE, 960, 300, 120, entrada="cai"))
for k, n in enumerate((50, 51, 52, 53, 54)):
    P(S(n), fa if k % 2 == 0 else TEAL, O(TERRA, 960, 760, 700) if k % 2 == 0 else X("rewind", "serio"), ON(str(k + 1), 960, 360, cor="#FFFFFF", tam=200, som="tique"), zoom=0.0)
P3(S(55), V3("horta", sync=(1.0, S(55) + 0.1)))
P(S(56), VERDE, R("rewind", "estrela"), CM(0, 0.1), RE(0.1))
P(S(57), TEAL, R("rewind", "confiante"))
P(S(58), TEAL, J("THE RULE", "Plant it. Wait 5 seconds. Harvest.", dt=0.05), O(CENOURA, 1650, 760, 200, dt=(58, 5)))
P(S(59), fa, O(CENOURA, 960, 380, 280), ON("+50", 1300, 300, dt=0.15, cor="#7CD957", som="moedas"))
P(S(60), co, B("mom", x=760, h=760, expr="serio"), O(CENOURA, 1180, 560, 160))
P(S(61), co, R("mom", "estrela"), O(CENOURA, 1450, 560, 200))
P(S(62), co, R("rewind", "confiante"))
P(S(63), co, R("mom", "feliz"), O(CENOURA, 1450, 560, 200), O(CENOURA, 1600, 600, 180, dt=(63, 2)))

# ═════════ 05 · Day 1
P3(S(64), V3("horta", 0.0), DIA("DAY ONE", "GROW EVERYTHING", "1"))
P(S(66), fa, O(TERRA, 960, 760, 760), *[O(TOMATE, 560 + 260 * k, 520, 180, dt=0.08 * k) for k in range(4)], SOM(0, "pop"))
P(S(67), fa, O(TERRA, 960, 760, 760), *[O(MELANCIA, 600 + 360 * k, 540, 280, dt=0.1 * k) for k in range(3)], SOM(0, "pop"))
P(S(68), fa, B("dad", x=700, h=640, expr="espanto"), O(ABACAXI, 1200, 160, 420, h=760))
P(S(69), ru, R("dad", "espanto", x=600), O(CARRO, 1350, 620, 520), O(ABACAXI, 1350, 160, 260, dt=0.2, entrada="cai"), ON("BONK!", 1350, 200, dt=0.6, som="bonk"))
P(S(70), ru, B("rewind", x=700, h=680, expr="feliz"), O(LOJA, 1250, 480, 420), MULT(14, 880, 1080, 3))
P(S(71), OURO, O(MOEDA, 960, 330, 260), ON("10", 1300, 300, dt=0.1, cor="#FFFFFF", som="moedas"))
P(S(72), OURO, *[O(MOEDA, 660 + 300 * k, 330, 220, dt=0.06 * k) for k in range(3)], ON("100", 1500, 260, dt=0.1, cor="#FFFFFF", som="moedas"))
P(S(73), OURO, R("rewind", "moeda"), ON("10,000", 1450, 280, dt=0.2, cor="#FFFFFF", som="moedas"))
P(S(74), fa, B("oops", x=760, h=720, expr="confiante"), O(SAPATO, 1250, 820, 220))
P(S(75), fa, R("oops", "confiante"), O(FEIJAO, 1450, 520, 140, dt=(75, 0)), O(SAPATO, 1450, 760, 220, dt=(75, 1)))
P(S(76), fa, O(SAPATO, 960, 760, 300), ON("POP!", 960, 360, cor="#7CD957", som="pop"))
P(S(77), fa, O(ARVORE_SAPATO, 960, 140, 640), B("oops", x=1450, h=640, expr="estrela"))
P(S(78), fa, R("oops", "estrela"), CM(0, 0.1))
P(S(79), fa, B("mia", x=760, h=740, expr="espanto"), O(TOMATE, 1250, 640, 160))
P(S(80), fa, R("mia", "serio"))
P(S(81), fa, R("rewind", "confiante"))
P(S(82), fa, R("mia", "normal"))

# ═════════ 06 · Day 2
P3(S(83), V3("cidade", 0.0), DIA("DAY TWO", "THE WHOLE TOWN", "2"))
P(S(85), au, *[O(o, 420 + 270 * k, 640, 200, dt=0.07 * k) for k, o in enumerate((TOMATE, CENOURA, MELANCIA, ABACAXI, ABOBORA))])
P(S(86), ru, O(CARRO, 600, 680, 420), *[O(o, 1150 + 230 * k, 680, 200, dt=0.08 * k) for k, o in enumerate((MELANCIA, ABOBORA, TOMATE))])
P3(S(87), V3("cidade", 3.0))
P(S(88), ru, MULT(20, 860, 1080, 5), B("oops", x=960, h=620, expr="estrela"))
P(S(89), au, B("professora", x=760, h=740, expr="feliz"), O(MACA, 1250, 520, 180), O(MACA, 1450, 600, 160, dt=0.3))
P(S(90), fa, R("glitch", "gargalhada", x=700), O(ASPERSOR, 1400, 460, 300), NOME("GLITCH", 700, 190))
P(S(91), NOITE, B("rewind", h=700, expr="espanto"), SP(960, 450))
P(S(92), fa, B("inverted", x=1250, h=700, expr="confiante"), SP(1250, 520))
P(S(93), fa, R("inverted", "confiante"), NOME("INVERTED REWIND", 960, 190))
P(S(94), fa, R("inverted", "gargalhada"), O(MOEDA, 1500, 320, 160, dt=(94, 2)))
P(S(95), fa, B("inverted", x=700, h=720, expr="gargalhada"), *[O(MELANCIA, 1200 + 150 * k, 700 - 90 * k, 200, dt=0.1 * k) for k in range(3)], MV(1, 0.3, 0.6, x=-500), MV(2, 0.4, 0.6, x=-560), MV(3, 0.5, 0.6, x=-620))
P(S(96), fa, R("rewind", "raiva"), TR(0.2))
P(S(97), fa, R("inverted", "confiante"))
P(S(98), fa, R("rewind", "triste"))
P(S(99), fa, B("glitch", x=700, h=720, expr="confiante"), O(ASPERSOR, 1250, 560, 240, dt=(99, 4)))
P(S(100), fa, O(ASPERSOR, 960, 360, 380))
P(S(101), fa, B("inverted", h=720, expr="grito"), O(AGUA, 960, 160, 520, entrada="cai"), ON("SPLASH!", 1400, 300, cor="#6EC8FF", som="boom"), TR(0.05))
P(S(102), fa, R("inverted", "chorando"))

# ═════════ 07 · Day 3
P(S(103), ru, B("rewind", h=640, expr="feliz"), DIA("DAY THREE", "THE GOLDEN FRUIT", "3"))
P(S(104), ru, MULT(20, 860, 1080, 7), B("mia", x=960, h=620, expr="espanto"))
P(S(105), ru, R("mia", "espanto"), O(MACA_OURO, 1480, 320, 200, dt=(105, 3)))
P(S(106), OURO, O(MACA_OURO, 960, 260, 420), ON("RARE!", 1450, 230, dt=(106, 2), cor="#FFFFFF", som="plim"))
P(S(107), OURO, O(MACA_OURO, 960, 260, 420), ON("1,000,000", 960, 860, dt=(107, 3), cor="#FFFFFF", tam=120, som="moedas"))
P(S(108), ru, *[B(q, x=x, h=600, expr="grito") for q, x in (("oops", 520), ("mia", 900), ("glitch", 1300))], *[MV(i, 0.05, 1.2, ease="power1.in", x=900) for i in range(3)])
P(S(109), ru, B("inverted", x=500, h=660, expr="confiante"), MV(0, 0.05, 0.9, ease="power2.in", x=1300))
P(S(110), fa, R("rewind", "confiante"))
P(S(111), fa, B("rewind", x=400, h=660, expr="confiante"), MV(0, 0.05, 1.0, x=700), B("granny", x=1550, h=640, expr="espanto"))
P3(S(112), V3("dourada", sync=(3.35, S(114) - 0.1)))
P(S(114), OURO, R("rewind", "moeda"), O(MACA_OURO, 1480, 300, 200), CM(0, 0.1))
P(S(115), ru, O(ABOBORA_CARRO, 1200, 520, 560), B("mom", x=560, h=680, expr="estrela"))
P(S(116), fa, B("dad", x=700, h=700, expr="feliz"), O(ABACAXI, 1250, 520, 220), O(CARRO, 1280, 820, 380))
P(S(117), fa, B("oops", x=700, h=700, expr="estrela"), O(SAPATO, 1250, 760, 240), ON("NO SEEDS", 1250, 520, dt=(117, 4), cor="#FFFFFF", tam=80, som=None))
P(S(118), OURO, B("rewind", h=660, expr="moeda"), *[O(MOEDA, 300 + 330 * k, 200 + (k % 2) * 120, 160, dt=0.05 * k, entrada="cai") for k in range(5)])

# ═════════ 08 · Nothing is special anymore
P(S(119), qd, R("rewind", "serio"), SP(960, 420))
P(S(120), sl, B("mia", h=700, expr="normal"), NOME("MIA'S BIRTHDAY", 960, 190))
P(S(121), sl, B("rewind", x=640, h=700, expr="feliz"), O(BOLO, 1250, 560, 300, dt=(121, 3)))
P(S(122), sl, O(BOLO, 960, 360, 420), ON("POP!", 1400, 300, dt=(122, 2), som="pop"))
P(S(123), sl, R("mia", "serio"))
P(S(124), sl, B("mia", x=640, h=700, expr="triste"), O(BOLO, 1250, 640, 240), B("rewind", x=1550, h=640, expr="espanto"))
P(S(125), sl, R("mia", "triste"))
P(S(126), fa, B("granny", x=760, h=600, expr="triste"), O(GIRASSOL_P, 1150, 820, 120))
P(S(127), fa, O(GIRASSOL_P, 960, 360, 380), zoom=0.06)
P(S(128), fa, X("granny", "triste"), zoom=0.0)
P(S(129), fa, R("granny", "triste"))
P(S(130), fa, R("rewind", "confiante"))
P(S(131), fa, O(TERRA_OURO, 960, 720, 720), O(FEIJAO, 960, 300, 140, dt=0.3, entrada="cai"))
P(S(132), VERDE, O(FEIJAO, 960, 300, 380), ON("GIANT BEAN", 960, 170, dt=0.2, cor="#FFFFFF", tam=110, som="plim"))
P(S(133), tv, J("GIANT BEAN", "Grow time: 5 seconds", dt=0.05), zoom=0.05)
P(S(134), tv, J("GIANT BEAN", "Size: ???", dt=0.05, tipo="alerta"), zoom=0.05)

# ═════════ 09 · Day 4: the storm
P3(S(135), V3("tempestade", 0.0), DIA("DAY FOUR", "THUNDERSTORM", "4"))
P(S(137), tv, J("WEATHER EVENT", "⚡ THUNDERSTORM ⚡", dt=0.05, tipo="alerta"), zoom=0.05)
P3(S(139), V3("tempestade", sync=(1.6, S(140))))
P(S(141), NOITE, O(PLANTA_ELE, 960, 330, 380), FL(0.05, "#7FF3FF"))
P(S(142), NOITE, O(PLANTA_ELE, 760, 330, 340), ON("SHOCKED!", 1350, 300, cor="#7FF3FF", som="boom"))
P(S(143), NOITE, O(PLANTA_ELE, 760, 330, 340), O(MOEDA, 1350, 380, 200, dt=0.1), ON("x10", 1350, 260, dt=0.2, cor="#FFD21F", som="moedas"))
P3(S(144), V3("tempestade", sync=(3.7, W(144, 8))))
P(S(145), NOITE, R("oops", "estrela"), CM(0, 0.1))
P3(S(146), V3("cresce", sync=(1.2, S(147))))
P(S(148), NOITE, X("rewind", "espanto"), zoom=0.0)
P3(S(149), V3("cresce", sync=(1.5, W(149, 3))))
P(S(153), fa, O(CASA, 960, 300, 560), O(FEIJAO, 960, 860, 200, dt=0.1), TR(0.1))
P(S(154), NOITE, R("mia", "grito"), TR(0.2))
P3(S(155), V3("cresce", sync=(5.5, E(155) - 0.2)))
P(S(156), CEU, R("granny", "espanto"), O(NUVEM, 300, 760, 360), O(NUVEM, 1600, 180, 300))
P(S(157), NOITE, R("rewind", "serio"))
P(S(158), tv, J("SHOP", "No items for this.", dt=0.05, tipo="alerta"), zoom=0.05)
P(S(159), NOITE, X("rewind", "serio"), zoom=0.0)
P(S(160), TEAL, O(CONTROLE, 960, 330, 360), ON("1,000 HOURS", 960, 820, dt=(160, 2), cor="#FFFFFF", tam=110, som="plim"))
P(S(161), CEU, R("rewind", "confiante"))
P3(S(162), V3("escalada", 0.0))
P(S(165), CEU, R("rewind", "susto"), O(NUVEM, 1550, 700, 400), TR(0.0))
P3(S(166), V3("escalada", 4.2))
P(S(170), CEU, R("inverted", "raiva"), O(FEIJAO_OURO, 1500, 300, 180))
P(S(171), CEU, O(CASA, 1350, 380, 420), O(FEIJAO_OURO, 560, 420, 200), O(NUVEM, 960, 820, 700))
P(S(172), OURO, O(FEIJAO_OURO, 960, 300, 400), ON("10,000,000", 960, 860, dt=0.2, cor="#FFFFFF", tam=120, som="moedas"))
P(S(173), CEU, O(CASA, 960, 300, 560), MV(0, 0.2, 1.0, rotation=-14, x=120), O(NUVEM, 960, 860, 900))
P(S(174), CEU, X("rewind", "confiante"), zoom=0.0)
P(S(175), CEU, B("rewind", x=700, h=700, expr="confiante"), B("granny", x=1250, h=700, expr="espanto"), BR(0, 0.05, "d", -90), BR(1, 0.05, "e", -90))
P(S(176), CEU, B("inverted", x=760, h=700, expr="estrela"), O(FEIJAO_OURO, 1180, 360, 200), CM(0, 0.1))
P(S(177), CEU, O(CASA, 960, 300, 560), MV(0, 0.05, 0.6, ease="power2.in", rotation=-40, y=600, x=300), O(NUVEM, 960, 860, 900), SOM(0.1, "whoosh"))
P(S(178), CEU, O(FOLHA, 960, 600, 900), B("rewind", x=780, h=560, expr="confiante", y=760), B("granny", x=1150, h=560, expr="espanto", y=760))
P(S(179), CEU, O(FOLHA, 960, 600, 900), B("rewind", x=780, h=560, expr="estrela", y=760), B("granny", x=1150, h=560, expr="estrela", y=760), *[MV(i, 0.1, 1.6, ease="power1.in", y=200, x=-200) for i in range(3)], SOM(0.1, "whoosh"))
P(S(180), CEU, B("rewind", x=780, h=600, expr="estrela"), B("granny", x=1150, h=600, expr="estrela"), O(NUVEM, 200, 300, 400), O(NUVEM, 1700, 700, 400), MV(2, 0, 1.2, y=-900), MV(3, 0, 1.2, y=-900))
P3(S(181), V3("tempestade", 7.5))
P(S(182), fa, B("rewind", x=760, h=700, expr="gargalhada"), B("granny", x=1180, h=700, expr="estrela"), TR(0.05), SOM(0.05, "bonk"))
P(S(183), fa, R("granny", "estrela"))
P(S(184), CEU, B("inverted", h=600, expr="triste"), O(FEIJAO_OURO, 1250, 440, 180), O(NUVEM, 960, 900, 900))
P(S(185), CEU, R("inverted", "chorando"))

# ═════════ 10 · Day 5
P(S(186), fa, B("rewind", h=660, expr="serio"), DIA("DAY FIVE", "SOME THINGS TAKE TIME", "5"))
P(S(188), tv, J("SETTINGS", "Undo: NOT FOUND", dt=0.05, tipo="alerta"), zoom=0.05)
P(S(189), tv, J("SETTINGS", "—", dt=0.05, tipo="alerta"), zoom=0.05)
P(S(190), qd, B("rewind", h=640, expr="triste"), SP(960, 520))
P(S(191), qd, X("rewind", "serio"), zoom=0.0)
P(S(192), fa, R("granny", "feliz"), O(GIRASSOL_P, 1450, 640, 160))
P(S(193), TEAL, ON("5s", 960, 330, cor="#FFFFFF", tam=220, som="tique"), O(CENOURA, 500, 620, 200), O(TOMATE, 1420, 620, 200))
P(S(194), qd, X("rewind", "confiante"), zoom=0.0)
P(S(195), fa, B("rewind", x=760, h=700, expr="confiante"), O(GIRASSOL_P, 1200, 760, 160))
P(S(196), fa, O(GIRASSOL_P, 960, 330, 380), zoom=0.06)
P3(S(197), V3("flor", 0.0))
P(S(201), fa, X("rewind", "serio"), zoom=0.0)
P(S(202), fa, O(GIRASSOL_P, 960, 380, 300), ON("10", 1350, 300, cor="#FFFFFF", tam=160, som="tique"))
P(S(203), fa, X("rewind", "espanto"), zoom=0.0)
P3(S(204), V3("flor", sync=(4.7, S(205))))
P(S(206), tv, FL(0.05, "#FFFFFF"), TR(0.05, 0.5), ON("FREEZE", 960, 300, cor="#9FDBFF", tam=140, som="boom"), zoom=0.0)
P(S(207), fa, FL(0.1, "#7CD957"), O(TERRA, 960, 760, 700, ate=(207, 3)))
P(S(208), ru, O(LOJA, 960, 430, 640), MV(0, 0.3, 0.4, ease="power2.in", scale=0.01, rotation=180), SOM(0.3, "whoosh"))
P(S(209), fa, B("rewind", h=700, expr="serio"))
P(S(210), fa, O(TERRA, 960, 700, 700))
P(S(211), fa, O(TERRA, 960, 760, 700), O(GIRASSOL_P, 960, 560, 200), SP(960, 600))

# ═════════ 11 · Forty days later
P(S(212), fa, B("rewind", x=700, h=700, expr="feliz"), B("granny", x=1200, h=700, expr="feliz"), O(REGADOR, 960, 620, 200), O(GIRASSOL_P, 960, 880, 120))
P(S(213), fa, *[O(GIRASSOL_P, 960, 520 - 60 * k, 180 + 70 * k, dt=0.3 * k) for k in range(3)])
P(S(214), fa, B("mia", x=760, h=700, expr="feliz"), O(REGADOR, 1250, 560, 220))
P(S(215), fa, B("oops", x=760, h=700, expr="gargalhada"), O(SAPATO, 1250, 820, 200), O(SAPATO, 1420, 840, 200))
P(S(216), TEAL, ON("40 DAYS LATER", 960, 420, cor="#FFFFFF", tam=130, som="plim"), zoom=0.0)
P(S(217), fa, O(GIRASSOL_G, 960, 120, 640, h=740), RE(0.1), SOM(0.1, "plim"))
P(S(218), fa, R("rewind", "estrela"))
P(S(219), fa, R("granny", "feliz"), O(GIRASSOL_G, 1450, 300, 280))
P(S(220), co, R("mom", "confiante"), O(CENOURA, 1450, 520, 200))
P(S(221), co, R("rewind", "feliz"), O(CENOURA, 1450, 560, 200))
P(S(222), TEAL, R("rewind", "confiante", x=560), J("COMMENTS", "GARDEN 🌻", dt=0.3, tipo="sistema", y=320))

# ═════════ 12 · The next morning
P(S(223), fa, O(LIXEIRA, 1300, 640, 260), B("glitch", x=760, h=720, expr="espanto"))
P(S(224), fa, R("glitch", "espanto"), O(SEMENTE_MUNDO, 1450, 380, 220, dt=0.2))
P(S(225), ROXO, O(SEMENTE_MUNDO, 960, 300, 380))
P(S(226), fa, R("glitch", "estrela"), O(FEIJAO, 1450, 360, 140, dt=(226, 3)))
P(S(227), CEU, B("inverted", h=680, expr="tonto", entrada="cai"), O(NUVEM, 300, 300, 360))
P(S(228), ru, R("inverted", "confiante", segura="tablet"))
P(S(229), tv, J("SEED SHOP", "Restocking...", dt=0.05), zoom=0.05)
P(S(230), tv, J("NEW ITEM", "???", dt=0.05, tipo="alerta"), zoom=0.05)
P(S(231), TEAL, O(SEMENTE_REW, 960, 300, 380), ON("REWIND SEED", 960, 160, dt=0.2, cor="#FFFFFF", tam=110, som="plim"), FL(0.05, "#19C2C2"))
P(S(232), ru, R("inverted", "espanto", segura="tablet"), TR((232, 1)))
RW(E(232) + 0.05, "fim")

# ---------------- monta: cada plano vai até o próximo
PL.sort(key=lambda p: p[0])
v = VideoLongo("What If The WHOLE WORLD Became GROW A GARDEN?", FIM, T)
cenas = []
for k, (t0, fundo, pecas, zoom) in enumerate(PL):
    t1 = PL[k + 1][0] if k + 1 < len(PL) else FIM
    if t1 - t0 < 0.15: continue
    if fundo == "RW":
        alvo = cenas if pecas == "trailer" else cenas[-26:]
        cenas.append(v.rewind_cena(f"rw{k}", t0, t1 - t0, list(alvo))); continue
    c = v.cena(f"p{k:03d}", t0, t1, fundo(), zoom=zoom); els = []
    for p in pecas: p(c, els)
    cenas.append(c)
v.legendas_auto(cores={"Garden": "verde", "Garden?": "verde", "GARDEN": "verde", "seed": "verde", "Seed.": "verde", "Seed": "verde", "Pop!": "verde", "Pop.": "verde",
                       "Mia": "rosa", "Mia.": "rosa", "Mia's": "rosa", "Granny": "roxo", "Granny's": "roxo", "Granny.": "roxo", "Granny,": "roxo",
                       "golden": "amarelo", "million": "amarelo", "coins.": "amarelo", "coins,": "amarelo", "Million.": "amarelo", "Coins.": "amarelo",
                       "five,": "amarelo", "Five.": "amarelo", "five": "amarelo", "thunderstorm.": "ciano", "Zap.": "ciano", "Shocked": "ciano",
                       "Oops.": "verde", "Oops": "verde", "Glitch": "roxo", "Inverted": "rosa", "UP.": "verde", "forever?": "vermelho", "Error.": "vermelho",
                       "Now.": "vermelho", "WORKS!": "verde", "Bean.": "verde", "Rewind": "ciano", "Rewind.": "ciano"},
                fortes=("Pop!", "WORKS!", "UP.", "Zap.", "Splash.", "Error.", "Nothing."))
v.gravar(".")
print("fim", FIM)
