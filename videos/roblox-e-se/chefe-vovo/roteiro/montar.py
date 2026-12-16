# "The FINAL BOSS of the impossible tower is someone I KNOW?!" — Short do RewindKid com cenas 3D do jogo (~74 s).
# História: o Rewind sobe a torre impossível até o nível 100, onde um chefão de armadura nunca perdeu. As pistas vão
# aparecendo (coque em cima do capacete, "back in my day", agulhas de tricô, cheiro de biscoito) e a pergunta "quem é?"
# fica aberta até o capacete sair (l19): é a Granny, que fez a torre em 2006. No round final ela esquece qual botão é
# o pulo (callback do Short "Mom gave me 60 SECONDS…") e cai. Loop: "where's Grandma going?" → o 1º quadro (o alerta).
# Rode da pasta do vídeo:  PYTHONUTF8=1 <venv-voz>/python roteiro/montar.py
import json, os, sys
RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../..")
sys.path.insert(0, os.path.join(RAIZ, "estilos/roblox-longo/kit"))
sys.path.insert(0, os.path.join(RAIZ, "estilos/roblox-e-se/kit"))
import longo                                   # gestos (CenaLonga) e cenários detalhados (S16)
import kit as K
K.W, K.H = 1080, 1920                          # o import do longo troca para 16:9; o Short é vertical
from kit import Video, emoji
import cenarios as S, sons
S16 = longo.S16

class VideoRico(Video):
    """Video do Short com os personagens gesticulando sozinhos (CenaLonga do kit longo)."""
    def cena(s, id, t0, t1, fundo, zoom=0.06, deslize=0, som_corte="whoosh"):
        c = longo.CenaLonga(s, id, t0, t1, fundo, zoom, deslize); s.cenas.append(c)
        if som_corte and t0 > 0.05: s.som(t0, som_corte, 0.35)
        return c
    def gravar(s, pasta="."):
        for c in s.cenas: c.emitir_gestos()
        super().gravar(pasta)

tempos = json.load(open("roteiro/tempos.json", encoding="utf-8"))
for f_ in tempos:                              # o whisper às vezes dá o mesmo tempo a 2 palavras: legenda de duração 0 fica presa
    w_ = f_["palavras"]
    for k_ in range(1, len(w_)):
        if w_[k_]["t"] < w_[k_-1]["t"] + 0.15: w_[k_]["t"] = round(w_[k_-1]["t"] + 0.2, 3)
off = json.load(open("roteiro/offsets.json", encoding="utf-8"))
falas = {f["id"]: f for f in json.load(open("roteiro/falas.json", encoding="utf-8"))}
F = {f["id"]: f for f in tempos}
ids = [f["id"] for f in tempos]
def ini(i): return F[i]["palavras"][0]["t"]
def pal(i, k): w = F[i]["palavras"]; return w[min(k, len(w) - 1)]["t"]
def fim(i):
    k = ids.index(i); return off["offsets"][ids[k+1]] if k + 1 < len(ids) else off["total"]
def corte(t): return round(t - 0.04, 3)

REW = 0.7
FIM = round(off["total"] + 0.3 + REW, 2)
v = VideoRico("The FINAL BOSS of the impossible tower is someone I KNOW?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); LAR = ("#FF8A1F", "#E8501A")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")
NOITE = ("#3A2A6A", "#1C1A3A")

# ───────── 3D
DUR3 = {"sobe": 6, "torre": 7, "chefe": 7, "queda": 6.5}
def cena3d(id, a, b, nome, ini_=0.0, sync=None):
    """Plano com um clipe 3D em tela cheia. sync=(t_no_clipe, t_absoluto) faz a ação do clipe cair na palavra."""
    c = v.cena(id, a, b, S.ceu_aberto(), zoom=0.0)
    d = b - a
    i = max(0.0, sync[0] - (sync[1] - a)) if sync else ini_
    i = min(i, max(0.0, DUR3[nome] - d))
    if i + d > DUR3[nome] + 0.01: print(f"AVISO 3D {nome}: plano de {d:.2f}s passa do clipe")
    c.html.append(f'<video id="{c.id}-v3" class="clip" src="assets/3d/{nome}.mp4" muted playsinline data-start="0" data-duration="{round(d,3)}" '
                  f'data-track-index="9" data-media-start="{round(i,3)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2"></video>')
    return c
SOBE = 1.7 + 0.35      # clipe "sobe": a lava chega no andar
EMPURRA = 4.74         # clipe "torre": o Inverted empurra o Rewind
LEVANTA = 2.9          # clipe "chefe": o chefão fica de pé
PULA = 1.3             # clipe "queda": a vovó pula para o lado errado

def nivel(c, a, b, n, y=150):
    """A pergunta aberta fica no topo: em que nível estamos e quem é o chefão."""
    html = (f'<div style="background:#2A1240;border:6px solid #fff;border-radius:28px;color:#fff;font:900 58px/1.15 Montserrat;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🗼 LEVEL <span style="color:#FFD21F">{n}</span> · BOSS: ???</div>')
    return c.objeto(html, a, b, 540, y, 820, z=46, entrada="corte")

def abertura(c, a, b, expr="espanto"):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr=expr, segura="celular")
    c.janela("⚠️ LEVEL 100", "FINAL BOSS: ??? · 9,999 WINS · 0 LOSSES", a, b, tipo="alerta", botao="FIGHT?!", y=170)
    return r

