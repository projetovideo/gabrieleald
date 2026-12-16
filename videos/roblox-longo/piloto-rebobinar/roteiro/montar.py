# Piloto do formato longo (16:9): capítulo 1 de "What if you could REWIND real life?" (canal RewindKid).
# Rode da pasta do vídeo:  PYTHONUTF8=1 python roteiro/montar.py
import json, os, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "estilos", "roblox-longo", "kit"))
from longo import VideoLongo, S16, K

T = json.load(open("roteiro/tempos.json", encoding="utf-8"))
F = {f["id"]: f for f in T}
def ini(i): return F[i]["palavras"][0]["t"] - 0.04
def pal(i, k): return F[i]["palavras"][k]["t"] - 0.04
def fim(i): return F[i]["palavras"][-1]["t"] + 0.45
OFF = json.load(open("roteiro/offsets.json"))
FIM = round(OFF["total"], 2)

# objetos simples desenhados em código
C = "#2B2340"
def svg(corpo, vb="0 0 200 200"): return f'<svg viewBox="{vb}" style="width:100%;height:100%;overflow:visible">{corpo}</svg>'
COPO = svg(f'<path d="M50 30 L150 30 L135 190 L65 190 Z" fill="#FFFFFF" stroke="{C}" stroke-width="8"/><path d="M56 80 L144 80 L135 186 L65 186 Z" fill="#FF9A1F"/><rect x="118" y="0" width="14" height="70" rx="6" fill="#FF5DB1" stroke="{C}" stroke-width="5"/>')
POCA = svg(f'<path d="M10 120 Q 40 60 100 80 Q 170 50 190 110 Q 200 160 120 150 Q 60 175 10 120 Z" fill="#FF9A1F" stroke="{C}" stroke-width="7"/>', "0 40 200 140")
BANDEJA = svg(f'<rect x="10" y="80" width="180" height="40" rx="10" fill="#36C8FF" stroke="{C}" stroke-width="8"/><circle cx="70" cy="70" r="34" fill="#FF6B3B" stroke="{C}" stroke-width="7"/><path d="M45 62 Q 70 40 95 62" fill="none" stroke="#FFD21F" stroke-width="9"/>')
ESPAGUETE = svg("".join(f'<path d="M{20+k*16} 40 Q {30+k*16} 120 {10+k*18} 190" fill="none" stroke="#FFD86B" stroke-width="10" stroke-linecap="round"/>' for k in range(10)) + f'<circle cx="100" cy="40" r="26" fill="#E8403A" stroke="{C}" stroke-width="6"/>')
TROFEU = svg(f'<path d="M50 20 L150 20 L140 100 Q 100 140 60 100 Z" fill="#FFD21F" stroke="{C}" stroke-width="8"/><rect x="85" y="120" width="30" height="40" fill="#FFD21F" stroke="{C}" stroke-width="7"/><rect x="55" y="160" width="90" height="30" rx="6" fill="#8A5A3C" stroke="{C}" stroke-width="7"/>')
PLACA = svg(f'<rect x="0" y="40" width="300" height="120" rx="14" fill="#FFD21F" stroke="{C}" stroke-width="8"/><text x="150" y="122" text-anchor="middle" font-family="Luckiest Guy" font-size="64" fill="{C}">PIZZA</text>', "0 0 300 200")
FAISCA = svg(f'<path d="M100 0 L120 80 L200 100 L120 120 L100 200 L80 120 L0 100 L80 80 Z" fill="#FFF36B" stroke="{C}" stroke-width="6"/>')
RELOGIO = f'<div style="transform:scale(1.6);transform-origin:50% 0">{K.relogio("0:10")}</div>'

v = VideoLongo("What if you could REWIND real life? (piloto)", FIM, T)

