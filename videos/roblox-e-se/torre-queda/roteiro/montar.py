# "Every time I FALL, the tower gets TALLER?!" — Short do RewindKid com cenas 3D do jogo (~77 s).
# Novo em relação aos Shorts anteriores (pedido do usuário): 4 clipes 3D verticais (jogo3d/, three.js) entram nos
# momentos "de jogo"; os planos 2D usam os cenários detalhados 16:9 (cenarios16, cortados no meio) e os gestos automáticos
# do kit longo. Detalhes plantados: o menu do Oops com "−10" (l06) e "which button is jump?" da Granny (l05) pagam no fim.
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
v = VideoRico("Every time I FALL, the tower gets TALLER?!", FIM, tempos)
OURO = ("#FFD21F", "#FFB000"); MAG = ("#E04BB0", "#9C1F78"); CIANO = ("#5FE0E0", "#19C2C2")
VERM = ("#FF5A4E", "#D93A30"); VERDE = ("#6CD45A", "#3BBF5C"); AZUL = ("#36C8FF", "#2C8FD8"); ROXO = ("#B48CFF", "#8E6CFF")

# ───────── 3D
DUR3 = {"torre": 7, "cresce": 6, "mega": 6, "granny": 8.5}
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
TS_TORRE, QUEDA_FIM = 4.44, 4.44 + 0.08 + 1.25

def torre_topo(c, a, b, andares, y=150):
    """A pergunta aberta fica no topo: quantos andares a torre tem agora."""
    html = (f'<div style="background:#1C1A26;border:6px solid #fff;border-radius:28px;color:#fff;font:900 60px/1.15 Montserrat;'
            f'text-align:center;padding:8px 0;box-shadow:0 10px 0 rgba(0,0,0,.3)">🏢 <span style="color:#FFD21F">{andares}</span> FLOORS</div>')
    return c.objeto(html, a, b, 540, y, 560, z=46, entrada="corte")

def abertura(c, a, b, expr="espanto"):
    r = c.rosto("rewind", a, b, 540, 1180, 1300, expr=expr, segura="celular")
    c.janela("⚠️ SERVER RULE", "Every time you FALL… the tower gets +10 FLOORS", a, b, tipo="alerta", botao="OK?!", y=170)
    return r

def menu(c, a, b, marcado="+10", y=250):
    """O menu de configuração do Oops (o detalhe plantado que decide o final)."""
    linha = lambda txt, on: (f'<div style="display:flex;justify-content:space-between;padding:10px 26px;margin:8px 0;border-radius:16px;'
                             f'background:{"#6CD45A" if on else "#2A2840"};color:#fff">{txt}<span>{"✅" if on else "⬜"}</span></div>')
    html = (f'<div style="background:#1C1A26;border:6px solid #fff;border-radius:28px;font:900 56px/1.2 Montserrat;padding:18px 20px;'
            f'box-shadow:0 10px 0 rgba(0,0,0,.3)"><div style="color:#FFD21F;text-align:center;margin-bottom:6px">⚙️ SETTINGS</div>'
            f'{linha("FALL = +10 FLOORS", marcado == "+10")}{linha("FALL = −10 FLOORS", marcado == "-10")}</div>')
    return c.objeto(html, a, b, 540, y, 860, z=47, entrada="pop")

# ───────── GANCHO (l01): a regra na tela, o Rewind em close
a, b = 0, corte(pal("l01", 6))
c = v.cena("gancho", a, b, S16.quarto(False), zoom=0.05)
abertura(c, a, b); c.pulo_zoom(pal("l01", 4))
a, b = corte(pal("l01", 6)), fim("l01")
c = cena3d("g3d", a, b, "cresce", sync=(1.3, pal("l01", 8)))

