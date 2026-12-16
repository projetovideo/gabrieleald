# Narração do estilo "What If… Roblox": uma só voz (Chatterbox, voz padrão) atuando todos os papéis.
# Passo 1 (precisa do /opt/vozenv, com o Chatterbox):
#   /opt/vozenv/bin/python voz.py gerar roteiro/falas.json
# Passo 2 (python3 do sistema, com faster-whisper): confere o texto e tira o tempo de cada palavra
#   python3 voz.py tempos roteiro/falas.json
# Rode de dentro da pasta do vídeo. falas.json: [{"id":"l01","papel":"narrador","texto":"...","pausa":0.4,"seed":7}, ...]
# Saídas: roteiro/vozes/<id>.wav (bruto) e <id>_p.wav (atuado), assets/voice/narracao.mp3, roteiro/offsets.json, roteiro/tempos.json
import json, os, re, subprocess, sys

# papel: (exaggeration, cfg_weight, filtro ffmpeg). A tabela vem da SKILL.md do estilo.
PAPEIS = {
    "narrador":   (0.65, 0.35, "rubberband=tempo=1.10"),
    "day":        (0.80, 0.30, "rubberband=tempo=1.05"),
    "cta":        (0.75, 0.35, "rubberband=tempo=1.08"),
    "crianca":    (0.95, 0.30, "rubberband=pitch=1.5:tempo=1.1:formant=shifted"),
    "mae":        (0.55, 0.50, "rubberband=pitch=1.26:tempo=1.05:formant=shifted"),
    "vovo":       (0.60, 0.45, "rubberband=pitch=1.3:tempo=0.97:formant=shifted,vibrato=f=5.5:d=0.12"),
    "autoridade": (0.60, 0.40, "rubberband=pitch=0.94:tempo=1.05"),
    "sistema":    (0.30, 0.50, "rubberband=pitch=0.9,aecho=0.8:0.6:12:0.5"),
}
# Elenco do canal RewindKid: Kokoro (Apache 2.0), uma voz nativa por personagem e SEM mudança de tom.
# A mudança de tom (rubberband) era a causa do som robótico: DNSMOS SIG 2,86 com ela × 3,2–3,5 sem.
# Vozes escolhidas por DNSMOS (P808) entre candidatas de cada papel. papel: (voz Kokoro, velocidade, filtro ffmpeg)
KOKORO = {
    "narrador": ("am_liam", 1.10, ""),
    "day":      ("am_liam", 1.05, ""),
    "cta":      ("am_liam", 1.08, ""),
    "rewind":   ("am_puck", 1.10, ""),
    "inverted": ("am_fenrir", 1.0, ""),
    "oops":     ("bm_daniel", 1.05, ""),
    "glitch":   ("af_kore", 1.15, ""),
    "mom":      ("af_alloy", 1.0, ""),
    "dad":      ("am_adam", 0.95, ""),
    "granny":   ("bf_isabella", 0.95, ""),
    "mia":      ("af_heart", 1.05, ""),
    "server":   ("am_onyx", 0.95, "aecho=0.8:0.6:12:0.5"),
}
CORTA = "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse"

def _ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)
def _dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)

def gerar(arq, so=None):
    import torch
    torch.set_num_threads(os.cpu_count() or 4)
    falas = json.load(open(arq, encoding="utf-8")); os.makedirs("roteiro/vozes", exist_ok=True)
    m, kp = None, {}
    for f in falas:
        bruto = f"roteiro/vozes/{f['id']}.wav"
        if (so and f["id"] not in so) or (not so and os.path.exists(bruto)): continue
        if f["papel"] in KOKORO:
            import numpy as np, soundfile as sf
            from kokoro import KPipeline
            voz, vel, _ = KOKORO[f["papel"]]
            lang = "b" if voz.startswith("b") else "a"
            if lang not in kp: kp[lang] = KPipeline(lang_code=lang)
            # o Kokoro soletra palavra toda em maiúscula como sigla ("ADMIN" → A-D-M-I-N); a legenda continua em caixa alta
            txt = re.sub(r"\b[A-Z][A-Z']+\b", lambda m: m.group().capitalize(), f["texto"])
            y = np.concatenate([a.numpy() for _, _, a in kp[lang](txt, voice=f.get("voz", voz), speed=f.get("vel", vel))])
            sf.write(bruto, y, 24000); print("voz", f["id"], flush=True); continue
        if m is None:
            import torchaudio as ta
            from chatterbox.tts import ChatterboxTTS
            m = ChatterboxTTS.from_pretrained(device="cpu")
        e, c, _ = PAPEIS[f["papel"]]
        torch.manual_seed(f.get("seed", 7))
        w = m.generate(f["texto"], exaggeration=f.get("exag", e), cfg_weight=f.get("cfg", c))
        ta.save(bruto, w, m.sr); print("voz", f["id"], flush=True)
    montar(arq)

