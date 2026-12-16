# "Every time MOM says NO, the LAVA rises?!" — Short do RewindKid com cenas 3D do jogo (~80 s). Modelo: torre-queda.
# História: o Oops liga a lava do jogo à voz da mãe (NO = sobe, YES = desce). O pai com fome (subtrama) faz a lava
# chegar ao andar 99 com a Mia lá em cima. O Rewind faz as perguntas "certas" para a mãe dizer YES; a lava escoa,
# mas agora ele tem de arrumar o quarto, fazer a lição e dormir às 7 — e o pai ganha a pizza sem esforço.
# Detalhe plantado: a tela do Oops (l06–l07) com "YES = lava desce" decide o final. Loop: "five more minutes?" → "NO."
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
for f_ in tempos:                              # o whisper às vezes dá o mesmo tempo a 2 palavras: legenda de duração 0 fica presa na tela
    w_ = f_["palavras"]
    for k_ in range(1, len(w_)):
        if w_[k_]["t"] < w_[k_-1]["t"] + 0.15: w_[k_]["t"] = round(w_[k_-1]["t"] + 0.2, 3)
off = json.load(open("roteiro/offsets.json", encoding="utf-8"))
falas = {f["id"]: f for f in json.load(open("roteiro/falas.json", encoding="utf-8"))}
F = {f["id"]: f for f in tempos}
ids = [f["id"] for f in tempos]
def ini(i): return F[i]["palavras"][0]["t"]
def pal(i, k): w = F[i]["palavras"]; return w[min(k, len(w) - 1)]["t"]   # o whisper às vezes junta palavras
def fim(i):
    k = ids.index(i); return off["offsets"][ids[k+1]] if k + 1 < len(ids) else off["total"]
def corte(t): return round(t - 0.04, 3)

REW = 0.7
FIM = round(off["total"] + 0.3 + REW, 2)
v = VideoRico("Every time MOM says NO, the LAVA rises?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); LAR = ("#FF8A1F", "#E8501A")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")

# ───────── 3D
DUR3 = {"sobe": 6, "server": 7, "topo": 6, "desce": 7}
def cena3d(id, a, b, nome, ini_=0.0, sync=None):
    """Plano com um clipe 3D em tela cheia. sync=(t_no_clipe, t_absoluto) faz a ação do clipe cair na palavra."""
    c = v.cena(id, a, b, S.ceu_aberto(), zoom=0.0)   # céu por baixo: o REWIND mostra céu, não preto
    d = b - a
    i = max(0.0, sync[0] - (sync[1] - a)) if sync else ini_
    i = min(i, max(0.0, DUR3[nome] - d))
    if i + d > DUR3[nome] + 0.01: print(f"AVISO 3D {nome}: plano de {d:.2f}s passa do clipe")
    c.html.append(f'<video id="{c.id}-v3" class="clip" src="assets/3d/{nome}.mp4" muted playsinline data-start="0" data-duration="{round(d,3)}" '
                  f'data-track-index="9" data-media-start="{round(i,3)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2"></video>')
    return c
SOBE = 1.7 + 0.35                # no clipe "sobe": a lava chega no andar
QU = [0.7, 2.2, 3.5]; DRENA, FESTA = 4.6, 5.3   # no clipe "desce"

def lava_topo(c, a, b, andar, y=150):
    """A pergunta aberta fica no topo: em que andar a lava está agora."""
    html = (f'<div style="background:#3A1206;border:6px solid #fff;border-radius:28px;color:#fff;font:900 58px/1.15 Montserrat;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🌋 LAVA: FLOOR <span style="color:#FF8A1F">{andar}</span></div>')
    return c.objeto(html, a, b, 540, y, 660, z=46, entrada="corte")

def abertura(c, a, b, expr="espanto"):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr=expr, segura="celular")
    c.janela("⚠️ SERVER RULE", "Every time MOM says NO… the LAVA rises +1 FLOOR", a, b, tipo="alerta", botao="OK?!", y=170)
    return r

