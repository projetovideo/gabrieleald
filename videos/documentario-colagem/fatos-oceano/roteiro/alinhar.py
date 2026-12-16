# Alinha cada palavra da legenda ao tempo da palavra falada (difflib sobre palavras normalizadas).
import json, difflib, unicodedata, re
def n(x): return re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",x.lower()).encode("ascii","ignore").decode())
T = json.load(open("roteiro/tempos.json"))
for L in T:
    leg = [p["w"] for p in L["palavras"]]
    ws = L["whisper"]
    a, b = [n(x) for x in leg], [n(x[0]) for x in ws]
    tt = [None]*len(leg)
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if op=="equal":
            for k in range(i2-i1): tt[i1+k]=ws[j1+k][1]
        elif j2>j1:   # bloco trocado: distribui as palavras da legenda no intervalo falado
            t0, t1 = ws[j1][1], ws[j2-1][2]
            for k in range(i2-i1): tt[i1+k]= t0 + (t1-t0)*k/max(1,i2-i1)
    for k in range(len(tt)):
        if tt[k] is None: tt[k] = tt[k-1] if k else L["ini"]
        if k and tt[k] < tt[k-1]: tt[k]=tt[k-1]
    L["palavras"] = [{"w":w,"t":round(x,3)} for w,x in zip(leg,tt)]
json.dump(T, open("roteiro/tempos.json","w"), ensure_ascii=False, indent=1)
for L in T: print(L["id"], " ".join(f'{p["w"]}@{p["t"]:.2f}' for p in L["palavras"])[:400])
