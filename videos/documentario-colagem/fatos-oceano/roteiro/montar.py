# Gera index.html e compositions/*.html a partir de roteiro/tempos.json e da lista de planos abaixo.
# Estilo: skill estilo-documentario-colagem (fundo de museu escuro, cartões de foto com borda branca,
# etiquetas de máquina de escrever, desenhos de linha branca, texto cinético, legenda amarela).
# Rode na pasta do projeto: python3 roteiro/montar.py
import json, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import desenhos as D

T = json.load(open("roteiro/tempos.json"))
FIM = 95.1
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
    def linha(s, svg, a, b, x, y, w, h, dur=0.8, z=6, cor="#F3EBDD", larg=6, deriva=0.03, entrada_fade=True, desenhar=True, passo=0.04):
        i = s.novo("lin")
        s.clip(i, a, b, svg, f"left:{x-w/2}px;top:{y-h/2}px;width:{w}px;height:{h}px;--cor:{cor};--larg:{larg};", z)
        if entrada_fade:
            s.js.append(f'tl.fromTo("#{i}-in",{{opacity:0}},{{opacity:1,duration:0.05}},{s.L(a)});')
        if desenhar: s.desenha(i, a, dur, passo)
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
    def dado(s, peq, grande, a, b, de=None, t_conta=None, z=9, sufixo=""):
        # bloco de canto: ano pequeno + número grande; contador estilo hodômetro de 0,5 s
        i = s.novo("dado")
        s.clip(i, a, b, f'<div class="dado-p">{peq}</div><div class="dado-g" id="{i}-n">{grande if de is None else f"{de}{sufixo}"}</div>',
               "left:140px;top:330px;", z)
        s.entra(i, a, "fade")
        if de is not None:
            tc = s.L(t_conta if t_conta else a)
            s.js.append(f'(function(){{var o={{v:{de}}};var e=document.querySelector("#{i}-n");'
                        f'tl.fromTo(o,{{v:{de}}},{{v:{grande},duration:0.5,ease:"power2.out",onUpdate:function(){{var n=Math.round(o.v);e.textContent=(n>=10000||{grande}==4000?String(n).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"."):String(n))+"{sufixo}"}}}},{tc});'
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
    def camada(s, a, b, fundo, t, dur, de=0.0, para=1.0, z=4):
        i = s.novo("cam")
        s.clip(i, a, b, f'<div style="width:100%;height:100%;background:{fundo}"></div>', f"left:0;top:0;width:{W}px;height:{H}px;", z)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:{de}}},{{opacity:{para},duration:{dur},ease:"power1.inOut"}},{s.L(t)});')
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

# ======================================================== A · gancho (0 – 11,4)
A = cena("gancho", 0, ini("l03"))
m = A.foto(IMG + "mapa1818.jpg", 0, P("l02", "maior") - 0.04, 540, 500, 980, rot=-1, entrada="corte", cinza=IMG + "mapa1818_azul.jpg", deriva=0.07)
A.etiqueta("montanha", P("l01", "montanha") - 0.04, P("l01", "Agora") if False else ini("l02"), 160, 600, rot=-3, tam=38)
A.etiqueta("rio", P("l01", "rio") - 0.04, ini("l02"), 640, 690, rot=2, tam=38)
A.etiqueta("cidade", P("l01", "cidade") - 0.04, ini("l02"), 360, 890, rot=-2, tam=38)
A.js.append(f'tl.fromTo("#{m}-cz",{{opacity:0}},{{opacity:1,duration:0.3,ease:"none"}},{A.L(P("l02", "azul") - 0.1)});')
som(P("l02", "azul"), "whoosh", 0.4)
A.dado("DO PLANETA", "71", P("l02", "Ele"), P("l02", "maior") - 0.04, de=0, t_conta=P("l02", "71%"), sufixo="%")
A.linha(D.fundo_mar(), P("l02", "maior") - 0.04, ini("l03"), 540, 760, 900, 386, dur=1.0, larg=7)
A.etiqueta("fundo: nunca visto de perto", P("l02", "nunca") - 0.04, ini("l03"), 170, 1000, rot=-2, tam=34)

# ======================================================== B · título (11,4 – 15,4)
B = cena("titulo", ini("l03"), ini("l04"))
B.linha(D.regua_profundidade(), ini("l03"), ini("l04"), 540, 560, 200, 480, dur=0.9, larg=6, cor="#8F8273")
B.cinetico([("Fatos sobre o oceano", P("l03", "acontecem"), False, False), ("que ninguém", P("l03", "ninguém"), False, True),
            ("explica", P("l03", "explicar"), True, True)], P("l03", "acontecem") - 0.02, B.t1, y=880, tam=80)

