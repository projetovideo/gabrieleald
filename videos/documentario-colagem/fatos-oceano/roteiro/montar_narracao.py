# Junta as falas em assets/voice/narracao.wav e grava roteiro/tempos.json
# (início de cada fala e o tempo de cada palavra da legenda, alinhado pelo Whisper).
import json, subprocess, sys, numpy as np, soundfile as sf, re
from faster_whisper import WhisperModel
falas = json.load(open("roteiro/falas.json"))
PAUSA = {"l04": 0.3, "l05": 0.35, "l08": 0.35, "l10": 0.3, "l11": 0.6, "l12": 0.35, "l13": 0.35, "l16": 0.5}   # pausas maiores antes destas falas
SR = 24000
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=4)
partes, t, saida = [], 0.35, []
partes.append(np.zeros(int(SR*0.35), np.float32))
for i, f in enumerate(falas):
    a, sr = sf.read(f"assets/voice/{f['id']}.wav", dtype="float32")
    assert sr == SR
    if a.ndim > 1: a = a.mean(1)
    if i: 
        p = PAUSA.get(f["id"], 0.18)
        partes.append(np.zeros(int(SR*p), np.float32)); t += p
    a16 = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",f"assets/voice/{f['id']}.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(a16,np.float32), language="pt", word_timestamps=True, beam_size=5, initial_prompt=f["fala"])
    ww = [w for s in segs for w in s.words]
    # mapa por posição relativa nos caracteres: palavra k da legenda -> palavra do whisper na mesma fração
    leg = f["legenda"].split()
    tot_w = sum(len(w.word.strip()) for w in ww) or 1
    acc, marks = 0, []
    for w in ww:
        marks.append((acc/tot_w, w.start, w.end)); acc += len(w.word.strip())
    tot_l = sum(len(x) for x in leg); acc = 0; pal = []
    for x in leg:
        fr = acc/tot_l; acc += len(x)
        # palavra do whisper com fração mais próxima
        j = min(range(len(marks)), key=lambda k: abs(marks[k][0]-fr))
        pal.append({"w": x, "t": round(t + marks[j][1], 3)})
    for k in range(1, len(pal)):   # garante ordem crescente
        if pal[k]["t"] < pal[k-1]["t"]: pal[k]["t"] = pal[k-1]["t"]
    saida.append({"id": f["id"], "ini": round(t,3), "fim": round(t+len(a)/SR,3), "whisper": [[w.word.strip(), round(t+w.start,3), round(t+w.end,3)] for w in ww], "palavras": pal})
    print(f["id"], round(t,2), "|", " ".join(x[0] for x in saida[-1]["whisper"]), flush=True)
    partes.append(a); t += len(a)/SR
partes.append(np.zeros(int(SR*1.2), np.float32))
sf.write("assets/voice/narracao.wav", np.concatenate(partes), SR)
json.dump(saida, open("roteiro/tempos.json","w"), ensure_ascii=False, indent=1)
print("total", round(t+1.2,2))
subprocess.run(["ffmpeg","-nostdin","-v","error","-y","-i","assets/voice/narracao.wav","-af","loudnorm=I=-16:TP=-1.5","-ar","48000","-c:a","libmp3lame","-b:a","192k","assets/voice/narracao.mp3"],check=True)
