# "Every time I JUMP… the LAVA rises?!": Short do RewindKid com 3 cenas 3D (~65 s).
# Plantado: a jangada que boia (l06). Virada: a lava vira elevador. Loop: "Boing." → 1º quadro.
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
v = VideoRico("Every time I JUMP… the LAVA rises?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); LAR = ("#FF8A1F", "#E8501A")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")
NOITE = ("#3A2A6A", "#1C1A3A")


DUR3 = {"pula": 7, "pilar": 6, "jangada": 8.5}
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

COCE, CAI3 = 1.6, 3.9       # clipe "pilar": o Glitch faz cócegas; o Inverted cai (OOF)
BATE = 6.8                  # clipe "jangada": o Rewind bate no botão

# ───────── peças (SVG próprio)
L_ = 'stroke="#1A1030" stroke-width="9" stroke-linejoin="round"'
JANGADA = ('<svg viewBox="0 0 400 170" width="100%" style="display:block;overflow:visible">' + "".join(f'<rect x="{20+k*72}" y="40" width="66" height="96" rx="12" fill="{c}" {L_}/>' for k, c in enumerate(("#C98B4F", "#B57A43", "#C98B4F", "#B57A43", "#C98B4F")))
           + f'<rect x="6" y="60" width="388" height="22" rx="8" fill="#8A5A33" {L_}/><rect x="6" y="104" width="388" height="22" rx="8" fill="#8A5A33" {L_}/></svg>')
TRAMPO = ('<svg viewBox="0 0 300 200" width="100%" style="display:block;overflow:visible">' + "".join(f'<rect x="{x}" y="90" width="22" height="100" rx="6" fill="#3A4256" {L_}/>' for x in (30, 248))
          + f'<ellipse cx="150" cy="86" rx="140" ry="30" fill="#36C8FF" {L_}/><ellipse cx="150" cy="80" rx="96" ry="14" fill="#9FE8FF"/></svg>')
BOTAO = ('<svg viewBox="0 0 220 200" width="100%" style="display:block;overflow:visible"><rect x="10" y="120" width="200" height="66" rx="14" fill="#3A4256" ' + L_ + '/>'
         '<ellipse cx="110" cy="104" rx="84" ry="36" fill="#FFC81F" ' + L_ + '/><text x="110" y="116" text-anchor="middle" font-family="Luckiest Guy" font-size="40" fill="#fff" stroke="#1A1030" stroke-width="7" paint-order="stroke">WIN</text></svg>')
def topo(c, a, b, n, y=150):
    """A pergunta aberta no topo: quantos pulos e até onde a lava subiu."""
    html = (f'<div style="background:#5B1A0A;border:6px solid #fff;border-radius:28px;color:#fff;font:900 50px/1.2 Montserrat;white-space:nowrap;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🦘 JUMPS <span style="color:#FFD21F">{n}</span> · 🌋 LAVA <span style="color:#FF8A1F">+{n}</span></div>')
    return c.objeto(html, a, b, 540, y, 880, z=46, entrada="corte")
def emo(c, e, t, b, x=820, y=620, tam=200): return c.objeto(emoji(e, tam), t, b, x, y, tam + 20, z=20, entrada="pop")
def jang(c, a, b, x=540, y=1500, w=520, entrada="pop"):
    o = c.objeto(JANGADA, a, b, x, y, w, z=12, entrada=entrada)
    c.js.append(f'tl.fromTo("#{o}-in",{{rotation:-3,y:-6}},{{rotation:3,y:6,duration:0.5,yoyo:true,repeat:{int((b-a)/0.5)+1},ease:"sine.inOut"}},{c.L(a)});'); return o
def abertura(c, a, b):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto")
    j = c.janela("⚠️ OBBY RULE", "EVERY JUMP = LAVA +1", a, b, tipo="alerta", botao="DON'T JUMP?!", y=170)
    c.js[:] = [x for x in c.js if not (f"#{j}-in" in x and "opacity:0" in x)]      # o conflito já está escrito no quadro 0
    return r

# ───────── GANCHO (l01)
a, b = 0, corte(pal("l01", 7))
c = v.cena("gancho", a, b, S.lava(seed=5), zoom=0.05); abertura(c, a, b)
a, b = corte(pal("l01", 7)), fim("l01")
cena3d("g-pula", a, b, "pula", ini_=4.6)

# ───────── l02–l04
a, b = fim("l01"), fim("l02")
c = v.cena("facil", a, b, S.lobby(seed=3), zoom=0.1); c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante"); emo(c, "😎", pal("l02", 1), b, 830, 540)
a, b = fim("l02"), corte(pal("l03", 6))
c = v.cena("botao", a, b, S.raios(*OURO), zoom=0.1); c.objeto(BOTAO, a, b, 540, 640, 560, z=12, entrada="pop")
a, b = corte(pal("l03", 6)), fim("l03")
c = v.cena("cinquenta", a, b, S.lava(seed=6), zoom=0.08); c.boneco("rewind", a, b, 540, 1850, h=900, expr="espanto")
c.objeto(BOTAO, a, b, 540, 260, 240, z=12, entrada="corte")
c.contador("BLOCKS UP", 0, 50, a, b, t_conta=pal("l03", 7), icone='<span class="ico-txt">⬆️</span>', y=520, mais=False)
a, b = fim("l03"), fim("l04")
c = v.cena("glitch", a, b, S.raios(*ROXO), zoom=0.14); c.rosto("glitch", a, b, 540, 1180, 1300, expr="gargalhada"); c.tremer(pal("l04", 2), 0.3, amp=18)
c.onomatopeia("JUMP!", pal("l04", 5), 540, 400, rot=-8, cor="#7CFF6B", tam=170, dur=b - pal("l04", 5), som="bonk")

# ───────── PULO 1 (l05–l06): a lava sobe; a jangada plantada
a, b = fim("l04"), corte(pal("l05", 2))
c = v.cena("p1", a, b, S.lava(seed=7), zoom=0.06); c.day(1, a + 0.05, palavra="JUMP"); c.boneco("oops", a, b, 540, 1600, h=900, expr="feliz"); topo(c, a, b, 1)
a, b = corte(pal("l05", 2)), fim("l05")
c = cena3d("p1-3d", a, b, "pula", ini_=0.4)
a, b = fim("l05"), fim("l06")
c = v.cena("jangada", a, b, S.lava(seed=8), zoom=0.1); jang(c, pal("l06", 5), b, 540, 1300, 620); topo(c, a, b, 1)
c.onomatopeia("RAFT", pal("l06", 7), 540, 820, rot=-6, cor="#FFD21F", tam=150, dur=b - pal("l06", 7), som="plim")

# ───────── TRAMPOLIM (l07–l08)
a, b = fim("l06"), fim("l07")
c = v.cena("trampo", a, b, S.raios(*VERDE), zoom=0.12); c.rosto("oops", a, b, 540, 1050, 1300, expr="estrela")
c.objeto(TRAMPO, pal("l07", 4), b, 540, 1450, 560, z=14, entrada="pop")
a, b = fim("l07"), fim("l08")
c = cena3d("boing3d", a, b, "pula", ini_=0.5)

# ───────── PULO 20 (l09–l11)
a, b = fim("l08"), corte(pal("l09", 2))
c = v.cena("p20", a, b, S.lava(seed=9), zoom=0.06); c.day(20, a + 0.05, palavra="JUMP"); c.boneco("mia", a, b, 540, 1700, h=900, expr="espanto"); topo(c, a, b, 20)
a, b = corte(pal("l09", 2)), fim("l09")
c = cena3d("come3d", a, b, "pula", ini_=4.0)
a, b = fim("l09"), fim("l10")
c = v.cena("para", a, b, S.raios(*VERM), zoom=0.16); c.rosto("mia", a, b, 540, 1180, 1300, expr="grito"); c.tremer(pal("l10", 1), 0.3, amp=20); topo(c, a, b, 20)
a, b = fim("l10"), fim("l11")
c = v.cena("fun", a, b, S.raios(*VERDE), zoom=0.12); c.rosto("oops", a, b, 540, 1180, 1300, expr="gargalhada"); emo(c, "🤸", pal("l11", 3), b, 830, 560)

# ───────── PULO 40 (l12–l15): o Inverted não pula... até as cócegas
a, b = fim("l11"), corte(pal("l12", 2))
c = v.cena("p40", a, b, S.lava(seed=10), zoom=0.06); c.day(40, a + 0.05, palavra="JUMP"); c.boneco("inverted", a, b, 540, 1600, h=900, expr="confiante"); topo(c, a, b, 40)
a, b = corte(pal("l12", 2)), fim("l12")
cena3d("pilar3d", a, b, "pilar", ini_=0.0)
a, b = fim("l12"), fim("l13")
c = v.cena("esperto", a, b, S.raios(*MAG), zoom=0.12); c.rosto("inverted", a, b, 540, 1180, 1300, expr="confiante"); emo(c, "🧠", pal("l13", 1), b, 830, 540)
a, b = fim("l13"), fim("l15")
c = cena3d("coceguinha", a, b, "pilar", sync=(CAI3, pal("l15", 3))); c.tremer(pal("l15", 3), 0.3, amp=22)

# ───────── A VIRADA (l16–l20): a jangada sobe com a lava
a, b = fim("l15"), fim("l16")
c = v.cena("sapatos", a, b, S.lava(seed=11), zoom=0.08); c.boneco("rewind", a, b, 540, 1900, h=1100, expr="susto"); topo(c, a, b, 48)
a, b = fim("l16"), fim("l17")
c = v.cena("ao-lado", a, b, S.lava(seed=11), zoom=0.1); c.boneco("rewind", a, b, 360, 1900, h=1000, expr="espanto"); jang(c, pal("l17", 4), b, 800, 1560, 440)
a, b = fim("l17"), corte(pal("l18", 5))
c = v.cena("espera", a, b, S.raios(*AZUL), zoom=0.16); c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto"); emo(c, "⬆️", pal("l18", 4), b, 830, 540)
a, b = corte(pal("l18", 5)), fim("l18")
c = v.cena("ideia", a, b, S.raios(*OURO), zoom=0.12); c.rosto("rewind", a, b, 540, 1050, 1300, expr="estrela"); jang(c, a, b, 540, 1560, 520, entrada="corte"); emo(c, "💡", a + 0.1, b, 830, 480)
a, b = fim("l18"), fim("l19")
c = v.cena("todos", a, b, S.lava(seed=12), zoom=0.12); c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante")
c.onomatopeia("JUMP!", pal("l19", 5), 540, 420, rot=-8, cor="#7CFF6B", tam=180, dur=b - pal("l19", 5), som="bonk")
a, b = fim("l19"), fim("l20")
c = v.cena("enfim", a, b, S.raios(*VERDE), zoom=0.16); c.rosto("oops", a, b, 540, 1180, 1300, expr="estrela"); c.tremer(a + 0.1, 0.25, amp=16)

# ───────── PULO 99 → WIN (l21–l23)
a, b = fim("l20"), fim("l21")
cena3d("sobe3d", a, b, "jangada", ini_=0.2)
a, b = fim("l21"), fim("l22")
c = v.cena("subindo", a, b, S.lava(seed=13), zoom=0.12); jang(c, a, b, 540, 1250, 640, entrada="corte"); c.boneco("rewind", a, b, 540, 1300, h=700, expr="estrela")
c.objeto(BOTAO, a, b, 540, 200, 260, z=12, entrada="corte"); c.contador("BLOCKS UP", 30, 50, a, b, t_conta=a + 0.2, icone='<span class="ico-txt">⬆️</span>', y=520, mais=False)
a, b = fim("l22"), fim("l23")
c = cena3d("bate3d", a, b, "jangada", sync=(BATE, ini("l23") + 0.05)); c.som(ini("l23") + 0.05, "plim", 1.0)

# ───────── DESFECHO (l24–l25)
a, b = fim("l23"), fim("l24")
c = v.cena("elevador", a, b, S.raios(*OURO), zoom=0.12); c.rosto("mia", a, b, 540, 1180, 1300, expr="estrela"); emo(c, "🛗", pal("l24", 5), b, 830, 520, 220)
c.janela("🏆 YOU WIN", "LAVA ELEVATOR: UNLOCKED", a + 0.02, b, tipo="vitoria", botao=None, y=170)
a, b = fim("l24"), fim("l25")
c = v.cena("posso", a, b, S.raios(*VERDE), zoom=0.1); c.rosto("oops", a, b, 540, 1050, 1300, expr="normal"); c.objeto(TRAMPO, a, b, 540, 1480, 520, z=14, entrada="corte")

# ───────── CTA (l26): RAFT
a, b = fim("l25"), fim("l26")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("RAFT", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted", "i got TICKLED. that's cheating", "12K"),
                          ("@oops_official", "the trampoline saved you btw", "8.1K"),
                          ("@sx_glitch_xs", "hehehe pulled it again", "21K")])
