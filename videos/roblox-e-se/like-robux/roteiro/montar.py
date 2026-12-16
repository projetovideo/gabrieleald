# "What if every video you LIKED gave you 1 ROBUX?" — Short de ~55 s no estilo "What If… Roblox".
# Receita de crescimento (skill estilo-roblox-e-se/referencias/crescimento.md):
# 1º quadro em close com o celular e o like; rosto grande ≥ 35% do tempo; ≥ 13 acontecimentos/10 s;
# sem pedido de inscrição; comentário de 1 palavra (LIKE) com teclado; som cheio; último plano = primeiro + REWIND.
# Rode da pasta do vídeo:  python3 roteiro/montar.py
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../estilos/roblox-e-se/kit"))
from kit import Video, celular, relogio, emoji, gelo
import cenarios as S, sons

tempos = json.load(open("roteiro/tempos.json"))
off = json.load(open("roteiro/offsets.json"))
F = {f["id"]: f for f in tempos}
ids = [f["id"] for f in tempos]
def ini(i): return F[i]["palavras"][0]["t"]
def pal(i, k): return F[i]["palavras"][k]["t"]
def fim(i):
    k = ids.index(i); return off["offsets"][ids[k+1]] if k + 1 < len(ids) else off["total"]
def corte(t): return round(t - 0.04, 3)          # o corte cai um pouco antes da palavra

REW = 0.7
FIM = round(off["total"] + 0.3 + REW, 2)
v = Video("What if every video you LIKED gave you 1 ROBUX?", FIM, tempos)
ROBUX = '<span class="ico-moeda">R</span>'
LIKE = '<span class="ico-txt">👍</span>'
OURO = ("#FFD21F", "#FFB000"); AZUL = ("#36C8FF", "#2C8FD8"); ROSA = ("#FF7AB8", "#E8559A")
ROXO = ("#B48CFF", "#8E6CFF"); VERDE = ("#6CD45A", "#3BBF5C"); VERM = ("#FF5A4E", "#D93A30")

def abertura(c, a, b, expr="feliz"):
    """O plano do 1º quadro (e do último): você em close, celular na mão, like grande ao lado."""
    r = c.rosto("voce", a, b, 470, 1000, 1300, expr=expr, segura="celular")
    cel = c.objeto(celular(n_like="+1"), a, b, 850, 760, 300, 570, z=20, entrada="corte", rot=8)
    return r, cel

# ───────── 1. GANCHO (l01): "What if every video you LIKED gave you one ROBUX?"
t_liked, t_one = corte(pal("l01", 5)), corte(pal("l01", 8))
c = v.cena("gancho", 0, t_liked, S.raios(*OURO), zoom=0.05)
r, cel = abertura(c, 0, t_liked)
c.expressao(r, pal("l01", 2), "confiante")
c = v.cena("like", t_liked, t_one, S.raios(*AZUL), zoom=0.08)
cel = c.objeto(celular(n_like="1"), t_liked, t_one, 540, 330, 620, 1180, z=10, entrada="corte")
c.objeto(emoji("👆", 220), pal("l01", 5) + 0.12, t_one, 560, 1150, 260, z=30, entrada="pop")
c.pulo_zoom(pal("l01", 5) + 0.15); v.som(pal("l01", 5) + 0.15, "clique", 0.9)
c = v.cena("robux1", t_one, fim("l01"), S.raios(*VERDE), zoom=0.07)
r = c.rosto("voce", t_one, fim("l01"), 540, 1050, 1250, expr="moeda", segura="celular")
c.contador("ROBUX", 0, 1, t_one, fim("l01"), t_conta=pal("l01", 9), dur=0.25, icone=ROBUX, y=300)

# ───────── 2. CONFLITO (l02, l03)
a, b = fim("l01"), fim("l02")
c = v.cena("nada", a, b, S.quarto(noite=True), zoom=0.06, deslize=-20)
r = c.rosto("voce", a, b, 540, 1000, 1300, expr="confiante", segura="celular")
c.expressao(r, pal("l02", 3), "gargalhada"); c.pulo_zoom(pal("l02", 3))
c.onomatopeia("PFFT!", pal("l02", 2), 300, 420, rot=-12, cor="#36C8FF", tam=110, dur=0.6, som="pop")
a, b = fim("l02"), fim("l03")
c = v.cena("mae", a, b, S.quarto(noite=True), zoom=0.07, deslize=20)
m = c.rosto("mae", a, b, 540, 1020, 1300, expr="serio")
c.objeto(relogio("0:10"), pal("l03", 1), b, 800, 1180, 330, z=25, entrada="pop", rot=8)
c.expressao(m, pal("l03", 3), "confiante"); v.som(pal("l03", 1), "tique", 0.8)

