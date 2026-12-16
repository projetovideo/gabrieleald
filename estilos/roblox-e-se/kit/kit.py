# Kit do estilo "What If… Roblox" para HyperFrames. Gera index.html, compositions/*.html e roteiro/eventos_som.json.
# Uso (num roteiro/montar.py do vídeo):
#   import sys; sys.path.insert(0, "../../../estilos/roblox-e-se/kit")
#   from kit import Video
#   v = Video("Título", fim=55.0, tempos=json.load(open("roteiro/tempos.json")))
#   c = v.cena("abre", 0, 2.1, S.sala()); c.boneco("voce", 0, 2.1, x=540, y=1500, h=900) ...
#   v.legendas_auto(cores={"GRANDMA": "amarelo"}); v.rewind(); v.gravar()
# Tempos sempre globais (segundos do vídeo). Regras de medida e tempo: skill estilo-roblox-e-se/referencias/visual.md.
import html, json, os, re, shutil
import personagens as P
import cenarios as S

W, H = 1080, 1920
KIT = os.path.dirname(os.path.abspath(__file__))
CORES = {"branco": "#FFFFFF", "verde": "#3BE03B", "amarelo": "#FFD21F", "ciano": "#36C8FF", "rosa": "#FF5DB1",
         "roxo": "#B48CFF", "laranja": "#FF9A1F", "vermelho": "#FF3B3B"}
CONT = "#2B2340"

CSS = f"""
@font-face {{ font-family:"Montserrat"; font-weight:900; src:url("assets/fonts/montserrat-latin-900-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Luckiest Guy"; src:url("assets/fonts/luckiest-guy-latin-400-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Bangers"; src:url("assets/fonts/bangers-latin-400-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Fredoka"; font-weight:600; src:url("assets/fonts/fredoka-latin-600-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Fredoka"; font-weight:700; src:url("assets/fonts/fredoka-latin-700-normal.woff2") format("woff2"); }}
"""

# ---------------- peças prontas (HTML) para c.objeto(...)
def celular(conteudo="", cor_tela="#7CC8FF", like=True, n_like=None):
    """Celular grande em pé, com um 'vídeo' na tela e o botão de like. Use em c.objeto(celular(), …, w=…, h=w*1.9)."""
    lk = (f'<div class="cel-like"><span>👍</span>' + (f'<b>{n_like}</b>' if n_like is not None else '') + '</div>') if like else ""
    return (f'<div class="cel"><div class="cel-tela" style="background:{cor_tela}">'
            f'<div class="cel-video"><span class="cel-play">▶</span></div>{conteudo}{lk}</div></div>')

def relogio(txt="0:10"):
    """Relógio despertador vermelho com o tempo do bordão 'Ten seconds. Then you go to bed.'"""
    return f'<div class="relogio"><span class="rel-sino e"></span><span class="rel-sino d"></span><div class="rel-vis">{html.escape(txt)}</div></div>'

def emoji(e, tam=200):
    return f'<div style="font-size:{tam}px;line-height:1;text-align:center">{e}</div>'

def gelo():
    """Camada de gelo para 'conta congelada' (use em c.objeto(gelo(), a, b, 540, 0, 1080, 1920, z=40))."""
    return '<div class="gelo"><span>❄️</span><span>❄️</span><span>❄️</span><span>❄️</span></div>'

def _num_js(fmt):
    # formata número com vírgulas (en) ou pontos (pt/es)
    sep = "," if fmt == "en" else "."
    return f'function(n){{return String(Math.round(n)).replace(/\\B(?=(\\d{{3}})+(?!\\d))/g,"{sep}")}}'

