# Trilha contínua por capítulo + efeitos (kit sons.py). Rode da pasta do vídeo depois de montar.py.
import json, os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "estilos", "roblox-e-se", "kit")))
import sons
T = json.load(open("roteiro/tempos.json", encoding="utf-8")); caps = json.load(open("roteiro/capitulos.json", encoding="utf-8"))
FIM = round(json.load(open("roteiro/offsets.json"))["total"] + 1.1, 2)
CLIMA = ["misterio", "alegre", "alegre2", "alegre3", "tenso", "misterio", "alegre", "misterio", "tenso", "misterio", "alegre2", "tenso", "final"]
ini = [T[c["primeira"] - 1]["t0"] - (0 if i == 0 else 0.3) for i, c in enumerate(caps)]
trechos = [(max(0, a), (ini[i + 1] if i + 1 < len(ini) else FIM), CLIMA[i]) for i, a in enumerate(ini)]
sons.musica("assets/audio/musica.mp3", FIM, trechos, voz="assets/voice/narracao.mp3", abaixo_db=10, duck_db=3)
assert len(CLIMA) == len(caps), (len(CLIMA), len(caps))
sons.efeitos("assets/audio/efeitos.mp3", FIM, [e for e in json.load(open("roteiro/eventos_som.json")) if 0 <= e["t"] < FIM - 0.5])
print("som ok", FIM, [(round(a), c) for a, _, c in trechos])
