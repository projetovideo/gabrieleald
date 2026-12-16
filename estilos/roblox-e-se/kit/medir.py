# Mede um vídeo vertical contra os alvos do estilo "What If… Roblox" (medidos nas 9 referências).
# Uso:  python3 medir.py VIDEO.mp4 [palavras.json] [--saida relatorio.json] [--quadro primeiro.jpg]
#   palavras.json: transcrição com tempos ({"palavras":[{"w","s","e"}]}); sem ela, o faster-whisper transcreve.
# O que mede (as 4 diferenças que separam um vídeo que trava de um que viraliza):
#   1. ritmo: acontecimentos visuais por 10 s (cortes, zooms de repente, troca de expressão): scene_score > 0,10
#   2. cortes por 10 s (scene_score > 0,30)
#   3. som entre as falas: quanto o volume médio cai nos intervalos ≥ 0,25 s entre palavras (o "buraco")
#   4. loudness integrado e pico; o primeiro quadro é salvo para conferir o tamanho do rosto
# Rosto grande (tempo em close e tamanho no 1º quadro) vem do plano de cenas: veja kit.Video.relatorio_rosto().
import json, os, re, subprocess, sys, tempfile
import numpy as np

ALVOS = {  # faixa das referências (mín. aceitável, típico)
    "eventos_10s": (13.0, 16.0),
    "cortes_10s": (6.5, 8.0),
    "queda_mediana_db": (None, 8.5),     # máximo aceitável (referências: 5,0–10,6; típico 7,5)
    "queda_p90_db": (None, 16.0),
    "lufs": (-15.0, -13.0),
}

def _sinais(mp4, tmp):
    sc = os.path.join(tmp, "scene.txt")
    subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-filter_complex",
                    f"[0:v]scale=180:320,select='gte(scene,0)',metadata=print:key=lavfi.scene_score:file={sc}", "-f", "null", "-"], check=True)
    t, out = None, []
    for l in open(sc):
        m = re.search(r"pts_time:([\d.]+)", l)
        if m: t = float(m.group(1)); continue
        m = re.search(r"scene_score=([\d.]+)", l)
        if m and t is not None: out.append((t, float(m.group(1))))
    return out

def _conta(sc, lim, sep=0.2):
    ev, ult = [], -9
    for t, s in sc:
        if s > lim and t - ult > sep: ev.append(t); ult = t
    return ev

def _audio(mp4, sr=16000):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32), sr

def _palavras(mp4, arq):
    if arq:
        d = json.load(open(arq))
        if isinstance(d, dict): return [(w["s"], w["e"]) for w in d["palavras"]]
        # tempos.json do kit: só início; fim ≈ início da próxima palavra da mesma fala
        out = []
        for f in d:
            ws = f["palavras"]
            for k, w in enumerate(ws): out.append((w["t"], ws[k+1]["t"] if k + 1 < len(ws) else w["t"] + 0.35))
        return out
    from faster_whisper import WhisperModel
    a, sr = _audio(mp4)
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(a, word_timestamps=True, beam_size=5)
    return [(w.start, w.end) for s in segs for w in s.words]

def _quedas(a, sr, pal):
    h = int(0.05 * sr); n = len(a) // h
    rms = np.sqrt(np.mean(a[:n*h].reshape(n, h) ** 2, axis=1) + 1e-10)
    db = 20 * np.log10(rms)
    k = 4; db = np.convolve(db, np.ones(k) / k, "same")           # janela de 200 ms
    fala = [db[int(s/0.05):max(int(s/0.05)+1, int(e/0.05))] for s, e in pal]
    nivel = float(np.median(np.concatenate(fala))) if fala else float(np.median(db))
    quedas = []
    for (s0, e0), (s1, e1) in zip(pal, pal[1:]):
        if s1 - e0 >= 0.25:                                       # intervalo entre frases/palavras
            seg = db[int(e0/0.05)+1:int(s1/0.05)]
            if len(seg): quedas.append((round(e0, 2), round(s1 - e0, 2), round(nivel - float(seg.mean()), 1)))
    return nivel, quedas

def _lufs(mp4):
    o = subprocess.run(["ffmpeg", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = re.findall(r"I:\s+(-?[\d.]+) LUFS", o); p = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", o)
    return (float(i[-1]) if i else None), (float(p[-1]) if p else None)

def medir(mp4, palavras=None, quadro=None):
    with tempfile.TemporaryDirectory() as tmp:
        sc = _sinais(mp4, tmp)
    dur = sc[-1][0] if sc else 1
    ev, ct = _conta(sc, 0.10), _conta(sc, 0.30)
    a, sr = _audio(mp4); pal = _palavras(mp4, palavras)
    nivel, quedas = _quedas(a, sr, pal)
    qs = [q[2] for q in quedas]
    lufs, pico = _lufs(mp4)
    if quadro: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-frames:v", "1", quadro], check=True)
    # ritmo por janela de 10 s (para achar trechos parados)
    jan = [sum(1 for t in ev if k <= t < k + 10) for k in range(0, int(dur), 10)]
    r = {"video": os.path.basename(mp4), "duracao": round(dur, 2),
         "eventos_10s": round(len(ev) / dur * 10, 1), "eventos_por_janela_10s": jan,
         "cortes_10s": round(len(ct) / dur * 10, 1), "plano_medio_s": round(dur / max(1, len(ct) + 1), 2),
         "palavras": len(pal), "ppm": round(len(pal) / dur * 60),
         "queda_mediana_db": round(float(np.median(qs)), 1) if qs else None,
         "queda_p90_db": round(float(np.percentile(qs, 90)), 1) if qs else None,
         "quedas_acima_10db_pct": round(100 * sum(q > 10 for q in qs) / len(qs)) if qs else None,
         "piores_quedas": sorted(quedas, key=lambda q: -q[2])[:5],
         "lufs": lufs, "pico_dbfs": pico}
    return r

def avaliar(r):
    linhas = []
    for k, (mn, tip) in ALVOS.items():
        v = r.get(k)
        if v is None: continue
        if k.startswith("queda"):
            ok = v <= tip; alvo = f"≤ {tip}"
        elif k == "lufs":
            ok = mn <= v <= tip; alvo = f"{mn} a {tip}"
        else:
            ok = v >= mn; alvo = f"≥ {mn} (típico {tip})"
        linhas.append(f"{'OK ' if ok else 'BAIXO' if not k.startswith('queda') else 'ALTO '}  {k}: {v}  (alvo {alvo})")
    if any(j < 10 for j in r["eventos_por_janela_10s"][:-1]):
        linhas.append(f"ATENÇÃO  janela de 10 s com menos de 10 acontecimentos: {r['eventos_por_janela_10s']}")
    return "\n".join(linhas)

if __name__ == "__main__":
    args = sys.argv[1:]; saida = quadro = None
    if "--saida" in args: i = args.index("--saida"); saida = args[i+1]; del args[i:i+2]
    if "--quadro" in args: i = args.index("--quadro"); quadro = args[i+1]; del args[i:i+2]
    r = medir(args[0], args[1] if len(args) > 1 else None, quadro)
    print(json.dumps(r, ensure_ascii=False)); print(avaliar(r))
    if saida: json.dump(r, open(saida, "w"), ensure_ascii=False, indent=1)