def montar(arq):
    falas = json.load(open(arq, encoding="utf-8")); os.makedirs("assets/voice", exist_ok=True)
    lista, offs, t = [], {}, 0.0
    for f in falas:
        filtro = f.get("filtro", (KOKORO.get(f["papel"]) or PAPEIS[f["papel"]])[2])
        p = f"roteiro/vozes/{f['id']}_p.wav"
        _ff("-i", f"roteiro/vozes/{f['id']}.wav", "-af", CORTA + ("," + filtro if filtro else ""), "-ar", "44100", "-ac", "1", p)
        offs[f["id"]] = round(t, 3); t += _dur(p)
        lista.append(p)
        pausa = f.get("pausa", 0.4)
        s = f"roteiro/vozes/sil_{int(pausa*1000)}.wav"
        if not os.path.exists(s): _ff("-f", "lavfi", "-i", "anullsrc=r=44100:cl=mono", "-t", str(pausa), s)
        lista.append(s); t += pausa
    open("roteiro/vozes/lista.txt", "w").write("".join(f"file '{os.path.basename(x)}'\n" for x in lista))
    _ff("-f", "concat", "-safe", "0", "-i", "roteiro/vozes/lista.txt", "-af", "loudnorm=I=-14.5:TP=-1.5,aresample=44100",
        "-b:a", "192k", "assets/voice/narracao.mp3")
    json.dump({"offsets": offs, "total": round(t, 3)}, open("roteiro/offsets.json", "w"), indent=1)
    print("narração:", round(t, 2), "s")

def _norm(s): return re.sub(r"[^a-z0-9áéíóúâêôãõçñ ]", "", s.lower().replace("-", " ")).split()

def tempos(arq, modelo="small.en"):
    import numpy as np
    from faster_whisper import WhisperModel
    falas = json.load(open(arq, encoding="utf-8")); offs = json.load(open("roteiro/offsets.json", encoding="utf-8"))["offsets"]
    m = WhisperModel(modelo, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 4)
    out, ruins = [], []
    for f in falas:
        pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f"roteiro/vozes/{f['id']}_p.wav", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                             capture_output=True, check=True).stdout
        audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
        segs, _ = m.transcribe(audio, word_timestamps=True, beam_size=5, initial_prompt=f["texto"])
        ouvidas = [w for s in segs for w in s.words]
        escrito = f["texto"].split()
        # as palavras da legenda são as do roteiro (grafia certa); os tempos vêm do whisper, casados por posição
        ts = [w.start for w in ouvidas]
        if len(ts) != len(escrito):
            ts = [ouvidas[0].start + k * (ouvidas[-1].end - ouvidas[0].start) / len(escrito) for k in range(len(escrito))] if ouvidas else [0] * len(escrito)
        a, b = _norm(f["texto"]), _norm(" ".join(w.word for w in ouvidas))
        if a != b: ruins.append((f["id"], f["texto"], " ".join(w.word.strip() for w in ouvidas)))
        out.append({"id": f["id"], "papel": f["papel"], "t0": offs[f["id"]],
                    "palavras": [{"w": w, "t": round(offs[f["id"]] + t, 3)} for w, t in zip(escrito, ts)]})
    json.dump(out, open("roteiro/tempos.json", "w"), indent=0, ensure_ascii=False)
    for r in ruins: print("CONFIRA", r[0], "| roteiro:", r[1], "| ouvido:", r[2])
    print("tempos ok:", len(out), "falas;", len(ruins), "a conferir")

if __name__ == "__main__":
    cmd, arq = sys.argv[1], sys.argv[2]
    if cmd == "gerar": gerar(arq, ",".join(sys.argv[3:]).split(",") if len(sys.argv) > 3 else None)
    elif cmd == "montar": montar(arq)
    elif cmd == "tempos": tempos(arq)
