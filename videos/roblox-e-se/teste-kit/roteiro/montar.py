# Vídeo de teste do kit "What If… Roblox": "What if your GRANDMA played Roblox?" (versão curta, ~17 s).
# Segue a receita v2 (skill estilo-roblox-e-se/referencias/crescimento.md):
# 1º quadro em close, rosto grande ≥ 35% do tempo, ≥ 13 acontecimentos/10 s, sem pedido de inscrição,
# comentário de 1 palavra no fim com teclado, som cheio entre as falas, último quadro emendando no primeiro.
# Rode da pasta do vídeo:  python3 roteiro/montar.py
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../../../estilos/roblox-e-se/kit"))
from kit import Video
import cenarios as S, sons

tempos = json.load(open("roteiro/tempos.json"))
off = json.load(open("roteiro/offsets.json"))
F = {f["id"]: f for f in tempos}
def ini(i): return F[i]["palavras"][0]["t"]                     # início da 1ª palavra
def pal(i, k): return F[i]["palavras"][k]["t"]                   # início da palavra k
ids = [f["id"] for f in tempos]
def fim(i):                                                      # começo da fala seguinte (ou fim da narração)
    k = ids.index(i); return off["offsets"][ids[k+1]] if k + 1 < len(ids) else off["total"]

REW = 0.7
FIM = round(off["total"] + 0.25 + REW, 2)
v = Video("What if your GRANDMA played Roblox?", FIM, tempos)
COOKIE = '<div style="font-size:150px;line-height:1;text-align:center">🍪</div>'

# 1. gancho: 1º quadro já com a cabeça da vovó em ~42% da tela, segurando o objeto do título
t1 = pal("l01", 4)
c = v.cena("gancho", 0, t1, S.raios("#FFD21F", "#FFB000"), zoom=0.06)
r = c.rosto("vovo", 0, t1, 540, 980, 1300, expr="confiante", segura="tablet")
c.expressao(r, pal("l01", 3), "estrela"); c.pulo_zoom(pal("l01", 3))
c = v.cena("gancho2", t1, fim("l01"), S.lobby(seed=4, multidao=0), zoom=0.08)
c.multidao(t1, fim("l01"), n=6, y0=1150, y1=1300, h0=220, h1=300, seed=3)
vo = c.boneco("vovo", t1, fim("l01"), 540, 2250, h=1850, expr="feliz", segura="tablet")
c.nome("GrandmaJoy", t1, fim("l01"), 540, 420)

# 2. conflito: o neto grita (close)
a, b = fim("l01"), fim("l02")
c = v.cena("conflito", a, b, S.sala(), zoom=0.06, deslize=-20)
k = c.rosto("voce", a, b, 540, 980, 1250, expr="espanto", segura="celular")
c.expressao(k, pal("l02", 2), "grito"); c.tremer(pal("l02", 2), 0.3)
c.onomatopeia("NOT KNITTING!", pal("l02", 3), 540, 470, rot=-8, cor="#FF5DB1", tam=96, dur=b - pal("l02", 3), som="bonk")

# 3. Day 1: título no lobby, depois close da vovó, depois biscoitos para o servidor
a, b = fim("l02"), ini("l04")
c = v.cena("day1", a, b, S.lobby(seed=7, multidao=0), zoom=0.05)
c.multidao(a, b, n=10, y0=1120, y1=1450, h0=220, h1=360, seed=8)
c.boneco("vovo", a, b, 540, 1850, h=1100, expr="feliz")
c.day(1, ini("l03"))
a, b = ini("l04"), pal("l04", 5)
c = v.cena("biscoito", a, b, S.raios("#FF9A1F", "#FFB000"), zoom=0.07)
r = c.rosto("vovo", a, b, 540, 1000, 1300, expr="feliz")
c.objeto(COOKIE, pal("l04", 2), b, 820, 1150, 200, z=20, rot=12)
c.expressao(r, pal("l04", 2), "gargalhada")
a, b = pal("l04", 5), fim("l04")
c = v.cena("servidor", a, b, S.lobby(seed=9, multidao=0), zoom=0.07)
c.multidao(a, b, n=16, y0=1050, y1=1800, h0=220, h1=520, seed=12, entrada_onda=a + 0.02)
for n, (x, y) in enumerate([(290, 820), (760, 860), (420, 1000), (660, 1040)]):
    c.objeto(COOKIE, a + n * 0.08, b, x, y, 150, z=30, rot=-12 + n * 8)

