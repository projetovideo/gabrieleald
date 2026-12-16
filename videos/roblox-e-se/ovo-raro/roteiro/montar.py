# "I stole the RAREST egg… and every STEP makes it BIGGER?!": Short do RewindKid com cenas 3D do jogo (~65 s).
# História: o Rewind rouba o ovo mais raro; são 100 passos até a base e cada passo aumenta o ovo. A pergunta "o que tem
# dentro?" fica aberta até o passo 100: um pintinho que o chama de mamãe. A Mom avisou no começo ("that egg has a
# mother") e a fala volta no fim: agora a "mãe" é ele. Loop: "is that ANOTHER egg?" → o 1º quadro (o alerta).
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
v = VideoRico("I stole the RAREST egg… and every STEP makes it BIGGER?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); LAR = ("#FF8A1F", "#E8501A")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")
NOITE = ("#3A2A6A", "#1C1A3A")

# ───────── 3D
DUR3 = {"acorda": 5, "esmaga": 4.5, "rola": 8, "persegue": 6}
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
ACORDA, FOGE = 1.1, 3.0    # clipe "acorda": a guardiã se levanta; começa a corrida
SPLAT = 2.66               # clipe "esmaga": o ovo cai no Inverted
P98 = 5.4                  # clipe "rola": o placar vira STEP 98
DUAS = 2.0                 # clipe "persegue": a faixa GUARDIANS: 2

# ───────── peças do vídeo (SVG próprio): ovo, pintinho e o placar de passos
_n = [0]
def OVO(rachado=False):
    _n[0] += 1; g = f"ovo{_n[0]}"
    pintas = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="#8A4B00" stroke-width="4"/>' for x, y, r, c in
                     ((62, 92, 15, "#FFD21F"), (128, 66, 12, "#7CFFF0"), (148, 136, 18, "#FFD21F"), (88, 158, 20, "#7CFFF0"), (44, 168, 11, "#FFD21F"), (128, 204, 13, "#FFD21F")))
    racha = '<path d="M14 128 L48 108 L70 140 L98 104 L124 142 L150 108 L186 132" fill="none" stroke="#0E0C16" stroke-width="10" stroke-linejoin="round"/>' if rachado else ""
    return (f'<svg viewBox="0 0 200 250" width="100%" style="display:block;overflow:visible"><defs><linearGradient id="{g}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC2F0"/>'
            f'<stop offset=".5" stop-color="#B46BFF"/><stop offset="1" stop-color="#5B3BE0"/></linearGradient></defs>'
            f'<path d="M100 8 C150 8 190 90 190 150 C190 208 150 242 100 242 C50 242 10 208 10 150 C10 90 50 8 100 8Z" fill="url(#{g})" stroke="#1A1030" stroke-width="10"/>'
            f'{pintas}<ellipse cx="66" cy="54" rx="13" ry="24" fill="#fff" opacity=".6" transform="rotate(28 66 54)"/>{racha}</svg>')
PINTO = ('<svg viewBox="0 0 300 300" width="100%" style="display:block;overflow:visible"><g stroke="#1A1030" stroke-width="9" stroke-linejoin="round">'
         '<rect x="96" y="262" width="26" height="32" rx="6" fill="#FF8A1F"/><rect x="178" y="262" width="26" height="32" rx="6" fill="#FF8A1F"/>'
         '<path d="M134 34 L150 4 L166 34Z" fill="#FFB000"/><rect x="2" y="140" width="50" height="78" rx="20" fill="#FFC61F"/><rect x="248" y="140" width="50" height="78" rx="20" fill="#FFC61F"/>'
         '<rect x="32" y="30" width="236" height="236" rx="46" fill="#FFE04A"/></g>'
         '<g fill="#1A1030"><circle cx="100" cy="128" r="34"/><circle cx="200" cy="128" r="34"/></g><g fill="#fff"><circle cx="112" cy="114" r="13"/><circle cx="212" cy="114" r="13"/><circle cx="90" cy="142" r="6"/><circle cx="190" cy="142" r="6"/></g>'
         '<ellipse cx="62" cy="176" rx="18" ry="11" fill="#FF8FA0"/><ellipse cx="238" cy="176" rx="18" ry="11" fill="#FF8FA0"/>'
         '<path d="M124 168 L176 168 L150 200Z" fill="#FF8A1F" stroke="#1A1030" stroke-width="8" stroke-linejoin="round"/></svg>')