# ======================================================== C · mapeamento (15,4 – 22,4)
C = cena("mapeamento", ini("l04"), ini("l05"))
C.foto(IMG + "mapa1875.jpg", ini("l04"), P("l04", "A") - 0.04, 540, 540, 960, rot=1, legenda="MAPA-MÚNDI, 1875")
C.linha(D.quartos(), P("l04", "um") - 0.04, P("l04", "A") - 0.04, 540, 830, 400, 400, dur=0.8, larg=7, cor="#F8DC00", z=8)
C.dado("FUNDO DO MAR MAPEADO", "1/4", P("l04", "quarto") - 0.04, P("l04", "A") - 0.04)
C.etiqueta("em alta resolução", P("l04", "alta") - 0.04, P("l04", "A") - 0.04, 300, 1080, rot=2, tam=40)
C.linha(D.marte(), P("l04", "superfície") - 0.04, ini("l05"), 540, 680, 520, 520, dur=0.8, larg=7, cor="#E0794A")
C.etiqueta("Marte", P("l04", "Marte") - 0.04, ini("l05"), 420, 390, rot=-3, tam=56)
C.etiqueta("mapa mais detalhado", P("l04", "mapa") - 0.04, ini("l05"), 260, 1000, rot=2, tam=40)

# ======================================================== D · mar de leite (22,4 – 36,4)
Dd = cena("marleite", ini("l05"), ini("l07"))
Dd.foto(IMG + "luar.jpg", ini("l05"), P("l05", "noites") - 0.04, 540, 420, 960, rot=-2, legenda="MARINHEIROS, 1895")
Dd.etiqueta("marinheiros", P("l05", "marinheiros") - 0.04, P("l05", "noites") - 0.04, 330, 1000, rot=-2, tam=46)
lb = Dd.foto(IMG + "luar_bering.jpg", P("l05", "noites") - 0.04, P("l05", "Parecia") - 0.04, 540, 330, 620, rot=2, cinza=IMG + "luar_bering_brilho.jpg")
Dd.js.append(f'tl.fromTo("#{lb}-cz",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power1.out"}},{Dd.L(P("l05", "brilha") - 0.05)});')
som(P("l05", "brilha"), "ding", 0.5)
Dd.etiqueta("branco, até o horizonte", P("l05", "branco") - 0.04, P("l05", "Parecia") - 0.04, 170, 1060, rot=2, tam=36)
Dd.cinetico([("Parecia", P("l05", "Parecia"), False, False), ("lenda.", P("l05", "lenda"), True, False)],
            P("l05", "Parecia") - 0.02, ini("l06"), y=820, tam=100)
Dd.dado("SATÉLITE", "2019", ini("l06"), P("l06", "mais") - 0.04, de=1990, t_conta=P("l06", "2019"))
sat = Dd.linha(D.satelite(), P("l06", "satélite") - 0.04, P("l06", "mais") - 0.04, 300, 560, 400, 200, dur=0.5, larg=7, z=8)
Dd.mover(sat, P("l06", "satélite"), 3.0, x=460, y=-60)
Dd.linha(D.globo(), P("l06", "satélite") - 0.04, P("l06", "mais") - 0.04, 540, 820, 460, 460, dur=0.8, larg=5, cor="#8F8273", z=5)
Dd.etiqueta("mar de leite", P("l06", "mares") - 0.04, P("l06", "Java") - 0.04, 330, 1050, rot=-2, tam=52)
Dd.etiqueta("perto de Java, Indonésia", P("l06", "Java") - 0.04, P("l06", "mais") - 0.04, 230, 1050, rot=2, tam=40)
Dd.dado("KM² BRILHANDO", "100", P("l06", "mais") - 0.04, ini("l07"), de=0, t_conta=P("l06", "100"), sufixo=" MIL")
Dd.camada(P("l06", "mais") - 0.04, ini("l07"), "radial-gradient(circle at 50% 55%, rgba(240,248,255,.85) 0%, rgba(200,225,240,.35) 35%, rgba(0,0,0,0) 65%)", P("l06", "quilômetros"), 0.8)

