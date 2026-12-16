# "Someone STOLE the egg… and every LIE makes your HEAD BIGGER?!": Short do RewindKid com cenas 3D do jogo (~65 s).
# História: no servidor, cada mentira infla a cabeça de quem mentiu; serve de detector para achar quem roubou o ovo da Mia.
# Segredo à vista: o ovo está nas costas da Mia em TODAS as cenas dela (o público pode achar antes) e cai quando ela mente
# "I looked EVERYWHERE". O fim manda voltar e procurar; a última fala ("I will never lie again") é mentira e emenda no 1º quadro.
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
FIM = round(off["total"] + 0.55 + REW, 2)
v = VideoRico("Someone STOLE the egg… and every LIE makes your HEAD BIGGER?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); ROSA = ("#FF9CCB", "#FF6FB0")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")

# ───────── 3D
DUR3 = {"balao": 6, "mapa": 7, "lua": 4.5, "cai": 5}
def cena3d(id, a, b, nome, sync):
    """Plano com um clipe 3D em tela cheia. sync=(t_no_clipe, t_absoluto) faz a ação do clipe cair na palavra."""
    c = v.cena(id, a, b, S.ceu_aberto(), zoom=0.0)
    d = b - a; i = sync[0] - (sync[1] - a)
    if i < 0 or i + d > DUR3[nome] + 0.01: print(f"AVISO 3D {nome}: {i:.2f}–{i+d:.2f} fora do clipe")
    i = min(max(0.0, i), max(0.0, DUR3[nome] - d))
    c.html.append(f'<video id="{c.id}-v3" class="clip" src="assets/3d/{nome}.mp4" muted playsinline data-start="0" data-duration="{round(d,3)}" '
                  f'data-track-index="9" data-media-start="{round(i,3)}" style="position:absolute;left:-32px;top:-57px;width:1144px;height:2034px;object-fit:cover;z-index:2"></video>')
    c.som(sync[1], "pop", 1.0); c.som(sync[1] + 0.03, "boom", 0.6); c.tremer(sync[1], 0.35, amp=22)
    return c
CARRO, CASA, MAPA, LUA, CAI = 0.9, 1.0, 4.0, 0.9, 2.2     # instantes das ações em cada clipe

# ───────── peças do vídeo
_n = [0]
def OVO():
    _n[0] += 1; g = f"ovo{_n[0]}"
    pintas = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#8A4B00" stroke-width="4"/>' for x, y, r, c in
                     ((62, 92, 15, "#FF7AB8"), (128, 66, 12, "#fff"), (148, 136, 18, "#FF7AB8"), (88, 158, 20, "#fff"), (44, 168, 11, "#FF7AB8"), (128, 204, 13, "#FF7AB8")))
    return (f'<svg viewBox="0 0 200 250" width="100%" style="display:block;overflow:visible"><defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF0A0"/>'
            f'<stop offset=".5" stop-color="#FFD21F"/><stop offset="1" stop-color="#F09A00"/></linearGradient></defs>'
            f'<path d="M100 8 C150 8 190 90 190 150 C190 208 150 242 100 242 C50 242 10 208 10 150 C10 90 50 8 100 8Z" fill="url(#{g})" stroke="#1A1030" stroke-width="10"/>'
            f'{pintas}<ellipse cx="66" cy="54" rx="13" ry="24" fill="#fff" opacity=".7" transform="rotate(28 66 54)"/></svg>')
CIRCULO = '<svg viewBox="0 0 300 300" width="100%"><ellipse cx="150" cy="150" rx="128" ry="134" fill="none" stroke="#fff" stroke-width="34"/><ellipse cx="150" cy="150" rx="128" ry="134" fill="none" stroke="#FF2D3C" stroke-width="20"/></svg>'

def placar(c, a, b, n, y=165):
    """A pergunta aberta fica no topo o tempo todo, com as mentiras contadas."""
    html = (f'<div style="background:#3A1A5E;border:6px solid #fff;border-radius:28px;color:#fff;font:900 46px/1.25 Montserrat;white-space:nowrap;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🥚 WHO HAS IT? · LIES: <span style="color:#FF7A70">{n}</span></div>')
    return c.objeto(html, a, b, 540, y, 820, z=46, entrada="corte")