OLHOS = ('<svg viewBox="0 0 600 260" width="100%"><g fill="#FF3030" stroke="#5A0000" stroke-width="10"><path d="M40 60 L250 130 L230 200 L70 190Z"/><path d="M560 60 L350 130 L370 200 L530 190Z"/></g>'
         '<g fill="#FFF3B0"><circle cx="165" cy="160" r="20"/><circle cx="435" cy="160" r="20"/></g></svg>')

def passo(c, a, b, n, y=150):
    """A pergunta aberta fica no topo: em que passo estamos e o que tem dentro do ovo."""
    html = (f'<div style="background:#3A1A5E;border:6px solid #fff;border-radius:28px;color:#fff;font:900 50px/1.2 Montserrat;white-space:nowrap;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🥚 STEP <span style="color:#FFD21F">{n}/100</span> · INSIDE: ???</div>')
    return c.objeto(html, a, b, 540, y, 860, z=46, entrada="corte")
def ovo(c, a, b, x, y, w, z=14, rachado=False, entrada="corte"):
    """x = centro, y = base do ovo (assim ele cresce do chão para cima)."""
    return c.objeto(OVO(rachado), a, b, x, y - w * 1.25, w, z=z, entrada=entrada)
def cresce(c, el, t, k, y=0):
    c.mover(el, t, 0.22, ease="back.out(2.5)", scale=k, y=y); c.som(t, "pop", 0.6)
def balanca(c, el, t, n=5, r=7):
    c.js.append(f'tl.fromTo("#{el}-in",{{rotation:-{r}}},{{rotation:{r},duration:0.06,yoyo:true,repeat:{n},ease:"none"}},{c.L(t)});')
def emo(c, e, t, b, x=820, y=620, tam=200):
    return c.objeto(emoji(e, tam), t, b, x, y, tam + 20, z=20, entrada="pop")
def abertura(c, a, b):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr="espanto")
    j = c.janela("⚠️ EGG STOLEN", "EVERY STEP = BIGGER · 0/100", a, b, tipo="alerta", botao="RUN?!", y=170)
    c.js[:] = [x for x in c.js if not (f"#{j}-in" in x and "opacity:0" in x)]      # sem o pop: o conflito já está escrito no quadro 0
    return r, ovo(c, a, b, 540, 1860, 380)

# ───────── GANCHO (l01): o alerta → um gostinho do ovo gigante em 3D
a, b = 0, corte(pal("l01", 9))
c = v.cena("gancho", a, b, S.lobby(seed=3), zoom=0.05)
_, o = abertura(c, a, b); cresce(c, o, pal("l01", 3), 1.12); cresce(c, o, pal("l01", 5), 1.26)
a, b = corte(pal("l01", 9)), fim("l01")
cena3d("g-gigante", a, b, "rola", ini_=2.2)

# ───────── A MÃE (l02–l03): a frase plantada
a, b = fim("l01"), corte(pal("l02", 4))
c = v.cena("mae", a, b, S16.sala(), zoom=0.08)
c.rosto("mom", a, b, 540, 1180, 1300, expr="raiva")
a, b = corte(pal("l02", 4)), fim("l02")
c = v.cena("dono", a, b, S.raios(*ROXO), zoom=0.12)
o = ovo(c, a, b, 540, 1120, 520)
c.janela("🥚 MYTHIC EGG", "OWNER: ??? (ITS MOTHER)", pal("l02", 8), b, tipo="alerta", botao=None, y=170)
balanca(c, o, pal("l02", 8), 7, 5)
a, b = fim("l02"), corte(pal("l03", 2))
c = v.cena("relaxa", a, b, S16.sala(), zoom=0.08)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante")
emo(c, "😎", pal("l03", 1), b, 830, 540)
a, b = corte(pal("l03", 2)), fim("l03")
c = v.cena("so-ovo", a, b, S.raios(*AZUL), zoom=0.12)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="feliz")
ovo(c, a, b, 540, 1860, 360)

