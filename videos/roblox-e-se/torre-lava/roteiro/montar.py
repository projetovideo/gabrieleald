# "Every FLOOR I climb… the LAVA gets FASTER?!": Short do RewindKid com 3 cenas 3D (~70 s).
# Plantado: o elevador quebrado (l04). Virada: elevador não é subir. Loop: "Which button is DOWN?" → 1º quadro.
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
v = VideoRico("Every FLOOR I climb… the LAVA gets FASTER?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); LAR = ("#FF8A1F", "#E8501A")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")
NOITE = ("#3A2A6A", "#1C1A3A")


DUR3 = {"torre": 7, "foguete": 6, "elevador": 8.5}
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

PEGA = 4.4    # clipe "foguete": a lava pega o Inverted
DING = 6.8    # clipe "elevador": chega no andar 20

L_ = 'stroke="#1A1030" stroke-width="9" stroke-linejoin="round"'
def ELEV(quebrado=True):
    placa = (f'<g transform="rotate(-8 150 180)"><rect x="40" y="150" width="220" height="70" rx="10" fill="#FFD21F" {L_}/><text x="150" y="196" text-anchor="middle" font-family="Luckiest Guy" font-size="34" fill="#1A1030">OUT OF ORDER</text></g>' if quebrado else
             f'<circle cx="150" cy="40" r="22" fill="#7CFF6B" {L_}/>')
    return (f'<svg viewBox="0 0 300 380" width="100%" style="display:block;overflow:visible"><rect x="10" y="10" width="280" height="360" rx="14" fill="#8E9DAD" {L_}/>'
            f'<rect x="40" y="70" width="108" height="290" fill="#C9D3DD" {L_}/><rect x="152" y="70" width="108" height="290" fill="#C9D3DD" {L_}/>'
            f'<text x="150" y="56" text-anchor="middle" font-family="Luckiest Guy" font-size="30" fill="#fff" stroke="#1A1030" stroke-width="6" paint-order="stroke">20 ▲</text>{placa}</svg>')
def topo(c, a, b, seg, vel, y=150):
    """A pergunta aberta no topo: quanto tempo falta e quão rápida está a lava."""
    html = (f'<div style="background:#5B1A0A;border:6px solid #fff;border-radius:28px;color:#fff;font:900 50px/1.2 Montserrat;white-space:nowrap;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">⏱️ <span style="color:#FFD21F">{seg}s</span> · 🌋 LAVA <span style="color:#FF8A1F">x{vel}</span></div>')
    return c.objeto(html, a, b, 540, y, 880, z=46, entrada="corte")
def emo(c, e, t, b, x=820, y=620, tam=200): return c.objeto(emoji(e, tam), t, b, x, y, tam + 20, z=20, entrada="pop")
def abertura(c, a, b):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto")
    j = c.janela("⚠️ TOWER RULE", "EVERY FLOOR = LAVA FASTER", a, b, tipo="alerta", botao="DON'T CLIMB?!", y=170)
    c.js[:] = [x for x in c.js if not (f"#{j}-in" in x and "opacity:0" in x)]      # o conflito já está escrito no quadro 0
    return r

# ───────── GANCHO (l01)
a, b = 0, corte(pal("l01", 7))
c = v.cena("gancho", a, b, S.lava(seed=5), zoom=0.05); abertura(c, a, b)
a, b = corte(pal("l01", 7)), fim("l01")
cena3d("g-torre", a, b, "torre", ini_=4.4)

# ───────── A MÃE E O ELEVADOR (l02–l05)
a, b = fim("l01"), fim("l02")
c = v.cena("mae", a, b, S16.sala(), zoom=0.08); c.rosto("mom", a, b, 540, 1180, 1300, expr="raiva")
c.contador("DINNER IN", 60, 60, a, b, t_conta=a + 0.1, icone='<span class="ico-txt">⏱️</span>', y=170, mais=False)
a, b = fim("l02"), fim("l03")
c = v.cena("trinta", a, b, S.lobby(seed=3), zoom=0.1); c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante"); emo(c, "😎", pal("l03", 3), b, 830, 540)
a, b = fim("l03"), corte(pal("l04", 2))
cena3d("vinte", a, b, "torre", ini_=0.0)
a, b = corte(pal("l04", 2)), fim("l04")
c = v.cena("elev", a, b, S.raios(*AZUL), zoom=0.1); c.objeto(ELEV(), a, b, 540, 420, 560, z=12, entrada="pop")
a, b = fim("l04"), fim("l05")
c = v.cena("conserta", a, b, S.raios(*VERDE), zoom=0.12); c.rosto("oops", a, b, 540, 1180, 1300, expr="estrela"); emo(c, "🔧", pal("l05", 2), b, 830, 540)

# ───────── ANDAR 1 → 5 (l06–l08)
a, b = fim("l05"), fim("l06")
c = v.cena("a1", a, b, S.lava(seed=7), zoom=0.06); c.day(1, a + 0.05, palavra="FLOOR"); c.boneco("rewind", a, b, 540, 1700, h=900, expr="confiante"); topo(c, a, b, 55, 1)
a, b = fim("l06"), fim("l07")
cena3d("a5", a, b, "torre", ini_=3.0)
a, b = fim("l07"), fim("l08")
c = v.cena("pega", a, b, S.raios(*VERM), zoom=0.16); c.rosto("mia", a, b, 540, 1180, 1300, expr="grito"); c.tremer(pal("l08", 2), 0.3, amp=20); topo(c, a, b, 48, 5)

# ───────── O FOGUETE (l09–l13)
a, b = fim("l08"), fim("l09")
c = v.cena("foguete", a, b, S.raios(*MAG), zoom=0.12); c.boneco("inverted", a, b, 540, 1800, h=1000, expr="gargalhada", entrada="esquerda"); emo(c, "🚀", pal("l09", 3), b, 830, 520, 220)
a, b = fim("l09"), fim("l10")
c = v.cena("facil", a, b, S.raios(*MAG), zoom=0.14); c.rosto("inverted", a, b, 540, 1180, 1300, expr="confiante"); topo(c, a, b, 40, 12)
a, b = fim("l10"), fim("l13")
c = cena3d("vrum", a, b, "foguete", sync=(PEGA, ini("l13") + 0.4)); c.tremer(ini("l13") + 0.4, 0.4, amp=24)

# ───────── TRINTA SEGUNDOS (l14–l16)
a, b = fim("l13"), fim("l14")
c = v.cena("mae30", a, b, S16.sala(), zoom=0.1); c.rosto("mom", a, b, 540, 1180, 1300, expr="serio"); topo(c, a, b, 30, 5)
a, b = fim("l14"), fim("l15")
c = v.cena("congela", a, b, S.lava(seed=9), zoom=0.08); c.boneco("rewind", a, b, 540, 1800, h=1000, expr="espanto"); topo(c, a, b, 26, 5)
a, b = fim("l15"), fim("l16")
c = v.cena("nao-sobe", a, b, S.raios(*AZUL), zoom=0.14); c.rosto("rewind", a, b, 540, 1180, 1300, expr="triste")

# ───────── DING (l17–l19): o elevador plantado
a, b = fim("l16"), fim("l17")
c = v.cena("ding", a, b, S.raios(*OURO), zoom=0.1); c.objeto(ELEV(False), a, b, 540, 420, 560, z=12, entrada="corte")
c.onomatopeia("DING!", pal("l17", 1), 540, 330, rot=-8, cor="#FFFFFF", tam=180, dur=b - pal("l17", 1), som="plim")
a, b = fim("l17"), fim("l18")
c = v.cena("funciona", a, b, S.raios(*VERDE), zoom=0.12); c.rosto("oops", a, b, 540, 1180, 1300, expr="estrela"); c.objeto(ELEV(False), pal("l18", 3), b, 830, 440, 260, z=14, entrada="pop")
a, b = fim("l18"), fim("l19")
c = v.cena("ideia", a, b, S.raios(*OURO), zoom=0.14); c.rosto("rewind", a, b, 540, 1180, 1300, expr="estrela"); emo(c, "💡", pal("l19", 2), b, 830, 480)

# ───────── ANDAR 20 (l20–l22)
a, b = fim("l19"), fim("l20")
cena3d("sobe", a, b, "elevador", ini_=0.3)
a, b = fim("l20"), fim("l21")
c = v.cena("caracol", a, b, S.lava(seed=11), zoom=0.1); emo(c, "🐌", pal("l21", 4), b, 540, 900, 320); topo(c, a, b, 12, 1)
a, b = fim("l21"), fim("l22")
c = cena3d("win", a, b, "elevador", sync=(DING, ini("l22") + 0.05)); c.som(ini("l22") + 0.05, "plim", 1.0)

# ───────── DESFECHO (l23–l25)
a, b = fim("l22"), fim("l23")
c = v.cena("jantar", a, b, S16.sala(), zoom=0.1); c.rosto("mom", a, b, 540, 1180, 1300, expr="espanto"); emo(c, "🍝", pal("l23", 3), b, 830, 540)
c.janela("🏆 YOU WIN", "FLOOR 20 · 10s LEFT", a + 0.02, b, tipo="vitoria", botao=None, y=170)
a, b = fim("l23"), fim("l24")
c = v.cena("heroi", a, b, S.raios(*VERDE), zoom=0.12); c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto")
a, b = fim("l24"), fim("l25")
c = v.cena("hoje", a, b, S.raios(*OURO), zoom=0.1); c.rosto("rewind", a, b, 540, 1180, 1300, expr="feliz"); emo(c, "🏅", pal("l25", 4), b, 830, 520)

# ───────── CTA (l26): ELEVATOR
a, b = fim("l25"), fim("l26")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("ELEVATOR", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted", "climbing was the PLAN. ok?", "12K"),
                          ("@oops_official", "i'm the hero (today)", "8.1K"),
                          ("@mom", "dinner is getting cold", "21K")])