def cabeca(c, el, k, t=None):
    """Tamanho da cabeça: sem t, já começa assim; com t, infla na palavra (estouro)."""
    if t is None: c.js.append(f'tl.set("#{el}-svg .cabeca",{{scale:{k},svgOrigin:"120 140"}},0);'); return
    c.js.append(f'tl.to("#{el}-svg .cabeca",{{scale:{k},svgOrigin:"120 140",duration:0.3,ease:"back.out(3)"}},{c.L(t)});')
    c.som(t, "pop", 1.0); c.som(t, "bonk", 0.35); c.tremer(t, 0.22, amp=18)
def emo(c, e, t, b, x=850, y=420, tam=190):
    return c.objeto(emoji(e, tam), t, b, x, y, tam + 20, z=20, entrada="pop")
def mia(c, a, b, expr, ponta=250, y=1180):
    """Close da Mia com a ponta do ovo aparecendo atrás do ombro (camisa e ovo são da mesma cor: escondido à vista)."""
    c.objeto(OVO(), a, b, 955, y + 150 - ponta, 300, z=9, entrada="corte", rot=0)
    return c.rosto("mia", a, b, 500, y, 1300, expr=expr)
def mia_corpo(c, a, b, expr, x=540, y=1850, h=1150):
    c.objeto(OVO(), a, b, x + h * 0.17, y - h * 0.62, h * 0.27, z=9, entrada="corte")
    return c.boneco("mia", a, b, x, y, h=h, expr=expr)
def mentira(c, t, b, x=540, y=330):
    c.onomatopeia("LIE!", t, x, y, rot=-7, cor="#FF5A4E", tam=170, dur=min(0.7, b - t), som="pop")
def abertura(c, a, b, t0=None):
    """O 1º quadro: cabeça já grande, o aviso da regra escrito e o estouro logo no começo. Serve ao loop (t0 = a hora do estouro)."""
    r = c.rosto("rewind", a, b, 540, 1230, 1300, expr="susto" if t0 is None else "confiante")
    i = t0 or a
    j = c.janela("🤥 LIE DETECTED", "1 LIE = BIGGER HEAD", i, b, tipo="alerta", botao=None, y=130)
    if t0 is None: c.js[:] = [x for x in c.js if not (f"#{j}-in" in x and "opacity:0" in x)]      # sem o pop: já está escrito no quadro 0
    return r

# tamanho da cabeça do Rewind nos planos 2D, do começo ao fim da história
K1, K2, K3 = 1.25, 1.42, 1.6

# ───────── GANCHO (l01)
a, b = 0, corte(pal("l01", 7))
c = v.cena("gancho", a, b, S.lobby(seed=3), zoom=0.05)
r = abertura(c, a, b); cabeca(c, r, 1.12); cabeca(c, r, 1.35, 0.2); cabeca(c, r, 1.62, pal("l01", 5))
a, b = corte(pal("l01", 7)), fim("l01")
cena3d("g-gigante", a, b, "mapa", (MAPA, pal("l01", 10)))

# ───────── O ROUBO (l02)
a, b = fim("l01"), corte(pal("l02", 2))
c = v.cena("mia1", a, b, S.lobby(seed=4), zoom=0.08)
mia(c, a, b, "triste", 120); emo(c, "😭", a + 0.05, b, 210, 330)
a, b = corte(pal("l02", 2)), corte(pal("l02", 5))
c = v.cena("sumiu", a, b, S.raios(*ROXO), zoom=0.12)
c.objeto(OVO(), a, b, 540, 560, 480, z=12, entrada="pop")
c.janela("🥚 GOLDEN EGG", "STATUS: STOLEN", pal("l02", 3), b, tipo="alerta", botao=None, y=150)
a, b = corte(pal("l02", 5)), fim("l02")
c = v.cena("mia2", a, b, S.lobby(seed=4), zoom=0.14)
mia(c, a, b, "raiva", 150, y=1120); emo(c, "👉", a + 0.1, b, 190, 560, 190)