# 4. 10.000 amigos: contador + close da vovó coroada
a, b = fim("l04"), pal("l05", 2)
c = v.cena("amigos", a, b, S.lobby(seed=9, multidao=0), zoom=0.07)
c.multidao(a, b, n=14, y0=1100, y1=1800, h0=240, h1=520, seed=14)
c.contador("FRIENDS", 12, 10000, a, b, t_conta=ini("l05") + 0.05, dur=0.5, icone="pessoas", y=300)
v.som(ini("l05") + 0.2, "yay", 0.7)
a, b = pal("l05", 2), fim("l05")
c = v.cena("rainha", a, b, S.raios("#36C8FF", "#2C8FD8"), zoom=0.08)
r = c.rosto("vovo", a, b, 540, 1020, 1300, expr="estrela", chapeu="coroa", entrada="pop")

# 5. Day 5: o obby impossível
a, b = fim("l05"), pal("l08", 3)
c = v.cena("day5", a, b, S.lava(seed=5), zoom=0.05)
c.day(5, ini("l07"))
pro = c.boneco("amigo1", a, b, 700, 1180, h=420, expr="espanto")
c.contador("FAILS", 0, 9999, ini("l08"), b, t_conta=pal("l08", 1), dur=0.5, icone="caveira", y=300, mais=False)
c.mover(pro, pal("l08", 1), 0.45, ease="power2.in", y=900, rotation=40)
c.boneco("vovo", a, b, 230, 1450, h=600, expr="serio")
v.som(pal("l08", 1) + 0.3, "boom", 0.5)
a, b = pal("l08", 3), pal("l08", 6)
c = v.cena("devagar", a, b, S.lava(seed=6), zoom=0.10, deslize=-30)
r = c.rosto("vovo", a, b, 540, 1000, 1250, expr="serio", segura="tablet")
c.expressao(r, pal("l08", 5), "confiante")
v.som(pal("l08", 4), "grilos", 0.5)
a, b = pal("l08", 6), fim("l08")
t_win = pal("l08", 7)
c = v.cena("vence", a, b, S.raios("#FFD21F", "#FFB000"), zoom=0.06)
vo = c.boneco("vovo", a, b, 540, 2150, h=1700, expr="estrela", chapeu="coroa")
c.comemora(vo, t_win)
c.janela("GRANDMA WINS!", "Obby completed 🏆", t_win, b, tipo="vitoria", botao=None, y=320)
c.flash(t_win, "#FFFFFF", 0.7)

# 6. CTA de comentário: 1 palavra, com teclado
a, b = fim("l08"), fim("l09")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("GRANDMA", a, b, t_digita=a + 0.1, y=280)

# 7. Loop: as fotos de férias; o último plano repete o 1º (raios amarelos + close), e o REWIND volta ao começo
a, b = fim("l09"), FIM - REW
c = v.cena("final", a, b, S.raios("#FFD21F", "#FFB000"), zoom=0.07)
r = c.rosto("vovo", a, b, 540, 980, 1300, expr="confiante", segura="tablet")
c.objeto('<div style="font-size:200px;line-height:1;text-align:center">📸</div>', pal("l10", 5), b, 760, 400, 200, z=20, rot=10)
c.expressao(r, pal("l10", 7), "estrela")
c.balao("400 photos", pal("l10", 6), b, 140, 420, cor="#FFD21F")

v.legendas_auto(cores={"GRANDMA": "amarelo", "Roblox?": "verde", "WINS!": "verde", "Day": "amarelo",
                       "Ten": "ciano", "thousand": "ciano", "friends!": "ciano", "cookies": "laranja"},
                altos=[(fim("l08"), fim("l09"))], y_alto=1130, fala_cor={"l02": "rosa"}, fortes=("GRANDMA", "WINS!", "NOT"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l02"), "alegre"), (fim("l02"), fim("l05"), "alegre2"),
                     (fim("l05"), t_win, "tenso"), (t_win, FIM - REW, "final")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
