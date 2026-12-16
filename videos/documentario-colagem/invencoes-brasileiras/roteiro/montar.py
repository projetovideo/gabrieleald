# Gera index.html e compositions/*.html a partir de roteiro/tempos.json e da lista de planos abaixo.
# Estilo: skill estilo-documentario-colagem (fundo de museu escuro, cartões de foto com borda branca,
# etiquetas de máquina de escrever, desenhos de linha branca, texto cinético, legenda amarela).
# Rode na pasta do projeto: python3 roteiro/montar.py
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import desenhos as D

T = json.load(open("roteiro/tempos.json"))
FIM = 98.5
W, H = 1080, 1920
eventos_som = []          # (tempo global, efeito)

def som(t, s, v=1.0): eventos_som.append({"t": round(t, 3), "s": s, "v": v})

# ---------------------------------------------------------------- cenas
class Cena:
    def __init__(s, id, t0, t1):
        s.id, s.t0, s.t1 = id, t0, t1
        s.html, s.js, s.n = [], [], 0
    def novo(s, pref):
        s.n += 1; return f"{s.id}-{pref}{s.n}"
    def L(s, t): return round(max(0, t - s.t0), 3)
    def clip(s, el_id, a, b, inner, estilo, z=5, extra=""):
        a = max(a, s.t0); b = min(b, s.t1)
        s.html.append(f'<div id="{el_id}" class="clip peca" data-start="{s.L(a)}" data-duration="{round(b-a,3)}" '
                      f'data-track-index="{len(s.html)%8+1}" style="z-index:{z};{estilo}" {extra}>'
                      f'<div id="{el_id}-in" class="in">{inner}</div></div>')
        return el_id
    # entrada de objeto: 0,4 s com desfoque de movimento, ease-out forte
    def entra(s, el_id, t, tipo="obj", rot=0):
        lt = s.L(t)
        if tipo == "obj":
            s.js.append(f'tl.fromTo("#{el_id}-in",{{opacity:0,scale:0.86,y:40,rotation:{rot},filter:"blur(10px)"}},'
                        f'{{opacity:1,scale:1,y:0,rotation:{rot},filter:"blur(0px)",duration:0.4,ease:"expo.out"}},{lt});')
        elif tipo == "cartao":   # 0,25 s, de 8° e 110%
            s.js.append(f'tl.fromTo("#{el_id}-in",{{opacity:0,scale:1.1,rotation:{rot+8}}},'
                        f'{{opacity:1,scale:1,rotation:{rot},duration:0.25,ease:"power3.out"}},{lt});')
        elif tipo == "corte":
            s.js.append(f'tl.fromTo("#{el_id}-in",{{opacity:1,rotation:{rot}}},{{opacity:1,rotation:{rot},duration:0.01}},{lt});')
        elif tipo == "fade":
            s.js.append(f'tl.fromTo("#{el_id}-in",{{opacity:0}},{{opacity:1,duration:0.15,ease:"power1.out"}},{lt});')
    def deriva(s, el_id, a, b, esc=0.04, x=0):   # aproximação contínua (2-4 %/s)
        s.js.append(f'tl.fromTo("#{el_id}",{{scale:1,x:0}},{{scale:{1+esc},x:{x},duration:{round(b-a,3)},ease:"none"}},{s.L(a)});')
    def sai(s, el_id, t):
        s.js.append(f'tl.to("#{el_id}-in",{{opacity:0,duration:0.15,ease:"power1.in"}},{s.L(t-0.15)});')
    def desenha(s, el_id, t, dur=0.8, passo=0.04):
        s.js.append(f'tl.fromTo("#{el_id} .ln",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{dur},stagger:{passo},ease:"power2.out"}},{s.L(t)});')

    # -------- tipos de peça
    def foto(s, src, a, b, x, y, w, rot=-3, entrada="cartao", z=5, deriva=0.04, cinza=None, legenda=None):
        i = s.novo("foto")
        cap = f'<div class="foto-leg">{legenda}</div>' if legenda else ""
        g = f'<img class="cinza" id="{i}-cz" src="{cinza}">' if cinza else ""
        s.clip(i, a, b, f'<div class="cartao"><img src="{src}">{g}</div>{cap}',
               f"left:{x - w/2}px;top:{y}px;width:{w}px;", z)
        s.entra(i, a, entrada, rot); s.deriva(i, a, b, deriva)
        som(a, "whoosh" if entrada == "obj" else "pop", 0.5)
        return i
    def adesivo(s, src, a, b, x, y, d=420, z=6):
        i = s.novo("ades")
        s.clip(i, a, b, f'<div class="disco" style="width:{d}px;height:{d}px"><img src="{src}"></div>',
               f"left:{x-d/2}px;top:{y-d/2}px;width:{d}px;height:{d}px;", z)
        s.entra(i, a, "obj"); s.deriva(i, a, b, 0.05); som(a, "pop", 0.6)
        return i
    def linha(s, svg, a, b, x, y, w, h, dur=0.8, z=6, cor="#F3EBDD", larg=6, deriva=0.03, entrada_fade=True, desenhar=True):
        i = s.novo("lin")
        s.clip(i, a, b, svg, f"left:{x-w/2}px;top:{y-h/2}px;width:{w}px;height:{h}px;--cor:{cor};--larg:{larg};", z)
        if entrada_fade:
            s.js.append(f'tl.fromTo("#{i}-in",{{opacity:0}},{{opacity:1,duration:0.05}},{s.L(a)});')
        if desenhar: s.desenha(i, a, dur)
        s.deriva(i, a, b, deriva)
        return i
    def etiqueta(s, txt, a, b, x, y, z=8, rot=-2, tam=40):
        i = s.novo("etq"); n = len(txt)
        s.clip(i, a, b, f'<div class="etq" style="font-size:{tam}px">{html.escape(txt)}</div>',
               f"left:{x}px;top:{y}px;", z)
        # máquina de escrever: 0,25 s + 0,1 s de assentamento
        s.js.append(f'tl.fromTo("#{i}-in",{{rotation:{rot},clipPath:"inset(0% 100% 0% 0%)"}},'
                    f'{{rotation:{rot},clipPath:"inset(0% 0% 0% 0%)",duration:0.25,ease:"steps({max(n,1)})"}},{s.L(a)});')
        s.js.append(f'tl.fromTo("#{i}-in",{{y:-6}},{{y:0,duration:0.1,ease:"power2.out"}},{s.L(a+0.25)});')
        som(a, "tipo", 0.7)
        return i
    def dado(s, peq, grande, a, b, de=None, t_conta=None, z=9):
        # bloco de canto: ano pequeno + número grande; contador estilo hodômetro de 0,5 s
        i = s.novo("dado")
        s.clip(i, a, b, f'<div class="dado-p">{peq}</div><div class="dado-g" id="{i}-n">{grande if de is None else de}</div>',
               "left:140px;top:330px;", z)
        s.entra(i, a, "fade")
        if de is not None:
            tc = s.L(t_conta if t_conta else a)
            s.js.append(f'(function(){{var o={{v:{de}}};var e=document.querySelector("#{i}-n");'
                        f'tl.fromTo(o,{{v:{de}}},{{v:{grande},duration:0.5,ease:"power2.out",onUpdate:function(){{e.textContent=Math.round(o.v)}}}},{tc});'
                        '})();')
            som(t_conta or a, "contador", 0.6)
        return i
    def cinetico(s, palavras, a, b, y=860, z=12, tam=88):
        # palavras: lista de (texto, tempo, serifada?, quebra_antes?)
        i = s.novo("cin"); partes = []
        for k, (txt, t, serif, quebra) in enumerate(palavras):
            if quebra: partes.append("<br>")
            cls = "kw" if serif else "kn"
            partes.append(f'<span class="{cls}" id="{i}-w{k}">{html.escape(txt)}</span> ')
        s.clip(i, a, b, f'<div class="cin" style="font-size:{tam}px">{"".join(partes)}</div>',
               f"left:150px;width:780px;top:{y}px;", z)
        for k, (txt, t, serif, quebra) in enumerate(palavras):
            s.js.append(f'tl.fromTo("#{i}-w{k}",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.12,ease:"power2.out"}},{s.L(t-0.04)});')
        s.deriva(i, a, b, 0.03)
        return i
    def carimbo(s, txt, a, b, x, y, rot=-12, z=14, cor="#C8352B"):
        i = s.novo("carimbo")
        s.clip(i, a, b, f'<div class="carimbo" style="color:{cor};border-color:{cor}">{html.escape(txt)}</div>',
               f"left:{x}px;top:{y}px;", z)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:0,scale:1.8,rotation:{rot}}},{{opacity:1,scale:1,rotation:{rot},duration:0.18,ease:"power4.in"}},{s.L(a-0.18)});')
        som(a, "thud", 0.8)
        return i
    def marcador(s, a, x, y, w, h=46, z=7, cor="rgba(248,220,0,.55)", b=None):
        i = s.novo("marca")
        s.clip(i, a, b or s.t1, "", f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{cor};transform-origin:left center;mix-blend-mode:multiply;", z)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:1}},{{opacity:1,duration:0.01}},{s.L(a)});')
        s.js.append(f'tl.fromTo("#{i}",{{scaleX:0}},{{scaleX:1,duration:0.3,ease:"power2.out"}},{s.L(a)});')
        return i
    def documento(s, titulo, linhas, a, b, x, y, w=600, rot=2, z=6):
        i = s.novo("doc")
        corpo = "".join(f'<div class="doc-l">{html.escape(l)}</div>' for l in linhas)
        s.clip(i, a, b, f'<div class="doc"><div class="doc-t">{html.escape(titulo)}</div>{corpo}</div>',
               f"left:{x-w/2}px;top:{y}px;width:{w}px;", z)
        s.entra(i, a, "cartao", rot); s.deriva(i, a, b, 0.03); som(a, "pop", 0.5)
        return i
    def mover(s, el_id, t, dur, **props):
        p = ",".join(f"{k}:{v}" for k, v in props.items())
        s.js.append(f'tl.to("#{el_id}-in",{{{p},duration:{dur},ease:"power2.inOut"}},{s.L(t)});')

    def arquivo(s):
        d = round(s.t1 - s.t0, 3)
        return f'''<template>
<style>
#{s.id} {{ position:absolute; inset:0; overflow:hidden; }}
#{s.id} .palco {{ position:absolute; inset:0; }}
#{s.id} .peca {{ position:absolute; }}
#{s.id} .in {{ width:100%; height:100%; }}
#{s.id} .cartao {{ position:relative; background:#F4EFE6; padding:14px; box-shadow:0 22px 50px rgba(0,0,0,.55); }}
#{s.id} .cartao img {{ display:block; width:100%; height:auto; }}
#{s.id} .cartao img.cinza {{ position:absolute; left:14px; top:14px; width:calc(100% - 28px); opacity:0; }}
#{s.id} .foto-leg {{ margin-top:14px; font:400 30px/1.2 "IBM Plex Mono"; color:#E9DCC3; text-align:center; letter-spacing:.02em; }}
#{s.id} .disco {{ border-radius:50%; background:#E6D6B8; padding:22px; box-shadow:0 22px 50px rgba(0,0,0,.5); }}
#{s.id} .disco img {{ width:100%; height:100%; object-fit:cover; border-radius:50%; border:8px solid #F4EFE6; box-sizing:border-box; }}
#{s.id} svg {{ width:100%; height:100%; overflow:visible; }}
#{s.id} .ln {{ fill:none; stroke:var(--cor); stroke-width:var(--larg); stroke-linecap:round; stroke-linejoin:round; stroke-dasharray:1 1; stroke-dashoffset:0; }}
#{s.id} .etq {{ background:#EFE6D2; color:#1C1712; font-family:"IBM Plex Mono"; font-weight:700; padding:10px 22px; white-space:nowrap; box-shadow:0 8px 20px rgba(0,0,0,.45); text-transform:uppercase; letter-spacing:.04em; }}
#{s.id} .dado-p {{ font:700 40px/1 "IBM Plex Mono"; color:#E9DCC3; letter-spacing:.06em; }}
#{s.id} .dado-g {{ font:900 150px/1 "Inter"; color:#F8DC00; letter-spacing:-.03em; margin-top:6px; text-shadow:0 6px 24px rgba(0,0,0,.6); }}
#{s.id} .cin {{ text-align:center; line-height:1.12; color:#FFFFFF; text-shadow:0 6px 30px rgba(0,0,0,.7); }}
#{s.id} .cin .kn {{ font-family:"Inter"; font-weight:700; display:inline-block; }}
#{s.id} .cin .kw {{ font-family:"Playfair Display"; font-style:italic; font-weight:700; color:#F8DC00; font-size:1.18em; display:inline-block; }}
#{s.id} .carimbo {{ font:900 64px/1 "Inter"; border:8px solid; padding:12px 26px; letter-spacing:.06em; background:rgba(244,239,230,.08); }}
#{s.id} .doc {{ background:#F1E9D8; padding:40px 44px; box-shadow:0 22px 50px rgba(0,0,0,.55); color:#2B241D; font-family:"EB Garamond"; }}
#{s.id} .doc-t {{ font-weight:700; font-size:46px; text-align:center; margin-bottom:24px; letter-spacing:.04em; }}
#{s.id} .doc-l {{ font-size:34px; line-height:1.5; }}
</style>
<div id="{s.id}" data-composition-id="{s.id}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
<div class="palco" id="{s.id}-palco">
{chr(10).join(s.html)}
</div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#{s.id}-palco",{{scale:1}},{{scale:1.035,duration:{d},ease:"none"}},0);
{chr(10).join(s.js)}
window.__timelines["{s.id}"] = tl;
}})();
</script>
</template>
'''

# tempo de uma palavra: P("l04", "Santos-Dumont")
def P(lid, palavra, n=1):
    L = next(x for x in T if x["id"] == lid)
    k = 0
    for p in L["palavras"]:
        if p["w"].strip(".,:;?!").lower() == palavra.lower():
            k += 1
            if k == n: return p["t"]
    raise KeyError((lid, palavra))
def ini(lid): return next(x for x in T if x["id"] == lid)["ini"]
def fim(lid): return next(x for x in T if x["id"] == lid)["fim"]

IMG = "assets/img/"
cenas = []
def cena(id, t0, t1):
    c = Cena(id, t0, t1); cenas.append(c); return c

# ======================================================== A · gancho (0 – 10,4)
A = cena("gancho", 0, ini("l03"))
r = A.linha(D.relogio_pulso(), 0, P("l02", "todo") - 0.05, 540, 720, 640, 640, larg=7, deriva=0.08, entrada_fade=False, desenhar=False)  # quadro 0 já mostra o relógio
A.etiqueta("pulseira de couro", P("l01", "Pulseira") - 0.04, P("l01", "nada"), 590, 420, rot=-3)
A.etiqueta("caixa quadrada", P("l01", "caixa") - 0.04, P("l01", "nada"), 130, 1010, rot=2)
A.cinetico([("nada de", P("l01", "nada"), False, False), ("especial.", P("l01", "especial"), True, True)],
           P("l01", "nada"), P("l02", "todo") - 0.05, y=1050, tam=84)
# "quase todo mundo usa um": repetição de relógios
t_h = P("l02", "Hoje")
for k, (x, y) in enumerate([(260, 520), (540, 520), (820, 520), (260, 800), (540, 800), (820, 800), (260, 1080), (540, 1080), (820, 1080)]):
    ta = P("l02", "todo") + k * 0.08
    A.linha(D.relogio_pulso(), ta, P("l02", "Só"), x, y, 250, 250, dur=0.45, larg=9, deriva=0.02)
# "por causa de um brasileiro": Santos-Dumont em adesivo
A.adesivo(IMG + "santos_retrato.jpg", P("l02", "famoso") - 0.05, P("l02", "voando"), 540, 720, 520)
A.etiqueta("um brasileiro", P("l02", "brasileiro") - 0.04, P("l02", "voando"), 360, 1010, rot=-2)
A.foto(IMG + "balao_caricatura.jpg", P("l02", "voando") - 0.04, ini("l03"), 540, 400, 860, rot=2, legenda="CARICATURA, PARIS, 1901")

# ======================================================== B · ponte (10,4 – 14,0)
B = cena("ponte", ini("l03"), P("l04", "1904") + 0.1)
B.linha(D.globo(), ini("l03"), ini("l04"), 540, 700, 600, 600, dur=1.0, larg=5, cor="#8F8273")
icones = [(D.ondas(), 300, 470, 300, 172), (D.fita(), 790, 500, 260, 195), (D.frasco(), 270, 930, 220, 220),
          (D.pilula(), 800, 930, 260, 130), (D.aviao(), 540, 380, 320, 160)]
for k, (svg, x, y, w, h) in enumerate(icones):
    ta = P("l03", "única") + k * 0.22
    B.linha(svg, ta, ini("l04"), x, y, w, h, dur=0.4, larg=8)
    som(ta, "pop", 0.35)
B.cinetico([("Invenções", P("l03", "que"), False, False), ("brasileiras", P("l03", "que") + 0.15, True, True),
            ("que o mundo usa", P("l03", "mundo"), False, True)], P("l03", "que") - 0.02, B.t1, y=1040, tam=74)

# ======================================================== C · Santos-Dumont e Cartier (14,0 – 28,5)
C = cena("santos", P("l04", "1904") + 0.1, ini("l06"))
C.dado("PARIS", "1904", C.t0, P("l04", "pilotar"), de=1890, t_conta=P("l04", "1904"))
C.foto(IMG + "santos_nadar.jpg", P("l04", "Alberto") - 0.04, P("l04", "pilotar"), 540, 470, 560, rot=-3)
C.etiqueta("Alberto Santos-Dumont", P("l04", "Alberto") + 0.1, P("l04", "amigo"), 170, 990, rot=-2, tam=36)
C.etiqueta("amigo: Louis Cartier, joalheiro", P("l04", "amigo") - 0.04, P("l04", "pilotar"), 130, 990, rot=1, tam=32)
C.foto(IMG + "santos_demoiselle.jpg", P("l04", "pilotar") - 0.04, P("l04", "impossível") - 0.17, 400, 330, 560, rot=1)
pb = C.linha(D.relogio_bolso(), P("l04", "puxar"), P("l04", "impossível") - 0.17, 720, 900, 340, 340, dur=0.7, z=8)
C.linha(D.xis(), P("l04", "ao"), P("l04", "impossível") - 0.17, 720, 930, 260, 260, dur=0.35, cor="#D8402F", larg=14, z=9)
som(P("l04", "ao"), "thud", 0.5)
C.cinetico([("era", P("l04", "era"), False, False), ("impossível.", P("l04", "impossível"), True, False)],
           P("l04", "era") - 0.02, ini("l05"), y=820, tam=90)
rp = C.linha(D.relogio_pulso(), ini("l05"), ini("l06"), 540, 760, 520, 520, dur=0.9, larg=7)
C.etiqueta("Cartier, 1904", P("l05", "Cartier") + 0.15, P("l05", "Santos"), 130, 380, rot=-3)
C.etiqueta("modelo “Santos”", P("l05", "Santos") - 0.04, ini("l06"), 420, 1010, rot=2, tam=44)
som(P("l05", "Santos"), "ding", 0.6)
C.dado("POPULARIZOU O", "PULSO", P("l05", "ajudou"), ini("l06"))

# ======================================================== D · 14-bis (28,5 – 34,6)
Dd = cena("catorzebis", ini("l06"), ini("l07"))
Dd.dado("DOIS ANOS DEPOIS", "1906", ini("l06"), ini("l07"), de=1904, t_conta=P("l06", "Dois"))
Dd.foto(IMG + "14bis_voo.jpg", P("l06", "14-bis") - 0.04, ini("l07"), 540, 520, 940, rot=1)
Dd.etiqueta("14-bis", P("l06", "14-bis") + 0.1, P("l06", "sozinho"), 640, 440, rot=3, tam=56)
Dd.linha(D.circulo(), P("l06", "rodas") - 0.2, P("l06", "na"), 470, 960, 200, 170, dur=0.5, cor="#F8DC00", larg=10, z=9)
Dd.etiqueta("decolou sozinho", P("l06", "sozinho") - 0.04, P("l06", "na"), 560, 580, rot=-2)
Dd.etiqueta("diante de uma multidão", P("l06", "frente") - 0.04, ini("l07"), 400, 580, rot=2)

# ======================================================== E · Wright e a catapulta (34,6 – 46,0)
E = cena("wright", ini("l07"), ini("l09"))
E.foto(IMG + "wright_irmaos.jpg", P("l07", "americanos") - 0.06, P("l07", "voaram", 2) - 0.25, 540, 400, 700, rot=-2, legenda="IRMÃOS WRIGHT, EUA")
E.etiqueta("“voaram antes”", P("l07", "voaram") - 0.04, P("l07", "voaram", 2) - 0.25, 300, 1010, rot=-3, tam=46)
E.cinetico([("E", P("l07", "E"), False, False), ("voaram.", P("l07", "voaram", 2), True, False)],
           P("l07", "E") - 0.02, P("l07", "Só") - 0.02, y=820, tam=100)
E.foto(IMG + "wright_flyer_1903.jpg", P("l07", "Só") - 0.04, (P("l07", "depois") - 0.25) - 0.06, 540, 400, 940, rot=1, legenda="KITTY HAWK, EUA, 1903")
E.etiqueta("trilho", P("l07", "trilho") - 0.04, (P("l07", "depois") - 0.25) - 0.06, 640, 960, rot=-2, tam=52)
E.linha(D.seta(), P("l07", "trilho") - 0.1, (P("l07", "depois") - 0.25) - 0.06, 507, 797, 160, 160, dur=0.3, larg=9, cor="#F8DC00", z=9)
cat = E.linha(D.catapulta(), P("l07", "depois") - 0.1, ini("l08"), 540, 720, 900, 600, dur=0.9, larg=6)
av = E.linha(D.aviao(), P("l07", "lançado"), ini("l08"), 780, 900, 300, 150, dur=0.4, larg=7, z=7)
E.mover(av, P("l07", "catapulta") + 0.1, 0.45, x=260, y=-520, rotation=-18)
som(P("l07", "catapulta") + 0.1, "boing", 0.8)
E.etiqueta("catapulta", P("l07", "catapulta") - 0.04, ini("l08"), 140, 340, rot=-3, tam=56)
# a piada: geladeira lançada
gel = E.linha(D.geladeira(), P("l08", "até") - 0.04, ini("l09"), 330, 1000, 300, 300, dur=0.35, larg=8, z=8)
E.linha(D.rastro(), P("l08", "voa") - 0.02, ini("l09"), 130, 1000, 200, 200, dur=0.2, larg=8, z=7)
E.mover(gel, P("l08", "voa") - 0.05, 0.7, x=460, y=-560, rotation=28)
som(P("l08", "voa") - 0.05, "whoosh", 1.0)

# ======================================================== F · virada (46,0 – 49,3)
F = cena("virada", ini("l09"), ini("l10"))
F.cinetico([("Inventar", P("l09", "inventar"), True, False), ("é uma coisa.", P("l09", "é"), False, True)],
           ini("l09"), P("l09", "Levar") - 0.02, y=760, tam=92)
F.cinetico([("Levar o", P("l09", "Levar"), False, False), ("crédito", P("l09", "crédito"), True, True),
            ("é outra.", P("l09", "é", 2), False, True)], P("l09", "Levar") - 0.02, ini("l10"), y=700, tam=92)
som(P("l09", "Levar"), "whoosh", 0.4)

# ======================================================== G · Landell de Moura (49,3 – 59,6)
G = cena("landell", ini("l10"), ini("l11"))
G.dado("SÃO PAULO", "1900", ini("l10"), P("l10", "transmitiu"), de=1904, t_conta=P("l10", "1900"))
G.foto(IMG + "landell.jpg", P("l10", "padre") - 0.04, P("l10", "transmitiu"), 540, 470, 560, rot=2)
G.etiqueta("Pe. Roberto Landell de Moura", P("l10", "Roberto") - 0.04, P("l10", "transmitiu"), 130, 1000, rot=-2, tam=34)
G.linha(D.ondas(), P("l10", "transmitiu") - 0.04, P("l10", "Patenteou"), 540, 700, 860, 490, dur=1.2, larg=7)
G.etiqueta("voz, sem fio", P("l10", "voz") - 0.04, P("l10", "por"), 330, 410, rot=-2, tam=48)
G.dado("DISTÂNCIA", "8 KM", P("l10", "por"), P("l10", "Patenteou"))
G.documento("UNITED STATES PATENT OFFICE", ["R. Landell de Moura,", "of São Paulo, Brazil.", "Wireless telephone.", "Patented 1904."],
            P("l10", "Patenteou") - 0.04, (P("l10", "fama") - 0.16), 540, 480, w=760, rot=-2)
G.marcador(P("l10", "Estados") - 0.05, 210, 663, 470, z=8, b=P("l10", "fama") - 0.16)
lf = G.foto(IMG + "landell.jpg", (P("l10", "fama") - 0.16) - 0.04, ini("l11"), 540, 430, 560, rot=-2, cinza=IMG + "landell_cinza.jpg")
G.js.append(f'tl.fromTo("#{lf}-cz",{{opacity:0}},{{opacity:1,duration:0.3,ease:"none"}},{G.L(P("l10", "ficou"))});')

# ======================================================== H · Andreas Pavel (59,6 – 71,9)
Hh = cena("pavel", ini("l11"), ini("l12"))
Hh.dado("SÃO PAULO", "1972", ini("l11"), P("l11", "inventou"), de=1950, t_conta=P("l11", "1972"))
Hh.etiqueta("Andreas Pavel", P("l11", "Andreas") - 0.04, P("l11", "inventou"), 330, 640, rot=-2, tam=56)
Hh.etiqueta("alemão criado no Brasil", P("l11", "alemão") - 0.04, P("l11", "inventou"), 190, 760, rot=2, tam=38)
Hh.linha(D.fita(), P("l11", "inventou") - 0.04, P("l11", "Sete"), 540, 640, 520, 390, dur=0.7, larg=7)
Hh.etiqueta("Stereobelt", P("l11", "Stereobelt") - 0.04, P("l11", "Sete"), 360, 400, rot=-3, tam=56)
Hh.linha(D.fone(), P("l11", "fone") - 0.08, P("l11", "Sete"), 540, 990, 300, 300, dur=0.5, larg=8)
Hh.dado("SETE ANOS DEPOIS", "1979", P("l11", "Sete"), P("l11", "E", 1), de=1972, t_conta=P("l11", "Sete"))
Hh.linha(D.walkman(), P("l11", "Sony") - 0.04, P("l11", "E", 1), 540, 760, 520, 520, dur=0.6, larg=7)
Hh.etiqueta("Sony Walkman, 1979", P("l11", "Sony") + 0.1, P("l11", "E", 1), 260, 1040, rot=-2, tam=44)
Hh.dado("SÓ PAGOU EM", "2003", P("l11", "E", 1), ini("l12"), de=1979, t_conta=P("l11", "E", 1) + 0.1)
Hh.documento("ACORDO", ["Sony Corporation", "e Andreas Pavel", "reconhecimento e", "pagamento: 2003"], P("l11", "E", 1), ini("l12"), 540, 560, w=700, rot=2)
Hh.carimbo("PAGO", P("l11", "pagou") + 0.1, ini("l12"), 450, 900, rot=-10)

# ======================================================== I · Vital Brazil (71,9 – 78,6)
I = cena("vital", ini("l12"), ini("l13"))
I.adesivo(IMG + "vital.jpg", ini("l12"), P("l12", "cada"), 540, 700, 520)
I.etiqueta("Vital Brazil", ini("l12") + 0.15, P("l12", "cada"), 360, 1010, rot=-2, tam=52)
I.foto(IMG + "butantan.jpg", P("l12", "cada") - 0.04, P("l12", "regra") - 0.04, 540, 360, 880, rot=-2, legenda="SERPENTÁRIO DO BUTANTAN")
I.linha(D.cobra(), P("l12", "cobra") - 0.04, P("l12", "regra") - 0.04, 320, 930, 300, 300, dur=0.5, larg=8, z=8)
I.linha(D.frasco(), P("l12", "soro") - 0.3, P("l12", "regra") - 0.04, 740, 920, 300, 300, dur=0.5, larg=8, z=8)
I.etiqueta("1 veneno → 1 soro", P("l12", "precisa") - 0.04, P("l12", "regra") - 0.04, 120, 1050, rot=2, tam=44)
I.linha(D.globo(), P("l12", "regra") - 0.04, ini("l13"), 540, 700, 560, 560, dur=0.8, larg=6)
I.etiqueta("soro específico: usado no mundo todo", P("l12", "salva") - 0.04, ini("l13"), 110, 1060, rot=-1, tam=30)

# ======================================================== J · Sérgio Ferreira (78,6 – 88,7)
J = cena("sergio", ini("l13"), ini("l14"))
J.etiqueta("Sérgio Ferreira", ini("l13") + 0.05, P("l13", "veneno"), 300, 640, rot=-2, tam=60)
J.etiqueta("farmacologista, USP", P("l13", "Ferreira") + 0.3, P("l13", "veneno"), 300, 760, rot=2, tam=38)
J.linha(D.cobra(), P("l13", "veneno") - 0.04, P("l13", "molécula") - 0.04, 540, 700, 560, 560, dur=0.7, larg=8)
J.etiqueta("jararaca", P("l13", "jararaca") - 0.04, P("l13", "molécula") - 0.04, 600, 420, rot=3, tam=56)
J.linha(D.molecula(), P("l13", "molécula") - 0.04, P("l13", "pai"), 540, 700, 820, 546, dur=1.0, larg=8)
J.etiqueta("captopril", P("l13", "captopril") - 0.04, P("l13", "pai"), 360, 1010, rot=-2, tam=56)
for k, (x, y) in enumerate([(300, 520), (780, 520), (300, 760), (780, 760), (540, 640), (540, 900)]):
    J.linha(D.pilula(), P("l13", "família") + k * 0.1, (P("l13", "patente") - 0.11) - 0.04, x, y, 260, 130, dur=0.3, larg=8)
J.etiqueta("remédios de pressão", P("l13", "remédios") - 0.04, (P("l13", "patente") - 0.11) - 0.04, 210, 1040, rot=2, tam=44)
J.cinetico([("A", (P("l13", "patente") - 0.11), False, False), ("patente?", P("l13", "patente"), True, False)],
           (P("l13", "patente") - 0.11) - 0.02, P("l13", "Ficou") - 0.02, y=820, tam=100)
J.documento("PATENTE", ["Captopril", "titular: farmacêutica", "norte-americana", ""], P("l13", "Ficou") - 0.04, ini("l14"), 540, 500, w=680, rot=-2)
J.carimbo("EUA", P("l13", "americana"), ini("l14"), 600, 880, rot=-12)

# ======================================================== K · fechamento (88,7 – fim)
K = cena("final", ini("l14"), FIM)
K.cinetico([("gringo", P("l14", "gringo"), True, False)], P("l14", "gringo") - 0.02, P("l14", "dizer") - 0.02, y=1060, tam=120)
K.linha(D.relogio_pulso(), P("l14", "olhar") - 0.04, ini("l15"), 540, 680, 560, 560, dur=0.8, larg=7)
K.etiqueta("“o Brasil nunca inventou nada”", P("l14", "nunca") - 0.04, ini("l15"), 150, 1040, rot=-2, tam=31)
pw = K.linha(D.pulso(), ini("l15"), FIM, 540, 700, 960, 640, dur=1.0, larg=7, deriva=0.06)
K.etiqueta("Santos, 1904", P("l15", "invenção") - 0.04, FIM, 600, 400, rot=3, tam=48)
K.cinetico([("uma invenção", P("l15", "uma"), False, False), ("brasileira", P("l15", "brasileira"), True, True),
            ("no pulso.", P("l15", "no"), False, True)], P("l15", "uma") - 0.02, FIM, y=1010, tam=76)
som(P("l15", "pulso"), "ding", 0.7)

# ---------------------------------------------------------------- legendas amarelas
# quando há texto cinético na tela, a legenda some (o texto cinético substitui a legenda)
janelas_cin = [(0, 0)]
for c in cenas:
    for h in c.html:
        if 'id="' + c.id + '-cin' in h:
            st = float(h.split('data-start="')[1].split('"')[0]) + c.t0
            du = float(h.split('data-duration="')[1].split('"')[0])
            janelas_cin.append((st, st + du))
def em_cin(t): return any(a - 0.05 <= t < b for a, b in janelas_cin)

blocos = []
for Lh in T:
    ps = Lh["palavras"]; atual = []
    for k, p in enumerate(ps):
        atual.append(p)
        fim_frase = p["w"][-1] in ".,:;?!" or p["w"].endswith("...")
        if fim_frase or len(atual) >= 3 or sum(len(x["w"]) + 1 for x in atual) > 20:
            blocos.append(atual); atual = []
    if atual: blocos.append(atual)
leg_html = []
for k, b in enumerate(blocos):
    a = b[0]["t"] - 0.03
    prox = blocos[k + 1][0]["t"] - 0.03 if k + 1 < len(blocos) else FIM
    fimfala = next(x["fim"] for x in T if any(p is b[0] for p in x["palavras"]))
    e = min(prox, max(fimfala + 0.25, b[-1]["t"] + 0.5))
    for ja, jb in janelas_cin:          # a legenda não se sobrepõe ao texto cinético
        if a < ja < e: e = ja - 0.02
        if ja - 0.05 <= a < jb: a = e
    if e - a < 0.2: continue
    txt = " ".join(p["w"] for p in b).rstrip(",;:")
    leg_html.append(f'<div id="leg{k}" class="clip leg" data-start="{round(a,3)}" data-duration="{round(e-a,3)}" data-track-index="{k%2+1}"><span>{html.escape(txt)}</span></div>')
legendas = f'''<template>
<style>
#legendas {{ position:absolute; inset:0; }}
#legendas .leg {{ position:absolute; left:0; right:0; top:1150px; height:84px; display:flex; justify-content:center; align-items:center; }}
#legendas .leg span {{ background:rgba(22,17,12,.88); color:#F8DC00; font:700 50px/1 "Inter"; padding:15px 30px 17px; border-radius:40px; white-space:nowrap; letter-spacing:-.01em; }}
</style>
<div id="legendas" data-composition-id="legendas" data-width="{W}" data-height="{H}">
{chr(10).join(leg_html)}
</div>
<script>
window.__timelines["legendas"] = gsap.timeline({{ paused: true }});
</script>
</template>
'''

# ---------------------------------------------------------------- raiz
os.makedirs("compositions", exist_ok=True)
for c in cenas:
    open(f"compositions/{c.id}.html", "w").write(c.arquivo())
open("compositions/legendas.html", "w").write(legendas)
hosts = "\n".join(
    f'<div id="{c.id}" data-composition-id="{c.id}" data-composition-src="compositions/{c.id}.html" data-start="{c.t0}" '
    f'data-duration="{round(c.t1-c.t0,3)}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>'
    for c in cenas)
idx = f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<title>Invenções brasileiras que o mundo usa</title>
<script src="assets/gsap.min.js"></script>
<style>
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#191411; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
#fundo {{ position:absolute; inset:0; background: radial-gradient(ellipse 62% 42% at 50% 40%, #463B32 0%, #352C25 38%, #231C17 72%, #17120E 100%); }}
#luz {{ position:absolute; inset:0; background: radial-gradient(circle at 50% 30%, rgba(255,236,200,.10) 0%, rgba(255,236,200,0) 45%); }}
#vinheta {{ position:absolute; inset:0; background: radial-gradient(ellipse 80% 70% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.55) 100%); z-index:50; pointer-events:none; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{FIM}" data-width="{W}" data-height="{H}">
<div id="fundo"></div><div id="luz"></div>
{hosts}
<div id="legendas" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0" data-duration="{FIM}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:40"></div>
<div id="vinheta"></div>
<audio id="narracao" src="assets/voice/narracao.mp3" data-start="0" data-duration="{FIM}" data-track-index="3" data-volume="1"></audio>
<audio id="musica" src="assets/audio/musica.mp3" data-start="0" data-duration="{FIM}" data-track-index="4" data-timeline-role="music" data-volume="0.16"></audio>
<audio id="efeitos" src="assets/audio/efeitos.mp3" data-start="0" data-duration="{FIM}" data-track-index="5" data-volume="0.6"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
'''
open("index.html", "w").write(idx)
json.dump(sorted(eventos_som, key=lambda e: e["t"]), open("roteiro/eventos_som.json", "w"), indent=0)
print("cenas:", len(cenas), "legendas:", len(leg_html), "sons:", len(eventos_som))
