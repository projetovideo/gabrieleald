# Vozes do episódio no Chatterbox (placa de vídeo). Timbre de cada papel = a voz Kokoro do canal (roteiro/ref/PAPEL.wav,
# sintética; ninguém real é clonado). Depois: voz.py montar + tempos do kit. Uso: python roteiro/gerar_voz.py [ids...]
import json, os, re, sys, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.cuda.set_per_process_memory_fraction(0.75)          # teto de ~9 GB dos 12 GB da placa
m = ChatterboxTTS.from_pretrained(device="cuda")
#            exagero, cfg (menor = mais solto), temperatura
PAPEIS = {"narrador": (0.9, 0.35, 0.85), "day": (0.9, 0.35, 0.8), "rewind": (0.85, 0.35, 0.85), "mom": (0.9, 0.35, 0.8),
          "granny": (0.8, 0.4, 0.8), "mia": (0.85, 0.35, 0.85), "oops": (0.95, 0.3, 0.85), "glitch": (0.95, 0.3, 0.85),
          "inverted": (0.85, 0.35, 0.85), "dad": (0.8, 0.4, 0.8),
          "speedy": (0.95, 0.3, 0.85), "golem": (0.85, 0.4, 0.8), "king": (0.95, 0.3, 0.85), "lag": (0.6, 0.5, 0.7),
          "ghost": (0.9, 0.35, 0.85), "banhammer": (0.5, 0.5, 0.7), "tiny": (0.7, 0.4, 0.8), "echo": (0.9, 0.35, 0.85),
          "giant": (0.7, 0.4, 0.8), "guardian": (0.75, 0.4, 0.8), "nugget": (0.9, 0.35, 0.85), "tinyinv": (0.85, 0.35, 0.85), "gigoops": (0.85, 0.35, 0.85)}
REF = {"day": "narrador", "speedy": "oops", "golem": "dad", "king": "inverted", "lag": "glitch", "ghost": "mia", "banhammer": "dad", "tiny": "mia", "echo": "inverted", "giant": "mom", "guardian": "dad", "nugget": "mia", "tinyinv": "inverted", "gigoops": "oops"}
so = set(sys.argv[1:]); os.makedirs("roteiro/vozes", exist_ok=True)
for f in json.load(open("roteiro/falas.json", encoding="utf-8")):
    out = f"roteiro/vozes/{f['id']}.wav"
    if (so and f["id"] not in so) or (not so and os.path.exists(out)): continue
    e, c, tp = PAPEIS[f["papel"]]
    ref = f"roteiro/ref/{REF.get(f['papel'], f['papel'])}.wav"
    txt = re.sub(r"\b[A-Z][A-Z']+\b", lambda k: k.group().capitalize(), f["texto"])   # caixa alta vira ênfase na legenda, não sigla
    torch.manual_seed(f.get("seed", 3))
    w = m.generate(txt, audio_prompt_path=ref, exaggeration=f.get("exag", e), cfg_weight=c, temperature=tp)
    ta.save(out, w, m.sr); print(f["id"], round(w.shape[-1] / m.sr, 2), flush=True)
print("pico da placa:", round(torch.cuda.max_memory_allocated() / 2**30, 2), "GB")