# ───────── PASSO 1 (l04–l05)
a, b = fim("l03"), fim("l04")
c = v.cena("cem", a, b, S.lobby(seed=4), zoom=0.08)
c.boneco("rewind", a, b, 540, 1850, h=1100, expr="confiante")
ovo(c, a, b, 840, 1830, 170)
c.contador("STEPS TO BASE", 0, 100, a, b, t_conta=pal("l04", 1), icone='<span class="ico-txt">🏠</span>', y=170, mais=False)
a, b = fim("l04"), corte(pal("l05", 2))
c = cena3d("p1-3d", a, b, "acorda", ini_=0.0)
a, b = corte(pal("l05", 2)), corte(pal("l05", 4))
c = v.cena("ovinho", a, b, S.raios(*ROXO), zoom=0.08)
o = ovo(c, a, b, 540, 1010, 190, entrada="pop"); passo(c, a, b, 1, y=200)
c.onomatopeia("TINY", pal("l05", 2), 540, 480, rot=-6, cor="#FFD21F", tam=150, dur=b - pal("l05", 2), som="pop")
a, b = corte(pal("l05", 4)), fim("l05")
c = v.cena("facil", a, b, S.lobby(seed=5), zoom=0.1)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="confiante"); passo(c, a, b, 1)
emo(c, "💅", pal("l05", 6), b, 830, 560)

# ───────── A GUARDIÃ (l06–l08)
a, b = fim("l05"), corte(pal("l06", 2))
c = v.cena("oops", a, b, S.lobby(seed=6), zoom=0.1)
c.rosto("oops", a, b, 540, 1180, 1300, expr="susto"); passo(c, a, b, 1)
emo(c, "👉", pal("l06", 1), b, 840, 700)
a, b = corte(pal("l06", 2)), fim("l06")
c = v.cena("olhos", a, b, S.raios(*NOITE), zoom=0.2)
c.objeto(OLHOS, a, b, 540, 620, 820, z=12, entrada="pop"); c.tremer(pal("l06", 4), 0.4, amp=20)
c.onomatopeia("???", pal("l06", 4), 540, 420, rot=-6, cor="#FF5A4E", tam=160, dur=b - pal("l06", 4), som="bonk")
a, b = fim("l06"), corte(ini("l08"))
c = cena3d("acorda3d", a, b, "acorda", sync=(ACORDA, pal("l07", 2) - 0.1)); c.tremer(pal("l07", 2) + 0.3, 0.3, amp=20)
a, b = corte(ini("l08")), fim("l08")
c = cena3d("corre3d", a, b, "acorda", ini_=FOGE)
c.onomatopeia("RUN!", ini("l08"), 540, 560, rot=-8, cor="#FFD21F", tam=210, dur=b - ini("l08"), som="alarme")

# ───────── PASSO 20 (l09–l10)
a, b = fim("l08"), corte(pal("l09", 2))
c = v.cena("p20", a, b, S.lobby(seed=7), zoom=0.08)
c.day(20, a + 0.05, palavra="STEP")
c.boneco("rewind", a, b, 440, 1850, h=1050, expr="espanto")
o = ovo(c, a, b, 800, 1840, 250); cresce(c, o, pal("l09", 1), 1.45, y=-70); passo(c, a, b, 20)
a, b = corte(pal("l09", 2)), fim("l09")
c = v.cena("cabeca", a, b, S.raios(*ROXO), zoom=0.1)
c.rosto("rewind", a, b, 400, 1180, 1200, expr="espanto")
o = ovo(c, a, b, 800, 1500, 330); cresce(c, o, pal("l09", 5), 1.3); cresce(c, o, pal("l09", 8), 1.75, y=-60); passo(c, a, b, 20)
a, b = fim("l09"), fim("l10")
c = v.cena("pesado", a, b, S.raios(*VERM), zoom=0.14)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="raiva")
ovo(c, a, b, 540, 2120, 760); emo(c, "💦", pal("l10", 3), b, 840, 560)
c.contador("EGG WEIGHT (KG)", 20, 2000, a, b, t_conta=pal("l10", 2), icone='<span class="ico-txt">🏋️</span>', y=170, mais=False)