# ───────── 3. DAY 1 (l04–l06): 500 likes no ônibus
a, b = fim("l03"), corte(pal("l05", 3))
c = v.cena("day1", a, b, S.ceu_aberto(), zoom=0.05)
c.objeto(emoji("🚌", 760), a, b, 540, 760, 900, z=5, entrada="corte")
vo = c.boneco("voce", a, b, 540, 1880, h=1150, expr="feliz", segura="celular")
c.day(1, ini("l04"))
a, b = corte(pal("l05", 3)), fim("l05")
c = v.cena("quinhentos", a, b, S.raios(*ROSA), zoom=0.08)
c.objeto(celular(n_like="500"), a, b, 540, 380, 560, 1060, z=10, entrada="corte")
c.contador("LIKES", 1, 500, a, b, t_conta=a + 0.05, dur=b - a - 0.1, icone=LIKE, y=260, mais=False)
for k in range(4): v.som(a + 0.1 + k * 0.18, "clique", 0.5)
a, b = fim("l05"), fim("l06")
c = v.cena("r500", a, b, S.raios(*OURO), zoom=0.08)
r = c.rosto("voce", a, b, 540, 1060, 1250, expr="moeda", segura="celular", entrada="pop")
c.contador("ROBUX", 1, 500, a, b, t_conta=ini("l06"), dur=0.5, icone=ROBUX, y=300)

# ───────── 4. DAY 2 (l07–l09): o dedão pega fogo
a, b = fim("l06"), corte(pal("l08", 2))
c = v.cena("day2", a, b, S.sala(), zoom=0.05)
vo = c.boneco("voce", a, b, 540, 1900, h=1250, expr="confiante", segura="celular")
c.day(2, ini("l07"))
a, b = corte(pal("l08", 2)), fim("l08")
t_fire = pal("l08", 7)
c = v.cena("dedao", a, b, S.raios(*VERM), zoom=0.1)
d = c.objeto(emoji("👍", 620), a, b, 540, 520, 700, z=10, entrada="corte")
c.tremer(pal("l08", 3), 0.5, amp=18)
c.objeto(emoji("🔥", 520), t_fire, b, 560, 260, 600, z=20, entrada="pop")
c.flash(t_fire, "#FF9A1F", 0.6); c.onomatopeia("FWOOSH!", t_fire + 0.05, 540, 1450, rot=-8, cor="#FF9A1F", tam=120, dur=b - t_fire, som="whoosh")
a, b = fim("l08"), fim("l09")
c = v.cena("ai", a, b, S.sala(), zoom=0.07)
r = c.rosto("voce", a, b, 540, 1000, 1300, expr="grito")
c.objeto(emoji("🔥", 200), a, b, 860, 1250, 220, z=25, entrada="corte")
for k in range(3):
    t = pal("l09", k); c.tremer(t, 0.2, amp=16); v.som(t, "bonk", 0.5)
c.expressao(r, pal("l09", 2), "chorando")
c.onomatopeia("OW!", pal("l09", 2), 280, 460, rot=-14, cor="#FF5DB1", tam=140, dur=b - pal("l09", 2), som=None)

a, b = fim("l09"), fim("l09b")
c = v.cena("nariz", a, b, S.raios(*ROSA), zoom=0.08)
r = c.rosto("voce", a, b, 540, 1020, 1300, expr="confiante", segura="celular")
c.objeto(emoji("👃", 260), pal("l09b", 5), b, 300, 560, 280, z=30, entrada="pop", rot=-10)
c.pulo_zoom(pal("l09b", 5)); c.expressao(r, pal("l09b", 5), "gargalhada")
c.onomatopeia("BOOP!", pal("l09b", 5) + 0.1, 760, 520, rot=10, cor="#FF5DB1", tam=110, dur=0.5, som="plim")