# ───────── O REWIND MENTE (l03–l07)
a, b = fim("l02"), corte(pal("l03", 2))
c = v.cena("eu-nao", a, b, S.lobby(seed=5), zoom=0.1)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto"); placar(c, a, b, 0)
a, b = corte(pal("l03", 2)), fim("l04")
c = v.cena("nunca", a, b, S.lobby(seed=5), zoom=0.08)
r = c.rosto("rewind", a, b, 540, 1230, 1300, expr="confiante"); t = ini("l04")
placar(c, a, t, 0); placar(c, t, b, 1); cabeca(c, r, K1, t); c.expressao(r, t, "susto"); mentira(c, t, b)
a, b = fim("l04"), corte(pal("l05", 4))
c = v.cena("toquei", a, b, S.raios(*AZUL), zoom=0.1)
c.objeto(OVO(), a, b, 540, 620, 440, z=12, entrada="corte"); placar(c, a, b, 1)
m = c.objeto(emoji("👆", 260), a, b, 560, 1180, 280, z=20, entrada="corte"); c.mover(m, pal("l05", 2), 0.12, y=-90); c.som(pal("l05", 2), "plim", 0.7)
a, b = corte(pal("l05", 4)), fim("l06")
c = v.cena("uma-vez", a, b, S.lobby(seed=6), zoom=0.08)
r = c.rosto("rewind", a, b, 540, 1260, 1300, expr="confiante"); cabeca(c, r, K1); t, u = pal("l06", 0), pal("l06", 1)
placar(c, a, t, 1); placar(c, t, u, 2); placar(c, u, b, 3)
emo(c, "☝️", pal("l05", 6), t, 900, 330, 150); cabeca(c, r, K2, t); c.expressao(r, t, "susto"); cabeca(c, r, K3, u); mentira(c, t, b)
a, b = fim("l06"), corte(pal("l07", 3))
c = v.cena("ta-bom", a, b, S.raios(*VERM), zoom=0.12)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="raiva"); cabeca(c, r, K3); placar(c, a, b, 3)
a, b = corte(pal("l07", 3)), corte(pal("l08", 2))
c = v.cena("nao-roubei", a, b, S.raios(*VERM), zoom=0.1)
r = c.rosto("rewind", a, b, 540, 1300, 1380, expr="serio"); cabeca(c, r, K3); placar(c, a, b, 3)
c.onomatopeia("TRUE!", ini("l08"), 540, 330, rot=-6, cor="#6CFF7A", tam=170, dur=b - ini("l08"), som="ding")

# ───────── OS SUSPEITOS (l08–l09)
a, b = corte(pal("l08", 2)), fim("l08")
c = v.cena("quem", a, b, S.lobby(seed=7), zoom=0.08)
c.boneco("inverted", a, b, 205, 1800, h=820, expr="serio"); c.boneco("oops", a, b, 530, 1800, h=820, expr="espanto"); mia_corpo(c, a, b, "triste", 850, 1800, 820)
for x, t in ((205, a + 0.1), (530, pal("l08", 3)), (850, pal("l08", 4))): emo(c, "❓", t, b, x, 780, 150)
placar(c, a, b, 3)
a, b = fim("l08"), fim("l09")
c = v.cena("s1", a, b, S.raios(*MAG), zoom=0.08)
c.boneco("inverted", a, b, 540, 1860, h=1200, expr="confiante", entrada="direita")
c.janela("🕵️ SUSPECT 1", "Inverted_Rewind", a + 0.05, b, tipo="sistema", botao=None, y=150)

