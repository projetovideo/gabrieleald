# "What if the UNLUCKIEST kid got ADMIN commands?" — 1º vídeo do canal RewindKid (~62 s).
# Elenco e regras do canal: .claude/skills/estilo-roblox-e-se/SKILL.md ("Canal RewindKid").
# Detalhe plantado: no Day 3 o Glitch troca as etiquetas de nome; no Day 4 isso faz o Inverted banir a si mesmo.
# Rode da pasta do vídeo:  python3 roteiro/montar.py
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../estilos/roblox-e-se/kit"))
from kit import Video, celular, emoji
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
v = Video("What if the UNLUCKIEST kid got ADMIN commands?", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); AZUL = ("#36C8FF", "#2C8FD8"); ROSA = ("#FF7AB8", "#E8559A")
ROXO = ("#B48CFF", "#8E6CFF"); VERDE = ("#6CD45A", "#3BBF5C"); VERM = ("#FF5A4E", "#D93A30")
MAG = ("#E04BB0", "#9C1F78")
ADMIN = ('<div style="position:absolute;left:8%;right:8%;bottom:20%;background:#1C1A26;border:5px solid #FFD21F;border-radius:18px;'
         'color:#FFD21F;font:900 46px Montserrat;text-align:center;padding:10px 0">👑 ADMIN</div>')

def abertura(c, a, b, expr="feliz"):
    """1º quadro (e último): o Oops em close com o celular do admin ao lado."""
    r = c.rosto("oops", a, b, 470, 1000, 1300, expr=expr, segura="celular")
    c.objeto(celular(ADMIN, like=False), a, b, 840, 700, 320, 610, z=20, entrada="corte", rot=8)
    return r

def lobby4(c, a, b, quem, y=1700, h=600, exprs=None):
    xs = [200, 420, 640, 860]
    return [c.boneco(q, a, b, xs[k], y, h=h, expr=(exprs or {}).get(q, "normal")) for k, q in enumerate(quem)]

# ───────── GANCHO (l01)
t_adm = corte(pal("l01", 8))
c = v.cena("gancho", 0, t_adm, S.raios(*VERDE), zoom=0.05)
r = abertura(c, 0, t_adm)
c.expressao(r, pal("l01", 3), "espanto"); c.pulo_zoom(pal("l01", 3))
c = v.cena("admin", t_adm, fim("l01"), S.raios(*OURO), zoom=0.08)
c.objeto(celular(ADMIN, like=False), t_adm, fim("l01"), 540, 140, 520, 990, z=10, entrada="corte")
c.flash(pal("l01", 8), "#FFFFFF", 0.5); v.som(pal("l01", 8), "fanfarra", 0.7)

# ───────── CONFLITO (l02–l04)
a, b = fim("l01"), fim("l02")
c = v.cena("sortudo", a, b, S.raios(*VERDE), zoom=0.07)
r = c.rosto("oops", a, b, 540, 1050, 1250, expr="estrela", segura="celular")
c.barra("LUCK", 0, 100, a, b, t_conta=pal("l02", 5), dur=0.4, direita="")
a, b = fim("l02"), corte(pal("l03", 5))
c = v.cena("rewind1", a, b, S.sala(), zoom=0.07, deslize=-20)
c.rosto("rewind", a, b, 540, 1000, 1300, expr="serio", segura="celular")
a, b = corte(pal("l03", 5)), fim("l03")
c = v.cena("rewind1b", a, b, S.raios(*VERM), zoom=0.09)
r = c.rosto("rewind", a, b, 540, 1050, 1400, expr="serio")
c.expressao(r, pal("l03", 8), "espanto"); c.pulo_zoom(pal("l03", 8))
a, b = fim("l03"), fim("l04")
c = v.cena("relax", a, b, S.sala(), zoom=0.07, deslize=20)
r = c.rosto("oops", a, b, 540, 1000, 1300, expr="confiante", segura="celular")
c.expressao(r, pal("l04", 4), "gargalhada")