# ───────── CONFLITO (l02–l06): a aposta, a Granny e o menu errado
a, b = fim("l01"), fim("l02")
c = v.cena("race", a, b, S.raios(*MAG), zoom=0.08)
c.rosto("inverted", a, b, 540, 1050, 1300, expr="confiante")
torre_topo(c, a, b, 10)
a, b = fim("l02"), corte(pal("l03", 5))
c = v.cena("homework", a, b, S16.sala_aula(), zoom=0.06)
c.boneco("inverted", a, b, 540, 1850, h=1150, expr="confiante")
c.objeto(emoji("📚", 230), pal("l03", 2), b, 820, 760, 250, z=20, entrada="pop")
a, b = corte(pal("l03", 5)), fim("l03")
c = v.cena("mes", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="grito")
c.onomatopeia("1 MONTH?!", pal("l03", 6), 540, 420, rot=-6, cor="#FF5A4E", tam=130, dur=b - pal("l03", 6), som="bonk")
c.tremer(pal("l03", 6), 0.3, amp=18)
a, b = fim("l03"), fim("l04")
c = v.cena("facil", a, b, S16.quarto(False), zoom=0.07)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="confiante")
torre_topo(c, a, b, 10)
a, b = fim("l04"), fim("l05")
c = v.cena("granny", a, b, S16.sala(), zoom=0.06, deslize=-20)
c.boneco("granny", a, b, 540, 1800, h=1150, expr="normal")
c.objeto(emoji("🧶", 170), a, b, 780, 1450, 180, z=20, entrada="pop")
c.objeto(emoji("❓", 170), pal("l05", 3), b, 300, 700, 180, z=20, entrada="pop")
a, b = fim("l05"), corte(pal("l06", 2))
c = v.cena("oops", a, b, S16.quarto(True), zoom=0.08)
c.rosto("oops", a, b, 540, 1180, 1300, expr="espanto", segura="tablet")
a, b = corte(pal("l06", 2)), fim("l06")
c = v.cena("menu", a, b, S16.quarto(True), zoom=0.06)
c.rosto("oops", a, b, 540, 1250, 1200, expr="susto")
menu(c, a, b, "+10", y=330)

# ───────── 10 ANDARES (l07–l10): sobe, o empurrão, a queda (3D contínuo com um close no meio)
sync_t = (TS_TORRE, pal("l08", 2))
a, b = fim("l06"), fim("l07")
c = cena3d("t1", a, b, "torre", sync=sync_t)
a, b = fim("l07"), fim("l08")
c = cena3d("t2", a, b, "torre", sync=sync_t)
a, b = fim("l08"), fim("l09")
c = v.cena("inverted", a, b, S.raios(*MAG), zoom=0.1)
c.rosto("inverted", a, b, 540, 1050, 1300, expr="estrela")
c.flash(pal("l09", 3), "#FF5DB1", 0.5); c.tremer(pal("l09", 3), 0.3, amp=20)
a, b = fim("l09"), fim("l10")
c = cena3d("t3", a, b, "torre", sync=(QUEDA_FIM - 0.2, pal("l10", 1)))

# ───────── CRESCE (l11–l15)
a, b = fim("l10"), fim("l11")
c = cena3d("c1", a, b, "cresce", sync=(1.3, pal("l11", 3)))
a, b = fim("l11"), fim("l12")
c = v.cena("on", a, b, S.raios(*VERM), zoom=0.1)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="raiva")
c.onomatopeia("IT'S ON!", pal("l12", 2), 540, 420, rot=-8, cor="#FFD21F", tam=140, dur=b - pal("l12", 2), som="bonk")
a, b = fim("l12"), fim("l13")
c = v.cena("empurra", a, b, S.ceu_aberto(), zoom=0.07)
rk = c.boneco("rewind", a, b, 380, 1500, h=850, expr="raiva", gesto=None)
iv = c.boneco("inverted", a, b, 720, 1500, h=850, expr="espanto", gesto=None)
c.braco(rk, pal("l13", 2), "d", -70)
c.mover(iv, pal("l13", 2) + 0.05, b - pal("l13", 2) - 0.05, x=500, y=900, rotation=160, ease="power2.in")
c.onomatopeia("PUSH!", pal("l13", 2), 700, 480, rot=8, cor="#36C8FF", tam=130, dur=b - pal("l13", 2), som="whoosh")
for k, (n, fala_i) in enumerate([(30, 0), (40, 2), (50, 3)]):
    a = fim("l13") if k == 0 else corte(pal("l14", fala_i))
    b = corte(pal("l14", [2, 3][k])) if k < 2 else fim("l14")
    c = v.cena(f"n{n}", a, b, S.raios(*[OURO, AZUL, VERDE][k]), zoom=0.1)
    q = c.boneco(["inverted", "rewind", "inverted"][k], a, b, 540, 1300, h=800, expr="grito", gesto=None)
    c.mover(q, a + 0.05, b - a - 0.05, y=1200, rotation=200, ease="power2.in")
    torre_topo(c, a, b, n, y=170)
    c.flash(a + 0.02, "#FFFFFF", 0.35)
