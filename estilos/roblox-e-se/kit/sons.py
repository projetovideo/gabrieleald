# Música e efeitos do estilo "What If… Roblox", sintetizados em código (sem amostras de terceiros, sem licença a pagar).
# Uso (dentro de roteiro/montar.py, depois de v.gravar()):
#   import sons
#   sons.musica("assets/audio/musica.mp3", fim=55.0, trechos=[(0,8.4,"alegre"),(8.4,20,"alegre2"),(36,46,"tenso"),(46,55,"final")],
#               pausas=[(30.2,31.6)], voz="assets/voice/narracao.mp3")
#   sons.efeitos("assets/audio/efeitos.mp3", fim=55.0, eventos="roteiro/eventos_som.json")
# Tipos de trecho: alegre, alegre2, alegre3 (variações), cta, tenso, final, misterio.
# Efeitos: pop, plim, whoosh, bonk, ding, caixa, moedas, tique, digita, clique, alarme, fanfarra, rebobina, boom, grilos, yay, sino.
import json, subprocess, sys
import numpy as np
from scipy.signal import butter, sosfilt

SR = 44100

def _t(d): return np.arange(int(d * SR)) / SR
def _env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))
def _lp(x, f, o=2): return sosfilt(butter(o, min(f, SR/2-100), "low", fs=SR, output="sos"), x)
def _hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def _bp(x, f1, f2, o=2): return sosfilt(butter(o, [f1, min(f2, SR/2-100)], "band", fs=SR, output="sos"), x)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

# ---------------------------------------------------------------- instrumentos
def pizz(f, d=0.35, v=1.0):
    """Baixo pizzicato (Karplus-Strong)."""
    n = int(d * SR); p = max(2, int(SR / f))
    rng = np.random.default_rng(int(f * 10))
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    return _lp(out, 1800) * _env(n, 0.002, d * 0.45) * v

def marimba(f, d=0.45, v=1.0):
    t = _t(d)
    x = np.sin(2*np.pi*f*t) * np.exp(-t/0.28) + 0.35*np.sin(2*np.pi*f*3.93*t) * np.exp(-t/0.05) + 0.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t/0.015)
    return x * np.minimum(1, t / 0.002) * v

def sino(f, d=1.2, v=1.0):
    t = _t(d)
    mod = np.sin(2*np.pi*f*1.4*t) * 2.2 * np.exp(-t/0.4)
    return np.sin(2*np.pi*f*t + mod) * np.exp(-t/0.45) * np.minimum(1, t/0.002) * v

def synth(f, d=0.25, v=1.0, brilho=3500):
    t = _t(d)
    x = sum(np.sin(2*np.pi*f*k*t)/k for k in (1, 3, 5, 7))                      # quase-quadrada
    x = x * (1 + 0.004*np.sin(2*np.pi*5.5*t))
    return _lp(x, brilho) * _env(len(t), 0.008, d*0.8) * v

def cordas_trem(f, d, v=1.0):
    t = _t(d)
    x = sum(np.sin(2*np.pi*f*k*t*(1+0.002*j))/k for k in range(1, 8) for j in (-1, 1))
    x = _lp(x, 1600, 4) * (0.65 + 0.35*np.sin(2*np.pi*12*t))                    # tremolo suave
    a = np.minimum(1, t/0.15) * np.minimum(1, (d - t)/0.1)
    return x * a * v * 0.25

def kick(v=1.0):
    t = _t(0.25); f = 50 + 110*np.exp(-t/0.03)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t/0.12) * v
def caixa_bat(v=1.0):
    t = _t(0.18); r = np.random.default_rng(7).uniform(-1, 1, len(t))
    return (_bp(r, 1500, 8000)*0.7 + 0.4*np.sin(2*np.pi*190*t)) * np.exp(-t/0.05) * v
def chimbal(v=1.0):
    t = _t(0.06); r = np.random.default_rng(3).uniform(-1, 1, len(t))
    return _hp(r, 7000) * np.exp(-t/0.015) * v
def wood(v=1.0):
    t = _t(0.08)
    return np.sin(2*np.pi*1150*t) * np.exp(-t/0.018) * v

