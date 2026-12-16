# Refaz falas ruins com várias sementes e fica com a que o whisper ouve igual ao roteiro.
# python roteiro/repescar.py gerar ids...  (venv-chatter)   |   python roteiro/repescar.py escolher ids...  (venv-voz)
import json, os, re, sys, shutil, difflib, glob
modo, ids = sys.argv[1], sys.argv[2:]; F = {f["id"]: f for f in json.load(open("roteiro/falas.json", encoding="utf-8"))}; os.makedirs("roteiro/cand", exist_ok=True)
n = lambda s: re.sub(r"[^a-z' ]", "", s.lower()).split()
if modo == "gerar":
    import torch, torchaudio as ta
    src = open("roteiro/gerar_voz.py", encoding="utf-8").read(); exec(src[:src.index("so = set")])
    for i in ids:
        f = F[i]; e, c, tp = PAPEIS[f["papel"]]; ref = f"roteiro/ref/{REF.get(f['papel'], f['papel'])}.wav"
        txt = re.sub(r"\b[A-Z][A-Z']+\b", lambda k: k.group().capitalize(), f["texto"])
        for s, (de, dc, dt) in {11: (0, 0, 0), 21: (-.2, .1, -.1), 31: (-.35, .15, -.2), 41: (-.35, .15, -.2)}.items():
            torch.manual_seed(s); w = m.generate(txt, audio_prompt_path=ref, exaggeration=max(.35, e + de), cfg_weight=c + dc, temperature=tp + dt); ta.save(f"roteiro/cand/{i}_{s}.wav", w, m.sr)
else:
    from faster_whisper import WhisperModel
    import subprocess, numpy as np
    w = WhisperModel("small.en", device="cpu", compute_type="int8", cpu_threads=8)
    for i in ids:
        op = []
        for c in sorted(glob.glob(f"roteiro/cand/{i}_*.wav")):
            pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", c, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
            au = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768; d = len(au) / 16000
            o = " ".join(s.text.strip() for s in w.transcribe(au, beam_size=3)[0])
            op.append((round(difflib.SequenceMatcher(None, n(F[i]["texto"]), n(o)).ratio(), 2), -d, c, o))
        b = max(op); shutil.copy(b[2], f"roteiro/vozes/{i}.wav"); print(i, b[0], round(-b[1], 1), b[2][-6:-4], "|", F[i]["texto"], "|", b[3], flush=True)
