import os, sys, json
from PIL import Image
E = sys.argv[1]; res = {}
for v in sorted(os.listdir(E + "/quadros")):
    qs = sorted(os.listdir(f"{E}/quadros/{v}")); flags = []
    for q in qs:
        h, s_, v_ = Image.open(f"{E}/quadros/{v}/{q}").convert("HSV").resize((1, 1), Image.BOX).getpixel((0, 0))
        flags.append(1 if (70 <= h <= 140 and s_ > 80) else 0)
    # suaviza (mediana de 5)
    sm = [sorted(flags[max(0, i - 2):i + 3])[len(flags[max(0, i - 2):i + 3]) // 2] for i in range(len(flags))]
    trechos = []; ini = None
    for i, f in enumerate(sm + [0]):
        t = i / 4
        if f and ini is None: ini = t
        if not f and ini is not None: trechos.append((ini, t)); ini = None
    tot = len(sm) / 4
    res[v] = {"trechos": trechos, "frac": round(sum(b - a for a, b in trechos) / tot, 2)}
    print(v, res[v]["frac"], len(trechos), [(a, b) for a, b in trechos][:30])
json.dump(res, open(E + "/apresentador.json", "w"))