# ───────── LOOP (l27–l28)
a, b = fim("l26"), fim("l27")
c = v.cena("nao", a, b, S.raios(*VERM), zoom=0.2); c.rosto("rewind", a, b, 540, 1180, 1300, expr="grito"); c.tremer(a + 0.05, 0.3, amp=20)
a, b = fim("l27"), FIM - REW
c = v.cena("final", a, b, S.lava(seed=5), zoom=0.05); abertura(c, a, b)

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "inverted": "rosa", "mia": "amarelo", "glitch": "roxo"}
v.legendas_auto(cores={"jump": "verde", "lava": "vermelho", "rises?": "vermelho", "win": "amarelo", "top.": "amarelo", "fifty": "amarelo", "chaos!": "roxo",
                       "one.": "amarelo", "raft.": "amarelo", "trampoline!": "ciano", "boing.": "ciano", "twenty.": "amarelo", "island.": "vermelho",
                       "jumping!": "vermelho", "fun!": "verde", "forty.": "amarelo", "pillar.": "roxo", "noob!": "rosa", "tickled": "rosa", "oof!": "vermelho",
                       "shoes.": "vermelho", "up!": "verde", "up…": "verde", "raft!": "amarelo", "eighty.": "amarelo", "ninety.": "amarelo", "ninety-nine!": "verde",
                       "top.": "amarelo", "ding!": "amarelo", "elevator!": "amarelo", "raft": "amarelo", "no—": "vermelho"},
                altos=[(fim("l25"), fim("l26"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("JUMP", "LAVA", "CHAOS!", "TRAMPOLINE!", "JUMPING!", "FUN!", "NOOB!", "OOF!", "UP!", "NINETY-NINE!", "WIN.", "ELEVATOR!", "RAFT"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l04"), "alegre"), (fim("l04"), fim("l11"), "alegre2"), (fim("l11"), fim("l17"), "tenso"), (fim("l17"), fim("l20"), "misterio"),
                     (fim("l20"), fim("l23"), "tenso"), (fim("l23"), fim("l25"), "final"), (fim("l25"), FIM - REW, "cta")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