def tela_oops(c, a, b, marca=None, y=300):
    """A tela do Oops (o detalhe plantado): a voz da mãe controla a lava. NO = sobe, YES = desce."""
    linha = lambda txt, on, cor: (f'<div style="display:flex;justify-content:space-between;padding:10px 26px;margin:8px 0;border-radius:16px;'
                                  f'background:{cor if on else "#2A2840"};color:#fff">{txt}</div>')
    html = (f'<div style="background:#1C1A26;border:6px solid #fff;border-radius:28px;font:900 58px/1.2 Montserrat;padding:18px 20px;'
            f'box-shadow:0 10px 0 rgba(0,0,0,.3)"><div style="color:#FFD21F;text-align:center;margin-bottom:6px">🎤 MOM&#39;S VOICE</div>'
            f'{linha("“NO” = LAVA ⬆️", marca in (None, "no"), "#E8403A")}{linha("“YES” = LAVA ⬇️", marca in (None, "yes"), "#3BBF5C")}</div>')
    return c.objeto(html, a, b, 540, y, 860, z=47, entrada="pop")

def no_grande(c, t, b, cor="#FF5A4E", texto="NO!", x=540, y=420, rot=-6, tam=170):
    c.onomatopeia(texto, t, x, y, rot=rot, cor=cor, tam=tam, dur=b - t, som="bonk")
    c.tremer(t, 0.3, amp=20)

