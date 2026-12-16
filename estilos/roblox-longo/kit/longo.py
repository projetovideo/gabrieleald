# Kit do formato LONGO (16:9, 1920×1080), por cima do kit dos Shorts (estilos/roblox-e-se/kit).
# Uso num roteiro/montar.py:
#   import sys; sys.path.insert(0, "<raiz>/estilos/roblox-longo/kit")
#   from longo import VideoLongo, S16
#   v = VideoLongo("Título", fim, tempos)
#   c = v.cena("c01", 0, 2.1, S16.cozinha()); c.boneco("rewind", 0, 2.1, x=960, y=1000, h=800)
# Rode com PYTHONUTF8=1 no Windows (os arquivos levam ◄◄ e acentos).
# Medidas e tempos: skill estilo-roblox-longo (seções 4 e 5).
import html, os, sys, statistics
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "roblox-e-se", "kit"))
sys.path.insert(0, AQUI)
import kit as K
import cenarios16 as S16

K.W, K.H = 1920, 1080
W, H = K.W, K.H
CONT = K.CONT

CSS_LONGO = """
.dia { position:absolute; left:0; top:0; width:100%; height:100%; transform:scale(1.55); transform-origin:50% 0; }
.dia-pilula { position:absolute; left:50%; top:0; transform:translateX(-50%); display:flex; align-items:center; gap:22px;
  background:linear-gradient(#24306A,#151C46); border:6px solid #F3C44B; border-radius:60px; padding:14px 58px 14px 18px;
  box-shadow:0 8px 0 rgba(0,0,0,.35); white-space:nowrap; }
.dia-ico { width:96px; height:96px; border-radius:50%; background:#FF8FB8; border:6px solid #F3C44B; display:flex; align-items:center;
  justify-content:center; font:400 52px/1 "Luckiest Guy"; color:#2B2340; }
.dia-t { font:400 92px/1 "Luckiest Guy"; color:#fff; letter-spacing:.03em; -webkit-text-stroke:4px #2B2340; paint-order:stroke fill; }
.dia-faixa { position:absolute; left:50%; top:122px; width:820px; margin-left:-410px; height:62px; background:linear-gradient(#FFA43A,#F07A12);
  border:5px solid #2B2340; border-radius:10px; display:flex; align-items:center; justify-content:center;
  font:700 38px/1 "Fredoka"; color:#fff; letter-spacing:.08em; -webkit-text-stroke:2px #2B2340; paint-order:stroke fill; }
.dia-flash { position:absolute; left:50%; top:60px; width:900px; height:200px; margin-left:-450px; border-radius:50%;
  background:radial-gradient(rgba(255,230,120,.9), rgba(255,230,120,0) 70%); }
.reb-tinta { position:absolute; inset:0; background:rgba(25,194,194,.30); mix-blend-mode:screen; }
.reb-linhas { position:absolute; inset:0; background:repeating-linear-gradient(0deg, rgba(0,0,0,.16) 0 3px, rgba(255,255,255,.05) 3px 7px); }
.reb-ico { position:absolute; left:50%; top:50%; transform:translate(-50%,-50%); font:400 220px/1 "Luckiest Guy"; color:#19E0E0;
  -webkit-text-stroke:10px #2B2340; paint-order:stroke fill; text-shadow:0 0 40px rgba(25,224,224,.9); }
.reb-anel { position:absolute; left:50%; top:50%; width:600px; height:600px; margin:-300px 0 0 -300px; border-radius:50%;
  border:18px solid #19E0E0; box-shadow:0 0 50px rgba(25,224,224,.9), inset 0 0 40px rgba(25,224,224,.7); }
.spot { position:absolute; inset:0; }
"""

