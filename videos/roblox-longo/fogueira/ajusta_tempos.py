import json,subprocess,shutil,os,sys
le=lambda p:json.load(open(p,encoding="utf-8"))
A="roteiro/cand/l208-antes.wav"; assert not os.path.exists(A),"já rodou"
shutil.copy("roteiro/vozes/l208.wav",A); shutil.copy("roteiro/tempos.json","roteiro/cand/tempos-antes.json"); o0=le("roteiro/offsets.json")
subprocess.run(["ffmpeg","-v","error","-y","-i",A,"-t","1.5","-af","afade=t=out:st=1.42:d=0.08","roteiro/vozes/l208.wav"],check=True)
subprocess.run([sys.executable,"roteiro/voz_ep.py","montar","roteiro/falas.json"],check=True)
o1=le("roteiro/offsets.json"); k=next(x for x in o0 if isinstance(o0[x],dict)); T=le("roteiro/tempos.json")
fix={"l208":[0,.38,.7,.92],"l090":[0.02,.22,.7,1.55,1.68,2.16],"l218":[0,.3,.52,.72,1.6,1.84,2.12,2.32,2.52],"l255":[.12,.38,.8,1.12,1.6,1.9],"l242":[.1,1.0],"l243":[.02,.2,.35,.58,.7]}
for f in T:
    d=o1[k][f["id"]]-o0[k][f["id"]]; f["t0"]=round(f["t0"]+d,3)
    for w in f["palavras"]: w["t"]=round(w["t"]+d,3)
    if f["id"] in fix:
        assert len(fix[f["id"]])==len(f["palavras"]),f
        for w,t in zip(f["palavras"],fix[f["id"]]): w["t"]=round(o1[k][f["id"]]+t,3)
ant=-1
for f in T:
    for w in f["palavras"]:
        if w["t"]<ant: print("fora de ordem",f["id"],w,ant)
        ant=w["t"]
json.dump(T,open("roteiro/tempos.json","w",encoding="utf-8"),ensure_ascii=False); print("total",o1["total"],"antes",o0["total"])
