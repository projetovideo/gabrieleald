# Teste C: Chatterbox na placa de vídeo. Timbre de cada papel = a nossa voz do Kokoro (ref/PAPEL.wav, sintética,
# nenhuma pessoa real clonada); a emoção vem do modelo (exaggeration). Uso: python chatter.py falas.json saida/
import json, os, sys, torch, torchaudio as ta
from chatterbox.tts import ChatterboxTTS
torch.cuda.set_per_process_memory_fraction(0.75)   # teto de ~9 GB dos 12 GB da RTX 3060
m = ChatterboxTTS.from_pretrained(device="cuda")
#            exagero, cfg (menor = fala mais solta e dramática), temperatura
PAPEIS = {"narrador": (0.7, 0.4, 0.8), "rewind": (0.85, 0.35, 0.85), "mom": (0.95, 0.3, 0.85), "granny": (0.9, 0.35, 0.85)}
falas = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
for f in falas:
    e, c, tp = PAPEIS[f["papel"]]
    torch.manual_seed(f.get("seed", 3))
    w = m.generate(f["texto"], audio_prompt_path=f"ref/{f['papel']}.wav", exaggeration=f.get("exag", e), cfg_weight=f.get("cfg", c), temperature=tp)
    ta.save(f"{out}/{f['id']}.wav", w, m.sr); print(f["id"], round(w.shape[-1] / m.sr, 2), "s", flush=True)
print("pico de memória da placa:", round(torch.cuda.max_memory_allocated() / 2**30, 2), "GB")