class CenaLonga(K.Cena):
    def cartao_dia(s, texto, sub, t, icone="1", dur=2.6, y=60):
        """Cartão DAY N medido na referência: pílula azul-marinho de borda dourada escala 0,8→1,05→1 (~4 quadros),
        ícone redondo 1 quadro depois, faixa laranja estica do centro (~2 quadros) com flash; assenta em ~0,3 s."""
        i = s.novo("dia")
        s.clip(i, t, t + dur, f'<div class="dia"><div class="dia-flash" id="{i}-fl"></div>'
               f'<div class="dia-pilula" id="{i}-p"><div class="dia-ico" id="{i}-ic">{html.escape(icone)}</div>'
               f'<span class="dia-t">{html.escape(texto)}</span></div>'
               f'<div class="dia-faixa" id="{i}-f">{html.escape(sub)}</div></div>',
               f"left:0;top:{y}px;width:{W}px;height:220px;", 50)
        L = s.L(t)
        s.js.append(f'tl.fromTo("#{i}-p",{{scale:0.8,opacity:0}},{{keyframes:[{{scale:1.05,opacity:1,duration:0.1,ease:"power2.out"}},{{scale:1,duration:0.08}}]}},{L});')
        s.js.append(f'tl.fromTo("#{i}-ic",{{scale:0}},{{scale:1,duration:0.12,ease:"back.out(3)"}},{L+0.04});')
        s.js.append(f'tl.fromTo("#{i}-f",{{scaleX:0}},{{scaleX:1,duration:0.08,ease:"power2.out"}},{L+0.1});')
        s.js.append(f'tl.fromTo("#{i}-fl",{{opacity:0.9,scale:0.4}},{{opacity:0,scale:1.4,duration:0.35,ease:"power2.out"}},{L+0.1});')
        s.js.append(f'tl.to("#{i}-in",{{opacity:0,duration:0.15}},{s.L(t+dur-0.15)});')
        s.batidas.append(t); s.som(t, "ding", 0.6); s.som(t, "whoosh", 0.4)
        return i

    def rebobina(s, t, dur=0.45, x=None, y=None):
        """Motivo visual da premissa: tinta azul-turquesa com linhas de VHS, ◄◄ no centro e anel que pulsa (~0,3 s)."""
        i = s.novo("reb"); s.batidas.append(t)
        pos = f"left:{(x or W/2) - W/2}px;top:{(y or H/2) - H/2}px;" if x or y else "left:0;top:0;"
        s.clip(i, t, min(s.t1, t + dur), f'<div style="position:absolute;inset:0"><div class="reb-tinta"></div><div class="reb-linhas"></div>'
               f'<div class="reb-anel" id="{i}-a"></div><div class="reb-ico" id="{i}-ic">◄◄</div></div>',
               f"{pos}width:{W}px;height:{H}px;", 58)
        s.js.append(f'tl.fromTo("#{i}-a",{{scale:0.3,opacity:1}},{{scale:1.6,opacity:0,duration:0.3,ease:"power2.out"}},{s.L(t)});')
        s.js.append(f'tl.fromTo("#{i}-ic",{{scale:0.6,x:60}},{{scale:1,x:-30,duration:0.3,ease:"power2.out"}},{s.L(t)});')
        s.js.append(f'tl.to("#{i}-in",{{opacity:0,duration:0.1}},{s.L(min(s.t1, t+dur)-0.1)});')
        s.som(t, "rebobina", 0.7)
        return i

    def spotlight(s, t, b=None, x=960, y=420):
        """'NO.' / perigo: vinheta escura radial fecha em ~0,25 s e segura."""
        i = s.novo("spt"); b = b or s.t1; s.batidas.append(t)
        s.clip(i, t, b, f'<div class="spot" style="background:radial-gradient(circle at {x}px {y}px, rgba(0,0,0,0) 0 260px, rgba(10,8,30,.82) 520px)"></div>',
               f"left:0;top:0;width:{W}px;height:{H}px;", 45)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:0}},{{opacity:1,duration:0.25,ease:"power2.out"}},{s.L(t)});')
        return i

    def reacao(s, t, esc=1.08):
        """Push-in de reação: ~8% em 0,2 s, ease-out, e fica."""
        s.batidas.append(t)
        s.js.append(f'tl.to("#{s.id}-pulo",{{scale:{esc},duration:0.2,ease:"power2.out"}},{s.L(t)});')


    # ---------------- gestos automáticos (personagens sempre "atuando", como na referência)
    # Cada boneco/close ganha um ciclo de braços conforme a expressão. Se o roteiro chamar braco/acenar/comemora
    # no mesmo personagem, o ciclo automático para 0,05 s antes (os dois não brigam pelo mesmo braço).
    GESTO_DE = {"normal": "fala", "serio": "fala", "confiante": "fala", "feliz": "alegre", "gargalhada": "alegre",
                "estrela": "festa", "moeda": "festa", "espanto": "susto", "grito": "susto", "susto": "susto",
                "raiva": "raiva", "triste": "triste", "chorando": "triste", "dormindo": "balanca", "tonto": "balanca"}

    def boneco(s, quem, a, b, x, y, h=900, expr="normal", chapeu=None, segura=None, espelhar=False,
               entrada="corte", balanco=True, z=10, uid=None, gesto="auto"):
        i = super().boneco(quem, a, b, x, y, h, expr, chapeu, segura, espelhar, entrada, balanco, z, uid)
        s._gesto(i, a, b, expr, gesto, ("40 152", "200 152"), oi=(entrada != "corte" and expr in ("normal", "feliz")))
        return i

    def rosto(s, quem, a, b, x=540, y=1000, h=1300, expr="normal", chapeu=None, entrada="corte", z=10, segura=None, gesto="auto"):
        i = super().rosto(quem, a, b, x, y, h, expr, chapeu, entrada, z, segura)
        if not segura and h < 2000: s._gesto(i, a, b, expr, gesto, ("32 150", "208 150"))
        return i

    def _gesto(s, el, a, b, expr, gesto, origens, oi=False):
        if gesto is None: return
        if not hasattr(s, "_gestos"): s._gestos, s._manuais = [], {}
        s._gestos.append((el, max(a, s.t0), min(b, s.t1), s.GESTO_DE.get(expr, "fala") if gesto == "auto" else gesto, origens, oi))

    def braco(s, el, t, *a, **k): s._marca(el, t); return super().braco(el, t, *a, **k)
    def acenar(s, el, t, *a, **k): s._marca(el, t); return super().acenar(el, t, *a, **k)
    def comemora(s, el, t): s._marca(el, t); return super().comemora(el, t)
    def oi(s, el, t, dur=1.0): return s.acenar(el, t, dur)
    def _marca(s, el, t):
        if not hasattr(s, "_gestos"): s._gestos, s._manuais = [], {}
        s._manuais.setdefault(el, []).append(t)

    def emitir_gestos(s):
        for el, a, b, g, (oe, od), oi in getattr(s, "_gestos", []):
            fim = min([b] + [t - 0.05 for t in s._manuais.get(el, []) if t > a])
            if fim - a < 0.25: continue
            E, D = f"#{el}-svg .braco-e", f"#{el}-svg .braco-d"
            L = s.L
            def ciclo(sel, o, de, ate, dur, t0, ease="sine.inOut"):
                k = int((fim - t0) / dur) - 1
                if k >= 0 and t0 < fim:
                    s.js.append(f'tl.fromTo("{sel}",{{rotation:{de}}},{{rotation:{ate},svgOrigin:"{o}",duration:{dur},ease:"{ease}",yoyo:true,repeat:{k},immediateRender:false}},{L(t0)});')
            def pose(sel, o, ang, t0, dur=0.14):
                s.js.append(f'tl.fromTo("{sel}",{{rotation:0}},{{rotation:{ang},svgOrigin:"{o}",duration:{dur},ease:"back.out(2.2)",immediateRender:false}},{L(t0)});')
            t = a
            if oi and fim - a > 1.4:   # chegou na cena: dá oi antes de atuar
                pose(D, od, -150, a); ciclo(D, od, -150, -175, 0.16, a + 0.14)
                s.js.append(f'tl.to("{D}",{{rotation:0,svgOrigin:"{od}",duration:0.18}},{L(a + 1.0)});'); t = a + 1.2
            if g == "fala":
                ciclo(E, oe, 0, 26, 0.42, t + 0.05); ciclo(D, od, 0, -48, 0.55, t + 0.25)
            elif g == "alegre":
                pose(D, od, -125, t); ciclo(D, od, -125, -100, 0.3, t + 0.14); ciclo(E, oe, 0, 35, 0.38, t + 0.1)
            elif g == "festa":
                pose(E, oe, 150, t); pose(D, od, -150, t); ciclo(E, oe, 150, 122, 0.24, t + 0.14); ciclo(D, od, -150, -122, 0.24, t + 0.14)
            elif g == "susto":
                pose(E, oe, 165, t, 0.1); pose(D, od, -165, t, 0.1)
                ciclo(E, oe, 165, 157, 0.07, t + 0.1, "none"); ciclo(D, od, -165, -157, 0.07, t + 0.1, "none")
            elif g == "raiva":
                pose(E, oe, 40, t); pose(D, od, -40, t); ciclo(E, oe, 40, 72, 0.15, t + 0.14); ciclo(D, od, -40, -72, 0.15, t + 0.21)
            elif g == "triste":
                pose(E, oe, 6, t, 0.4); pose(D, od, -6, t, 0.4)
                k = int((fim - t) / 0.9) - 1
                if k >= 0: s.js.append(f'tl.fromTo("#{el}-svg .cabeca",{{rotation:0}},{{rotation:-6,svgOrigin:"120 140",duration:0.9,ease:"sine.inOut",yoyo:true,repeat:{k},immediateRender:false}},{L(t)});')
            elif g == "balanca":
                ciclo(E, oe, 0, 12, 0.8, t); ciclo(D, od, 0, -12, 0.8, t)

    def close_extremo(s, quem, a, b, expr="serio", x=1020, y=620):
        """Close extremo parado (a cabeça passa do quadro; um olho e meio rosto enchem a tela)."""
        return s.rosto(quem, a, b, x=x, y=y, h=2300, expr=expr)

