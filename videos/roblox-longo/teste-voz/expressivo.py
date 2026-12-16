# Teste B: o mesmo Kokoro, dirigido como narrador de desenho (sem baixar nada).
# Técnicas: voz misturada mais enérgica, velocidade por frase, ênfase por palavra (*palavra* = mais alta, mais aguda,
# um pouco mais lenta), tom geral mais alto, pausas curtas dentro do bloco e longas só antes do soco.
import json, os, re, subprocess, numpy as np, soundfile as sf
from kokoro import KPipeline
SR = 24000
P = KPipeline(lang_code="a")
VOZ = {"narrador": ("am_puck,am_liam", +2.0), "rewind": ("am_puck", +4.5), "mom": ("af_alloy", +1.0)}
#           papel,     texto com *ênfase*,                                                    vel,  pausa depois
FALAS = [("narrador", "What if you could *rewind* real life?",                              1.0,  0.35),
         ("narrador", "*Ten* seconds. *Any* time you want.",                                1.05, 0.30),
         ("narrador", "Spill your *juice*?",                                                1.1,  0.10),
         ("rewind",   "Rewind.",                                                            1.15, 0.25),
         ("narrador", "Say something *weird* to Mia?",                                      1.1,  0.10),
         ("rewind",   "Rewind!",                                                            1.2,  0.25),
         ("mom",      "Phone. Down. *NOW*.",                                                1.0,  0.15),
         ("rewind",   "Rewind, rewind, *rewind*!",                                          1.3,  0.40),
         ("narrador", "You'll beat Inverted Rewind in front of the *whole school*,",        1.12, 0.12),
         ("narrador", "save Granny's *big* tournament,",                                    1.12, 0.12),
         ("narrador", "and pull your best friend out from under a *giant* falling sign.",   1.1,  0.45),
         ("narrador", "But by day *five*,",                                                 0.95, 0.20),
         ("narrador", "you'll want *one* thing more than anything.",                       0.95, 0.55),
         ("narrador", "To *never* rewind again.",                                           0.82, 0.9)]

def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def tts(txt, voz, vel):
    txt = re.sub(r"\b[A-Z][A-Z']+\b", lambda m: m.group().capitalize(), txt)
    return np.concatenate([a.numpy() for _, _, a in P(txt, voice=voz, speed=vel)])
def apara(y, lim=0.01):
    i = np.where(np.abs(y) > lim)[0]; return y[max(0, i[0]-240): i[-1]+480] if len(i) else y
def tom(y, st, tmp):
    if abs(st) < 0.05: return y
    sf.write(tmp + "a.wav", y, SR)
    ff("-i", tmp + "a.wav", "-af", f"rubberband=pitch={2**(st/12):.4f}:formant=preserved", tmp + "b.wav")
    return sf.read(tmp + "b.wav")[0]

saida = []
for k, (papel, txt, vel, pausa) in enumerate(FALAS):
    voz, st = VOZ[papel]; pedacos = re.split(r"(\*[^*]+\*)", txt); y = []
    for p in pedacos:
        if not p.strip(): continue
        enf = p.startswith("*"); p = p.strip("*").strip()
        a = apara(tts(p, voz, vel * (0.9 if enf else 1.0)))
        a = tom(a, st + (2.5 if enf else 0), f"partes/{k}")
        y += [a * (1.45 if enf else 1.0), np.zeros(int(0.03 * SR))]
    y = np.concatenate(y); saida += [y, np.zeros(int(pausa * SR))]
y = np.concatenate(saida); y = y / np.abs(y).max() * 0.9
sf.write("B-expressivo-bruto.wav", y, SR)
ff("-i", "B-expressivo-bruto.wav", "-af", "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5", "-ar", "44100", "B-kokoro-dirigido.wav")
print("ok", round(len(y) / SR, 1), "s")