# ───────── LOOP (l27): o 1º quadro de novo → REWIND
a, b = fim("l26"), corte(pal("l27", 4))
c = v.cena("baixo", a, b, S.raios(*VERM), zoom=0.16); c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto")
a, b = corte(pal("l27", 4)), FIM - REW
c = v.cena("final", a, b, S.lava(seed=5), zoom=0.05); abertura(c, a, b)

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "inverted": "rosa", "mia": "amarelo", "mom": "roxo"}
v.legendas_auto(cores={"floor": "amarelo", "lava": "vermelho", "faster?": "vermelho", "sixty": "amarelo", "mine.": "roxo", "thirty.": "verde",
                       "elevator.": "amarelo", "order.": "vermelho", "great": "verde", "one.": "amarelo", "five.": "amarelo", "faster.": "vermelho",
                       "up!": "vermelho", "rocket.": "rosa", "easy!": "rosa", "vroooom.": "vermelho", "nooo!": "vermelho", "seconds,": "amarelo",
                       "climb.": "vermelho", "ding.": "amarelo", "works!": "verde", "climbing!": "verde", "twenty!": "verde", "snail.": "verde",
                       "win.": "amarelo", "ready.": "amarelo", "hero?": "verde", "hero.": "verde", "elevator": "amarelo", "down?": "vermelho"},
                altos=[(fim("l25"), fim("l26"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("FLOOR", "LAVA", "FASTER?", "MINE.", "GREAT", "UP!", "EASY!", "NOOO!", "WORKS!", "CLIMBING!", "TWENTY!", "WIN.", "ELEVATOR", "DOWN?"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l05"), "alegre"), (fim("l05"), fim("l08"), "alegre2"), (fim("l08"), fim("l13"), "tenso"), (fim("l13"), fim("l16"), "misterio"),
                     (fim("l16"), fim("l22"), "tenso"), (fim("l22"), fim("l25"), "final"), (fim("l25"), FIM - REW, "cta")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