# ───────── DAY 1 (l05–l09): /fly vira /fry
a, b = fim("l04"), fim("l05")
c = v.cena("day1", a, b, S.lobby(seed=1, multidao=0), zoom=0.05)
c.multidao(a, b, n=10, y0=1100, y1=1450, h0=220, h1=360, seed=2)
c.boneco("oops", a, b, 540, 1880, h=1150, expr="feliz", segura="celular")
c.day(1, ini("l05"))
a, b = fim("l05"), fim("l07")
c = v.cena("digita", a, b, S.raios(*AZUL), zoom=0.06)
c.rosto("oops", a, b, 540, 1150, 1150, expr="confiante", segura="celular")
c.chat([("Mia", "#FF7AB8", "oops is admin?? 😳"), ("RewindKid", "#19C2C2", "pls don't")], a, b,
       comando="/fry all", t_cmd=ini("l07") + 0.1, y=200)
c.onomatopeia("FRY?!", pal("l07", 3) + 0.1, 760, 620, rot=10, cor="#FFD21F", tam=120, dur=b - pal("l07", 3) - 0.1, som="bonk")
a, b = fim("l07"), fim("l08")
c = v.cena("fritas", a, b, S.lobby(seed=3, multidao=0), zoom=0.08)
for k in range(12):
    c.objeto(emoji("🍟", 210), a + 0.04 * k, b, 180 + (k % 4) * 240, 980 + (k // 4) * 260, 220, z=10, entrada="corte", poster=k < 4)
c.janela("SERVER", "Everyone is now: 🍟", ini("l08"), b, tipo="sistema", botao=None, y=360)
c.flash(a + 0.02, "#FFD21F", 0.5); v.som(a + 0.05, "boom", 0.5)
a, b = fim("l08"), fim("l09")
c = v.cena("undo", a, b, S.raios(*AZUL), zoom=0.07)
r = c.rosto("rewind", a, b, 540, 1150, 1150, expr="confiante", segura="celular")
c.chat([("Server", "#FFD21F", "🍟🍟🍟🍟🍟")], a, b, comando="/undo", t_cmd=pal("l09", 5), sistema="Server restored.", y=200)
c.onomatopeia("◄◄", pal("l09", 6), 280, 1000, rot=-8, cor="#19C2C2", tam=140, dur=b - pal("l09", 6), som="rebobina")

# ───────── DAY 2 (l10–l14): o pet vira PEST
a, b = fim("l09"), fim("l10")
c = v.cena("day2", a, b, S.lobby(seed=4, multidao=0), zoom=0.05)
lobby4(c, a, b, ["oops", "mia", "rewind"], y=1800, h=700, exprs={"mia": "feliz", "oops": "feliz"})
c.day(2, ini("l10"))
a, b = fim("l10"), fim("l11")
c = v.cena("pet", a, b, S.raios(*ROSA), zoom=0.07)
r = c.rosto("oops", a, b, 540, 1050, 1250, expr="feliz", segura="celular")
c.objeto(emoji("🐶", 220), pal("l11", 5), b, 820, 520, 240, z=25, entrada="pop")
a, b = fim("l11"), fim("l12")
c = v.cena("pest", a, b, S.raios(*AZUL), zoom=0.06)
c.rosto("oops", a, b, 540, 1150, 1150, expr="confiante", segura="celular")
c.chat([("Mia", "#FF7AB8", "aww a pet? 🥺")], a, b, comando="/give Mia pest", t_cmd=ini("l12"), y=200)
a, b = fim("l12"), fim("l13")
c = v.cena("barata", a, b, S.lobby(seed=5, multidao=0), zoom=0.1)
c.boneco("mia", a, b, 300, 1850, h=1000, expr="grito")
c.objeto(emoji("🪳", 620), a, b, 760, 760, 640, z=20, entrada="cai", rot=-12)
c.tremer(pal("l13", 3), 0.4, amp=20)
c.onomatopeia("EEEK!", pal("l13", 4), 300, 560, rot=-10, cor="#FF5DB1", tam=130, dur=b - pal("l13", 4), som=None)
a, b = fim("l13"), fim("l14")
c = v.cena("heroi", a, b, S.raios(*ROSA), zoom=0.07)
c.boneco("rewind", a, b, 330, 1850, h=1050, expr="confiante", segura="celular")
m = c.boneco("mia", a, b, 790, 1850, h=1000, expr="espanto", espelhar=True)
c.expressao(m, pal("l14", 3), "estrela")
c.objeto(emoji("💗", 180), pal("l14", 4), b, 790, 620, 200, z=30, entrada="pop")

# ───────── DAY 3 (l15–l18): o Inverted e o Glitch; o Glitch troca as etiquetas (detalhe plantado)
a, b = fim("l14"), fim("l15")
c = v.cena("day3", a, b, S.tela_cheia("#2A0F2E"), zoom=0.05)
c.boneco("inverted", a, b, 360, 1850, h=1100, expr="confiante", entrada="cai")
c.boneco("glitch", a, b, 800, 1850, h=950, expr="gargalhada", entrada="cai")
c.day(3, ini("l15"))
a, b = fim("l15"), fim("l16")
c = v.cena("inverted", a, b, S.raios(*MAG), zoom=0.08)
r = c.rosto("inverted", a, b, 540, 1020, 1300, expr="confiante")
c.expressao(r, pal("l16", 6), "raiva")
c.flash(pal("l16", 6), "#E04BB0", 0.6)
c.onomatopeia("INVERTED!", pal("l16", 6), 540, 420, rot=-6, cor="#E04BB0", tam=120, dur=b - pal("l16", 6), som="whoosh")
a, b = fim("l16"), fim("l17")
c = v.cena("glitch", a, b, S.raios(*ROXO), zoom=0.1)
r = c.rosto("glitch", a, b, 540, 1020, 1300, expr="gargalhada")
c.tremer(pal("l17", 1), 0.35, amp=22)
c.onomatopeia("CHAOS!", pal("l17", 1), 300, 440, rot=-14, cor="#39E07A", tam=130, dur=b - pal("l17", 1), som="boom")
a, b = fim("l17"), corte(pal("l18", 4))
c = v.cena("rouba", a, b, S.raios(*ROXO), zoom=0.08)
c.rosto("glitch", a, b, 540, 1050, 1250, expr="gargalhada", segura="celular")
c.objeto(emoji("🏃", 200), pal("l18", 1), b, 840, 500, 220, z=25, entrada="pop")
a, b = corte(pal("l18", 4)), fim("l18")
t_troca = pal("l18", 7)
c = v.cena("etiquetas", a, b, S.lobby(seed=6, multidao=0), zoom=0.06)
lobby4(c, a, b, ["rewind", "inverted", "oops", "mia"], y=1800, h=640,
       exprs={"rewind": "espanto", "inverted": "confiante", "oops": "espanto", "mia": "espanto"})
g = c.boneco("glitch", a, b, 540, 1150, h=500, expr="gargalhada", segura="celular", z=20)
c.mover(g, pal("l18", 1), 0.5, x=420)
xs = [200, 420, 640, 860]
antes = ["RewindKid", "InvertedRewind", "Oops", "Mia"]
depois = ["Oops", "RewindKid", "Mia", "InvertedRewind"]
for k in range(4):
    c.nome(antes[k], a, t_troca, xs[k], 1030, z=30)
    c.nome(depois[k], t_troca, b, xs[k], 1030, z=30)
c.flash(t_troca, "#39E07A", 0.5); v.som(t_troca, "whoosh", 0.7); c.pulo_zoom(t_troca)

# ───────── DAY 4 (l19–l23): o ban volta para ele
a, b = fim("l18"), fim("l19")
c = v.cena("day4", a, b, S.tela_cheia("#2A0F2E"), zoom=0.05)
c.boneco("inverted", a, b, 540, 1880, h=1150, expr="confiante", segura="celular", chapeu="coroa")
c.day(4, ini("l19"))
a, b = fim("l19"), fim("l20")
c = v.cena("ban", a, b, S.raios(*MAG), zoom=0.07)
c.rosto("inverted", a, b, 540, 1150, 1150, expr="confiante", segura="celular", chapeu="coroa")
c.chat([("Glitch", "#39E07A", "do it boss hehehe")], a, b, comando="/ban RewindKid", t_cmd=pal("l20", 4), y=200)
a, b = fim("l20"), fim("l21")
c = v.cena("revela", a, b, S.lobby(seed=7, multidao=0), zoom=0.08)
c.boneco("inverted", a, b, 330, 1850, h=1000, expr="confiante")
c.boneco("rewind", a, b, 790, 1850, h=1000, expr="confiante")
c.nome("RewindKid", a, b, 330, 860, z=30)
c.nome("InvertedRewind", a, b, 790, 860, z=30)
c.objeto(emoji("👇", 160), pal("l21", 4), b, 330, 640, 180, z=35, entrada="pop")
c.pulo_zoom(pal("l21", 6))
a, b = fim("l21"), fim("l22")
c = v.cena("martelo", a, corte(pal("l22", 4)), S.lobby(seed=7, multidao=0), zoom=0.08)
inv = c.boneco("inverted", a, corte(pal("l22", 4)), 540, 1850, h=1100, expr="espanto")
c.objeto(emoji("🔨", 520), a + 0.1, corte(pal("l22", 4)), 560, 420, 560, z=30, entrada="cai", rot=-30)
c.flash(a + 0.35, "#FFFFFF", 0.6); c.tremer(a + 0.35, 0.3, amp=22)
a2 = corte(pal("l22", 4))
c2 = v.cena("banido", a2, b, S.tela_cheia("#4A0E12"), zoom=0.05)
c2.rosto("inverted", a2, b, 540, 1150, 1200, expr="tonto")
c2.janela("BANNED", "Inverted Rewind has been banned.", a2, b, tipo="alerta", botao=None, y=260)
a, b = fim("l22"), fim("l23")
c = v.cena("nooo", a, b, S.raios(*VERM), zoom=0.1)
r = c.rosto("inverted", a, b, 540, 1020, 1300, expr="chorando")
c.tremer(ini("l23"), 0.5, amp=20)

# ───────── DAY 5 (l24–l31): o servidor cai, a mãe corta, a Granny é a dona
a, b = fim("l23"), fim("l24")
c = v.cena("day5", a, b, S.tela_cheia("#3A1430"), zoom=0.05)
c.rosto("rewind", a, b, 540, 1100, 1200, expr="serio", segura="celular")
c.day(5, ini("l24"))
a, b = fim("l24"), corte(pal("l25", 3))
c = v.cena("treme", a, b, S.lobby(seed=9, multidao=0), zoom=0.08)
c.multidao(a, b, n=12, y0=1100, y1=1700, h0=240, h1=460, seed=9)
c.tremer(a + 0.1, b - a - 0.1, amp=24); c.flash(a + 0.2, "#FF3B3B", 0.4)
a, b = corte(pal("l25", 3)), fim("l25")
c = v.cena("crash", a, b, S.tela_cheia("#4A0E12"), zoom=0.04)
c.rosto("oops", a, b, 540, 1150, 1200, expr="grito", segura="celular")
c.janela("⚠ SERVER CRASHED", "Too much chaos detected", pal("l25", 4), b, tipo="alerta", botao=None, y=300)
c.flash(pal("l25", 4), "#FF3B3B", 0.6)
a, b = fim("l25"), fim("l26")
c = v.cena("mom", a, b, S.quarto(noite=True), zoom=0.07)
m = c.rosto("mom", a, b, 540, 1020, 1300, expr="raiva")
c.objeto(emoji("📱", 200), a, pal("l26", 1), 840, 1150, 220, z=25, entrada="corte")
c.pulo_zoom(pal("l26", 2)); c.tremer(pal("l26", 2), 0.25)
t_grilos = fim("l26") - 0.45
v.som(t_grilos, "grilos", 0.8)
a, b = fim("l26"), fim("l27")
c = v.cena("granny1", a, b, S.sala(), zoom=0.05)
gr = c.boneco("granny", a, b, 540, 1880, h=1200, expr="normal", segura="celular")
c.pula(gr, pal("l27", 2))
a, b = fim("l27"), fim("l28")
c = v.cena("granny2", a, b, S.sala(), zoom=0.07)
c.rosto("granny", a, b, 540, 1020, 1300, expr="espanto", segura="celular")
c.objeto(emoji("❓", 180), pal("l28", 3), b, 820, 420, 200, z=25, entrada="pop")
a, b = fim("l28"), fim("l29")
c = v.cena("hacker", a, b, S.raios(*OURO), zoom=0.08)
c.rosto("granny", a, b, 540, 1150, 1150, expr="confiante", chapeu="headset", segura="celular")
c.chat([("Granny", "#D98C5F", "/unban all"), ("Granny", "#D98C5F", "/restore server"), ("Granny", "#D98C5F", "/fix oops")], a, b,
       comando="/owner Granny", t_cmd=pal("l29", 3), y=200)
c.barra("SERVER", 0, 100, a, b, t_conta=pal("l29", 5), dur=0.5, y=760, direita="")
c.onomatopeia("TAP TAP TAP!", ini("l29"), 300, 1380, rot=-8, cor="#FFD21F", tam=90, dur=0.8, som="digita")
a, b = fim("l29"), fim("l30")
c = v.cena("owner", a, b, S.raios(*OURO), zoom=0.07)
gb = c.boneco("granny", a, b, 540, 2000, h=1450, expr="estrela", chapeu="coroa")
c.comemora(gb, pal("l30", 5))
c.janela("NEW OWNER", "👑 Granny", pal("l30", 5), b, tipo="vitoria", botao=None, y=260)
a, b = fim("l30"), fim("l31")
c = v.cena("granny_chocado", a, b, S.raios(*VERM), zoom=0.1)
r = c.rosto("rewind", a, b, 540, 1020, 1300, expr="grito")
c.tremer(ini("l31"), 0.4, amp=20)

# ───────── CTA do tema (l32): UNDO
a, b = fim("l31"), fim("l32")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("UNDO", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@oops_official", "sorry about the fries 🍟", "9.1K"),
                          ("@inverted_rewind", "I wasn't banned. I LEFT.", "7.7K"),
                          ("@mia_star", "the cockroach was NOT cute 😭", "5.2K")])

# ───────── LOOP (l33): o mesmo plano do 1º quadro → REWIND
a, b = fim("l32"), FIM - REW
c = v.cena("final", a, b, S.raios(*VERDE), zoom=0.05)
r = abertura(c, a, b, expr="confiante")
c.expressao(r, pal("l33", 4), "espanto"); c.pulo_zoom(pal("l33", 4))

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "mia": "rosa", "inverted": "roxo", "glitch": "laranja",
             "mom": "vermelho", "granny": "amarelo", "server": "ciano"}