# ── 1. Pergunta + trailer
c = v.cena("c01", 0, pal("l01", 4), S16.fachada())
c.boneco("rewind", 0, 9, x=960, y=1000, h=560, expr="normal")
c = v.cena("c02", pal("l01", 4), ini("l02"), S16.cozinha())
r = c.rosto("rewind", c.t0, c.t1, x=960, y=600, h=900, expr="confiante"); c.rebobina(pal("l01", 5))
c = v.cena("c03", ini("l02"), pal("l02", 2), S16.raios("#19C2C2", "#13A8A8"))
c.objeto(RELOGIO, c.t0, c.t1, 960, 250, 300); c.som(c.t0, "tique", 0.8)
c = v.cena("c04", pal("l02", 2), ini("l03"), S16.fachada())
b = c.boneco("rewind", c.t0, c.t1, x=960, y=1020, h=760, expr="feliz", segura="celular"); c.comemora(b, pal("l02", 4))
c = v.cena("c05", ini("l03"), ini("l05"), S16.cozinha())
b = c.boneco("rewind", c.t0, c.t1, x=760, y=1040, h=820, expr="espanto")
o = c.objeto(COPO, c.t0, pal("l04", 0), 1100, 520, 120, entrada="corte")
c.mover(o, ini("l03") + 0.1, 0.25, rotation=100, x=60, y=380, ease="power2.in")
c.objeto(POCA, ini("l03") + 0.35, pal("l04", 0), 1180, 930, 300, entrada="corte"); c.som(ini("l03") + 0.35, "bonk", 0.5)
c.rebobina(pal("l04", 0)); c.objeto(COPO, pal("l04", 0) + 0.2, c.t1, 1100, 520, 120, entrada="corte")
c.expressao(b, pal("l04", 0) + 0.25, "confiante")
c = v.cena("c06", ini("l05"), ini("l06"), S16.refeitorio())
b = c.boneco("rewind", c.t0, c.t1, x=700, y=1040, h=820, expr="feliz")
m = c.boneco("mia", c.t0, c.t1, x=1220, y=1040, h=800, expr="normal", espelhar=True)
c.expressao(m, pal("l05", 3) + 0.2, "espanto"); c.expressao(b, pal("l05", 3) + 0.3, "triste")
c = v.cena("c07", ini("l06"), ini("l07"), S16.refeitorio())
c.rosto("rewind", c.t0, c.t1, x=960, y=600, h=900, expr="confiante"); c.rebobina(ini("l06"))
c = v.cena("c08", ini("l07"), ini("l08"), S16.cozinha())
c.rosto("mom", c.t0, c.t1, x=960, y=600, h=900, expr="raiva"); c.tremer(pal("l07", 2), 0.3)
c = v.cena("c09", ini("l08"), pal("l08", 1), S16.cozinha())
c.rosto("mom", c.t0, c.t1, x=960, y=600, h=900, expr="raiva"); c.rebobina(c.t0)
c = v.cena("c10", pal("l08", 1), pal("l08", 2), S16.cozinha())
c.rosto("mom", c.t0, c.t1, x=960, y=600, h=900, expr="espanto"); c.rebobina(c.t0)
c = v.cena("c11", pal("l08", 2), ini("l09"), S16.cozinha())
c.rosto("mom", c.t0, c.t1, x=960, y=600, h=900, expr="tonto"); c.rebobina(c.t0); c.som(c.t0 + 0.4, "bonk", 0.5)
c = v.cena("c12", ini("l09"), pal("l09", 6), S16.palco())
c.boneco("rewind", c.t0, c.t1, x=640, y=900, h=700, expr="confiante")
iv = c.boneco("inverted", c.t0, c.t1, x=1280, y=900, h=700, expr="raiva", entrada="direita")
c = v.cena("c13", pal("l09", 6), ini("l10"), S16.palco(5))
b = c.boneco("rewind", c.t0, c.t1, x=960, y=880, h=620, expr="gargalhada"); c.comemora(b, c.t0 + 0.1)
c.objeto(TROFEU, c.t0 + 0.15, c.t1, 1250, 420, 200); c.reacao(c.t0 + 0.1)
c = v.cena("c14", ini("l10"), ini("l11"), S16.arena())
g = c.boneco("granny", c.t0, c.t1, x=820, y=1040, h=820, expr="estrela", chapeu="headset")
c.boneco("rewind", c.t0, c.t1, x=1260, y=1040, h=760, expr="feliz"); c.comemora(g, pal("l10", 2))
c = v.cena("c15", ini("l11"), pal("l11", 5), S16.rua())
c.boneco("oops", c.t0, c.t1, x=1130, y=1000, h=600, expr="normal")
p = c.objeto(PLACA, pal("l11", 2), c.t1, 1130, 470, 300, entrada="corte")
c.mover(p, pal("l11", 2), 0.6, y=260, rotation=14, ease="power2.in"); c.som(pal("l11", 2), "whoosh", 0.6)
c = v.cena("c16", pal("l11", 5), ini("l12"), S16.rua())
c.rebobina(c.t0)
c.boneco("oops", c.t0, c.t1, x=1340, y=1000, h=600, expr="espanto")
b = c.boneco("rewind", c.t0 + 0.3, c.t1, x=1000, y=1000, h=640, expr="confiante", entrada="esquerda")
c.objeto(PLACA, c.t0 + 0.55, c.t1, 1000, 360, 280, entrada="cai"); c.braco(b, c.t0 + 0.5, "e", -150); c.braco(b, c.t0 + 0.5, "d", 150)
c = v.cena("c17", ini("l12"), ini("l13"), S16.quarto(True))
c.boneco("rewind", c.t0, c.t1, x=1120, y=900, h=560, expr="triste"); c.spotlight(c.t0, x=1120, y=650)
c = v.cena("c18", ini("l13"), ini("l14"), S16.quarto(True))
c.rosto("rewind", c.t0, c.t1, x=960, y=600, h=900, expr="triste")
c = v.cena("c19", ini("l14"), fim("l14") + 0.1, S16.quarto(True), zoom=0.0)
c.close_extremo("rewind", c.t0, c.t1, expr="serio")
v.rewind(t0=fim("l14") + 0.1, dur=0.7)