# ───────── 5. DAY 3 (l10–l12): a máquina de likes com 30 celulares
a, b = fim("l09b"), corte(pal("l11", 3))
c = v.cena("day3", a, b, S.quarto(noite=False), zoom=0.05)
vo = c.boneco("voce", a, b, 540, 1900, h=1250, expr="confiante")
c.objeto(emoji("🛠️", 260), a, b, 860, 1180, 280, z=20, entrada="corte")
c.day(3, ini("l10"))
a, b = corte(pal("l11", 3)), fim("l11")
c = v.cena("maquina", a, b, S.tela_cheia("#1E2140"), zoom=0.06)
t_trinta = pal("l11", 6)
for k in range(30):
    col, lin = k % 5, k // 5
    t = a + 0.05 + (t_trinta - a) * k / 30
    o = c.objeto('<div style="position:relative;font-size:150px;line-height:1;text-align:center">📱'
                 '<span style="position:absolute;left:50%;top:38%;transform:translateX(-50%);font-size:56px">👍</span></div>',
                 t, b, 160 + col * 180, 260 + lin * 175, 170, z=10, entrada="corte", poster=k < 10)
    c.pop(o, t, 0.3, dur=0.12)
for k in range(0, 30, 3): v.som(a + 0.05 + (t_trinta - a) * k / 30, "pop", 0.35)
c.pulo_zoom(t_trinta)
a, b = fim("l11"), fim("l12")
c = v.cena("milhao", a, b, S.raios(*OURO), zoom=0.08)
r = c.rosto("voce", a, b, 540, 1080, 1250, expr="moeda", chapeu="coroa", entrada="pop")
c.contador("ROBUX", 500, 1000000, a, b, t_conta=ini("l12") + 0.1, dur=0.6, icone=ROBUX, y=280)
c.flash(pal("l12", 1), "#FFFFFF", 0.5); v.som(pal("l12", 1), "moedas", 0.9)

# ───────── 6. DAY 4 (l13–l15): compra o servidor; o Noob King trabalha para você
a, b = fim("l12"), corte(pal("l14", 2))
c = v.cena("day4", a, b, S.lobby(seed=4, multidao=0), zoom=0.05)
c.multidao(a, b, n=10, y0=1120, y1=1450, h0=220, h1=360, seed=5)
vo = c.boneco("voce", a, b, 540, 1900, h=1150, expr="confiante", chapeu="coroa")
c.day(4, ini("l13"))
a, b = corte(pal("l14", 2)), fim("l14")
c = v.cena("compra", a, b, S.lobby(seed=6, multidao=0), zoom=0.06)
c.multidao(a, b, n=14, y0=1100, y1=1800, h0=240, h1=480, seed=7)
c.janela("BUY SERVER?", "1,000,000 R$", a, b, tipo="compra", botao="BUY", y=360)
c.objeto(emoji("👆", 200), pal("l14", 3), b, 600, 690, 220, z=60, entrada="pop")
c.flash(pal("l14", 4), "#FFD21F", 0.5); v.som(pal("l14", 4), "caixa", 1.0)
a, b = fim("l14"), corte(pal("l15", 4))
c = v.cena("noob", a, b, S.raios(*ROXO), zoom=0.08)
n = c.rosto("noob", a, b, 540, 1020, 1300, expr="triste", chapeu="coroa")
c.expressao(n, pal("l15", 3), "chorando")
a, b = corte(pal("l15", 4)), fim("l15")
c = v.cena("chefe", a, b, S.lobby(seed=8, multidao=0), zoom=0.06)
n = c.boneco("noob", a, b, 320, 1800, h=1000, expr="triste", chapeu="coroa")
c.objeto(emoji("🧹", 300), a, b, 120, 1050, 300, z=20, entrada="corte", rot=-20)
vo = c.boneco("voce", a, b, 790, 1800, h=1000, expr="confiante", chapeu="coroa", espelhar=True)
c.balao("Yes, boss…", pal("l15", 5), b, 140, 560, cor="#FFFFFF")
c.nome("OWNER", a, b, 790, 700, coroa="👑 YOU")