CAPACETE = ('<svg viewBox="0 0 200 170" width="100%"><rect x="8" y="22" width="184" height="140" rx="34" fill="#2A2340" stroke="#0E0C16" stroke-width="8"/>'
            '<rect x="70" y="0" width="60" height="34" rx="14" fill="#3A3550" stroke="#0E0C16" stroke-width="7"/>'   # o "coque" do capacete: a pista
            '<rect x="34" y="78" width="132" height="24" rx="12" fill="#FF3030" stroke="#0E0C16" stroke-width="6"/>'
            '<rect x="40" y="82" width="120" height="8" rx="4" fill="#FFB0B0"/></svg>')
def chefao(c, a, b, x=540, y=1180, h=1300, expr="feliz", revela=None):
    """O chefão em 2D: a Granny escurecida com um capacete por cima. revela=t tira o capacete e acende a cor."""
    r = c.rosto("granny", a, b, x, y, h, expr=expr)
    c.js.append(f'tl.set("#{r}",{{filter:"brightness(0.16) saturate(0)"}},{c.L(a)});')
    k = h / 1300
    cap = c.objeto(CAPACETE, a, b, x, y - 620 * k, 860 * k, z=12, entrada="corte")
    if revela:
        c.mover(cap, revela, 0.55, ease="power2.in", y=-1100, x=260, rotation=40)
        c.js.append(f'tl.to("#{r}",{{filter:"brightness(1) saturate(1)",duration:0.3}},{c.L(revela + 0.15)});')
        c.flash(revela + 0.15); c.som(revela, "whoosh", 0.8)
    return r, cap

def emo(c, e, t, b, x=820, y=620, tam=200):
    return c.objeto(emoji(e, tam), t, b, x, y, tam + 20, z=20, entrada="pop")

# ───────── GANCHO (l01): o alerta do nível 100 → o chefão misterioso
a, b = 0, corte(pal("l01", 9))
c = v.cena("gancho", a, b, S.lava(seed=3), zoom=0.05)
abertura(c, a, b); c.pulo_zoom(pal("l01", 3))
a, b = corte(pal("l01", 9)), fim("l01")
c = v.cena("g-boss", a, b, S.raios(*NOITE), zoom=0.12)
chefao(c, a, b, expr="confiante")
c.onomatopeia("???", pal("l01", 11), 540, 330, rot=-6, cor="#FF5A4E", tam=170, dur=b - pal("l01", 11), som="bonk")
c.tremer(pal("l01", 11), 0.3, amp=18)

# ───────── A VOVÓ (l02): o detalhe plantado
a, b = fim("l01"), fim("l02")
c = v.cena("vovo", a, b, S16.sala(), zoom=0.07)
g = c.rosto("granny", a, b, 540, 1180, 1300, expr="feliz")
c.acenar(g, a + 0.1, 1.2)
emo(c, "😴", pal("l02", 6), b, 830, 560)

# ───────── O CHEFÃO (l03–l05)
a, b = fim("l02"), fim("l03")
c = v.cena("recorde", a, b, S.raios(*NOITE), zoom=0.1)
chefao(c, a, b, 540, 1250, 1150, expr="confiante")
c.contador("WINS", 0, 9999, a, b, t_conta=pal("l03", 3), icone="trofeu", y=170)
c.onomatopeia("0 LOSSES", pal("l03", 7), 540, 560, rot=-5, cor="#FF5A4E", tam=110, dur=b - pal("l03", 7), som="bonk")
a, b = fim("l03"), fim("l04")
c = v.cena("oops", a, b, S16.quarto(True), zoom=0.1)
c.rosto("oops", a, b, 540, 1180, 1300, expr="susto", segura="tablet")
emo(c, "❓", pal("l04", 5), b, 830, 580)
a, b = fim("l04"), fim("l05")
c = v.cena("primeiro", a, b, S.raios(*AZUL), zoom=0.12)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="confiante")
emo(c, "😎", pal("l05", 3), b, 820, 520, 220)

