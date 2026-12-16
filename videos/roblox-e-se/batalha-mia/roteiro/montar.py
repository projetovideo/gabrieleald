# "Inverted Rewind challenged ME to a battle?!" — 2º vídeo do canal RewindKid (~51 s).
# Correções da análise do 1º vídeo (26,1% ficaram / média 0:42):
#  - 1º quadro: o PROTAGONISTA em close + o desafio já na tela (no 1º vídeo era o Oops e um celular pequeno);
#  - uma pergunta aberta do 1º segundo ao fim ("quem vira noob para sempre?"), com placar no topo;
#  - nenhum personagem novo depois da metade: a Mia (juíza) está plantada no 5º segundo e decide o final;
#  - 50–55 s, sem buraco de som (a pausa de comédia tem grilos).
# Detalhes plantados: "loser becomes a NOOB" (l02) e "I'm the judge" (l03) pagam no fim (l24–l29).
# Rode da pasta do vídeo:  python3 roteiro/montar.py
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../estilos/roblox-e-se/kit"))
from kit import Video, emoji, relogio, gelo
import cenarios as S, sons

tempos = json.load(open("roteiro/tempos.json"))
off = json.load(open("roteiro/offsets.json"))
falas = {f["id"]: f for f in json.load(open("roteiro/falas.json"))}
F = {f["id"]: f for f in tempos}
ids = [f["id"] for f in tempos]
def ini(i): return F[i]["palavras"][0]["t"]
def pal(i, k): return F[i]["palavras"][k]["t"]
def fim(i):
    k = ids.index(i); return off["offsets"][ids[k+1]] if k + 1 < len(ids) else off["total"]
def corte(t): return round(t - 0.04, 3)

