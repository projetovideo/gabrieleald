import sys, os, json
from PIL import Image, ImageDraw, ImageFont
E, v, passo, col, lin, larg = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6])
ini = float(sys.argv[7]) if len(sys.argv) > 7 else 0; fim = float(sys.argv[8]) if len(sys.argv) > 8 else 1e9
saida = sys.argv[9] if len(sys.argv) > 9 else None
qs = sorted(os.listdir(f"{E}/quadros/{v}"))  # 4 fps: quadro i (1-based) = t (i-1)/4 + 0.125
alt = int(larg * 16 / 9); rot = 22
try: fonte = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 16)
except: fonte = ImageFont.load_default()
cortes = json.load(open(f"{E}/sinais.json"))[v]["cortes"]
ts = []; t = ini
while t <= fim and int(t * 4) < len(qs): ts.append(t); t += passo
por = col * lin
for p in range(0, len(ts), por):
    lote = ts[p:p + por]; n_l = (len(lote) + col - 1) // col
    im = Image.new("RGB", (col * larg, n_l * (alt + rot)), "white"); d = ImageDraw.Draw(im)
    for k, t in enumerate(lote):
        q = Image.open(f"{E}/quadros/{v}/{qs[int(t * 4)]}").resize((larg, alt))
        x, y = (k % col) * larg, (k // col) * (alt + rot)
        im.paste(q, (x, y + rot))
        corte = any(t - passo < c <= t for c in cortes)
        d.rectangle([x, y, x + larg - 1, y + rot - 1], fill="#d22" if corte else "#222")
        d.text((x + 4, y + 2), f"{t:.2f}s" + (" CORTE" if corte else ""), fill="white", font=fonte)
    nome = saida or f"{E}/folhas/{v}-p{p // por + 1}.jpg"
    os.makedirs(os.path.dirname(nome), exist_ok=True); im.save(nome, quality=80); print(nome)
