# Encurta silêncio DENTRO das falas (> 0,34 s vira 0,24 s). Lê roteiro/vozes-boas, grava em roteiro/vozes. Rode no .venv-voz.
import glob, os, subprocess, numpy as np, wave
tot = 0; R = 24000
for f in sorted(glob.glob("roteiro/vozes-boas/l*.wav")):
    x = np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(R),"-f","s16le","-"],capture_output=True,check=True).stdout, np.int16).astype(np.float32)/32768
    q = R//50; on = np.array([np.sqrt((x[k:k+q]**2).mean()) > .010 for k in range(0, len(x), q)]); idx = np.flatnonzero(on)
    if not len(idx): print("muda", f); continue
    out, a = [], max(0, idx[0]-2)
    for i, j in zip(idx, idx[1:]):
        if j-i > 17:   # corta o miolo, guarda 0,14 s depois da palavra e 0,10 s antes da próxima
            out.append((a, i+7)); a = j-5
    out.append((a, idx[-1]+6)); ps = []
    for s, e in out:
        y = x[s*q:e*q].copy(); n = min(120, len(y)//4); y[:n] *= np.linspace(0,1,n); y[-n:] *= np.linspace(1,0,n); ps.append(y)
    y = np.concatenate(ps); tot += (len(x)-len(y))/R
    w = wave.open("roteiro/vozes/"+os.path.basename(f), "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((y*32767).astype(np.int16).tobytes()); w.close()
print("segundos tirados", round(tot,1))