a, b = fim("l14"), fim("l15")
c = v.cena("nuvens", a, b, S.ceu_aberto(), zoom=0.07)
c.rosto("oops", a, b, 540, 1100, 1300, expr="susto", segura="tablet")
c.objeto(emoji("☁️", 260), a, b, 230, 520, 280, z=20, entrada="pop"); c.objeto(emoji("☁️", 200), a, b, 860, 380, 220, z=20, entrada="pop")
torre_topo(c, a, b, 50)

# ───────── O OOPS AJUDA (l16–l18)
a, b = fim("l15"), fim("l16")
c = v.cena("ajuda", a, b, S.lava(seed=4), zoom=0.06)
o = c.boneco("oops", a, b, 1300, 1800, h=950, expr="feliz", gesto=None)
c.mover(o, a + 0.05, 0.5, x=-760)   # mover é deslocamento, não posição
a, b = fim("l16"), fim("l17")
c = v.cena("oops2", a, b, S.raios(*VERDE), zoom=0.12)
c.rosto("oops", a, b, 540, 1050, 1300, expr="espanto")
c.tremer(ini("l17"), 0.25)
a, b = fim("l17"), fim("l18")
c = v.cena("both", a, b, S.ceu_aberto(), zoom=0.08)
q1 = c.boneco("rewind", a, b, 380, 1200, h=700, expr="grito", gesto=None)
q2 = c.boneco("inverted", a, b, 720, 1100, h=700, expr="grito", gesto=None)
c.mover(q1, pal("l18", 1), b - pal("l18", 1), y=1400, rotation=-220, ease="power2.in")
c.mover(q2, pal("l18", 1), b - pal("l18", 1), y=1400, rotation=200, ease="power2.in")
c.onomatopeia("BONK!", pal("l18", 1), 540, 480, rot=-8, cor="#FFD21F", tam=150, dur=b - pal("l18", 1), som="bonk")

# ───────── 1000 ANDARES (l19–l22)
sync_m = (4.3, pal("l21", 1))
a, b = fim("l18"), fim("l19")
c = cena3d("m1", a, b, "mega", sync=sync_m)
a, b = fim("l19"), fim("l20")
c = cena3d("m2", a, b, "mega", sync=sync_m)
c.chat([("noob_42", "#39E07A", "JUMP OFF FOR THE TOWER!!"), ("xX_pro_Xx", "#FFD21F", "falling on purpose lol"),
        ("Oops", "#4CC35A", "sorry guys")], a, b, y=1300)
a, b = fim("l20"), fim("l21")
c = cena3d("m3", a, b, "mega", sync=sync_m)
a, b = fim("l21"), fim("l22")
c = v.cena("nunca", a, b, S16.quarto(True), zoom=0.1)
c.rosto("rewind", a, b, 540, 1050, 1300, expr="chorando")
torre_topo(c, a, b, "1,000")

# ───────── A GRANNY (l23–l29): o menu de novo, −10, ela cai até vencer
a, b = fim("l22"), fim("l23")
c = v.cena("laptop", a, b, S16.sala(), zoom=0.06)
c.boneco("granny", a, b, 380, 1800, h=1000, expr="normal", segura="tablet")
c.boneco("oops", a, b, 1300, 1850, h=900, expr="espanto", entrada="esquerda")
a, b = fim("l23"), fim("l24")
c = v.cena("jump", a, b, S16.sala(), zoom=0.08)
c.rosto("granny", a, b, 540, 1250, 1200, expr="feliz")
menu(c, a, b, "+10", y=330)
a, b = fim("l24"), corte(pal("l25", 5))
c = v.cena("clica", a, b, S16.sala(), zoom=0.06)
c.rosto("granny", a, b, 540, 1250, 1200, expr="normal")
menu(c, a, pal("l25", 3), "+10", y=330); menu(c, pal("l25", 3), b, "-10", y=330)
a, b = corte(pal("l25", 5)), fim("l25")
c = v.cena("menos", a, b, S.raios(*ROXO), zoom=0.12)
c.rosto("oops", a, b, 540, 1050, 1300, expr="susto")
c.onomatopeia("−10!", pal("l25", 5), 540, 420, rot=-6, cor="#FF5A4E", tam=170, dur=b - pal("l25", 5), som="bonk")
sync_g = (0.6 + 0.45, pal("l26", 1))
a, b = fim("l25"), fim("l26")
c = cena3d("g1", a, b, "granny", sync=sync_g)
a, b = fim("l26"), fim("l27")
c = cena3d("g2", a, b, "granny", sync=sync_g)
a, b = fim("l27"), fim("l28")
c = cena3d("g3", a, b, "granny", sync=(5.75 + 0.55, pal("l28", 4)))
a, b = fim("l28"), fim("l29")
c = v.cena("ganhou", a, b, S.raios(*OURO), zoom=0.1)
gr = c.rosto("granny", a, b, 540, 1050, 1300, expr="estrela", chapeu="coroa")
c.onomatopeia("TOP!", ini("l29"), 540, 400, rot=-6, cor="#FFD21F", tam=150, dur=b - ini("l29"), som="pop")
t_grilos = fim("l29") - 0.5
v.som(t_grilos, "grilos", 0.8)