# ======================================================== E · bactérias (36,4 – 42,6)
E = cena("bacterias", ini("l07"), ini("l08"))
E.camada(ini("l07"), P("l07", "Mas") - 0.04, "radial-gradient(circle at 50% 42%, rgba(200,240,255,.45) 0%, rgba(0,0,0,0) 45%)", ini("l07"), 0.4)
E.linha(D.bacterias(), P("l07", "bactérias") - 0.04, ini("l08"), 540, 790, 580, 580, dur=0.8, larg=6, cor="#CFEFFF")
E.etiqueta("bactérias luminosas?", P("l07", "bactérias") + 0.1, P("l07", "Mas") - 0.04, 230, 380, rot=-2, tam=44)
E.dado("BACTÉRIAS", "TRILHÕES", P("l07", "trilhões") - 0.04, P("l07", "ninguém") - 0.04)
E.etiqueta("acendem juntas. por quê?", P("l07", "acendem") - 0.04, P("l07", "ninguém") - 0.04, 200, 1085, rot=2, tam=38)
E.cinetico([("ninguém", P("l07", "ninguém"), False, False), ("sabe.", P("l07", "sabe"), True, False)],
           P("l07", "ninguém") - 0.02, ini("l08"), y=1040, tam=100)

# ======================================================== F · Upsweep (42,6 – 54,2)
F = cena("upsweep", ini("l08"), ini("l10"))
F.dado("OCEANO PACÍFICO", "1991", ini("l08"), P("l08", "Subia") - 0.04, de=1960, t_conta=P("l08", "1991"))
F.foto(IMG + "mapa1875.jpg", ini("l08"), P("l08", "hidrofones") - 0.04, 540, 540, 960, rot=-2)
F.linha(D.circulo(), P("l08", "1991") + 0.3, P("l08", "hidrofones") - 0.04, 330, 760, 300, 260, dur=0.5, larg=10, cor="#F8DC00", z=8)
F.linha(D.hidrofone(), P("l08", "hidrofones") - 0.04, P("l08", "Subia") - 0.04, 540, 760, 330, 550, dur=0.8, larg=7)
F.etiqueta("hidrofones dos EUA", P("l08", "hidrofones") + 0.1, P("l08", "Subia") - 0.04, 200, 1060, rot=-2, tam=40)
F.etiqueta("um som desconhecido", P("l08", "som") - 0.04, P("l08", "Subia") - 0.04, 520, 560, rot=3, tam=34)
som(P("l08", "som"), "boing", 0.3)
F.linha(D.varredura(), P("l08", "Subia") - 0.04, ini("l10"), 540, 700, 900, 522, dur=1.8, larg=8, cor="#F8DC00", passo=0.5)
F.etiqueta("sobe de tom", P("l08", "Subia") + 0.2, P("l08", "estações") - 0.04, 150, 420, rot=-2, tam=40)
F.etiqueta("mais forte na primavera e no outono", P("l08", "estações") - 0.04, P("l09", "Batizaram") - 0.04, 130, 1020, rot=2, tam=30)
F.etiqueta("UPSWEEP", P("l09", "Upsweep") - 0.04, ini("l10"), 360, 400, rot=-3, tam=70)
F.carimbo("ORIGEM: ?", P("l09", "confirmada"), ini("l10"), 300, 1000, rot=-8)

# ======================================================== G · Bloop (54,2 – 62,4)
G = cena("bloop", ini("l10"), ini("l12"))
G.foto(IMG + "serpente1617.jpg", P("l10", "Bloop") - 0.04, P("l10", "certo") - 0.04, 540, 520, 860, rot=-2, legenda="GRAVURA DE 1555 (EDIÇÃO DE 1617)")
G.dado("O SOM", "1997", P("l10", "Bloop") - 0.04, P("l10", "Parecia") - 0.04, de=1990, t_conta=P("l10", "1997"))
G.etiqueta("BLOOP", P("l10", "Bloop") + 0.05, P("l10", "certo") - 0.04, 640, 480, rot=4, tam=60)
G.etiqueta("monstro marinho?", P("l10", "monstro") - 0.04, P("l10", "certo") - 0.04, 280, 940, rot=-2, tam=46)
G.cinetico([("certo?", P("l10", "certo"), True, False)], P("l10", "certo") - 0.02, ini("l11"), y=820, tam=130)
G.cinetico([("Não", ini("l11"), False, False), ("exatamente.", P("l11", "exatamente"), True, True)], ini("l11") - 0.02, P("l11", "Era") - 0.02, y=780, tam=100)
G.foto(IMG + "iceberg.jpg", P("l11", "Era") - 0.04, ini("l12"), 540, 400, 960, rot=1, legenda="ANTÁRTIDA, 1910")
G.linha(D.rachadura(), P("l11", "rachando") - 0.06, ini("l12"), 600, 640, 320, 420, dur=0.35, larg=10, cor="#F8DC00", z=8)
som(P("l11", "rachando"), "thud", 0.9)
G.etiqueta("gelo rachando", P("l11", "rachando") + 0.05, ini("l12"), 300, 1050, rot=-2, tam=48)