# ── 2. Vida normal
c = v.cena("c20", ini("l15"), ini("l16"), S16.fachada())
b = c.boneco("rewind", c.t0, c.t1, x=960, y=1000, h=620, expr="feliz"); c.acenar(b, c.t0 + 0.2)
c.nome("REWIND KID", c.t0 + 0.2, c.t1, 960, 250); c.som(c.t0 + 0.2, "pop", 0.5)
c = v.cena("c21", ini("l16"), ini("l17"), S16.fachada())
c.rosto("rewind", c.t0, c.t1, x=960, y=600, h=900, expr="confiante")
c = v.cena("c22", ini("l17"), ini("l18"), S16.refeitorio())
c.boneco("rewind", c.t0, c.t1, x=640, y=1040, h=760, expr="normal")
c.objeto(BANDEJA, c.t0, c.t1, 820, 640, 230, entrada="corte")
c.boneco("oops", c.t0, c.t1, x=1300, y=1040, h=740, expr="feliz")
c = v.cena("c23", ini("l18"), ini("l19"), S16.refeitorio())
c.rosto("oops", c.t0, c.t1, x=960, y=600, h=900, expr="espanto")
c = v.cena("c24", ini("l19"), pal("l19", 2), S16.refeitorio())
o = c.boneco("oops", c.t0, c.t1, x=960, y=1040, h=760, expr="grito")
c.mover(o, c.t0 + 0.1, 0.3, rotation=-70, x=-120, y=120, ease="power2.in"); c.som(c.t0 + 0.35, "bonk", 0.7)
c = v.cena("c25", pal("l19", 2), pal("l19", 5), S16.refeitorio())
t_ = c.objeto(BANDEJA, c.t0, c.t1, 500, 700, 260, entrada="corte")
c.mover(t_, c.t0, 0.6, x=900, y=-520, rotation=540, ease="power1.out"); c.som(c.t0, "whoosh", 0.6)
c = v.cena("c26", pal("l19", 5), pal("l19", 6), S16.refeitorio())
c.rosto("rewind", c.t0, c.t1, x=960, y=620, h=900, expr="espanto")
c.objeto(ESPAGUETE, c.t0, c.t1, 960, 60, 300, entrada="cai")
c = v.cena("c27", pal("l19", 6), ini("l20"), S16.refeitorio())
for k, (q, x) in enumerate((("mia", 420), ("rewind", 820), ("oops", 1220), ("granny", 1580))):
    c.boneco(q, c.t0, c.t1, x=x, y=1040, h=640, expr=("espanto", "triste", "tonto", "gargalhada")[k])
    c.objeto(ESPAGUETE, c.t0 + 0.06 * k, c.t1, x, 330, 170, entrada="cai")
c = v.cena("c28", ini("l20"), ini("l21"), S16.refeitorio())
c.rosto("mia", c.t0, c.t1, x=960, y=600, h=900, expr="serio")

# ── 3. Gatilho
c = v.cena("c29", ini("l21"), ini("l22"), S16.quarto(True))
c.boneco("rewind", c.t0, c.t1, x=1100, y=960, h=600, expr="normal")
c.objeto(FAISCA, pal("l21", 6), c.t1, 520, 300, 220); c.flash(pal("l21", 6), "#FFF36B", 0.6)
c.onomatopeia("ZZAP!", pal("l21", 6), 640, 220, cor="#FFF36B", tam=120, som="boom")
c = v.cena("c30", ini("l22"), fim("l23"), S16.tv(), zoom=0.05)
c.janela("◄◄ REWIND UNLOCKED", "Hold to go back 10 seconds", ini("l23"), c.t1, tipo="sistema", botao="START", y=240)
c.rebobina(pal("l23", 1))
c = v.cena("c31", fim("l23"), ini("l25"), S16.fachada())
c.boneco("rewind", c.t0, c.t1, x=960, y=1020, h=620, expr="estrela")
c.cartao_dia("DAY ONE", "REWIND EVERYTHING", ini("l24") + 0.4, icone="◄◄", dur=c.t1 - ini("l24") - 0.4 + 1.2)
c = v.cena("c32", ini("l25"), FIM, S16.fachada())
c.rosto("rewind", c.t0, c.t1, x=960, y=600, h=900, expr="gargalhada"); c.rebobina(pal("l25", 1))

v.legendas_auto(cores={"rewind": "ciano", "rewind.": "ciano", "rewind!": "ciano", "rewind,": "ciano", "NOW.": "vermelho",
                       "Mia?": "rosa", "Granny's": "roxo", "five,": "amarelo", "never": "vermelho", "Spaghetti.": "laranja",
                       "unlocked.": "verde", "one.": "amarelo", "Ten": "amarelo", "weird.": "rosa"},
                fortes=("NOW.", "never", "Spaghetti.", "unlocked."))
v.gravar(".")