# ───────── DESFECHO (l30–l31): na escola, o castigo é tricô
a, b = fim("l29"), fim("l30")
c = v.cena("escola", a, b, S16.sala_aula(), zoom=0.07)
c.boneco("rewind", a, b, 330, 1850, h=950, expr="chorando")
c.boneco("inverted", a, b, 760, 1850, h=950, expr="espanto")
a, b = fim("l30"), fim("l31")
c = v.cena("tricô", a, b, S16.sala(), zoom=0.08)
c.rosto("granny", a, b, 540, 1100, 1250, expr="feliz")
c.objeto(emoji("🧣", 200), pal("l31", 3), b, 250, 620, 220, z=20, entrada="pop")
c.objeto(emoji("🧣", 200), pal("l31", 4), b, 830, 620, 220, z=20, entrada="pop")

# ───────── CTA do tema (l32): FALL
a, b = fim("l31"), fim("l32")
c = v.cena("comenta", a, b, S.tela_cheia("#1E2140"), zoom=0.03)
c.comentarios("FALL", a, b, t_digita=a + 0.15, y=280,
              existentes=[("@inverted_rewind", "i only pushed him ONCE", "9.1K"),
                          ("@oops_official", "the settings menu was confusing ok", "7.3K"),
                          ("@granny", "which button is like?", "12K")])

# ───────── LOOP (l33): o 1º quadro de novo → REWIND
a, b = fim("l32"), FIM - REW
c = v.cena("final", a, b, S16.quarto(False), zoom=0.05)
abertura(c, a, b, expr="confiante")

COR_PAPEL = {"oops": "verde", "rewind": "ciano", "granny": "laranja", "inverted": "roxo"}
v.legendas_auto(cores={"fell…": "vermelho", "taller?": "amarelo", "top,": "amarelo", "month.": "vermelho", "ten": "amarelo",
                       "jump?": "laranja", "wrong": "vermelho", "inverted!": "roxo", "fell.": "vermelho", "twenty": "amarelo",
                       "on.": "vermelho", "fifty.": "amarelo", "clouds": "ciano", "both": "vermelho", "hundred": "amarelo",
                       "purpose.": "vermelho", "thousand": "amarelo", "top!": "amarelo", "minus": "vermelho", "shorter.": "verde",
                       "win?": "amarelo", "fall": "vermelho", "back.": "ciano"},
                altos=[(fim("l31"), fim("l32"))], y_alto=1130,
                fala_cor={i: COR_PAPEL[f["papel"]] for i, f in falas.items() if f["papel"] in COR_PAPEL},
                fortes=("FELL…", "TALLER?", "MONTH.", "INVERTED!", "TWENTY", "FIFTY.", "BOTH", "THOUSAND", "MINUS", "SHORTER.", "FALL"))
v.completar_ritmo()
v.rewind(dur=REW)
v.gravar(".")

os.makedirs("assets/audio", exist_ok=True)
sons.musica("assets/audio/musica.mp3", FIM,
            trechos=[(0, fim("l06"), "tenso"), (fim("l06"), fim("l10"), "alegre"), (fim("l10"), fim("l18"), "alegre2"),
                     (fim("l18"), fim("l22"), "alegre3"), (fim("l22"), fim("l25"), "misterio"), (fim("l25"), fim("l29"), "final"),
                     (fim("l29"), FIM - REW, "cta")],
            pausas=[(t_grilos, fim("l29") + 0.6)],
            voz="assets/voice/narracao.mp3")
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim:", FIM)