# ───────── NÍVEL 10 (l06–l08): um botão, e o chão vira lava
a, b = fim("l05"), fim("l06")
c = v.cena("n10", a, b, S.lobby(seed=4), zoom=0.08)
c.day(10, a + 0.05, palavra="LEVEL")
r, _ = chefao(c, a, b, 540, 1300, 1100, expr="confiante")
emo(c, "🔴", pal("l06", 5), b, 830, 1080, 210)
nivel(c, a, b, 10)
a, b = fim("l06"), fim("l07")
cena3d("lava3d", a, b, "sobe", sync=(SOBE, pal("l07", 5)))
a, b = fim("l07"), fim("l08")
c = v.cena("facil", a, b, S.lava(seed=7), zoom=0.08)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante")
emo(c, "🔥", pal("l08", 3), b, 820, 600)
nivel(c, a, b, 10)

# ───────── NÍVEL 50 (l09–l11): o chat — "back in my day"
a, b = fim("l08"), fim("l09")
c = v.cena("n50", a, b, S.lobby(seed=6, multidao=6), zoom=0.07)
c.day(50, a + 0.05, palavra="LEVEL")
c.boneco("rewind", a, b, 540, 1850, h=1100, expr="espanto")
nivel(c, a, b, 50)
a, b = fim("l09"), fim("l10")
c = v.cena("chat", a, b, S.tela_cheia("#1E2140"), zoom=0.04)
c.chat([("noob_42", "#39E07A", "the boss is typing..."), ("Inverted", "#FF5DB1", "who is this guy")], a, b,
       comando="back in my day we had NO checkpoints", t_cmd=ini("l10"), y=560)
a, b = fim("l10"), fim("l11")
c = v.cena("inverted", a, b, S.raios(*MAG), zoom=0.12)
c.rosto("inverted", a, b, 540, 1050, 1300, expr="confiante")
emo(c, "🤨", pal("l11", 2), b, 820, 520, 220)

# ───────── NÍVEL 90 (l12–l13): agulhas de tricô e cheiro de biscoito
a, b = fim("l11"), corte(pal("l12", 5))
c = v.cena("n90", a, b, S.raios(*NOITE), zoom=0.08)
c.day(90, a + 0.05, palavra="LEVEL")
chefao(c, a, b, 540, 1300, 1100, expr="confiante")
nivel(c, a, b, 90)
a, b = corte(pal("l12", 5)), fim("l12")
c = v.cena("agulhas", a, b, S.raios(*ROXO), zoom=0.12)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto")
for k, (x, y) in enumerate(((260, 520), (820, 460))):
    agu = c.objeto(emoji("🧶" if k else "🪡", 200), a + k * 0.15, b, x, y, 220, z=20, entrada="pop")
a, b = fim("l12"), fim("l13")
c = v.cena("biscoito", a, b, S16.quarto(True), zoom=0.1)
c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto")
emo(c, "🍪", pal("l13", 6), b, 820, 600, 220)
nivel(c, a, b, 90)

# ───────── NÍVEL 99 (l14–l16): o Inverted empurra, 47 quedas
a, b = fim("l13"), corte(pal("l15", 2))
cena3d("empurra", a, b, "torre", sync=(EMPURRA, pal("l14", 4)))
a, b = corte(pal("l15", 2)), fim("l15")
c = v.cena("quedas", a, b, S.lava(seed=2), zoom=0.1)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="tonto")
c.contador("FALLS", 1, 47, a, b, t_conta=pal("l15", 2), icone="fogo", y=170)
a, b = fim("l15"), fim("l16")
c = v.cena("mais-uma", a, b, S.raios(*VERM), zoom=0.12)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="raiva")
emo(c, "☝️", pal("l16", 4), b, 820, 520, 220)
nivel(c, a, b, 99)

# ───────── NÍVEL 100 (l17–l18): o chefão se levanta
a, b = fim("l16"), fim("l17")
cena3d("boss3d", a, b, "chefe", sync=(LEVANTA, pal("l17", 6)))
a, b = fim("l17"), fim("l18")
c = v.cena("quem", a, b, S.raios(*NOITE), zoom=0.14)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="susto")
c.onomatopeia("WHO?!", pal("l18", 1), 540, 420, rot=-6, cor="#FFD21F", tam=160, dur=b - pal("l18", 1), som="bonk")