class VideoLongo(K.Video):
    def cena(s, id, t0, t1, fundo, zoom=0.03, deslize=0, som_corte=None):
        """Plano: deriva lenta de câmera (3% no plano todo). Sem som de corte por padrão (o longo usa efeitos esparsos)."""
        c = CenaLonga(s, id, t0, t1, fundo, zoom, deslize); s.cenas.append(c)
        if som_corte and t0 > 0.05: s.som(t0, som_corte, 0.3)
        return c

    def legendas_auto(s, cores=None, max_palavras=3, max_chars=16, y=770, **kw):
        return super().legendas_auto(cores=cores, max_palavras=max_palavras, max_chars=max_chars, y=y, **kw)

    def _legendas_html(s):
        t = super()._legendas_html()
        return (t.replace("left:40px; width:1000px;", f"left:160px; width:{W-320}px;")
                 .replace("font-size:104px", "font-size:84px").replace("-webkit-text-stroke:16px", "-webkit-text-stroke:13px")
                 .replace("text-shadow:0 8px 0", "text-shadow:0 6px 0"))

    def relatorio(s, close=0.30):
        fim = s.fim
        cortes = sorted(c.t0 for c in s.cenas)
        durs = [b - a for a, b in zip(cortes, cortes[1:] + [fim])]
        palavras = [w["t"] for f in s.tempos for w in f["palavras"]]
        na_palavra = sum(1 for t in cortes[1:] if palavras and min(abs(t - p) for p in palavras) <= 0.15)
        r = {"planos": len(cortes), "cortes_min": round(len(cortes) / fim * 60, 1),
             "plano_mediano_s": round(statistics.median(durs), 2) if durs else 0,
             "corte_na_palavra_pct": round(100 * na_palavra / max(1, len(cortes) - 1))}
        avisos = []
        if not 24 <= r["cortes_min"] <= 40: avisos.append(f"cortes/min {r['cortes_min']} (referência ~30)")
        if r["corte_na_palavra_pct"] < 55: avisos.append(f"só {r['corte_na_palavra_pct']}% dos cortes na palavra (alvo ≥ 55%)")
        r["avisos"] = avisos
        return r

    def gravar(s, pasta="."):
        for c in s.cenas:
            if hasattr(c, "emitir_gestos"): c.emitir_gestos()
        super().gravar(pasta)
        p = f"{pasta}/index.html"; t = open(p, encoding="utf-8").read()
        open(p, "w", encoding="utf-8").write(t.replace("</style>", CSS_LONGO + "\n</style>", 1))

