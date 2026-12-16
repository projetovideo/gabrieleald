# Demo: vídeo 2D com uma cena 3D "dentro do jogo" no meio (o 3D vem de videos/roblox-longo/prototipo-3d).
# Vozes: teste C (Chatterbox) em ../teste-voz/C-demo/d01..d07.wav. As falas do trecho 3D caem nos tempos do clipe.
import os, sys, json, subprocess, soundfile as sf, numpy as np
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "estilos", "roblox-longo", "kit")))
from longo import VideoLongo, S16, K
import sons
VOZ = "../teste-voz/C-demo"
def le(i):
    y, sr = sf.read(f"{VOZ}/d{i:02d}.wav"); y = y if y.ndim == 1 else y.mean(1)
    k = np.where(np.abs(y) > 0.01)[0]; return y[max(0, k[0]-200):k[-1]+800], sr
F = {i: le(i) for i in range(1, 8)}; SR = F[1][1]; dur = {i: len(F[i][0]) / SR for i in F}
CLIP = 7.5                                   # duração do clipe 3D; pulo 1 em 1,6 s, pulo 2 em 3,9 s, pouso em 5,0 s
t = {1: 0.15}; t[2] = t[1] + dur[1] + 0.3
T3 = t[2] + dur[2] + 0.15                    # entra o jogo
t[3] = T3 + 0.1; t[4] = max(T3 + 2.75, t[3] + dur[3] + 0.1); t[5] = max(T3 + 4.95, t[4] + dur[4] + 0.03)
t[6] = max(T3 + CLIP + 0.1, t[5] + dur[5] + 0.1); t[7] = t[6] + dur[6] + 0.3
FIM = t[7] + dur[7] + 0.9
buf = np.zeros(int(FIM * SR) + SR)
for i, (y, _) in F.items(): a = int(t[i] * SR); buf[a:a + len(y)] += y
sf.write("assets/voice/narracao.wav", buf, SR)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "assets/voice/narracao.wav", "-af", "loudnorm=I=-16:TP=-1.5", "-b:a", "192k", "assets/voice/narracao.mp3"], check=True)

TXT = json.load(open("../teste-voz/falas-demo.json", encoding="utf-8"))
v = VideoLongo("demo 2D+3D", FIM, [])
def legenda(i, n=3):     # sem whisper: blocos de ~3 palavras repartidos pela duração da fala
    pal = TXT[i-1]["texto"].split(); blocos = [" ".join(pal[k:k+n]) for k in range(0, len(pal), n)]
    for j, b in enumerate(blocos): v.legenda(b, t[i] + dur[i]*j/len(blocos), t[i] + dur[i]*(j+1)/len(blocos), forte=b.isupper(), y=770)
for i in range(1, 8): legenda(i)
# 1 · a pergunta: a cidade toda vira obby
c = v.cena("c1", 0, t[2] - 0.05, S16.fachada())
r = c.boneco("rewind", 0, t[2], x=960, y=1010, h=760, expr="espanto", entrada="pop")
c.onomatopeia("OBBY?!", t[1] + dur[1]*0.6, 1440, 300, rot=8)
# 2 · pega o tablet e aperta PLAY (close com tablet, flash e zoom no PLAY)
c = v.cena("c2", t[2] - 0.05, T3, S16.quarto(True))
c.rosto("rewind", t[2] - 0.05, T3, x=960, y=640, h=1150, expr="feliz", segura="tablet")
c.flash(T3 - 0.18, "#FFFFFF", 0.9); c.pulo_zoom(T3 - 0.3, 1.25); c.som(T3 - 0.2, "whoosh")
# 3 · DENTRO DO JOGO: o clipe 3D inteiro
c = v.cena("c3", T3, T3 + CLIP, S16.tela("#000"), zoom=0)
c.html.append(f'<video id="obby3d" class="clip" src="assets/3d/obby.mp4" muted playsinline data-start="0" data-duration="{CLIP}" '
              f'data-track-index="9" data-media-start="0" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:2"></video>')
c.som(T3 + 1.6, "whoosh", 0.6); c.som(T3 + 2.6, "pop", 0.6); c.som(T3 + 3.9, "whoosh", 0.6); c.som(T3 + 5.0, "fanfarra", 0.8)
# 4 · Granny vendo na TV, comemorando
c = v.cena("c4", T3 + CLIP, t[7] - 0.1, S16.sala())
c.boneco("granny", T3 + CLIP, t[7], x=960, y=1010, h=760, expr="estrela")
c.som(t[6], "yay", 0.7)
# 5 · close do Rewind: "Too easy"
c = v.cena("c5", t[7] - 0.1, FIM, S16.raios("#19C2C2", "#13A3A3"))
c.rosto("rewind", t[7] - 0.1, FIM, x=960, y=640, h=1150, expr="confiante")
v.gravar(".")
sons.musica("assets/audio/musica.mp3", FIM, [(0, T3, "misterio"), (T3, T3 + CLIP, "tenso"), (T3 + CLIP, FIM, "alegre")], voz="assets/voice/narracao.mp3", abaixo_db=10, duck_db=3)
sons.efeitos("assets/audio/efeitos.mp3", FIM, "roteiro/eventos_som.json")
print("fim", round(FIM, 2), "3D em", round(T3, 2))