REW = 0.7
FIM = round(off["total"] + 0.3 + REW, 2)
v = Video("Inverted Rewind challenged ME to a battle?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); AZUL = ("#36C8FF", "#2C8FD8"); ROSA = ("#FF7AB8", "#E8559A")
ROXO = ("#B48CFF", "#8E6CFF"); VERDE = ("#6CD45A", "#3BBF5C"); VERM = ("#FF5A4E", "#D93A30")
MAG = ("#E04BB0", "#9C1F78"); CIANO = ("#5FE0E0", "#19C2C2")

def placar(c, a, b, r, i, y=150, w=430, grande=False):
    """Placar Rewind × Inverted no topo: a pergunta aberta do vídeo fica sempre na tela."""
    tam = 96 if grande else 58
    html = (f'<div style="background:#1C1A26;border:6px solid #fff;border-radius:28px;color:#fff;font:900 {tam}px/1.15 Montserrat;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">'
            f'<span style="color:#19C2C2">◄◄ {r}</span> : <span style="color:#FF5DB1">{i} ►►</span></div>')
    return c.objeto(html, a, b, 540, y, w * (1.6 if grande else 1), z=46, entrada="pop" if grande else "corte")

def abertura(c, a, b, quem="rewind", expr="espanto", titulo="⚔️ BATTLE REQUEST"):
    """1º quadro (e último): o Rewind Kid em close com o pedido de batalha na tela."""
    r = c.rosto(quem, a, b, 540, 1180, 1300, expr=expr, segura="celular")
    c.janela(titulo, "InvertedRewind challenged you! Loser = NOOB forever", a, b, tipo="alerta", botao="ACCEPT", y=170)
    return r

# ───────── GANCHO (l01): o desafio
a, b = 0, corte(pal("l01", 6))
c = v.cena("gancho", a, b, S.raios(*MAG), zoom=0.05)
r = abertura(c, a, b)
c.pulo_zoom(pal("l01", 3))
a, b = corte(pal("l01", 6)), fim("l01")
c = v.cena("batalha", a, b, S.raios(*VERM), zoom=0.09)
c.rosto("rewind", a, b, 540, 1100, 1350, expr="grito")
c.onomatopeia("⚔️ BATTLE?!", a + 0.05, 540, 420, rot=-6, cor="#FFD21F", tam=120, dur=b - a - 0.05, som="bonk")
c.tremer(a + 0.05, 0.3, amp=18)

# ───────── CONFLITO (l02–l04): as regras e a juíza
a, b = fim("l01"), corte(pal("l02", 2))
c = v.cena("regras", a, b, S.raios(*MAG), zoom=0.07)
c.rosto("inverted", a, b, 540, 1020, 1300, expr="confiante")
c.onomatopeia("3 ROUNDS", pal("l02", 0) + 0.05, 540, 360, rot=-6, cor="#FF5DB1", tam=120, dur=b - pal("l02", 0) - 0.05, som="pop")
a, b = corte(pal("l02", 2)), fim("l02")
c = v.cena("noob", a, b, S.raios(*OURO), zoom=0.1)
n = c.boneco("rewind_noob", a, b, 540, 1850, h=1250, expr="chorando", entrada="pop")
c.onomatopeia("NOOB!", pal("l02", 6), 540, 360, rot=8, cor="#1E6FD9", tam=150, dur=b - pal("l02", 6), som="bonk")
c.flash(pal("l02", 7), "#FFFFFF", 0.5); c.tremer(pal("l02", 7), 0.3, amp=20)
a, b = fim("l02"), fim("l03")
c = v.cena("juiza", a, b, S.raios(*ROSA), zoom=0.07)
c.rosto("mia", a, b, 540, 1050, 1250, expr="feliz", segura="celular")
c.contador("WATCHING LIVE", 0, 1200, a, b, t_conta=pal("l03", 4), dur=0.5, icone="pessoas", y=170)
a, b = fim("l03"), fim("l04")
c = v.cena("facil", a, b, S.raios(*CIANO), zoom=0.08, deslize=-20)
r = c.rosto("rewind", a, b, 540, 1020, 1300, expr="confiante")
c.objeto(emoji("😎", 200), pal("l04", 2), b, 840, 420, 220, z=25, entrada="pop")

# ───────── ROUND 1 (l05–l10): obby race, o speed hack sai pela culatra
a, b = fim("l04"), fim("l05")
c = v.cena("round1", a, b, S.lava(seed=3), zoom=0.05)
c.boneco("rewind", a, b, 330, 1500, h=800, expr="confiante")
c.boneco("inverted", a, b, 760, 1500, h=800, expr="confiante")
c.day(1, ini("l05"), palavra="ROUND")
a, b = fim("l05"), fim("l06")
c = v.cena("corrida", a, b, S.lava(seed=6), zoom=0.07, deslize=-40)
r1 = c.boneco("rewind", a, b, 300, 1500, h=700, expr="serio")
i1 = c.boneco("inverted", a, b, 700, 1500, h=700, expr="confiante")
c.mover(r1, a + 0.1, b - a - 0.1, x=120); c.mover(i1, a + 0.1, b - a - 0.1, x=80)
placar(c, a, b, 0, 0)
a, b = fim("l06"), corte(pal("l07", 2))
c = v.cena("hack", a, b, S.raios(*MAG), zoom=0.07)
c.rosto("inverted", a, b, 540, 1150, 1150, expr="confiante", segura="celular")
c.chat([("Glitch", "#39E07A", "do it boss hehehe")], a, b, comando="/speed 100", t_cmd=pal("l07", 0), y=200)
a, b = corte(pal("l07", 2)), fim("l07")
c = v.cena("x100", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("inverted", a, b, 540, 1050, 1300, expr="estrela")
c.contador("SPEED", 1, 100, a, b, t_conta=pal("l07", 3), dur=0.4, icone="fogo", y=170, sufixo="x")
a, b = fim("l07"), corte(pal("l08", 3))
c = v.cena("zoom", a, b, S.ceu_aberto(), zoom=0.06)
z1 = c.boneco("inverted", a, b, 300, 1700, h=800, expr="estrela")
c.mover(z1, a + 0.05, b - a - 0.05, x=900, ease="power3.in")
c.onomatopeia("ZOOOM!", a + 0.1, 400, 500, rot=-8, cor="#FF5DB1", tam=130, dur=b - a - 0.1, som="whoosh")
a, b = corte(pal("l08", 3)), fim("l08")
c = v.cena("cai", a, b, S.ceu_aberto(), zoom=0.08)
q = c.boneco("inverted", a, b, 540, 1300, h=700, expr="grito")
c.mover(q, a + 0.05, b - a - 0.05, y=1600, rotation=200, ease="power2.in")
c.objeto(emoji("💨", 200), a, b, 780, 600, 220, z=20, entrada="pop")
a, b = fim("l08"), fim("l09")
c = v.cena("quis", a, b, S.lava(seed=8), zoom=0.08)
r = c.rosto("inverted", a, b, 540, 1020, 1300, expr="triste")
c.expressao(r, pal("l09", 3), "confiante")
a, b = fim("l09"), corte(pal("l10", 3))
c = v.cena("ponto1", a, b, S.raios(*ROSA), zoom=0.07)
c.rosto("mia", a, b, 540, 1050, 1250, expr="feliz", segura="celular")
placar(c, a, pal("l10", 2), 0, 0); placar(c, pal("l10", 2), b, 1, 0)
a, b = corte(pal("l10", 3)), fim("l10")
c = v.cena("comemora1", a, b, S.lava(seed=3), zoom=0.08)
rr = c.boneco("rewind", a, b, 330, 1650, h=900, expr="gargalhada")
c.boneco("inverted", a, b, 800, 1700, h=750, expr="chorando")
c.comemora(rr, a + 0.1)
placar(c, a, b, 1, 0, y=380, grande=True)

# ───────── ROUND 2 (l11–l16): sword fight, o Oops derruba o Wi-Fi
a, b = fim("l10"), fim("l11")
c = v.cena("round2", a, b, S.lobby(seed=4, multidao=0), zoom=0.05)
c.boneco("rewind", a, b, 330, 1750, h=850, expr="confiante")
c.boneco("inverted", a, b, 760, 1750, h=850, expr="raiva")
c.objeto(emoji("⚔️", 220), a, b, 540, 1100, 240, z=20, entrada="corte")
c.day(2, ini("l11"), palavra="ROUND")
a, b = fim("l11"), corte(pal("l12", 2))
c = v.cena("espadas", a, b, S.lobby(seed=5, multidao=0), zoom=0.1)
c.boneco("rewind", a, b, 380, 1750, h=950, expr="raiva")
c.boneco("inverted", a, b, 720, 1750, h=950, expr="raiva")
c.objeto(emoji("⚔️", 300), a, b, 540, 900, 320, z=20, entrada="pop")
c.onomatopeia("CLANG!", pal("l12", 1), 540, 420, rot=-8, cor="#FFD21F", tam=130, dur=b - pal("l12", 1), som="bonk")
c.tremer(pal("l12", 1), 0.25)
placar(c, a, b, 1, 0)
a, b = corte(pal("l12", 2)), fim("l12")
c = v.cena("casa", a, b, S.quarto(noite=False), zoom=0.06)
c.boneco("rewind", a, b, 280, 1800, h=900, expr="serio", segura="celular")
o = c.boneco("oops", a, b, 1300, 1800, h=900, expr="feliz")
c.mover(o, a + 0.05, 0.5, x=780)
c.objeto(emoji("📶", 160), a, b, 560, 1640, 170, z=20, entrada="corte")
a, b = fim("l12"), fim("l13")
c = v.cena("wifi", a, b, S.quarto(noite=False), zoom=0.09)
c.rosto("oops", a, b, 540, 1050, 1300, expr="espanto")
c.objeto(emoji("🔌", 220), a, b, 830, 1250, 240, z=25, entrada="pop", rot=-20)
c.onomatopeia("📶❌", pal("l13", 4), 300, 420, rot=-8, cor="#FF5A4E", tam=120, dur=b - pal("l13", 4), som="bonk")
a, b = fim("l13"), fim("l14")
c = v.cena("lag", a, b, S.raios(*AZUL), zoom=0.1)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="grito", segura="celular")
c.objeto(gelo(), pal("l14", 1), b, 540, 0, 1080, 1920, z=40, entrada="corte")
c.onomatopeia("999 ms", ini("l14"), 540, 360, rot=-6, cor="#FF5A4E", tam=120, dur=b - ini("l14"), som="alarme")
c.tremer(pal("l14", 2), 0.3, amp=20)
a, b = fim("l14"), fim("l15")
c = v.cena("perde", a, b, S.lobby(seed=5, multidao=0), zoom=0.08)
c.boneco("rewind", a, b, 330, 1750, h=850, expr="dormindo")
c.objeto(gelo(), a, b, 330, 950, 640, 900, z=15, entrada="corte")
iv = c.boneco("inverted", a, b, 770, 1750, h=950, expr="gargalhada")
c.comemora(iv, pal("l15", 1))
c.objeto(emoji("⚔️", 200), pal("l15", 1), b, 900, 800, 220, z=25, entrada="pop")
placar(c, a, b, 1, 0)
a, b = fim("l15"), fim("l16")
c = v.cena("ponto2", a, b, S.raios(*ROSA), zoom=0.08)
c.rosto("mia", a, b, 540, 1100, 1200, expr="espanto", segura="celular")
placar(c, a, b, 1, 1, y=330, grande=True)

# ───────── ROUND 3 (l17–l22): build battle, o Glitch explode o próprio chefe
a, b = fim("l16"), fim("l17")
c = v.cena("round3", a, b, S.ceu_aberto(), zoom=0.05)
c.boneco("rewind", a, b, 330, 1750, h=850, expr="confiante")
c.boneco("inverted", a, b, 760, 1750, h=850, expr="confiante")
c.objeto(emoji("🧱", 160), a, b, 540, 1450, 170, z=20, entrada="corte")
c.day(3, ini("l17"), palavra="ROUND")
a, b = fim("l17"), corte(pal("l18", 2))
c = v.cena("castelo", a, b, S.ceu_aberto(), zoom=0.08)
c.objeto(emoji("🏰", 620), a, b, 620, 700, 640, z=8, entrada="pop")
c.boneco("rewind", a, b, 250, 1800, h=800, expr="feliz")
placar(c, a, b, 1, 1)
a, b = corte(pal("l18", 2)), fim("l18")
c = v.cena("estatua", a, b, S.ceu_aberto(), zoom=0.07)
c.boneco("inverted", a, b, 620, 1750, h=1500, expr="confiante", z=6, balanco=False)
c.boneco("inverted", a, b, 200, 1820, h=500, expr="gargalhada", z=12)
c.boneco("glitch", a, b, 950, 1820, h=480, expr="gargalhada", entrada="pop", z=12)
placar(c, a, b, 1, 1)
a, b = fim("l18"), fim("l19")
c = v.cena("glitch", a, b, S.raios(*ROXO), zoom=0.1)
c.rosto("glitch", a, b, 540, 1020, 1300, expr="gargalhada")
c.objeto(emoji("🧨", 260), pal("l19", 1), b, 840, 1180, 280, z=25, entrada="pop", rot=15)
c.tremer(pal("l19", 2), 0.3, amp=20)
a, b = fim("l19"), corte(pal("l20", 4))
c = v.cena("explode", a, b, S.ceu_aberto(), zoom=0.08)
c.boneco("inverted", a, b, 540, 1750, h=1500, expr="confiante", z=6, balanco=False)
c.objeto(emoji("🧨", 200), a, pal("l20", 3), 540, 1350, 220, z=20, entrada="corte")
c.objeto(emoji("💥", 900), pal("l20", 3), b, 540, 400, 950, z=30, entrada="pop")
c.flash(pal("l20", 3), "#FFD21F", 0.7); c.tremer(pal("l20", 3), 0.4, amp=26); v.som(pal("l20", 3), "boom", 0.9)
a, b = corte(pal("l20", 4)), fim("l20")
c = v.cena("soterrado", a, b, S.ceu_aberto(), zoom=0.1)
c.boneco("inverted", a, b, 540, 1800, h=900, expr="tonto")
for k in range(5):
    c.objeto(emoji("🧱", 170), a + 0.06 * k, b, 300 + k * 120, 600 + (k % 2) * 140, 180, z=20, entrada="cai", poster=k < 2)
a, b = fim("l20"), fim("l21")
c = v.cena("demitido", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("inverted", a, b, 540, 1020, 1300, expr="raiva")
c.onomatopeia("FIRED!", pal("l21", 2), 540, 400, rot=-8, cor="#FF5A4E", tam=150, dur=b - pal("l21", 2), som="bonk")
c.tremer(pal("l21", 2), 0.3, amp=22)
a, b = fim("l21"), fim("l22")
c = v.cena("valeu", a, b, S.raios(*ROXO), zoom=0.06)
c.rosto("glitch", a, b, 540, 1020, 1300, expr="confiante")
c.objeto(emoji("😎", 220), a + 0.1, b, 820, 450, 240, z=25, entrada="pop")

# ───────── VIRADA (l23–l29): a juíza joga a última rodada e vence os dois
a, b = fim("l22"), corte(pal("l23", 3))
c = v.cena("vitoria", a, b, S.raios(*CIANO), zoom=0.07)
rv = c.boneco("rewind", a, b, 540, 1880, h=1250, expr="estrela", chapeu="coroa")
c.comemora(rv, a + 0.1)
placar(c, a, b, 2, 1, y=330, grande=True)
a, b = corte(pal("l23", 3)), fim("l23")
c = v.cena("espera", a, b, S.raios(*ROSA), zoom=0.1)
c.rosto("mia", a, b, 540, 1020, 1300, expr="serio", segura="celular")
c.pulo_zoom(pal("l23", 4)); v.som(pal("l23", 4), "rebobina", 0.6)
a, b = fim("l23"), fim("l24")
c = v.cena("final_round", a, b, S.lava(seed=9), zoom=0.07)
c.rosto("mia", a, b, 540, 1100, 1250, expr="confiante", chapeu="headset", segura="celular")
c.day(4, pal("l24", 4), palavra="ROUND")
a, b = fim("l24"), corte(pal("l25", 3))
c = v.cena("mia_corre", a, b, S.lava(seed=10), zoom=0.08, deslize=-40)
mc = c.boneco("mia", a, b, 200, 1500, h=800, expr="confiante", chapeu="headset")
c.mover(mc, a + 0.05, b - a - 0.05, x=880, ease="power3.in")
c.onomatopeia("ZOOM!", a + 0.1, 500, 500, rot=-6, cor="#FF5DB1", tam=120, dur=b - a - 0.1, som="whoosh")
a, b = corte(pal("l25", 3)), fim("l25")
c = v.cena("tres_s", a, b, S.raios(*OURO), zoom=0.08)
mw = c.boneco("mia", a, b, 540, 1880, h=1200, expr="estrela", chapeu="coroa")
c.objeto(relogio("0:03"), a, b, 540, 220, 420, z=30, entrada="pop")
c.objeto(emoji("🏆", 220), pal("l25", 4), b, 860, 1000, 240, z=30, entrada="pop")
c.comemora(mw, pal("l25", 4))
a, b = fim("l25"), fim("l26")
c = v.cena("pro", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("inverted", a, b, 540, 1020, 1300, expr="grito")
c.tremer(pal("l26", 2), 0.4, amp=20)
a, b = fim("l26"), corte(pal("l27", 3))
c = v.cena("nunca", a, b, S.raios(*AZUL), zoom=0.07)
rn = c.rosto("rewind", a, b, 540, 1020, 1300, expr="triste")
a, b = corte(pal("l27", 3)), fim("l27")
c = v.cena("pra_mia", a, b, S.raios(*ROSA), zoom=0.09)
c.rosto("rewind", a, b, 540, 1020, 1300, expr="feliz")
c.objeto(emoji("💗", 200), a + 0.1, b, 830, 420, 220, z=25, entrada="pop")
a, b = fim("l27"), corte(pal("l28", 3))
c = v.cena("regras2", a, b, S.raios(*ROSA), zoom=0.07)
c.rosto("mia", a, b, 540, 1050, 1250, expr="serio", chapeu="coroa")
a, b = corte(pal("l28", 3)), fim("l28")
c = v.cena("ambos", a, b, S.lobby(seed=11, multidao=0), zoom=0.1)
c.boneco("rewind", a, b, 320, 1800, h=950, expr="espanto")
c.boneco("inverted", a, b, 770, 1800, h=950, expr="espanto")
c.flash(pal("l28", 4), "#FFFFFF", 0.6); c.tremer(pal("l28", 4), 0.3, amp=20)
a, b = fim("l28"), fim("l29")
c = v.cena("noobs", a, b, S.lobby(seed=12, multidao=0), zoom=0.08)
c.boneco("rewind_noob", a, b, 320, 1800, h=950, expr="chorando")
c.boneco("inverted_noob", a, b, 770, 1800, h=950, expr="chorando")
c.nome("RewindKid", a, b, 320, 800, z=30); c.nome("InvertedRewind", a, b, 770, 800, z=30)
c.flash(a + 0.02, "#F5CD30", 0.7); v.som(a + 0.05, "boom", 0.5)
c.janela("FOREVER", "2 new noobs joined the server", pal("l29", 3), b, tipo="sistema", botao=None, y=260)
t_grilos = fim("l29") - 0.45
v.som(t_grilos, "grilos", 0.8)
a, b = fim("l29"), fim("l30")
c = v.cena("estranhos", a, b, S.raios(*ROSA), zoom=0.07)
c.rosto("mia", a, b, 540, 1020, 1300, expr="normal", chapeu="coroa")

# ───────── CTA do tema (l31): REMATCH
a, b = fim("l30"), fim("l31")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("REMATCH", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted_rewind", "the statue was a DECOY", "8.4K"),
                          ("@oops_official", "sorry about the wifi 🔌", "6.9K"),
                          ("@glitch", "worth it 😎", "5.5K")])

# ───────── LOOP (l32): o 1º quadro, mas agora ele é noob → REWIND volta ao desafio
a, b = fim("l31"), FIM - REW
c = v.cena("final", a, b, S.raios(*MAG), zoom=0.05)
r = abertura(c, a, b, quem="rewind_noob", expr="confiante", titulo="⚔️ REMATCH?")
c.pulo_zoom(pal("l32", 3))

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "mia": "rosa", "inverted": "roxo", "glitch": "laranja"}
v.legendas_auto(cores={"me": "amarelo", "battle?!": "vermelho", "noob.": "amarelo", "forever!": "vermelho", "judge.": "rosa",
                       "live!": "vermelho", "never": "ciano", "obby": "verde", "speed": "vermelho", "hundred!": "vermelho",
                       "map.": "vermelho", "one.": "ciano", "zero!": "roxo", "sword": "amarelo", "oops": "verde", "wi-fi?": "verde",
                       "lag?!": "vermelho", "now?!": "vermelho", "build": "amarelo", "boom!": "laranja", "explodes…": "vermelho",
                       "fired!": "vermelho", "wins!": "ciano", "wait.": "vermelho", "judge": "rosa", "last": "vermelho",
                       "three": "amarelo", "seconds.": "amarelo", "pro?!": "amarelo", "mia.": "rosa", "both": "vermelho",
                       "noobs.": "amarelo", "weird.": "rosa", "rematch": "vermelho", "back.": "ciano"},
                altos=[(fim("l30"), fim("l31"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("ME", "BATTLE?!", "NOOB.", "FOREVER!", "BOOM!", "FIRED!", "NOW?!", "PRO?!", "BOTH", "SO", "REMATCH"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l04"), "tenso"), (fim("l04"), fim("l10"), "alegre"), (fim("l10"), fim("l16"), "alegre2"),
                     (fim("l16"), fim("l22"), "alegre3"), (fim("l22"), fim("l25"), "misterio"), (fim("l25"), fim("l29"), "final"),
                     (fim("l29"), FIM - REW, "cta")],
            pausas=[(t_grilos, fim("l29") + 0.6)],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