# ───────── PASSO 50 (l11–l14): o Inverted rouba, dá um passo e vira panqueca
a, b = fim("l10"), corte(pal("l11", 2))
c = v.cena("p50", a, b, S.lobby(seed=8), zoom=0.08)
c.day(50, a + 0.05, palavra="STEP")
c.rosto("rewind", a, b, 540, 1180, 1300, expr="tonto"); passo(c, a, b, 50)
a, b = corte(pal("l11", 2)), fim("l11")
c = v.cena("rouba", a, b, S.lobby(seed=8), zoom=0.08)
c.boneco("inverted", a, b, 400, 1850, h=1100, expr="gargalhada", entrada="esquerda")
o = ovo(c, a, b, 770, 1600, 420); c.mover(o, pal("l11", 3), 0.3, ease="back.out(1.6)", x=-180, y=-420, rotation=-12); passo(c, a, b, 50)
c.onomatopeia("YOINK!", pal("l11", 3), 620, 420, rot=-8, cor="#FF5DB1", tam=150, dur=b - pal("l11", 3), som="whoosh")
a, b = fim("l11"), fim("l12")
c = v.cena("meu", a, b, S.raios(*MAG), zoom=0.12)
c.rosto("inverted", a, b, 540, 1050, 1300, expr="gargalhada")
ovo(c, a, b, 540, 1900, 460)
a, b = fim("l12"), fim("l14")
c = cena3d("splat3d", a, b, "esmaga", sync=(SPLAT, ini("l14") + 0.06)); c.som(ini("l14") + 0.06, "bonk", 1.0); c.tremer(ini("l14") + 0.06, 0.4, amp=26)

# ───────── TOC TOC (l15)
a, b = fim("l14"), corte(pal("l15", 1))
c = v.cena("gente", a, b, S.lobby(seed=6), zoom=0.1)
c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto"); passo(c, a, b, 51)
a, b = corte(pal("l15", 1)), fim("l15")
c = v.cena("toc", a, b, S.raios(*NOITE), zoom=0.08)
o = ovo(c, a, b, 540, 1230, 660); passo(c, a, b, 51, y=220)
for k, t in enumerate((pal("l15", 1) + 0.12, pal("l15", 4))):
    balanca(c, o, t, 5, 6); c.som(t, "bonk", 0.7)
    c.onomatopeia("KNOCK!", t, 330 if k == 0 else 760, 420 if k == 0 else 520, rot=-12 if k == 0 else 10, cor="#FFD21F", tam=120, dur=0.6, som="tique")

# ───────── PASSO 90 (l16–l18): maior que uma casa, e rolando
a, b = fim("l15"), corte(pal("l16", 2))
c = v.cena("p90", a, b, S.lobby(seed=9), zoom=0.06)
ovo(c, a, b, 640, 1800, 820, z=9); c.day(90, a + 0.05, palavra="STEP", y=430)
c.boneco("rewind", a, b, 270, 1860, h=700, expr="espanto")
a, b = corte(pal("l16", 2)), fim("l16")
c = v.cena("casa", a, b, S16.fachada(), zoom=0.08)
o = ovo(c, a, b, 600, 1640, 500); cresce(c, o, pal("l16", 5), 1.5, y=-150); cresce(c, o, pal("l16", 8), 1.8, y=-250); passo(c, a, b, 90)
c.tremer(pal("l16", 8), 0.3, amp=20)
a, b = fim("l16"), corte(pal("l17", 1))
c = v.cena("ta", a, b, S.raios(*VERM), zoom=0.12)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="raiva")
a, b = corte(pal("l17", 1)), fim("l18")
cena3d("rola3d", a, b, "rola", sync=(P98, pal("l18", 0)))