# ---------------------------------------------------------------- trechos de música
ESCALA_MAI = [0, 2, 4, 5, 7, 9, 11]
ESCALA_MEN = [0, 2, 3, 5, 7, 8, 10]
TIPOS = {
    # bpm, tônica (MIDI), modo, progressão em graus, camadas
    "alegre":   dict(bpm=110, ton=60, modo="mai", prog=[0, 4, 5, 3], lead="marimba", bat=True,  sinos=True),
    "alegre2":  dict(bpm=114, ton=62, modo="mai", prog=[0, 3, 4, 0], lead="marimba", bat=True,  sinos=False),
    "alegre3":  dict(bpm=106, ton=65, modo="mai", prog=[0, 5, 3, 4], lead="synth",   bat=True,  sinos=True),
    "cta":      dict(bpm=117, ton=64, modo="mai", prog=[0, 4, 5, 4], lead="synth",   bat=True,  sinos=True),
    "final":    dict(bpm=112, ton=60, modo="mai", prog=[3, 4, 0, 0], lead="marimba", bat=True,  sinos=True),
    "tenso":    dict(bpm=104, ton=57, modo="men", prog=[0, 0, 5, 4], lead=None,      bat=False, sinos=False),
    "misterio": dict(bpm=103, ton=59, modo="men", prog=[0, 5, 0, 6], lead="sino",    bat=False, sinos=False),
}

