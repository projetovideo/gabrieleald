# Codificador aac "fast": o padrão criou um estalo de +5,8 dB em 4:11.
# A risada do Tiny (8:27) saiu embolada depois do corte e do tom 1.22. Troca só esse trecho no áudio final, sem refazer o vídeo.
import subprocess, numpy as np, os
SR = 48000; A, B = 507.35, 510.70; G = 1.273   # G: peso das 3 trilhas no áudio masterizado (medido)
def le(f, ss=0, t=None, af=None, ch=2):
    c = ["ffmpeg", "-v", "error", "-ss", str(ss)] + (["-t", str(t)] if t else []) + ["-i", f, "-vn"] + (["-af", af] if af else []) + ["-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).copy()
tudo = le("renders/fogueira.mp4"); i, n = int(A * SR), int((B - A) * SR)
novo = le("assets/audio/musica.mp3", A, B - A)[:n] + le("assets/audio/efeitos.mp3", A, B - A)[:n]
alvo = np.sqrt(np.mean(le("assets/voice/narracao.mp3", 508.05, 1.3) ** 2))
for f, t0, fim, tempo in (("vozes/l241", 507.397, 508.04, 1.06), ("cand/l242_31", 508.04, 509.62, 1.26), ("vozes/l243", 509.631, 510.69, 1.0)):
    v = le(f"roteiro/{f}.wav", af=f"rubberband=pitch=1.08:tempo={tempo}:formant=shifted")
    v = v[:int((fim - t0) * SR)]; k = 480; v[-k:] *= np.linspace(1, 0, k)[:, None]
    v *= alvo / np.sqrt(np.mean(v ** 2)); p = int((t0 - A) * SR); novo[p:p + len(v)] += v
novo = np.clip(novo * G, -10, 10); pico = np.abs(novo); novo = np.where(pico > .6, np.sign(novo) * (.6 + .22 * np.tanh((pico - .6) / .22)), novo)   # limite suave em 0,82
r = np.ones((n, 1), np.float32); k = 960; r[:k, 0] = np.linspace(0, 1, k); r[-k:, 0] = np.linspace(1, 0, k)
tudo[i:i + n] = tudo[i:i + n] * (1 - r) + novo * r
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "renders/fogueira.mp4", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-movflags", "+faststart", "renders/tmp.mp4"], input=tudo.astype(np.float32).tobytes(), check=True)
os.replace("renders/tmp.mp4", "renders/fogueira.mp4")
