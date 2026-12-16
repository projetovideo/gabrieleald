import sys, numpy as np, librosa, json
out={}
for v in sys.argv[1:]:
    y, sr = librosa.load("voz_"+v+".wav", sr=16000)
    f0, vf, vp = librosa.pyin(y, fmin=70, fmax=600, sr=sr, frame_length=1024, hop_length=320)
    t = librosa.times_like(f0, sr=sr, hop_length=320)
    ok = vf & (vp > 0.5)
    f = f0[ok]
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=320)[0]
    db = 20*np.log10(rms+1e-6)
    out[v] = {"t": t[ok].round(2).tolist(), "f0": f.round(1).tolist()}
    print(v, "f0 mediana %.0f Hz, p10 %.0f, p90 %.0f, voz %.0f%% do tempo; ruído de fundo (p10 rms) %.1f dB, p90 %.1f dB" % (np.median(f), np.percentile(f,10), np.percentile(f,90), 100*ok.mean(), np.percentile(db,10), np.percentile(db,90)), flush=True)
json.dump(out, open("f0_voz.json","w"))