# ───────── GANCHO (l01): a regra na tela, o Rewind em close → a mãe diz NO → a lava sobe (3D)
a, b = 0, corte(pal("l01", 4))
c = v.cena("gancho", a, b, S16.sala(), zoom=0.05)
abertura(c, a, b); c.pulo_zoom(pal("l01", 2))
a, b = corte(pal("l01", 4)), corte(pal("l01", 7))
c = v.cena("g-mae", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("mom", a, b, 540, 1050, 1300, expr="raiva")
no_grande(c, pal("l01", 6), b)
a, b = corte(pal("l01", 7)), fim("l01")
c = cena3d("g3d", a, b, "sobe", sync=(SOBE, pal("l01", 9)))

# ───────── CONFLITO (l02–l08): o pedido, o NO, a lava sobe, o Oops explica a regra
a, b = fim("l01"), fim("l02")
c = v.cena("pede", a, b, S16.sala(), zoom=0.07)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="triste", segura="celular")
c.objeto(emoji("🙏", 170), pal("l02", 4), b, 830, 640, 190, z=20, entrada="pop")
lava_topo(c, a, b, 0)
a, b = fim("l02"), fim("l03")
c = v.cena("no1", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("mom", a, b, 540, 1050, 1300, expr="raiva")
no_grande(c, ini("l03"), b, texto="NO.")
a, b = fim("l03"), fim("l04")
c = cena3d("s1", a, b, "sobe", sync=(SOBE, pal("l04", 4)))
a, b = fim("l04"), fim("l05")
c = v.cena("mia1", a, b, S.lava(seed=4), zoom=0.08)
c.rosto("mia", a, b, 540, 1100, 1300, expr="susto")
c.onomatopeia("UP!", pal("l05", 4), 800, 520, rot=8, cor="#FF8A1F", tam=130, dur=b - pal("l05", 4), som="whoosh")
lava_topo(c, a, b, 1)
a, b = fim("l05"), corte(pal("l06", 1))
c = v.cena("oops", a, b, S16.quarto(True), zoom=0.1)
c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto", segura="tablet")
a, b = corte(pal("l06", 1)), fim("l06")
c = v.cena("tela", a, b, S16.quarto(True), zoom=0.06)
c.rosto("oops", a, b, 540, 1250, 1200, expr="susto")
tela_oops(c, pal("l06", 4), b)
a, b = fim("l06"), corte(pal("l07", 3))
c = v.cena("regra-no", a, b, S.raios(*VERM), zoom=0.08)
tela_oops(c, a, b, "no", y=620)
c.objeto(emoji("⬆️", 200), pal("l07", 2), b, 540, 1250, 220, z=20, entrada="pop")
a, b = corte(pal("l07", 3)), fim("l07")
c = v.cena("regra-yes", a, b, S.raios(*VERDE), zoom=0.08)
tela_oops(c, a, b, "yes", y=620)
c.objeto(emoji("⬇️", 200), pal("l07", 5), b, 540, 1250, 220, z=20, entrada="pop")
a, b = fim("l07"), fim("l08")
c = v.cena("facil", a, b, S16.quarto(False), zoom=0.07)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante", segura="celular")
c.objeto(emoji("🤐", 170), pal("l08", 3), b, 820, 620, 190, z=20, entrada="pop")
lava_topo(c, a, b, 1)

# ───────── O PAI COM FOME (l09–l17): cada pedido dele = um NO = a lava sobe
a, b = fim("l08"), fim("l09")
c = v.cena("fome", a, b, S16.cozinha(), zoom=0.06, deslize=-20)
c.boneco("dad", a, b, 540, 1850, h=1150, expr="triste")
c.objeto(emoji("🍕", 170), pal("l09", 3), b, 820, 700, 190, z=20, entrada="pop")
a, b = fim("l09"), fim("l10")
c = v.cena("pizza", a, b, S16.cozinha(), zoom=0.08)
c.rosto("dad", a, b, 540, 1180, 1300, expr="feliz")
c.objeto(emoji("🍕", 200), pal("l10", 4), b, 830, 640, 220, z=20, entrada="pop")
a, b = fim("l10"), fim("l11")
c = v.cena("no2", a, b, S16.cozinha(), zoom=0.1)
c.rosto("mom", a, b, 540, 1180, 1300, expr="serio")
no_grande(c, ini("l11"), b, texto="NO.", tam=150)
a, b = fim("l11"), fim("l12")
c = cena3d("v1", a, b, "server", ini_=0.0)
a, b = fim("l12"), fim("l13")
c = v.cena("queijo", a, b, S16.cozinha(), zoom=0.1)
c.rosto("dad", a, b, 540, 1180, 1300, expr="estrela")
c.objeto(emoji("🧀", 200), ini("l13"), b, 820, 640, 220, z=20, entrada="pop")
lava_topo(c, a, b, 5)
a, b = fim("l13"), fim("l14")
c = v.cena("no3", a, b, S.raios(*VERM), zoom=0.12)
c.rosto("mom", a, b, 540, 1050, 1300, expr="raiva")
no_grande(c, ini("l14"), b)
a, b = fim("l14"), corte(pal("l15", 2))
c = cena3d("v2", a, b, "server", sync=(5.6, pal("l15", 0) + 0.3))
a, b = corte(pal("l15", 2)), fim("l15")
c = cena3d("v3", a, b, "server", sync=(5.6, pal("l15", 0) + 0.3))
c.chat([("noob_42", "#39E07A", "LAVA IS COMING!!"), ("xX_pro_Xx", "#FFD21F", "who keeps saying no??"),
        ("Oops", "#4CC35A", "sorry guys")], a, b, y=1300)
a, b = fim("l15"), fim("l16")
c = v.cena("lanche", a, b, S16.cozinha(), zoom=0.08)
c.rosto("dad", a, b, 540, 1180, 1300, expr="triste")
c.objeto(emoji("🍪", 180), pal("l16", 5), b, 820, 640, 200, z=20, entrada="pop")
lava_topo(c, a, b, 20)
for k, cor in enumerate((VERM, LAR, ROXO)):      # "No, no, NO!": um corte por NO
    a = fim("l16") if k == 0 else corte(pal("l17", k))
    b = corte(pal("l17", k + 1)) if k < 2 else fim("l17")
    c = v.cena(f"nos{k}", a, b, S.raios(*cor), zoom=0.12)
    c.rosto("mom", a, b, 540, 1050, 1300 + k * 80, expr="raiva")
    no_grande(c, pal("l17", k), b, texto="NO!" if k < 2 else "NOOO!", rot=[-8, 8, -4][k], tam=[150, 160, 190][k])

# ───────── ANDAR 99 (l18–l22)
a, b = fim("l17"), fim("l18")
c = cena3d("topo", a, b, "topo", sync=(3.3, pal("l18", 4)))
a, b = fim("l18"), fim("l19")
c = v.cena("socorro", a, b, S.lava(seed=7), zoom=0.1)
c.rosto("mia", a, b, 540, 1100, 1300, expr="chorando")
c.onomatopeia("HELP!", pal("l19", 1), 540, 420, rot=-6, cor="#FF5A4E", tam=160, dur=b - pal("l19", 1), som="bonk")
lava_topo(c, a, b, 99, y=170)
a, b = fim("l19"), fim("l20")
c = v.cena("yes", a, b, S16.quarto(False), zoom=0.08)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="serio", segura="celular")
c.onomatopeia("YES?", pal("l20", 3), 540, 420, rot=-6, cor="#6CD45A", tam=150, dur=b - pal("l20", 3), som="pop")
a, b = fim("l20"), fim("l21")
c = v.cena("nunca", a, b, S16.sala(), zoom=0.07)
c.rosto("mom", a, b, 540, 1180, 1300, expr="serio")
c.objeto(emoji("🚫", 200), pal("l21", 2), b, 820, 620, 220, z=20, entrada="pop")
a, b = fim("l21"), fim("l22")
c = v.cena("ideia", a, b, S.raios(*OURO), zoom=0.1)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="confiante")
c.objeto(emoji("💡", 220), pal("l22", 3), b, 820, 520, 240, z=20, entrada="pop")

