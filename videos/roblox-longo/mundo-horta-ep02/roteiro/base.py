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