v.legendas_auto(cores={"unluckiest": "vermelho", "admin": "amarelo", "admin!": "amarelo", "admin.": "amarelo", "admin,": "amarelo",
                       "admin?": "amarelo", "lucky!": "verde", "whole": "vermelho", "fly.": "ciano", "fry.": "amarelo", "fry": "amarelo",
                       "undo!": "ciano", "pet!": "rosa", "pest.": "vermelho", "giant": "vermelho", "inverted!": "roxo", "chaos!": "laranja",
                       "name": "verde", "tags.": "verde", "tag.": "verde", "banned.": "vermelho", "crashes.": "vermelho",
                       "now!": "vermelho", "owner.": "amarelo", "granny": "amarelo", "granny?!": "amarelo", "undo": "ciano", "reset": "vermelho"},
                altos=[(fim("l31"), fim("l32"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("ADMIN", "LUCKY!", "FRY.", "UNDO!", "PEST.", "INVERTED!", "CHAOS!", "BANNED.", "CRASHES.", "NOW!", "OWNER.", "GRANNY?!", "RESET"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l04"), "alegre"), (fim("l04"), fim("l09"), "alegre2"), (fim("l09"), fim("l14"), "alegre3"),
                     (fim("l14"), fim("l18"), "misterio"), (fim("l18"), fim("l23"), "tenso"), (fim("l23"), fim("l26"), "tenso"),
                     (fim("l26"), fim("l31"), "final"), (fim("l31"), FIM - REW, "cta")],
            pausas=[(t_grilos, fim("l26") + 0.6)],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