# ───────── AS PERGUNTAS CERTAS (l23–l30): cada YES = a lava desce
a, b = fim("l22"), fim("l23")
c = v.cena("quarto", a, b, S16.sala(), zoom=0.06)
c.boneco("rewind", a, b, 330, 1850, h=1000, expr="feliz")
c.boneco("mom", a, b, 760, 1850, h=1050, expr="serio")
c.objeto(emoji("🧹", 170), pal("l23", 4), b, 540, 760, 190, z=20, entrada="pop")
a, b = fim("l23"), fim("l24")
c = v.cena("yes1", a, b, S.raios(*VERDE), zoom=0.1)
c.rosto("mom", a, b, 540, 1050, 1300, expr="espanto")
c.onomatopeia("YES?", ini("l24"), 540, 420, rot=-6, cor="#6CD45A", tam=160, dur=b - ini("l24"), som="pop")
a, b = fim("l24"), fim("l25")
c = cena3d("d1", a, b, "desce", sync=(QU[0] + 0.3, pal("l25", 1)))
a, b = fim("l25"), fim("l26")
c = v.cena("licao", a, b, S16.sala(), zoom=0.08)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="feliz")
c.objeto(emoji("📚", 190), pal("l26", 4), b, 820, 640, 210, z=20, entrada="pop")
lava_topo(c, a, b, 89)
a, b = fim("l26"), fim("l27")
c = v.cena("yes2", a, b, S.raios(*VERDE), zoom=0.12)
c.rosto("mom", a, b, 540, 1050, 1300, expr="feliz")
c.onomatopeia("YES!", ini("l27"), 540, 420, rot=6, cor="#6CD45A", tam=170, dur=b - ini("l27"), som="pop")
a, b = fim("l27"), fim("l28")
c = v.cena("cama", a, b, S16.quarto(True), zoom=0.08)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante")
c.objeto('<div style="background:#1C1A26;border:6px solid #fff;border-radius:24px;color:#FFD21F;font:900 80px/1 Montserrat;padding:14px 26px">🛏️ 7:00 PM</div>',
         pal("l28", 5), b, 760, 560, 440, z=20, entrada="pop")
lava_topo(c, a, b, 79)
a, b = fim("l28"), fim("l29")
c = cena3d("d2", a, b, "desce", sync=(QU[2] + 0.2, pal("l29", 1)))
a, b = fim("l29"), fim("l30")
c = cena3d("d3", a, b, "desce", sync=(FESTA, pal("l30", 4)))