# ───────── PASSO 100 (l19–l22): a casca quebra
a, b = fim("l18"), corte(pal("l19", 2))
c = v.cena("p100", a, b, S.raios(*OURO), zoom=0.1)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="estrela")
c.janela("🏠 BASE REACHED", "STEP 100/100", a + 0.02, b, tipo="vitoria", botao=None, y=170)
a, b = corte(pal("l19", 2)), corte(pal("l19", 4))
c = v.cena("quieto", a, b, S.raios(*NOITE), zoom=0.1)
o = ovo(c, a, b, 540, 1230, 700); balanca(c, o, pal("l19", 3), 11, 4); passo(c, a, b, 100, y=220)
a, b = corte(pal("l19", 4)), fim("l19")
c = v.cena("crac", a, b, S.raios(*NOITE), zoom=0.1)
ovo(c, a, b, 540, 1270, 760, rachado=True); c.flash(a + 0.02); c.tremer(a + 0.02, 0.3, amp=22); passo(c, a, b, 100)
c.onomatopeia("CRACK!", pal("l19", 4), 540, 400, rot=-7, cor="#FFD21F", tam=180, dur=b - pal("l19", 4), som="bonk")
a, b = fim("l19"), corte(pal("l20", 4))
c = v.cena("dragao", a, b, S.raios(*AZUL), zoom=0.12)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="estrela")
emo(c, "🐉", pal("l20", 3), b, 830, 560, 230)
a, b = corte(pal("l20", 4)), fim("l20")
c = v.cena("dragao2", a, b, S.raios(*ROXO), zoom=0.16)
c.rosto("rewind", a, b, 540, 1050, 1450, expr="estrela")
emo(c, "🙏", pal("l20", 5), b, 250, 480, 200); emo(c, "🐲", pal("l20", 7), b, 830, 460, 230)
a, b = fim("l20"), fim("l21")
c = v.cena("pinto", a, b, S.raios(*OURO), zoom=0.1)
c.flash(a + 0.02); p_ = c.objeto(PINTO, a, b, 540, 560, 660, z=12, entrada="pop"); c.som(a, "plim", 0.9)
a, b = fim("l21"), corte(pal("l22", 3))
c = v.cena("nao", a, b, S.lobby(seed=4), zoom=0.12)
c.rosto("rewind", a, b, 540, 1180, 1300, expr="susto")
c.onomatopeia("NOPE!", ini("l22"), 540, 420, rot=-6, cor="#FF5A4E", tam=170, dur=b - ini("l22"), som="bonk")
a, b = corte(pal("l22", 3)), fim("l22")
c = v.cena("colado", a, b, S.lobby(seed=4), zoom=0.1)
c.rosto("rewind", a, b, 540, 1250, 1300, expr="raiva")
c.objeto(PINTO, a, b, 540, 280, 360, z=14, entrada="cai"); emo(c, "💛", pal("l22", 5), b, 850, 420, 170)

# ───────── O ROUBO (l23–l25): agora o guardião é ele
a, b = fim("l22"), corte(pal("l23", 2))
c = v.cena("inv2", a, b, S.raios(*MAG), zoom=0.12)
c.rosto("inverted", a, b, 540, 1180, 1300, expr="confiante")
a, b = corte(pal("l23", 2)), fim("l23")
c = v.cena("leva", a, b, S.lobby(seed=5), zoom=0.08)
c.boneco("inverted", a, b, 540, 1850, h=1100, expr="gargalhada", entrada="direita")
p_ = c.objeto(PINTO, a, b, 540, 500, 330, z=14, entrada="corte"); c.mover(p_, pal("l23", 4), 0.25, ease="back.out(2)", y=-60, rotation=10)
a, b = fim("l23"), corte(pal("l24", 1))
c = v.cena("ei", a, b, S.raios(*VERM), zoom=0.2)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="grito"); c.tremer(a, 0.25, amp=22)
a, b = corte(pal("l24", 1)), fim("l24")
c = v.cena("meu-bebe", a, b, S.raios(*VERM), zoom=0.16)
c.rosto("rewind", a, b, 540, 1120, 1500, expr="raiva")
c.onomatopeia("MY BABY!", pal("l24", 2), 540, 330, rot=-6, cor="#FFD21F", tam=150, dur=b - pal("l24", 2), som="bonk")
a, b = fim("l24"), fim("l25")
c = cena3d("persegue3d", a, b, "persegue", sync=(DUAS, pal("l25", 3))); c.tremer(pal("l25", 3), 0.3, amp=20)