# ───────── INVERTED (l10–l13): carro → balão
a, b = fim("l09"), corte(pal("l10", 1))
c = v.cena("por-favor", a, b, S.lobby(seed=8), zoom=0.1)
c.rosto("inverted", a, b, 540, 1180, 1300, expr="confiante"); placar(c, a, b, 3)
a, b = corte(pal("l10", 1)), fim("l10")
c = v.cena("nunca-perco", a, b, S.raios(*MAG), zoom=0.14)
c.rosto("inverted", a, b, 540, 1120, 1400, expr="gargalhada"); emo(c, "🏆", pal("l10", 2), b, 200, 330); placar(c, a, b, 3)
a, b = fim("l10"), fim("l11")
cena3d("carro3d", a, b, "balao", (CARRO, pal("l11", 3)))
a, b = fim("l11"), corte(pal("l12", 4))
c = v.cena("e-tenho", a, b, S.lobby(seed=8), zoom=0.1)
r = c.rosto("inverted", a, b, 540, 1280, 1300, expr="confiante"); cabeca(c, r, 1.6); placar(c, a, b, 4)
a, b = corte(pal("l12", 4)), round(fim("l12") - 0.28, 3)
c = v.cena("amigos", a, b, S.raios(*MAG), zoom=0.1)
r = c.rosto("inverted", a, b, 540, 1280, 1300, expr="estrela"); cabeca(c, r, 1.6)
c.janela("👥 FRIENDS: 1", "Glitch (unfollowed)", pal("l12", 5), b, tipo="alerta", botao=None, y=130)
a, b = round(fim("l12") - 0.28, 3), fim("l13")
cena3d("balao3d", a, b, "balao", (3.0, a + 0.12))

# ───────── OOPS (l14–l17): mente que foi ele
a, b = fim("l13"), fim("l14")
c = v.cena("s2", a, b, S.raios(*VERDE), zoom=0.08)
c.boneco("oops", a, b, 540, 1860, h=1200, expr="susto", entrada="esquerda")
c.janela("🕵️ SUSPECT 2", "Oops", a + 0.05, b, tipo="sistema", botao=None, y=150)
a, b = fim("l14"), corte(pal("l15", 3))
c = v.cena("fui-eu", a, b, S.lobby(seed=9), zoom=0.12)
c.rosto("oops", a, b, 540, 1180, 1300, expr="grito"); placar(c, a, b, 5)
a, b = corte(pal("l15", 3)), corte(pal("l16", 1))
c = v.cena("ladrao", a, b, S.lobby(seed=9), zoom=0.08)
r = c.rosto("oops", a, b, 540, 1270, 1300, expr="estrela"); t = ini("l16")
c.janela("✅ CASE CLOSED", "Oops = THIEF", pal("l15", 5), t, tipo="vitoria", botao=None, y=130)
placar(c, t, b, 6); cabeca(c, r, 1.6, t); c.expressao(r, t, "susto"); mentira(c, t, b)
a, b = corte(pal("l16", 1)), fim("l16")
c = v.cena("hein", a, b, S.lobby(seed=5), zoom=0.1)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="tonto"); cabeca(c, r, K3); emo(c, "🤨", pal("l16", 5), b, 180, 300, 170); placar(c, a, b, 6)
a, b = fim("l16"), fim("l17")
c = v.cena("ajudar", a, b, S.raios(*VERDE), zoom=0.1)
r = c.rosto("oops", a, b, 540, 1280, 1300, expr="triste"); cabeca(c, r, 1.6); emo(c, "💚", pal("l17", 4), b, 900, 330, 150); placar(c, a, b, 6)