CSS_LONGO += """
.rw-palco { position:absolute; inset:0; filter:saturate(.45) contrast(1.15) brightness(.95); transform:skewX(-2deg) scale(1.03); }
.rw-linhas { position:absolute; inset:0; background:repeating-linear-gradient(0deg, rgba(0,0,0,.18) 0 3px, rgba(255,255,255,.04) 3px 7px); }
.rw-rot { position:absolute; left:60px; top:50px; font:400 64px/1 "Luckiest Guy"; color:#fff; text-shadow:4px 0 0 rgba(255,0,80,.7), -4px 0 0 rgba(0,200,255,.7); }
"""

def _rewind_cena(s, id, t0, dur, cenas):
    """REWIND no meio do vídeo (o do kit só serve para o fim): as cenas dadas voltam ao contrário, ~1 quadro por plano."""
    c = s.cena(id, t0, t0 + dur, S16.tela("#000"), zoom=0)
    cenas = [x for x in cenas if x is not c][::-1]; passo = dur / max(1, len(cenas))
    for k, x in enumerate(cenas):
        c.clip(c.novo("rw"), t0 + k * passo, t0 + (k + 1) * passo, f'<div class="rw-palco"><div class="fundo">{x.fundo}</div>{"".join(x.poster)}</div>',
               f"left:0;top:0;width:{W}px;height:{H}px;", 5)
    c.clip(c.novo("rwo"), t0, t0 + dur, '<div class="rw-linhas"></div><div class="rw-rot">◄◄ REWIND</div>', f"left:0;top:0;width:{W}px;height:{H}px;", 60)
    s.som(t0, "rebobina", 1.0)
    return c
VideoLongo.rewind_cena = _rewind_cena