# ───────── A REVELAÇÃO (l19–l22)
a, b = fim("l18"), fim("l20")
c = v.cena("revela", a, b, S.raios(*OURO), zoom=0.08)
r, _ = chefao(c, a, b, expr="feliz", revela=pal("l19", 2))
emo(c, "🍪", pal("l20", 4), b, 820, 620, 220)
a, b = fim("l20"), fim("l21")
c = v.cena("vovo-grito", a, b, S.raios(*VERM), zoom=0.14)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="grito")
c.onomatopeia("GRANDMA?!", ini("l21"), 540, 400, rot=-6, cor="#FFD21F", tam=150, dur=b - ini("l21"), som="bonk")
c.tremer(ini("l21"), 0.3, amp=22)
a, b = fim("l21"), corte(pal("l22", 7))
c = v.cena("2006", a, b, S16.sala(), zoom=0.08)
c.rosto("granny", a, b, 540, 1180, 1300, expr="confiante")
c.janela("🗼 IMPOSSIBLE TOWER", "CREATED BY: grandma_2006", pal("l22", 4), b, tipo="vitoria", botao=None, y=170)
a, b = corte(pal("l22", 7)), fim("l22")
c = v.cena("demora", a, b, S.raios(*AZUL), zoom=0.12)
c.rosto("granny", a, b, 540, 1050, 1300, expr="dormindo")
emo(c, "⏳", a + 0.05, b, 820, 520, 220)

# ───────── ROUND FINAL (l23–l26)
a, b = fim("l22"), fim("l23")
c = v.cena("vs", a, b, S.raios(*VERM), zoom=0.08)
c.rosto("rewind", a, b, 300, 1250, 900, expr="raiva")
c.rosto("granny", a, b, 790, 1250, 900, expr="confiante")
c.onomatopeia("VS", pal("l23", 3), 540, 560, rot=-8, cor="#FFD21F", tam=200, dur=b - pal("l23", 3), som="bonk")
c.day("FINAL", a + 0.05, palavra="ROUND")
a, b = fim("l23"), fim("l24")
c = v.cena("botao", a, b, S.lobby(seed=8), zoom=0.1)
c.rosto("granny", a, b, 540, 1180, 1300, expr="tonto", segura="celular")
c.janela("CONTROLS", "JUMP = SPACE · ??? = ???", pal("l24", 2), b, tipo="sistema", botao="❓", y=170)
a, b = fim("l24"), fim("l26")
cena3d("queda3d", a, b, "queda", sync=(PULA, pal("l25", 3)))

# ───────── DESFECHO (l27)
a, b = fim("l26"), fim("l27")
c = v.cena("revanche", a, b, S.ceu_aberto(), zoom=0.08)
c.boneco("granny", a, b, 540, 1850, h=1150, expr="tonto")
emo(c, "😴", pal("l27", 2), b, 820, 700)

# ───────── CTA (l28): COOKIE
a, b = fim("l27"), fim("l28")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("COOKIE", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@granny_2006", "which button is jump", "12K"),
                          ("@inverted", "i was NOT pushing. ok i was", "8.1K"),
                          ("@oops_official", "i knew it was the cookies", "9.6K")])

# ───────── LOOP (l29): o 1º quadro de novo → REWIND
a, b = fim("l28"), FIM - REW
c = v.cena("final", a, b, S.lava(seed=3), zoom=0.05)
abertura(c, a, b, expr="espanto")

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "granny": "roxo", "inverted": "rosa"}
v.legendas_auto(cores={"boss": "vermelho", "know?": "amarelo", "nap.": "roxo", "lost.": "vermelho", "face.": "amarelo",
                       "first.": "ciano", "ten.": "amarelo", "button…": "vermelho", "lava.": "laranja", "fifty.": "amarelo",
                       "checkpoints.": "vermelho", "day?": "rosa", "ninety.": "amarelo", "needles?": "roxo", "cookies?": "amarelo",
                       "ninety-nine.": "amarelo", "forty-seven": "vermelho", "one": "amarelo", "hundred.": "amarelo",
                       "up.": "vermelho", "you?": "amarelo", "off…": "amarelo", "cookie?": "amarelo", "grandma?!": "roxo",
                       "six.": "amarelo", "forever.": "roxo", "versus": "vermelho", "jump": "amarelo", "wrong": "vermelho",
                       "beat": "verde", "rematch": "roxo", "cookie": "amarelo", "pro!": "verde", "going?": "amarelo"},
                altos=[(fim("l27"), fim("l28"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("KNOW?", "LAVA.", "NO", "ONE.", "ARE", "GRANDMA?!", "COOKIE"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l08"), "tenso"), (fim("l08"), fim("l16"), "alegre"), (fim("l16"), fim("l21"), "misterio"),
                     (fim("l21"), fim("l26"), "alegre2"), (fim("l26"), fim("l27"), "final"), (fim("l27"), FIM - REW, "cta")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