# ───────── A MÃE (l18–l24): casa → mapa
a, b = fim("l17"), corte(pal("l18", 2))
c = v.cena("entrou", a, b, S.lobby(seed=6), zoom=0.08)
c.boneco("mom", a, b, 540, 1860, h=1250, expr="raiva", entrada="cai"); c.chat([("[SERVER]", "#FFD21F", "MOM joined the game 😳")], a, b, y=140)
a, b = corte(pal("l18", 2)), fim("l18")
c = v.cena("ops-mae", a, b, S.lobby(seed=6), zoom=0.12)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="grito"); cabeca(c, r, K3); c.chat([("[SERVER]", "#FFD21F", "MOM joined the game 😳"), ("Oops", "#6CFF7A", "oh no")], a, b, y=140)
a, b = fim("l18"), corte(pal("l19", 1))
c = v.cena("rewind-", a, b, S.raios(*ROXO), zoom=0.16)
c.rosto("mom", a, b, 540, 1120, 1400, expr="raiva")
a, b = corte(pal("l19", 1)), fim("l19")
c = v.cena("licao", a, b, S.lobby(seed=6), zoom=0.08)
c.rosto("mom", a, b, 540, 1180, 1300, expr="serio"); emo(c, "📚", pal("l19", 5), b, 200, 330); placar(c, a, b, 6)
a, b = fim("l19"), fim("l20")
c = v.cena("sim", a, b, S.lobby(seed=5), zoom=0.2)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="normal"); cabeca(c, r, K3); emo(c, "💦", a + 0.1, b, 960, 330, 130)
a, b = fim("l20"), fim("l21")
cena3d("casa3d", a, b, "mapa", (CASA, pal("l21", 3)))
a, b = fim("l21"), corte(pal("l22", 3))
c = v.cena("dentes", a, b, S.raios(*ROXO), zoom=0.1)
c.rosto("mom", a, b, 540, 1180, 1300, expr="raiva"); placar(c, a, b, 7)
a, b = corte(pal("l22", 3)), fim("l22")
c = v.cena("dentes2", a, b, S.raios(*ROXO), zoom=0.1)
c.rosto("mom", a, b, 540, 1120, 1450, expr="serio"); emo(c, "🪥", pal("l22", 5), b, 200, 330); placar(c, a, b, 7)
for k, (e, h) in enumerate((("confiante", 1200), ("confiante", 1350), ("estrela", 1500))):
    a = fim("l22") if k == 0 else corte(pal("l23", k)); b = corte(pal("l23", k + 1)) if k < 2 else fim("l23")
    c = v.cena(f"todo{k}", a, b, S.raios(*(AZUL, VERDE, OURO)[k]), zoom=0.1)
    r = c.rosto("rewind", a, b, 540, 1300, h, expr=e); cabeca(c, r, K3); placar(c, a, b, 7)
    if k == 2: emo(c, "✨", pal("l23", 2) + 0.1, b, 190, 330, 160)
a, b = fim("l23"), fim("l24")
cena3d("mapa3d", a, b, "mapa", (MAPA, pal("l24", 4)))

# ───────── A MAIOR MENTIRA (l25–l27): até a Lua
a, b = fim("l24"), corte(pal("l25", 1))
c = v.cena("mia3", a, b, S.raios(*ROSA), zoom=0.1)
mia(c, a, b, "normal", 230); placar(c, a, b, 8)
a, b = corte(pal("l25", 1)), fim("l25")
c = v.cena("gosta", a, b, S.raios(*ROSA), zoom=0.12)
mia(c, a, b, "feliz", 270, y=1120); emo(c, "💛", pal("l25", 3), b, 190, 330, 180); placar(c, a, b, 8)
a, b = fim("l25"), corte(pal("l26", 2))
c = v.cena("que", a, b, S.raios(*VERM), zoom=0.12)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="grito"); cabeca(c, r, K3); placar(c, a, b, 8)
a, b = corte(pal("l26", 2)), fim("l26")
c = v.cena("so-amigos", a, b, S.lobby(seed=4), zoom=0.1)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="normal"); cabeca(c, r, K3)
for k, x in enumerate((170, 900, 540)): emo(c, "💗", pal("l26", 2 + k), b, x, (520, 420, 280)[k], 130)
placar(c, a, b, 8)
a, b = fim("l26"), fim("l27")
cena3d("lua3d", a, b, "lua", (LUA, pal("l27", 2)))

# ───────── A MIA MENTE (l28–l31)
a, b = fim("l27"), corte(pal("l28", 1))
c = v.cena("bem", a, b, S.lobby(seed=4), zoom=0.1)
mia(c, a, b, "confiante", 360); placar(c, a, b, 9)
a, b = corte(pal("l28", 1)), fim("l29")
c = v.cena("procurei", a, b, S.lobby(seed=4), zoom=0.08)
r = mia_corpo(c, a, b, "triste", 520, 1860, 1250); t = ini("l29")
emo(c, "🔍", pal("l28", 3), t, 190, 620, 190); placar(c, a, t, 9); placar(c, t, b, 10)
cabeca(c, r, 1.7, t); c.expressao(r, t, "susto"); mentira(c, t, b, y=400)
a, b = fim("l29"), corte(pal("l30", 1))
c = v.cena("espera", a, b, S.raios(*AZUL), zoom=0.12)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="espanto"); cabeca(c, r, K3); placar(c, a, b, 10)
a, b = corte(pal("l30", 1)), fim("l30")
c = v.cena("voce", a, b, S.raios(*VERM), zoom=0.18)
r = c.rosto("rewind", a, b, 540, 1300, 1450, expr="grito"); cabeca(c, r, K3)
c.onomatopeia("YOU?!", pal("l30", 1), 540, 300, rot=-6, cor="#FFD21F", tam=190, dur=b - pal("l30", 1), som="bonk")
a, b = fim("l30"), fim("l31")
cena3d("cai3d", a, b, "cai", (CAI, pal("l31", 3)))