class Cena:
    def __init__(s, video, id, t0, t1, fundo, zoom=0.06, deslize=0):
        s.v, s.id, s.t0, s.t1 = video, id, t0, t1
        s.html, s.js, s.n = [], [], 0
        s.fundo = fundo; s.zoom = zoom; s.deslize = deslize
        s.poster = []          # peças estáticas para o REWIND
        s.rostos = []          # (a, b, altura da cabeça em px) para medir close e 1º quadro
        s.batidas = [t0]       # acontecimentos visuais planejados (corte, zoom, troca de expressão…)
        s.zooms = []
    def novo(s, pref): s.n += 1; return f"{s.id}-{pref}{s.n}"
    def L(s, t): return round(max(0.0, t - s.t0), 3)
    def som(s, t, nome, vol=1.0): s.v.som(t, nome, vol)
    def clip(s, el_id, a, b, inner, estilo, z=5, poster=False):
        a = max(a, s.t0); b = min(b, s.t1)
        s.html.append(f'<div id="{el_id}" class="clip peca" data-start="{s.L(a)}" data-duration="{round(b-a,3)}" '
                      f'data-track-index="{len(s.html)%8+1}" style="z-index:{z};{estilo}">'
                      f'<div id="{el_id}-in" class="in">{inner}</div></div>')
        if poster: s.poster.append(f'<div class="peca" style="z-index:{z};{estilo}"><div class="in">{inner}</div></div>')
        return el_id

    def textos(s, sel, eventos, inicial=""):
        """Troca o texto de `sel` nos tempos dados: eventos=[(t, "texto")]. Um tween linear amostrado a 30 qps,
        que funciona com seek (tl.call não dispara quando o renderizador busca um quadro)."""
        ev = sorted(eventos); t0, t1 = ev[0][0], ev[-1][0]; passo = 1 / 30
        n = max(1, int(round((t1 - t0) / passo)) + 1); arr = []
        for k in range(n + 1):
            t = t0 + k * passo; atual = inicial
            for te, tx in ev:
                if te <= t + 1e-6: atual = tx
            arr.append(atual)
        arr[-1] = ev[-1][1]
        s.js.append(f'(function(){{var o={{v:0}},e=document.querySelector({json.dumps(sel)}),A={json.dumps(arr, ensure_ascii=False)};'
                    f'tl.fromTo(o,{{v:0}},{{v:A.length-1,duration:{round(n*passo,3)},ease:"none",onUpdate:function(){{e.textContent=A[Math.min(A.length-1,Math.floor(o.v+1e-6))]}}}},{s.L(t0)});}})();')

    # ---------------- entradas e movimentos genéricos
    def pop(s, el, t, de=0.6, rot=0, dur=0.18):
        s.js.append(f'tl.fromTo("#{el}-in",{{opacity:0,scale:{de},rotation:{rot}}},{{opacity:1,scale:1,rotation:{rot},duration:{dur},ease:"back.out(2.4)"}},{s.L(t)});')
    def desliza(s, el, t, dx=-300, dur=0.22):
        s.js.append(f'tl.fromTo("#{el}-in",{{opacity:0,x:{dx}}},{{opacity:1,x:0,duration:{dur},ease:"power3.out"}},{s.L(t)});')
    def cai(s, el, t, dy=-900, dur=0.35):
        s.js.append(f'tl.fromTo("#{el}-in",{{y:{dy}}},{{y:0,duration:{dur},ease:"bounce.out"}},{s.L(t)});')
    def some(s, el, t, dur=0.12):
        s.js.append(f'tl.to("#{el}-in",{{opacity:0,scale:0.8,duration:{dur},ease:"power1.in"}},{s.L(t-dur)});')
    def mover(s, el, t, dur, ease="power2.inOut", **p):
        props = ",".join(f"{k}:{v}" for k, v in p.items())
        s.js.append(f'tl.to("#{el}-in",{{{props},duration:{dur},ease:"{ease}"}},{s.L(t)});')
    def tremer(s, t, dur=0.25, amp=14):
        s.batidas.append(t)
        k = max(2, int(dur / 0.04))
        s.js.append(f'tl.fromTo("#{s.id}-palco",{{x:0,y:0}},{{x:{amp},y:{-amp*0.6},duration:0.04,ease:"none",yoyo:true,repeat:{k}}},{s.L(t)});'
                    f'tl.set("#{s.id}-palco",{{x:0,y:0}},{s.L(t+0.04*(k+1))});')
    def pulo_zoom(s, t, esc=1.12):
        if any(abs(t - z) < 0.36 for z in s.zooms): return      # não sobrepõe dois zooms
        s.batidas.append(t); s.zooms.append(t)
        s.js.append(f'tl.fromTo("#{s.id}-pulo",{{scale:1}},{{scale:{esc},duration:0.1,ease:"power2.out"}},{s.L(t)});'
                    f'tl.to("#{s.id}-pulo",{{scale:1,duration:0.25,ease:"power2.out"}},{s.L(t+0.1)});')
    def flash(s, t, cor="#FFFFFF", op=0.6):
        s.batidas.append(t)
        i = s.novo("fl")
        s.clip(i, t, min(s.t1, t + 0.25), f'<div style="width:100%;height:100%;background:{cor}"></div>', f"left:0;top:0;width:{W}px;height:{H}px;", 60)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:{op}}},{{opacity:0,duration:0.22,ease:"power1.out"}},{s.L(t)});')

    # ---------------- personagens
    def boneco(s, quem, a, b, x, y, h=900, expr="normal", chapeu=None, segura=None, espelhar=False,
               entrada="corte", balanco=True, z=10, uid=None):
        """x, y: centro dos pés; h: altura total em px."""
        i = uid or s.novo("bon"); w = h * 280 / 380
        s.rostos.append((max(a, s.t0), min(b, s.t1), 0.33 * h))
        svg = P.boneco(quem, f"{i}-svg", expr, chapeu, segura)
        sx = -1 if espelhar else 1
        s.clip(i, a, b, f'<div style="width:100%;height:100%;transform:scaleX({sx})">{svg}</div>',
               f"left:{x - w/2}px;top:{y - h*0.94}px;width:{w}px;height:{h}px;", z, poster=True)
        if entrada == "pop": s.pop(i, a, 0.7); s.som(a, "pop", 0.5)
        elif entrada == "esquerda": s.desliza(i, a, -700); s.som(a, "whoosh", 0.5)
        elif entrada == "direita": s.desliza(i, a, 700); s.som(a, "whoosh", 0.5)
        elif entrada == "cai": s.cai(i, a); s.som(a + 0.25, "bonk", 0.5)
        if balanco:
            d = max(0.3, min(b, s.t1) - a); k = max(1, int(d / 0.45))
            s.js.append(f'tl.fromTo("#{i}-svg .corpo",{{y:0}},{{y:-7,duration:0.45,ease:"sine.inOut",yoyo:true,repeat:{k}}},{s.L(a)});')
        return i
    def rosto(s, quem, a, b, x=540, y=1000, h=1300, expr="normal", chapeu=None, entrada="corte", z=10, segura=None):
        i = s.novo("ros"); w = h * 220 / 260
        s.rostos.append((max(a, s.t0), min(b, s.t1), 0.62 * h))
        s.clip(i, a, b, P.rosto(quem, f"{i}-svg", expr, chapeu, segura), f"left:{x - w/2}px;top:{y - h/2}px;width:{w}px;height:{h}px;", z, poster=True)
        if entrada == "pop": s.pop(i, a, 0.8)
        d = max(0.3, min(b, s.t1) - a); k = max(1, int(d / 0.5))
        s.js.append(f'tl.fromTo("#{i}-svg .cabeca",{{y:0,rotation:0}},{{y:-6,rotation:1.5,svgOrigin:"120 140",duration:0.5,ease:"sine.inOut",yoyo:true,repeat:{k}}},{s.L(a)});')
        return i
    def expressao(s, el, t, nome):
        s.batidas.append(t)
        s.js.append(f'tl.set("#{el}-svg .ex",{{opacity:0}},{s.L(t)});tl.set("#{el}-svg .ex-{nome}",{{opacity:1}},{s.L(t)});')
    def braco(s, el, t, lado="d", ang=-120, dur=0.18, volta=None):
        so = "40 152" if lado == "e" else "200 152"
        s.js.append(f'tl.to("#{el}-svg .braco-{lado}",{{rotation:{ang},svgOrigin:"{so}",duration:{dur},ease:"back.out(2)"}},{s.L(t)});')
        if volta: s.js.append(f'tl.to("#{el}-svg .braco-{lado}",{{rotation:0,svgOrigin:"{so}",duration:0.2,ease:"power2.out"}},{s.L(volta)});')
    def acenar(s, el, t, dur=1.0, lado="d"):
        so = "40 152" if lado == "e" else "200 152"; k = max(1, int(dur / 0.16))
        s.js.append(f'tl.fromTo("#{el}-svg .braco-{lado}",{{rotation:{-140 if lado=="d" else 140}}},{{rotation:{-170 if lado=="d" else 170},svgOrigin:"{so}",duration:0.16,yoyo:true,repeat:{k},ease:"sine.inOut"}},{s.L(t)});')
    def comemora(s, el, t):
        s.braco(el, t, "e", 150); s.braco(el, t, "d", -150); s.pula(el, t)
    def pula(s, el, t, alt=120):
        s.js.append(f'tl.to("#{el}-in",{{y:-{alt},duration:0.18,ease:"power2.out"}},{s.L(t)});tl.to("#{el}-in",{{y:0,duration:0.22,ease:"bounce.out"}},{s.L(t+0.18)});')
    def multidao(s, a, b, n=18, y0=1150, y1=1800, seed=1, h0=260, h1=520, z=6, entrada_onda=None):
        """Figurantes em perspectiva (mais longe = menor). entrada_onda: tempo em que surgem em ondas."""
        import random
        r = random.Random(seed); tipos = ["amigo1", "amiga1", "amigo2", "amiga2", "noob"]
        ids = []
        for k in range(n):
            f = k / max(1, n - 1); y = y0 + (y1 - y0) * f; h = h0 + (h1 - h0) * f
            x = r.randint(60, 1020)
            i = s.boneco(r.choice(tipos), a, b, x, y, h, expr=r.choice(["feliz", "normal", "espanto", "estrela"]),
                         espelhar=r.random() < .5, z=z + k // 4, balanco=True)
            if entrada_onda is not None:
                s.pop(i, entrada_onda + f * 0.6, 0.3)
            ids.append(i)
        return ids

    # ---------------- objetos e fundos
    def objeto(s, inner, a, b, x, y, w, h=None, z=8, entrada="pop", rot=0, poster=True):
        i = s.novo("obj"); hh = f"height:{h}px;" if h else ""
        s.clip(i, a, b, inner, f"left:{x-w/2}px;top:{y}px;width:{w}px;{hh}", z, poster=poster)
        if entrada == "pop": s.pop(i, a, 0.5, rot); s.som(a, "pop", 0.6)
        elif entrada == "cai": s.cai(i, a); s.som(a + 0.25, "bonk", 0.6)
        elif entrada == "esquerda": s.desliza(i, a, -900)
        return i

    # ---------------- texto de tela
    def day(s, n, t, x=None, y=560, dur=0.95, palavra="DAY"):
        """Título 'DAY N' escrito à mão: letras em 0,25 s, sublinhado em 0,15 s, fica 0,5 s, some."""
        i = s.novo("day"); txt = f"{palavra} {n}"
        left = (x - 340) if x is not None else 200
        s.clip(i, t, t + dur, f'<div class="day"><span class="day-t" id="{i}-t">{html.escape(txt)}</span>'
               f'<svg class="day-s" viewBox="0 0 600 60"><path id="{i}-s" d="M10 40 Q 300 10 590 30" pathLength="1"/></svg>'
               f'<div class="day-anel" id="{i}-a"></div></div>', f"left:{left}px;top:{y-150}px;width:720px;height:300px;", 50)
        s.js.append(f'tl.fromTo("#{i}-t",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:0.25,ease:"steps({len(txt)})"}},{s.L(t)});')
        s.js.append(f'tl.fromTo("#{i}-s",{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:0.15,ease:"power2.out"}},{s.L(t+0.22)});')
        s.js.append(f'tl.fromTo("#{i}-a",{{scale:0.2,opacity:0.9}},{{scale:1.6,opacity:0,duration:0.4,ease:"power2.out"}},{s.L(t+0.2)});')
        s.js.append(f'tl.to("#{i}-in",{{opacity:0,duration:0.1}},{s.L(t+dur-0.1)});')
        s.som(t, "ding", 0.7); s.som(t, "whoosh", 0.4)
        return i
    def onomatopeia(s, texto, t, x, y, rot=-10, cor="#FFD21F", tam=130, dur=0.6, som="bonk"):
        i = s.novo("sfx")
        s.clip(i, t, t + dur, f'<div class="sfx" style="color:{cor};font-size:{tam}px;transform:rotate({rot}deg)">'
               f'<span class="sfx-estrela"></span>{html.escape(texto)}</div>', f"left:{x-300}px;top:{y-120}px;width:600px;height:240px;", 55)
        s.js.append(f'tl.fromTo("#{i}-in",{{opacity:0,scale:0.5}},{{opacity:1,scale:1,duration:0.15,ease:"back.out(3)"}},{s.L(t)});')
        s.js.append(f'tl.to("#{i}-in",{{opacity:0,duration:0.1}},{s.L(t+dur-0.1)});')
        if som: s.som(t, som, 0.9)
        return i
    def balao(s, texto, a, b, x, y, z=30, cor="#FFFFFF"):
        i = s.novo("bal")
        s.clip(i, a, b, f'<div class="balao" style="background:{cor}">{html.escape(texto)}</div>', f"left:{x}px;top:{y}px;", z)
        s.pop(i, a, 0.4); s.som(a, "plim", 0.5)
        return i
    def nome(s, texto, a, b, x, y, coroa=None, z=30):
        """Etiqueta de nome do jogador sobre o avatar (ex.: 'BaconKid'); coroa='ADMIN' adiciona um selo."""
        i = s.novo("nom"); c = f'<div class="selo">{html.escape(coroa)}</div>' if coroa else ""
        s.clip(i, a, b, f'{c}<div class="nometag">{html.escape(texto)}</div>', f"left:{x-200}px;top:{y}px;width:400px;", z, poster=True)
        return i

    # ---------------- interface do jogo
    def contador(s, rotulo, de, para, a, b, t_conta=None, dur=0.6, icone="moeda", y=170, fmt="en", sufixo="", mais=True, z=45):
        i = s.novo("cnt")
        ico = {"moeda": '<span class="ico-moeda">$</span>', "pessoas": '<span class="ico-txt">👥</span>',
               "trofeu": '<span class="ico-txt">🏆</span>', "fogo": '<span class="ico-txt">🔥</span>',
               "caveira": '<span class="ico-txt">💀</span>', "hamburguer": '<span class="ico-txt">🍔</span>'}.get(icone, icone)
        s.clip(i, a, b, f'<div class="pilula"><div class="pil-rot">{html.escape(rotulo)}</div>'
               f'<div class="pil-lin">{ico}<span class="pil-num" id="{i}-n">{de:,}{sufixo}</span></div>'
               + (f'<div class="mais" id="{i}-m">+1</div>' if mais else "") + '</div>',
               f"left:{W/2-330}px;top:{y}px;width:660px;", z)
        s.pop(i, a, 0.6); s.som(a, "pop", 0.6)
        tc = s.L(t_conta if t_conta is not None else a + 0.2)
        s.js.append(f'(function(){{var o={{v:{de}}},e=document.querySelector("#{i}-n"),f={_num_js(fmt)};'
                    f'tl.fromTo(o,{{v:{de}}},{{v:{para},duration:{dur},ease:"expo.in",onUpdate:function(){{e.textContent=f(o.v)+"{sufixo}"}}}},{tc});}})();')
        s.js.append(f'tl.fromTo("#{i}-n",{{scale:1}},{{scale:1.18,duration:0.08,yoyo:true,repeat:1}},{round(tc+dur,3)});')
        if mais: s.js.append(f'tl.fromTo("#{i}-m",{{opacity:1,y:0}},{{opacity:0,y:-60,duration:0.9,ease:"power1.in"}},{tc});')
        s.som(t_conta if t_conta is not None else a + 0.2, "caixa" if icone == "moeda" else "tique", 0.8)
        return i
    def barra(s, rotulo, de, para, a, b, t_conta=None, dur=0.8, y=170, direita="2h LIMIT", infinito=False, z=45):
        i = s.novo("bar")
        s.clip(i, a, b, f'<div class="cartao-ui"><div class="bar-top"><span>⏱ {html.escape(rotulo)}</span><span class="bar-dir" id="{i}-d">{html.escape(direita)}</span></div>'
               f'<div class="bar-trilho"><div class="bar-ench" id="{i}-f"></div><div class="bar-pct" id="{i}-p">{de}%</div></div></div>',
               f"left:{W/2-440}px;top:{y}px;width:880px;", z)
        s.pop(i, a, 0.7)
        tc = s.L(t_conta if t_conta is not None else a + 0.2)
        s.js.append(f'tl.fromTo("#{i}-f",{{scaleX:{min(de,100)/100}}},{{scaleX:{min(para,100)/100},duration:{dur},ease:"power2.in"}},{tc});')
        fim_txt = '"∞ UNLIMITED"' if infinito else 'Math.round(o.v)+"%"'
        s.js.append(f'(function(){{var o={{v:{de}}},e=document.querySelector("#{i}-p");tl.fromTo(o,{{v:{de}}},{{v:{para},duration:{dur},ease:"power2.in",onUpdate:function(){{e.textContent=this.progress()>=1?{fim_txt}:Math.round(o.v)+"%"}}}},{tc});}})();')
        if infinito: s.textos(f"#{i}-d", [((t_conta if t_conta is not None else a + 0.2) + dur, "NO LIMIT")], direita)
        return i
    def chat(s, linhas, a, b, comando=None, t_cmd=None, sistema=None, y=130, z=45):
        """linhas: [(nome, cor, texto)]. comando: texto digitado letra a letra a partir de t_cmd; sistema: resposta [SYSTEM]."""
        i = s.novo("chat")
        ls = "".join(f'<div class="ch-l"><b style="color:{c}">{html.escape(n)}:</b> {html.escape(t)}</div>' for n, c, t in linhas)
        sis = f'<div class="ch-l ch-sis" id="{i}-sis"><b>[SYSTEM]</b> {html.escape(sistema)}</div>' if sistema else ""
        cmd = f'<div class="ch-in"><span id="{i}-c"></span><span class="ch-cur">▌</span><span class="ch-env">➤</span></div>'
        s.clip(i, a, b, f'<div class="chat">{ls}{sis}{cmd}</div>', f"left:40px;top:{y}px;width:1000px;", z)
        s.desliza(i, a, 0, 0.01)
        if sistema: s.js.append(f'tl.set("#{i}-sis",{{opacity:0}},0);')
        if comando:
            t0 = t_cmd if t_cmd is not None else a + 0.2
            ev = [(t0 + 0.05*k, comando[:k]) for k in range(1, len(comando) + 1)]
            for k in range(0, len(comando), 3): s.som(t0 + 0.05*(k+1), "digita", 0.35)
            tf = t0 + 0.05 * len(comando) + 0.15
            if sistema:
                ev.append((tf, ""))
                s.js.append(f'tl.set("#{i}-sis",{{opacity:1}},{s.L(tf)});')
                s.som(tf, "plim", 0.6)
            s.textos(f"#{i}-c", ev)
        return i
    def janela(s, titulo, texto, a, b, tipo="sistema", botao="OK", y=640, z=48):
        """tipo: sistema (azul escuro) | alerta (vermelho, faixas) | vitoria (dourado) | compra (escuro com selo)."""
        i = s.novo("jan")
        s.clip(i, a, b, f'<div class="janela j-{tipo}"><div class="j-tit">{html.escape(titulo)}</div>'
               f'<div class="j-txt">{html.escape(texto)}</div>' + (f'<div class="j-bot">{html.escape(botao)}</div>' if botao else "") + '</div>',
               f"left:{W/2-430}px;top:{y}px;width:860px;", z)
        s.pop(i, a, 0.5)
        if tipo == "alerta": s.tremer(a, 0.3); s.som(a, "alarme", 0.9)
        elif tipo == "vitoria": s.som(a, "fanfarra", 0.8)
        else: s.som(a, "plim", 0.7)
        return i
    def inscrever(s, a, b, t_clique=None, premio=None, y=1060, z=52):
        """Botão SUBSCRIBE: aparece, a mão clica, vira SUBSCRIBED com sino; selo do prêmio 0,25 s depois."""
        i = s.novo("insc"); tc = t_clique if t_clique is not None else a + 0.3
        pr = f'<div class="premio" id="{i}-p">{html.escape(premio)}</div>' if premio else ""
        s.clip(i, a, b, f'<div class="insc"><div class="insc-b" id="{i}-b">SUBSCRIBE</div>'
               f'<div class="insc-ok" id="{i}-ok"><span class="insc-v">✓</span> SUBSCRIBED <span class="sino" id="{i}-s">🔔</span></div>'
               f'<div class="mao" id="{i}-m">👆</div>{pr}</div>', f"left:{W/2-300}px;top:{y}px;width:600px;height:260px;", z)
        s.pop(i, a, 0.5); s.som(a, "pop", 0.7)
        s.js.append(f'tl.set("#{i}-ok",{{opacity:0}},0);' + (f'tl.set("#{i}-p",{{opacity:0}},0);' if premio else ""))
        s.js.append(f'tl.fromTo("#{i}-m",{{opacity:0,x:160,y:160}},{{opacity:1,x:0,y:0,duration:0.22,ease:"power2.out"}},{s.L(tc-0.22)});')
        s.js.append(f'tl.to("#{i}-b",{{scale:0.9,duration:0.06,yoyo:true,repeat:1}},{s.L(tc)});')
        s.js.append(f'tl.set("#{i}-b",{{opacity:0}},{s.L(tc+0.12)});tl.set("#{i}-ok",{{opacity:1}},{s.L(tc+0.12)});')
        s.js.append(f'tl.fromTo("#{i}-s",{{rotation:-25}},{{rotation:25,duration:0.08,yoyo:true,repeat:5,transformOrigin:"50% 0%"}},{s.L(tc+0.15)});')
        s.js.append(f'tl.to("#{i}-m",{{opacity:0,duration:0.15}},{s.L(tc+0.35)});')
        if premio: s.js.append(f'tl.fromTo("#{i}-p",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.2,ease:"back.out(3)"}},{s.L(tc+0.37)});')
        s.som(tc, "clique", 1.0); s.som(tc + 0.12, "ding", 0.6)
        return i
    def comentarios(s, palavra, a, b, t_digita=None, existentes=None, total="16.6K", y=300, z=52, teclado=True):
        """Painel de comentários: a palavra é digitada, o comentário de @you entra no topo com fundo amarelo."""
        i = s.novo("com"); td = t_digita if t_digita is not None else a + 0.25
        ex = existentes or [("@noob_master", palavra + " 🔥", "9.9K"), ("@pixel_kid", palavra + "!!", "3.2K"), ("@obby_queen", palavra.lower() + " lol", "1.4K")]
        av = ["#FFC83D", "#FF7AB8", "#6CD45A", "#3D7BE0"]
        linhas = "".join(f'<div class="cm-l"><span class="cm-av" style="background:{av[k%4]}"></span><div><div class="cm-n">{html.escape(n)}</div>'
                         f'<div class="cm-t">{html.escape(t)}</div></div><span class="cm-lk">♥ {l}</span></div>' for k, (n, t, l) in enumerate(ex))
        s.clip(i, a, b, f'<div class="coment"><div class="cm-top"><b>Comments</b> <span id="{i}-tot">{total}</span><span class="cm-x">✕</span></div>'
               f'<div class="cm-l cm-eu" id="{i}-eu"><span class="cm-av" style="background:#E8403A"></span><div><div class="cm-n">@you · now</div>'
               f'<div class="cm-t">{html.escape(palavra)} 🔥</div></div><span class="cm-lk" id="{i}-lk">♥ 1</span></div>{linhas}'
               f'<div class="cm-in"><span id="{i}-c">Add a comment…</span><span class="cm-env">➤</span></div></div>',
               f"left:130px;top:{y}px;width:780px;", z)
        s.js.append(f'tl.fromTo("#{i}-in",{{y:-80,opacity:0}},{{y:0,opacity:1,duration:0.2,ease:"power2.out"}},{s.L(a)});')
        s.js.append(f'tl.set("#{i}-eu",{{display:"none"}},0);')
        for k in range(0, len(palavra), 2): s.som(td + 0.06*(k+1), "digita", 0.35)
        te = td + 0.06 * len(palavra) + 0.2
        s.textos(f"#{i}-c", [(td + 0.06*k, palavra[:k]) for k in range(1, len(palavra) + 1)] + [(te, "Add a comment…")], "Add a comment…")
        s.js.append(f'tl.set("#{i}-eu",{{display:"flex"}},{s.L(te)});')
        s.js.append(f'tl.fromTo("#{i}-eu",{{scale:0.8}},{{scale:1,duration:0.18,ease:"back.out(3)"}},{s.L(te)});')
        s.js.append(f'(function(){{var o={{v:1}},e=document.querySelector("#{i}-lk");tl.fromTo(o,{{v:1}},{{v:2400,duration:{max(0.4, b-te-0.1):.2f},ease:"expo.in",onUpdate:function(){{e.textContent="♥ "+(o.v>=1000?(o.v/1000).toFixed(1)+"K":Math.round(o.v))}}}},{s.L(te+0.1)});}})();')
        s.som(te, "plim", 0.8)
        if teclado:
            k = s.novo("tec"); linhas = ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
            teclas = "".join(f'<div class="tc-l">' + "".join(f'<span class="tc-k" id="{k}-{c}">{c}</span>' for c in l) + '</div>' for l in linhas)
            teclas += '<div class="tc-l"><span class="tc-k tc-esp">space</span></div>'
            s.clip(k, a, b, f'<div class="teclado">{teclas}</div>', f"left:0;top:1330px;width:{W}px;height:590px;", z)
            s.js.append(f'tl.fromTo("#{k}-in",{{y:600}},{{y:0,duration:0.2,ease:"power2.out"}},{s.L(a)});')
            for n, c in enumerate(palavra.upper()):
                if c.isalpha():
                    t = s.L(td + 0.06 * (n + 1))
                    s.js.append(f'tl.set("#{k}-{c}",{{backgroundColor:"#3D7BE0",color:"#fff"}},{t});tl.set("#{k}-{c}",{{backgroundColor:"#fff",color:"#2B2340"}},{round(t+0.05,3)});')
        return i

    def arquivo(s):
        d = round(s.t1 - s.t0, 3)
        return f'''<template>
<style>
#{s.id} {{ position:absolute; inset:0; overflow:hidden; }}
</style>
<div id="{s.id}" data-composition-id="{s.id}" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
<div class="palco" id="{s.id}-palco"><div class="pulo" id="{s.id}-pulo"><div class="mov" id="{s.id}-mov">
<div class="fundo">{s.fundo}</div>
{chr(10).join(s.html)}
</div></div></div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#{s.id}-mov",{{scale:1,x:0}},{{scale:{1+s.zoom},x:{s.deslize},duration:{d},ease:"none"}},0);
{chr(10).join(s.js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["{s.id}"] = tl;
}})();
</script>
</template>
'''

class Video:
    def __init__(s, titulo, fim, tempos=None, idioma="en"):
        s.titulo, s.fim, s.tempos, s.idioma = titulo, fim, tempos or [], idioma
        s.cenas, s.eventos, s.grupos = [], [], []
        s.rew = None
    def som(s, t, nome, vol=1.0): s.eventos.append({"t": round(t, 3), "s": nome, "v": vol})
    def cena(s, id, t0, t1, fundo, zoom=0.06, deslize=0, som_corte="whoosh"):
        c = Cena(s, id, t0, t1, fundo, zoom, deslize); s.cenas.append(c)
        if som_corte and t0 > 0.05: s.som(t0, som_corte, 0.35)
        return c

    # ---------------- legenda
    def legenda(s, texto, a, b, cores=None, y=1170, forte=False):
        s.grupos.append(dict(texto=texto, a=a, b=b, cores=cores or {}, y=y, forte=forte))
    def legendas_auto(s, cores=None, max_palavras=2, max_chars=12, y=1170, y_alto=700, altos=(), fala_cor=None, fortes=()):
        """Agrupa as palavras de tempos.json em blocos de 1–3 palavras, quebrando na pontuação.
        cores: {"PALAVRA": "verde"}; altos: [(t0,t1)] em que a legenda sobe (painel embaixo);
        fala_cor: {"l03": "rosa"} pinta a fala inteira de um personagem; fortes: palavras com pulo maior."""
        cores = {k.lower().strip(".,!?…"): v for k, v in (cores or {}).items()}
        fala_cor = fala_cor or {}
        for fala in s.tempos:
            ws = fala["palavras"]; bloco = []
            def fecha(bl, prox):
                if not bl: return
                a = bl[0]["t"] - 0.03; b = prox - 0.03 if prox else bl[-1]["t"] + 0.45
                yy = y_alto if any(t0 <= a < t1 for t0, t1 in altos) else y
                cm = {}
                for w in bl:
                    k = w["w"].lower().strip(".,!?…\"“”")
                    if k in cores: cm[w["w"]] = cores[k]
                    elif fala["id"] in fala_cor: cm[w["w"]] = fala_cor[fala["id"]]
                forte = any(w["w"].lower().strip(".,!?…") in [f.lower() for f in fortes] for w in bl)
                s.grupos.append(dict(texto=" ".join(w["w"] for w in bl), a=a, b=b, cores=cm, y=yy, forte=forte))
            for k, w in enumerate(ws):
                if bloco and len(" ".join(x["w"] for x in bloco + [w])) > max_chars:
                    fecha(bloco, w["t"]); bloco = []
                bloco.append(w)
                txt = " ".join(x["w"] for x in bloco)
                fim_frase = w["w"][-1:] in ".!?…,"
                if fim_frase or len(bloco) >= max_palavras or len(txt) >= max_chars:
                    prox = ws[k+1]["t"] if k + 1 < len(ws) else None
                    if prox is None: fecha(bloco, None)
                    else: fecha(bloco, prox if not fim_frase else min(prox, w["t"] + 0.9))
                    bloco = []
            fecha(bloco, None)

    def _legendas_html(s):
        itens, js = [], []
        for k, g in enumerate(s.grupos):
            partes = []
            for w in g["texto"].split(" "):
                cor = CORES.get(g["cores"].get(w, ""), None)
                partes.append(f'<span style="color:{cor}">{html.escape(w)}</span>' if cor else html.escape(w))
            i = f"lg{k}"; n = len(g["texto"]); fs = 104 if n <= 10 else max(72, int(104 * 10.5 / n))   # largura máx. ~700 px (área segura)
            itens.append(f'<div id="{i}" class="clip lg" data-start="{round(g["a"],3)}" data-duration="{round(g["b"]-g["a"],3)}" '
                         f'data-track-index="{k%4+1}" style="top:{g["y"]-120}px"><div id="{i}-in" class="lg-in" style="font-size:{fs}px">{" ".join(partes)}</div></div>')
            de, pico, d = (0.7, 1.12, 0.16) if g["forte"] else (0.82, 1.06, 0.12)
            js.append(f'tl.fromTo("#{i}-in",{{scale:{de}}},{{keyframes:[{{scale:{pico},duration:{d*0.6:.3f},ease:"power2.out"}},{{scale:1,duration:{d*0.4:.3f},ease:"power2.out"}}]}},{round(g["a"],3)});')
        return f'''<template>
<style>
#legendas {{ position:absolute; inset:0; pointer-events:none; }}
#legendas .lg {{ position:absolute; left:40px; width:1000px; height:240px; display:flex; align-items:center; justify-content:center; }}
#legendas .lg-in {{ font-family:"Montserrat"; font-weight:900; font-size:104px; line-height:1.0; color:#fff; text-align:center;
  -webkit-text-stroke:16px {CONT}; paint-order:stroke fill; text-shadow:0 8px 0 rgba(0,0,0,.55); letter-spacing:-0.01em; }}
</style>
<div id="legendas" data-composition-id="legendas" data-width="{W}" data-height="{H}">
{chr(10).join(itens)}
</div>
<script>
(function(){{
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines = window.__timelines || {{}};
window.__timelines["legendas"] = tl;
}})();
</script>
</template>
'''

    # ---------------- REWIND (volta as cenas ao contrário até a 1ª)
    def rewind(s, t0=None, dur=0.7, rotulo="◄◄ REWIND"):
        t0 = s.fim - dur if t0 is None else t0
        s.rew = (t0, dur, rotulo); s.som(t0, "rebobina", 1.0)

    def _rewind_html(s):
        t0, dur, rotulo = s.rew
        cenas = [c for c in s.cenas if c.t0 < t0][::-1]
        passo = dur / max(1, len(cenas))
        qs, js = [], []
        for k, c in enumerate(cenas):
            qs.append(f'<div id="rw{k}" class="clip rw-q" data-start="{round(k*passo,3)}" data-duration="{round(passo if k < len(cenas)-1 else dur-k*passo,3)}" data-track-index="{k%4+1}">'
                      f'<div class="rw-palco"><div class="fundo">{c.fundo}</div>{"".join(c.poster)}</div></div>')
        return f'''<template>
<style>
#rewind {{ position:absolute; inset:0; overflow:hidden; }}
#rewind .rw-q {{ position:absolute; inset:0; }}
#rewind .rw-palco {{ position:absolute; inset:0; filter:saturate(.45) contrast(1.15) brightness(.95); transform:skewX(-2deg) scale(1.03); }}
#rewind .rw-linhas {{ position:absolute; inset:0; background:repeating-linear-gradient(0deg, rgba(0,0,0,.18) 0 3px, rgba(255,255,255,.04) 3px 7px); mix-blend-mode:multiply; z-index:5; }}
#rewind .rw-faixa {{ position:absolute; left:0; top:0; width:100%; height:70px; background:rgba(255,255,255,.18); z-index:6; }}
#rewind .rw-rot {{ position:absolute; left:60px; top:110px; font:600 46px/1 "IBM Plex Mono"; color:#fff; text-shadow:3px 0 0 rgba(255,0,80,.7), -3px 0 0 rgba(0,200,255,.7); z-index:7; }}
</style>
<div id="rewind" data-composition-id="rewind" data-width="{W}" data-height="{H}" data-layout-allow-overflow data-layout-allow-overlap>
{chr(10).join(qs)}
<div class="rw-linhas"></div><div class="rw-faixa" id="rw-f"></div><div class="rw-rot">{html.escape(rotulo)}</div>
</div>
<script>
(function(){{
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#rw-f",{{y:1900}},{{y:-80,duration:{dur},ease:"none"}},0);
window.__timelines = window.__timelines || {{}};
window.__timelines["rewind"] = tl;
}})();
</script>
</template>
'''

    # ---------------- medidas do plano (antes de renderizar)
    def punch(s, t, esc=1.12):
        """Zoom de repente na cena que está no ar em t (um 'acontecimento' a mais no ritmo)."""
        for c in s.cenas:
            if c.t0 <= t < c.t1: c.pulo_zoom(t, esc); return

    def completar_ritmo(s, maximo=0.75, esc=1.07):
        """Onde houver mais de `maximo` s sem acontecimento, põe um zoom de repente no início da palavra mais próxima
        do meio do buraco. Rode depois de montar as cenas. Garante ~13+/10 s sem pensar plano a plano."""
        fim = s.rew[0] if s.rew else s.fim
        palavras = sorted(w["t"] for f in s.tempos for w in f["palavras"])
        for _ in range(200):
            bat = sorted({t for c in s.cenas for t in c.batidas if t < fim} | {fim})
            buraco = next(((a, b) for a, b in zip(bat, bat[1:]) if b - a > maximo), None)
            if not buraco: break
            a, b = buraco; meio = (a + b) / 2
            cand = [t for t in palavras if a + 0.3 < t < b - 0.3]
            t = min(cand, key=lambda x: abs(x - meio)) if cand else meio
            antes = sum(len(c.batidas) for c in s.cenas); s.punch(t, esc)
            if sum(len(c.batidas) for c in s.cenas) == antes:          # zoom recusado: marca para não insistir
                for c in s.cenas:
                    if c.t0 <= t < c.t1: c.batidas.append(t)

    def relatorio(s, close=0.30):
        """Rosto grande (cabeça ≥ 30% da altura) em % do tempo, cabeça no 1º quadro e acontecimentos por 10 s.
        Alvos (referências + o canal que cresceu): close ≥ 35% do tempo; 1º quadro ≥ 40%; ≥ 13 acontecimentos/10 s."""
        fim = s.rew[0] if s.rew else s.fim
        iv = sorted((a, b) for c in s.cenas for a, b, hc in c.rostos if hc >= close * H and b > a)
        tot, cur = 0.0, None
        for a, b in iv:
            if cur and a <= cur[1]: cur[1] = max(cur[1], b)
            else:
                if cur: tot += cur[1] - cur[0]
                cur = [a, b]
        if cur: tot += cur[1] - cur[0]
        q0 = max([hc for c in s.cenas for a, b, hc in c.rostos if a <= 0.001 < b] or [0]) / H
        bat = sorted({round(t, 2) for c in s.cenas for t in c.batidas if t < fim})
        jan = [sum(1 for t in bat if k <= t < k + 10) for k in range(0, max(1, int(fim)), 10)]
        r = {"close_pct": round(100 * tot / fim), "cabeca_1o_quadro_pct": round(100 * q0),
             "batidas_10s": round(len(bat) / fim * 10, 1), "batidas_por_janela": jan}
        avisos = []
        if r["close_pct"] < 35: avisos.append(f"pouco close: {r['close_pct']}% do tempo (alvo ≥ 35%)")
        if r["cabeca_1o_quadro_pct"] < 40: avisos.append(f"1º quadro com cabeça de {r['cabeca_1o_quadro_pct']}% da altura (alvo ≥ 40%)")
        if r["batidas_10s"] < 13: avisos.append(f"ritmo baixo: {r['batidas_10s']} acontecimentos/10 s (alvo ≥ 13)")
        r["avisos"] = avisos
        return r

    # ---------------- gravar
    def gravar(s, pasta="."):
        os.makedirs(f"{pasta}/compositions", exist_ok=True); os.makedirs(f"{pasta}/assets/fonts", exist_ok=True)
        for f in os.listdir(f"{KIT}/fontes"):
            if f.endswith(".woff2"): shutil.copy(f"{KIT}/fontes/{f}", f"{pasta}/assets/fonts/{f}")
        if not os.path.exists(f"{pasta}/assets/gsap.min.js"):
            shutil.copy(f"{KIT}/gsap.min.js", f"{pasta}/assets/gsap.min.js")
        for c in s.cenas: open(f"{pasta}/compositions/{c.id}.html", "w").write(c.arquivo())
        open(f"{pasta}/compositions/legendas.html", "w").write(s._legendas_html())
        hosts = "\n".join(
            f'<div id="{c.id}" data-composition-id="{c.id}" data-composition-src="compositions/{c.id}.html" data-start="{c.t0}" '
            f'data-duration="{round(c.t1-c.t0,3)}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}"></div>'
            for c in s.cenas)
        rw = ""
        if s.rew:
            open(f"{pasta}/compositions/rewind.html", "w").write(s._rewind_html())
            rw = (f'<div id="rewind" data-composition-id="rewind" data-composition-src="compositions/rewind.html" data-start="{round(s.rew[0],3)}" '
                  f'data-duration="{round(s.rew[1],3)}" data-track-index="3" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:70"></div>')
        idx = f'''<!doctype html>
<html lang="{s.idioma}">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width={W}, height={H}" />
<title>{html.escape(s.titulo)}</title>
<script src="assets/gsap.min.js"></script>
<style>
{CSS}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#7CC8FF; }}
#root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; }}
{open(f"{KIT}/kit.css").read()}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{s.fim}" data-width="{W}" data-height="{H}">
{hosts}
<div id="legendas" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0" data-duration="{s.fim}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:40"></div>
{rw}
<audio id="narracao" src="assets/voice/narracao.mp3" data-start="0" data-duration="{s.fim}" data-track-index="4" data-volume="1"></audio>
<audio id="musica" src="assets/audio/musica.mp3" data-start="0" data-duration="{s.fim}" data-track-index="5" data-timeline-role="music" data-volume="1"></audio>
<audio id="efeitos" src="assets/audio/efeitos.mp3" data-start="0" data-duration="{s.fim}" data-track-index="6" data-volume="1"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = gsap.timeline({{ paused: true }});
</script>
</body>
</html>
'''
        open(f"{pasta}/index.html", "w").write(idx)
        os.makedirs(f"{pasta}/roteiro", exist_ok=True)
        json.dump(sorted(s.eventos, key=lambda e: e["t"]), open(f"{pasta}/roteiro/eventos_som.json", "w"), indent=0)
        print("cenas:", len(s.cenas), "legendas:", len(s.grupos), "sons:", len(s.eventos))
        r = s.relatorio(); json.dump(r, open(f"{pasta}/roteiro/plano_medidas.json", "w"), ensure_ascii=False, indent=1)
        print("plano:", {k: v for k, v in r.items() if k != "avisos"})
        for a in r["avisos"]: print("AVISO", a)