# ───────── 7. DAY 5 (l16–l19): suspeita, conta congelada, NOOO
a, b = fim("l15"), fim("l16")
c = v.cena("day5", a, b, S.tela_cheia("#3A1430"), zoom=0.05)
r = c.rosto("voce", a, b, 540, 1100, 1200, expr="feliz", chapeu="coroa", segura="celular")
c.day(5, ini("l16"))
a, b = fim("l16"), fim("l17")
c = v.cena("alerta", a, b, S.tela_cheia("#4A0E12"), zoom=0.04)
r = c.rosto("voce", a, b, 540, 1150, 1200, expr="espanto", segura="celular")
c.janela("⚠ SUSPICIOUS LIKING", "DETECTED", ini("l17"), b, tipo="alerta", botao=None, y=300)
c.flash(ini("l17"), "#FF3B3B", 0.5)
a, b = fim("l17"), fim("l17b")
c = v.cena("admins", a, b, S.tela_cheia("#1E2140"), zoom=0.06)
for k in range(15):
    c.objeto(emoji("📱", 140), a, b, 200 + (k % 5) * 170, 300 + (k // 5) * 190, 150, z=10, entrada="corte", poster=k < 5)
lupa = c.objeto(emoji("🔍", 360), a, b, 300, 380, 380, z=30, entrada="corte")
c.mover(lupa, a + 0.05, b - a - 0.1, x=380)
c.nome("ADMIN", pal("l17b", 1), b, 540, 940, coroa="🛡️ STAFF"); c.pulo_zoom(pal("l17b", 3))
a, b = fim("l17b"), fim("l18")
t_frz = pal("l18", 2)
c = v.cena("congela", a, b, S.quarto(noite=True), zoom=0.05)
r = c.rosto("voce", a, b, 540, 1020, 1300, expr="espanto", segura="celular")
c.objeto(gelo(), t_frz, b, 540, 0, 1080, 1920, z=40, entrada="corte")
c.janela("❄ ACCOUNT FROZEN", "Robux locked", t_frz, b, tipo="sistema", botao=None, y=360)
c.flash(t_frz, "#BFF0FF", 0.8); v.som(t_frz, "boom", 0.4); v.som(t_frz, "plim", 0.7)
a, b = fim("l18"), fim("l19")
c = v.cena("nooo", a, b, S.raios(*VERM), zoom=0.1)
r = c.rosto("voce", a, b, 540, 1050, 1300, expr="chorando")
c.tremer(ini("l19"), 0.6, amp=20)
c.contador("ROBUX", 1000000, 0, a, b, t_conta=pal("l19", 2), dur=0.5, icone=ROBUX, y=280, mais=False)
a, b = fim("l19"), fim("l19b")
c = v.cena("maebrava", a, b, S.quarto(noite=True), zoom=0.07)
m = c.rosto("mae", a, b, 540, 1020, 1300, expr="raiva")
c.objeto(emoji("📱", 220), a, pal("l19b", 1), 820, 1150, 240, z=25, entrada="corte")
c.pulo_zoom(pal("l19b", 3)); c.tremer(pal("l19b", 3), 0.25)
t_grilos = fim("l19b") - 0.45
v.som(t_grilos, "grilos", 0.8)

# ───────── 8. A VIRADA: o pai curte UM vídeo (l20–l23)
a, b = fim("l19b"), corte(pal("l20", 3))
c = v.cena("pai", a, b, S.sala(), zoom=0.05)
p = c.boneco("pai", a, b, 540, 1900, h=1250, expr="serio", segura="celular")
a, b = corte(pal("l20", 3)), fim("l20")
c = v.cena("umlike", a, b, S.raios(*AZUL), zoom=0.08)
c.objeto(celular(n_like="1"), a, b, 540, 330, 620, 1180, z=10, entrada="corte")
c.objeto(emoji("👆", 220), pal("l20", 4), b, 560, 1150, 260, z=30, entrada="pop")
c.pulo_zoom(pal("l20", 4)); v.som(pal("l20", 4), "clique", 0.9)
a, b = fim("l20"), fim("l21")
c = v.cena("huh", a, b, S.sala(), zoom=0.07)
p = c.rosto("pai", a, b, 540, 1020, 1300, expr="serio", segura="celular")
c.expressao(p, pal("l21", 1), "confiante")
c.contador("DAD'S ROBUX", 0, 1, a, b, t_conta=pal("l21", 2), dur=0.2, icone=ROBUX, y=280)
a, b = fim("l21"), fim("l21b")
c = v.cena("bonus", a, b, S.raios(*OURO), zoom=0.08)
p = c.rosto("pai", a, b, 540, 1080, 1250, expr="estrela", segura="celular")
c.janela("FIRST LIKE EVER!", "Bonus unlocked", ini("l21b"), b, tipo="vitoria", botao=None, y=260)
c.contador("DAD'S ROBUX", 1, 1000001, pal("l21b", 3), b, t_conta=pal("l21b", 5), dur=0.5, icone=ROBUX, y=560)
c.flash(pal("l21b", 5), "#FFFFFF", 0.5); v.som(pal("l21b", 5), "moedas", 0.9)
a, b = fim("l21b"), fim("l22")
c = v.cena("rico", a, b, S.raios(*OURO), zoom=0.07)
p = c.boneco("pai", a, b, 540, 2000, h=1450, expr="estrela", chapeu="coroa")
c.comemora(p, pal("l22", 3))
c.janela("#1 RICHEST PLAYER", "Dad · 1,000,001 R$", pal("l22", 3), b, tipo="vitoria", botao=None, y=280)
v.som(pal("l22", 3), "yay", 0.6)
a, b = fim("l22"), fim("l22b")
c = v.cena("injusto", a, b, S.raios(*VERM), zoom=0.1)
r = c.rosto("voce", a, b, 540, 1020, 1300, expr="raiva")
c.tremer(pal("l22b", 2), 0.35, amp=20)
c.onomatopeia("GRRR!", pal("l22b", 1), 290, 440, rot=-12, cor="#FF5A4E", tam=120, dur=b - pal("l22b", 1), som="bonk")
a, b = fim("l22b"), fim("l23")
c = v.cena("bordao", a, b, S.quarto(noite=True), zoom=0.07, deslize=-20)
p = c.rosto("pai", a, b, 540, 1020, 1300, expr="confiante", chapeu="coroa")
c.objeto(relogio("0:10"), pal("l23", 1), b, 800, 1200, 330, z=25, entrada="pop", rot=-8)
c.expressao(p, pal("l23", 3), "gargalhada"); v.som(pal("l23", 1), "tique", 0.8)

# ───────── 9. CTA de comentário (l24)
a, b = fim("l23"), fim("l24")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("LIKE", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@obby_queen", "LIKE 👍", "12K"), ("@noob_king", "pls unfreeze me", "8.1K"), ("@dad_gamer", "1 robux rich 😎", "5.4K")])

# ───────── 10. LOOP (l25): mesmo plano do 1º quadro → REWIND
a, b = fim("l24"), FIM - REW
c = v.cena("final", a, b, S.raios(*OURO), zoom=0.05)
r, cel = abertura(c, a, b, expr="confiante")
c.expressao(r, pal("l25", 3), "estrela"); c.pulo_zoom(pal("l25", 3))

v.legendas_auto(cores={"liked": "verde", "robux?": "amarelo", "robux": "amarelo", "robux!": "amarelo", "nothing!": "ciano",
                       "ten": "vermelho", "bed.": "vermelho", "day": "amarelo", "five": "amarelo", "hundred": "amarelo",
                       "fire.": "laranja", "thirty": "ciano", "million": "amarelo", "whole": "verde", "noob": "amarelo",
                       "king": "amarelo", "suspicious": "vermelho", "freezes.": "ciano", "dad": "azul", "one": "verde",
                       "richest": "amarelo", "like": "verde", "nose.": "laranja", "admins": "vermelho",
                       "phones.": "ciano", "now.": "vermelho", "ever!": "amarelo", "bonus:": "amarelo", "fair!": "rosa"},
                altos=[(fim("l23"), fim("l24"))], y_alto=1130,
                fala_cor={"l02": "rosa", "l03": "roxo", "l09": "rosa", "l17": "vermelho", "l19": "rosa", "l21": "ciano", "l23": "ciano", "l25": "rosa", "l19b": "roxo", "l21b": "vermelho", "l22b": "rosa"},
                fortes=("LIKED", "ROBUX?", "NOTHING!", "FIRE.", "MILLION", "WHOLE", "NOOO!", "ROBUX!", "ONE", "LIKE", "NOSE.", "NOW.", "EVER!", "FAIR!"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l03"), "alegre"), (fim("l03"), fim("l06"), "alegre2"), (fim("l06"), fim("l09"), "alegre3"),
                     (fim("l09"), fim("l12"), "cta"), (fim("l12"), fim("l15"), "alegre"), (fim("l15"), fim("l19b"), "tenso"),
                     (fim("l19b"), fim("l21"), "misterio"), (fim("l21"), FIM - REW, "final")],
            pausas=[(t_grilos, fim("l19b") + 0.6)],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
