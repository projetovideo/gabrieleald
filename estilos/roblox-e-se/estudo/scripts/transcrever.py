import json, sys, os, subprocess, numpy as np
from faster_whisper import WhisperModel
src, out = sys.argv[1], sys.argv[2]
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4)
os.makedirs(out, exist_ok=True)
for f in sorted(os.listdir(src)):
    if not f.endswith(".mp4"): continue
    vid = f[:-4]; dest = os.path.join(out, vid + ".json")
    if os.path.exists(dest): continue
    pcm = subprocess.run(["ffmpeg","-v","error","-i",os.path.join(src, f),"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    segs, info = m.transcribe(audio, word_timestamps=True, vad_filter=False, beam_size=5)
    words = []
    for s in segs:
        for w in s.words: words.append({"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)})
    json.dump({"video": vid, "duracao": info.duration, "palavras": words}, open(dest, "w"), ensure_ascii=False, indent=0)
    print("ok", vid, len(words), flush=True)