# ───────── DESFECHO (l31–l36): a Mia, o pai ganha a pizza, o preço do Rewind
a, b = fim("l30"), fim("l31")
c = v.cena("weird", a, b, S.ceu_aberto(), zoom=0.08)
c.rosto("mia", a, b, 540, 1100, 1300, expr="feliz")
c.objeto(emoji("💖", 160), pal("l31", 3), b, 240, 560, 170, z=20, entrada="pop")
c.objeto(emoji("💖", 120), pal("l31", 4), b, 860, 460, 130, z=20, entrada="pop")
a, b = fim("l31"), fim("l32")
c = v.cena("denovo", a, b, S16.cozinha(), zoom=0.06)
c.boneco("dad", a, b, 540, 1850, h=1150, expr="confiante")
a, b = fim("l32"), fim("l33")
c = v.cena("pizza2", a, b, S16.cozinha(), zoom=0.12)
c.rosto("dad", a, b, 540, 1180, 1300, expr="espanto")
c.objeto(emoji("🍕", 200), ini("l33"), b, 830, 620, 220, z=20, entrada="pop")
a, b = fim("l33"), fim("l34")
c = v.cena("yes3", a, b, S.raios(*VERDE), zoom=0.1)
c.rosto("mom", a, b, 540, 1050, 1300, expr="feliz")
c.onomatopeia("YES.", ini("l34"), 540, 420, rot=-6, cor="#6CD45A", tam=150, dur=b - ini("l34"), som="pop")
a, b = fim("l34"), fim("l35")
c = v.cena("sorte", a, b, S.raios(*OURO), zoom=0.1)
c.rosto("dad", a, b, 540, 1050, 1300, expr="confiante")
for k, (x, y) in enumerate(((220, 520), (860, 460), (180, 1500), (900, 1450))):
    c.objeto(emoji("🍕", 170), pal("l35", 1) + k * 0.12, b, x, y, 190, z=20, entrada="pop")
t_grilos = fim("l35") - 0.45
v.som(t_grilos, "grilos", 0.8)
quadros = [("chorando", None), ("triste", "🧹"), ("triste", "📚"), ("chorando", "🛏️")]
for k, (expr, em) in enumerate(quadros):          # "And you? Room. Homework. Bed at seven."
    a = fim("l35") if k == 0 else corte(pal("l36", [0, 2, 3, 4][k]))
    b = corte(pal("l36", [2, 3, 4][k])) if k < 3 else fim("l36")
    c = v.cena(f"preco{k}", a, b, S16.quarto(True) if k % 2 == 0 else S.raios(*[AZUL, ROXO][k // 2]), zoom=0.1)
    c.rosto("rewind", a, b, 540, 1180, 1300, expr=expr)
    if em: c.objeto(emoji(em, 220), a + 0.03, b, 820, 620, 240, z=20, entrada="pop")

# ───────── CTA do tema (l37): NO
a, b = fim("l36"), fim("l37")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("NO", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@dad", "i just wanted pizza 🍕", "11K"),
                          ("@oops_official", "the mic cable was RIGHT there ok", "7.8K"),
                          ("@mia", "floor 99 was actually kinda pretty", "9.4K")])

# ───────── LOOP (l38–l39): o 1º quadro de novo, a mãe diz NO → REWIND
a, b = fim("l37"), FIM - REW
c = v.cena("final", a, b, S16.sala(), zoom=0.05)
abertura(c, a, b, expr="triste")
c.onomatopeia("NO.", ini("l39"), 540, 1500, rot=-6, cor="#FF5A4E", tam=170, dur=b - ini("l39"), som="bonk")
c.tremer(ini("l39"), 0.3, amp=20)

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "mia": "rosa", "mom": "vermelho", "dad": "laranja"}
v.legendas_auto(cores={"no…": "vermelho", "rose?": "laranja", "minutes?": "amarelo", "floor.": "laranja", "up!": "laranja",
                       "voice.": "roxo", "up.": "vermelho", "down.": "verde", "anything.": "amarelo", "hungry.": "laranja",
                       "pizza?": "laranja", "five": "amarelo", "cheese?": "amarelo", "twenty": "amarelo", "upstairs.": "laranja",
                       "snack?": "laranja", "ninety-nine": "vermelho", "last": "vermelho", "something!": "vermelho",
                       "yes.": "verde", "right": "amarelo", "room?": "amarelo", "ten": "verde", "homework?": "amarelo",
                       "seven?": "amarelo", "drained.": "verde", "saved.": "verde", "weird.": "rosa", "luck.": "amarelo",
                       "no": "vermelho", "it": "amarelo"},
                altos=[(fim("l36"), fim("l37"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("NO…", "ROSE?", "NO.", "UP!", "NO!", "NOOO!", "DO", "YES.", "RIGHT", "YES!", "YES?", "SO", "NO"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l08"), "tenso"), (fim("l08"), fim("l17"), "alegre"), (fim("l17"), fim("l22"), "misterio"),
                     (fim("l22"), fim("l30"), "alegre2"), (fim("l30"), fim("l35"), "final"), (fim("l35"), FIM - REW, "cta")],
            pausas=[(t_grilos, fim("l35") + 0.5)],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