# ───────── DESFECHO (l26): a fala da mãe volta
a, b = fim("l25"), corte(pal("l26", 2))
c = v.cena("mae2", a, b, S16.sala(), zoom=0.08)
c.rosto("mom", a, b, 540, 1180, 1300, expr="confiante")
a, b = corte(pal("l26", 2)), fim("l26")
c = v.cena("guardiao", a, b, S16.sala(), zoom=0.08)
c.rosto("rewind", a, b, 540, 1250, 1300, expr="feliz")
c.objeto(PINTO, a, b, 540, 1400, 400, z=14, entrada="corte")
c.janela("NEW GUARDIAN", "Rewind_Kid (MAMA)", pal("l26", 3), b, tipo="vitoria", botao=None, y=170)

# ───────── CTA (l27): MAMA
a, b = fim("l26"), fim("l27")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("MAMA", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted", "i took ONE step. one.", "12K"),
                          ("@oops_official", "TOLD you it knocked", "8.1K"),
                          ("@the_chicken", "bawk. (he has my egg)", "21K")])

# ───────── LOOP (l28): o 1º quadro de novo → REWIND
a, b = fim("l27"), FIM - REW
c = v.cena("final", a, b, S.lobby(seed=3), zoom=0.05)
abertura(c, a, b)

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "mom": "roxo", "inverted": "rosa", "mia": "amarelo"}
v.legendas_auto(cores={"rarest": "roxo", "step": "amarelo", "bigger?": "vermelho", "mother.": "vermelho", "egg.": "amarelo", "hundred": "amarelo",
                       "one.": "amarelo", "tiny": "roxo", "easy.": "verde", "that?": "vermelho", "guardian": "vermelho", "run!": "vermelho",
                       "twenty.": "amarelo", "head.": "roxo", "heavy?!": "vermelho", "fifty.": "amarelo", "stole": "rosa", "mine": "rosa",
                       "splat.": "vermelho", "knocking.": "amarelo", "ninety.": "amarelo", "house.": "roxo", "roll": "amarelo",
                       "ninety-eight.": "amarelo", "ninety-nine…": "laranja", "hundred!": "verde", "crack.": "vermelho", "dragon.": "verde",
                       "mama?": "amarelo", "not": "vermelho", "chick.": "amarelo", "baby!": "amarelo", "two": "vermelho",
                       "guardians.": "vermelho", "you're": "amarelo", "mom.": "amarelo", "mama": "amarelo", "another": "vermelho"},
                altos=[(fim("l26"), fim("l27"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("RAREST", "BIGGER?", "RUN!", "HEAD.", "HEAVY?!", "ONE", "HOUSE.", "MAMA?", "BABY!", "TWO", "MAMA"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l03"), "alegre"), (fim("l03"), fim("l08"), "misterio"), (fim("l08"), fim("l14"), "tenso"), (fim("l14"), fim("l15"), "misterio"),
                     (fim("l15"), fim("l18"), "tenso"), (fim("l18"), fim("l20"), "misterio"), (fim("l20"), fim("l22"), "alegre2"), (fim("l22"), fim("l25"), "tenso"),
                     (fim("l25"), fim("l26"), "final"), (fim("l26"), FIM - REW, "cta")],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