def _nota(cfg, grau, oit=0):
    esc = ESCALA_MAI if cfg["modo"] == "mai" else ESCALA_MEN
    return cfg["ton"] + esc[grau % 7] + 12 * (grau // 7 + oit)

def _por(buf, x, i):
    if i >= len(buf): return
    m = min(len(x), len(buf) - i); buf[i:i+m] += x[:m]

def trecho(tipo, dur, seed=0):
    cfg = TIPOS[tipo]; rng = np.random.default_rng(seed + hash(tipo) % 1000)
    b = 60 / cfg["bpm"]; n = int(dur * SR) + SR; out = np.zeros(n)
    passos = int(dur / (b / 2)) + 1                                             # colcheias
    for k in range(passos):
        i = int(k * b / 2 * SR); comp = (k // 8) % len(cfg["prog"]); g = cfg["prog"][comp]; tempo = k % 8
        if cfg["modo"] == "mai" or tipo == "misterio":
            # baixo: tônica nos tempos 1 e 3, quinta no 2 e 4 (pulando)
            if tempo % 2 == 0:
                gb = g if tempo in (0, 4) else g + 4
                _por(out, pizz(hz(_nota(cfg, gb, -2)), 0.32, 0.9), i)
        if cfg["lead"] == "marimba":
            arp = [0, 2, 4, 7, 4, 2, 4, 2] if tempo != 7 or rng.random() > 0.3 else [0]*8
            _por(out, marimba(hz(_nota(cfg, g + arp[tempo], 1)), 0.4, 0.42 if tempo % 2 else 0.55), i)
        elif cfg["lead"] == "synth" and tempo in (0, 3, 6) :
            _por(out, synth(hz(_nota(cfg, g + [0, 4, 2][(tempo//3) % 3] + 7, 0)), b*1.6, 0.22), i)   # ligado: com 0,7 o trecho ficava mudo entre as notas
        elif cfg["lead"] == "sino" and tempo == 0:
            _por(out, sino(hz(_nota(cfg, g + 4, 1)), 2.0, 0.25), i)
        if cfg["sinos"] and tempo == 0 and comp % 2 == 0:
            _por(out, sino(hz(_nota(cfg, g + 4, 2)), 1.2, 0.18), i)
        if cfg["bat"]:
            if tempo in (0, 4): _por(out, kick(0.65), i)
            if tempo in (2, 6): _por(out, caixa_bat(0.32), i)
            if tempo % 2 == 1: _por(out, chimbal(0.22), i)
            if tempo == 7 and k % 32 == 31: _por(out, wood(0.4), i)
        if tipo in ("tenso", "misterio"):
            if tempo == 0:
                _por(out, cordas_trem(hz(_nota(cfg, g, -1)), b*4, 0.9), i)
                _por(out, cordas_trem(hz(_nota(cfg, g+2, -1)), b*4, 0.6), i)
            if tipo == "tenso":
                _por(out, wood(0.18 if tempo % 2 else 0.3), i)                    # relógio tique-taque
                if tempo == 0 and comp % 2 == 0: _por(out, kick(0.9) * 0.8, i)   # tímpano grave
    out = out[:int(dur * SR)]
    out *= np.minimum(1, np.arange(len(out)) / (0.02*SR))
    out[-int(0.03*SR):] *= np.linspace(1, 0, int(0.03*SR))
    return out

def musica(saida, fim, trechos, pausas=(), voz=None, abaixo_db=8.0, duck_db=4.0, seed=0):
    """trechos: [(t0, t1, tipo)]; pausas: [(t0, t1)] em que a música para de repente (pausa de comédia).
    voz: se dada, a música é nivelada `abaixo_db` abaixo da voz e desce mais `duck_db` enquanto a voz soa.
    8 dB + 4 dB de ducking: o som cai só ~8 dB entre as falas, como nas referências (o "buraco" de 12+ dB faz deslizar).
    Nas pausas de comédia, ponha grilos ou um efeito: a pausa é da música, não do som."""
    buf = np.zeros(int(fim * SR) + SR)
    for k, (a, b, tipo) in enumerate(trechos):
        x = trecho(tipo, b - a, seed + k); _por(buf, x, int(a * SR))
    for a, b in pausas:
        i, j = int(a * SR), int(b * SR); buf[i:j] = 0
        buf[j:j+int(0.25*SR)] *= np.linspace(0, 1, len(buf[j:j+int(0.25*SR)]))
    buf = buf[:int(fim * SR)]
    buf = buf / (np.sqrt(np.mean(buf**2)) + 1e-9) * 0.1                             # ~ -20 dBFS RMS
    if voz:
        v = _ler(voz, fim)
        rv = np.sqrt(np.mean(v[np.abs(v) > 0.01]**2)) if np.any(np.abs(v) > 0.01) else 0.1
        rm = np.sqrt(np.mean(buf[np.abs(buf) > 1e-4]**2))
        buf *= rv / rm * 10 ** (-abaixo_db / 20)
        if duck_db:
            e = np.convolve(np.abs(v), np.ones(int(0.08*SR)) / int(0.08*SR), "same") > 0.02
            g = np.where(e, 10 ** (-duck_db / 20), 1.0)
            g = np.convolve(g, np.ones(int(0.06*SR)) / int(0.06*SR), "same")
            buf *= g
    _gravar(saida, buf)

# ---------------------------------------------------------------- efeitos
def _ruido(d, seed=1): return np.random.default_rng(seed).uniform(-1, 1, int(d * SR))
def _varre(f0, f1, d, curva="exp"):
    t = _t(d); f = f0 * (f1 / f0) ** (t / d) if curva == "exp" else f0 + (f1 - f0) * t / d
    return np.sin(2*np.pi*np.cumsum(f)/SR)

def sfx(nome):
    if nome == "pop":
        d = 0.09; return _varre(420, 1300, d) * _env(int(d*SR), 0.001, 0.03)
    if nome == "plim":
        a = sino(hz(88), 0.5, 0.8); b = sino(hz(95), 0.6, 0.8); o = np.zeros(int(0.7*SR)); _por(o, a, 0); _por(o, b, int(0.07*SR)); return o * 0.6
    if nome == "whoosh":
        d = 0.32; r = _ruido(d, 5); t = _t(d); o = np.zeros(len(t))
        for k in range(0, len(t), 512):                                          # filtro passa-banda que varre
            fc = 300 + 3500 * (k / len(t)) ** 1.5
            seg = _bp(r[max(0, k-2048):k+512], fc*0.6, fc*1.6)[-512:] if k > 0 else r[:512] * 0
            o[k:k+len(seg)] = seg[:len(o[k:k+512])]
        return o * np.sin(np.pi * t / d) ** 2 * 1.6
    if nome == "bonk":
        d = 0.3; t = _t(d)
        x = np.sin(2*np.pi*np.cumsum(220*np.exp(-t/0.08)+90)/SR) * np.exp(-t/0.09)
        return x + np.pad(wood(0.8), (0, len(t) - len(wood())))
    if nome == "ding":
        return sino(hz(91), 1.4, 0.9) + 0.4 * sino(hz(103), 1.4, 0.5)
    if nome == "sino":
        return sino(hz(84), 2.0, 0.9)
    if nome in ("caixa", "moedas"):
        o = np.zeros(int(0.9*SR))
        if nome == "caixa": _por(o, sino(hz(96), 0.8, 0.8), 0); _por(o, wood(0.5), 0)
        rng = np.random.default_rng(11)
        for k in range(7):
            _por(o, sino(rng.uniform(2800, 4200), 0.25, 0.35), int((0.08 + k*0.055 + rng.uniform(0, 0.02)) * SR))
        return o
    if nome == "tique":
        t = _t(0.03); return np.sin(2*np.pi*2400*t) * np.exp(-t/0.006)
    if nome in ("digita", "clique"):
        t = _t(0.04); r = _ruido(0.04, 9 if nome == "digita" else 13)
        return _bp(r, 1500, 6000) * np.exp(-t/0.006) * (0.8 if nome == "digita" else 1.0) + np.sin(2*np.pi*900*t)*np.exp(-t/0.004)*0.4
    if nome == "alarme":
        d = 0.9; t = _t(d); f = np.where((t * 5) % 1 < 0.5, 880, 660)
        x = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)); return _lp(x, 3000) * 0.35 * np.minimum(1, (d - t)/0.05)
    if nome == "fanfarra":
        o = np.zeros(int(1.2*SR))
        for k, m in enumerate([72, 76, 79, 84]):
            dd = 0.6 if k == 3 else 0.14
            x = synth(hz(m), dd, 0.5, brilho=5000) + synth(hz(m-12), dd, 0.3, brilho=3000)
            _por(o, x, int(k * 0.11 * SR))
        _por(o, caixa_bat(0.5), int(0.33*SR)); return o
    if nome == "rebobina":
        d = 0.7; t = _t(d)
        f = 300 * (12) ** (t / d) * (1 + 0.08*np.sin(2*np.pi*31*t))
        x = 0.5*np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)) + 0.4*_bp(_ruido(d, 4), 2000, 9000)
        return _lp(x, 6000) * np.minimum(1, t/0.02) * np.minimum(1, (d - t)/0.03) * 0.6
    if nome == "boom":
        d = 1.2; t = _t(d)
        return (np.sin(2*np.pi*np.cumsum(35+80*np.exp(-t/0.1))/SR) * np.exp(-t/0.35) + 0.8*_lp(_ruido(d, 2), 900) * np.exp(-t/0.25)) * 0.9
    if nome == "grilos":
        d = 1.6; t = _t(d); o = np.sin(2*np.pi*4300*t) * ((t * 16) % 1 < 0.35) * (((t*1.6) % 1) < 0.5)
        return _lp(o, 6000) * 0.25
    if nome == "yay":
        # "yay" de multidão sintético: muitas vozes formantes "ei" subindo
        d = 1.1; t = _t(d); rng = np.random.default_rng(21); o = np.zeros(len(t))
        for k in range(14):
            f0 = rng.uniform(180, 420); f = f0 * (1 + 0.35 * np.minimum(1, t/0.25)) * (1 + 0.01*np.sin(2*np.pi*6*t + k))
            fonte = np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))
            v = _bp(fonte, 500, 900) + 0.7*_bp(fonte, 1900, 2600)
            o += np.roll(v, int(rng.uniform(0, 0.08)*SR))
        return o / 14 * np.minimum(1, t/0.06) * np.exp(-np.maximum(0, t-0.5)/0.25) * 2.0
    raise ValueError(f"efeito desconhecido: {nome}")

def efeitos(saida, fim, eventos, ganho_db=-6.0):
    ev = json.load(open(eventos)) if isinstance(eventos, str) else eventos
    buf = np.zeros(int(fim * SR) + 2 * SR); cache = {}
    for e in ev:
        if e["s"] not in cache:
            x = sfx(e["s"]); cache[e["s"]] = x / (np.max(np.abs(x)) + 1e-9)
        _por(buf, cache[e["s"]] * e.get("v", 1.0) * 10 ** (ganho_db / 20), int(e["t"] * SR))
    _gravar(saida, buf[:int(fim * SR)])

# ---------------------------------------------------------------- utilitários
def _ler(arq, fim):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(p.stdout, np.float32).astype(np.float64); n = int(fim * SR)
    return np.pad(x, (0, max(0, n - len(x))))[:n]

def _gravar(saida, x):
    x = np.clip(x, -0.98, 0.98).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k", saida],
                   input=x.tobytes(), check=True)

def masterizar(mp4, saida=None, alvo=-14.0, pico=-1.0):
    """Normaliza o áudio do vídeo renderizado para -14 LUFS / -1 dBTP (copia o vídeo sem recodificar)."""
    import os
    saida = saida or mp4; tmp = mp4 + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-c:v", "copy", "-af", f"loudnorm=I={alvo}:TP={pico}:LRA=11,aresample=48000",
                    "-c:a", "aac", "-b:a", "192k", tmp], check=True)
    os.replace(tmp, saida)

def amostras(pasta):
    """Grava cada efeito e 6 s de cada trecho de música para ouvir."""
    import os; os.makedirs(pasta, exist_ok=True)
    for n in ["pop", "plim", "whoosh", "bonk", "ding", "sino", "caixa", "moedas", "tique", "digita", "clique", "alarme", "fanfarra", "rebobina", "boom", "grilos", "yay"]:
        x = sfx(n); _gravar(f"{pasta}/sfx_{n}.mp3", x / np.max(np.abs(x)) * 0.8)
    for t in TIPOS:
        x = trecho(t, 8.0); _gravar(f"{pasta}/musica_{t}.mp3", x / np.max(np.abs(x)) * 0.8)

if __name__ == "__main__":
    # python3 sons.py amostras PASTA  |  python3 sons.py master VIDEO.mp4
    if len(sys.argv) > 2 and sys.argv[1] == "master": masterizar(sys.argv[2])
    else: amostras(sys.argv[-1] if len(sys.argv) > 1 else "amostras-sons")