# ───────── ESTAVA LÁ O TEMPO TODO (l32–l33): a prova
a, b = fim("l31"), corte(pal("l32", 3))
c = v.cena("estava", a, b, S.lobby(seed=9), zoom=0.12)
r = c.rosto("oops", a, b, 540, 1280, 1300, expr="espanto"); cabeca(c, r, 1.6)
a, b = corte(pal("l32", 3)), corte(pal("l32", 5))
c = v.cena("prova1", a, b, S.lobby(seed=4), zoom=0.05)
mia(c, a, b, "triste", 120); c.objeto(CIRCULO, a + 0.06, b, 950, 1160, 270, z=40, entrada="pop")
a, b = corte(pal("l32", 5)), fim("l32")
c = v.cena("prova2", a, b, S.raios(*ROSA), zoom=0.05)
mia(c, a, b, "feliz", 270, y=1120); c.objeto(CIRCULO, a + 0.06, b, 950, 970, 330, z=40, entrada="pop")
a, b = fim("l32"), fim("l33")
c = v.cena("volta", a, b, S.raios(*OURO), zoom=0.1)
r = c.rosto("rewind", a, b, 540, 1300, 1300, expr="confiante"); cabeca(c, r, K3)
c.janela("🔎 DID YOU SEE IT?", "GO BACK AND COUNT!", a, b, tipo="sistema", botao=None, y=130)

# ───────── CTA (l34): NEVER
a, b = fim("l33"), fim("l34")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("NEVER", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted", "i NEVER lie 🎈", "12K"),
                          ("@oops_official", "it was me. i did it.", "8.1K"),
                          ("@mia", "what egg? 😇", "21K")])

# ───────── LOOP (l35): a última promessa também é mentira → o 1º quadro
a, b = fim("l34"), FIM - REW
c = v.cena("final", a, b, S.lobby(seed=3), zoom=0.05)
t = round(pal("l35", 4) + 0.45, 3); r = abertura(c, a, b, t0=t); cabeca(c, r, 1.12, t); c.expressao(r, t, "susto")

COR_PAPEL = {}     # legenda no peito: branca para todos (a cor do papel sumia sobre a camisa da mesma cor)
v.legendas_auto(cores={"lied": "vermelho", "head": "amarelo", "bigger?": "vermelho", "stole": "vermelho", "golden": "amarelo", "pop!": "vermelho", "once!": "amarelo",
                       "not": "vermelho", "one.": "amarelo", "two.": "amarelo", "car.": "amarelo", "million": "amarelo", "floated": "ciano", "thief!": "vermelho",
                       "that?": "vermelho", "mom": "roxo", "house.": "amarelo", "map!": "vermelho", "like": "vermelho", "moon.": "amarelo",
                       "everywhere": "vermelho", "egg": "amarelo", "whole": "vermelho", "back": "amarelo", "look!": "amarelo", "never": "vermelho", "lie": "vermelho"},
                y=1450, altos=[(fim("l33"), fim("l34"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("LIED", "BIGGER?", "ONCE!", "NOT", "CAR.", "MILLION", "THAT?", "HOUSE.", "MAP!", "LIKE", "MOON.", "EVERYWHERE", "YOU", "WHOLE", "NEVER"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l01"), "alegre"), (fim("l01"), fim("l08"), "misterio"), (fim("l08"), fim("l13"), "alegre2"), (fim("l13"), fim("l17"), "alegre3"),
                     (fim("l17"), fim("l24"), "tenso"), (fim("l24"), fim("l27"), "alegre2"), (fim("l27"), fim("l31"), "misterio"),
                     (fim("l31"), fim("l33"), "final"), (fim("l33"), FIM - REW, "cta")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