# ======================================================== H · onda gigante (62,4 – 72,2)
Hh = cena("onda", ini("l12"), ini("l13"))
Hh.foto(IMG + "onda.jpg", ini("l12"), P("l12", "Até") - 0.04, 540, 420, 960, rot=-2, legenda="HOKUSAI, c. 1830")
Hh.etiqueta("papo de marinheiro", P("l12", "papo") - 0.04, P("l12", "Até") - 0.04, 250, 1030, rot=2, tam=44)
Hh.dado("MAR DO NORTE", "1995", P("l12", "Até") - 0.04, P("l12", "onda") - 0.04, de=1970, t_conta=P("l12", "1995"))
Hh.linha(D.plataforma(), P("l12", "plataforma") - 0.04, P("l12", "onda") - 0.04, 540, 760, 400, 500, dur=0.8, larg=7)
Hh.etiqueta("plataforma Draupner", P("l12", "plataforma") + 0.2, P("l12", "onda") - 0.04, 250, 1060, rot=-2, tam=40)
Hh.linha(D.ondas_comparacao(), P("l12", "onda") - 0.04, ini("l13"), 540, 760, 900, 514, dur=1.0, larg=8)
Hh.dado("ALTURA DA ONDA", "25", P("l12", "25") - 0.1, ini("l13"), de=0, t_conta=P("l12", "25"), sufixo=" M")
Hh.etiqueta("ondas em volta: 12 m", P("l12", "ondas", 2) - 0.04, ini("l13"), 240, 1060, rot=2, tam=40)

# ======================================================== I · oxigênio escuro (72,2 – 86,3)
I = cena("oxigenio", ini("l13"), ini("l15"))
I.foto(IMG + "beebe.jpg", ini("l13"), P("l13", "cientistas") - 0.04, 540, 520, 720, rot=2, legenda="BATISFERA, 1932")
I.dado("A MAIS RECENTE", "2024", P("l13", "em") - 0.04, P("l13", "cientistas") - 0.04, de=2000, t_conta=P("l13", "2024"))
I.linha(D.regua_profundidade(), P("l13", "cientistas") - 0.04, P("l13", "A") if False else ini("l14"), 300, 860, 230, 540, dur=1.0, larg=6)
I.etiqueta("O₂", P("l13", "oxigênio") - 0.04, ini("l14"), 560, 700, rot=-3, tam=90)
I.dado("DE PROFUNDIDADE", "4000", P("l13", "4") - 0.1, ini("l14"), de=0, t_conta=P("l13", "4"), sufixo=" M")
I.camada(P("l13", "onde") - 0.04, ini("l15"), "rgba(4,6,10,1)", P("l13", "onde"), 0.55, para=0.55)
I.etiqueta("sem luz, sem fotossíntese", P("l13", "não") - 0.04, ini("l14"), 230, 1060, rot=2, tam=38)
I.cinetico([("A", ini("l14"), False, False), ("hipótese?", P("l14", "hipótese"), True, False)], ini("l14") - 0.02, P("l14", "Pedras") - 0.02, y=820, tam=100)
I.linha(D.nodulos(), P("l14", "Pedras") - 0.04, ini("l15"), 540, 720, 900, 522, dur=0.9, larg=8)
I.etiqueta("nódulos metálicos", P("l14", "metálicas") - 0.04, P("l14", "pilhas") - 0.04, 260, 420, rot=-2, tam=44)
I.linha(D.pilha(), P("l14", "pilhas") - 0.06, ini("l15"), 540, 470, 360, 198, dur=0.4, larg=8, cor="#F8DC00", z=9)
I.carimbo("EM DEBATE", P("l14", "aberta"), ini("l15"), 290, 1000, rot=-8)

# ======================================================== J · fechamento (86,3 – fim)
J = cena("final", ini("l15"), FIM)
mf = J.foto(IMG + "mapa1818.jpg", P("l15", "olhar") - 0.04, FIM, 540, 360, 980, rot=-1, cinza=IMG + "mapa1818_escuro.jpg", deriva=0.06)
J.etiqueta("“já foi tudo descoberto”", P("l15", "descoberto") - 0.04, ini("l16"), 150, 1000, rot=-2, tam=36)
J.js.append(f'tl.fromTo("#{mf}-cz",{{opacity:0}},{{opacity:1,duration:1.2,ease:"power1.inOut"}},{J.L(P("l16", "maior"))});')
J.cinetico([("a maior parte", P("l16", "maior"), False, False), ("ainda está no", P("l16", "ainda"), False, True),
            ("escuro.", P("l16", "escuro"), True, True)], P("l16", "maior") - 0.02, FIM, y=980, tam=76)
som(P("l16", "escuro"), "ding", 0.5)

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
<title>Fatos sobre o oceano que ninguém explica</title>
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
