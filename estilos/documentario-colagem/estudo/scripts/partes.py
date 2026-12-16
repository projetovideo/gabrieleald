import json, sys, os
from PIL import Image, ImageDraw, ImageFont
E, OUT = sys.argv[1], sys.argv[2]
P = json.load(open(E + "/partes.json"))
f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
TW, TH, N, LW = 180, 320, 6, 250
for v, d in P.items():
    partes = d["partes"]; qs = sorted(os.listdir(f"{E}/quadros/{v}"))
    im = Image.new("RGB", (LW + N * (TW + 6) + 10, 60 + len(partes) * (TH + 30)), "#141210"); dr = ImageDraw.Draw(im)
    dr.text((12, 14), f"Estrutura: {d['titulo']} ({v})", fill="#F8DC00", font=ft)
    for r, (nome, a, b, desc) in enumerate(partes):
        y = 60 + r * (TH + 30)
        dr.text((12, y + 4), nome, fill="white", font=f1)
        dr.text((12, y + 32), f"{a:.1f}–{b:.1f} s ({b - a:.0f} s)", fill="#F8DC00", font=f2)
        import textwrap
        for j, l in enumerate(textwrap.wrap(desc, 30)[:14]): dr.text((12, y + 56 + j * 18), l, fill="#cfc6bc", font=f2)
        for k in range(N):
            t = a + (b - a) * (k + 0.5) / N; q = qs[min(int(t * 4), len(qs) - 1)]
            x = LW + k * (TW + 6)
            im.paste(Image.open(f"{E}/quadros/{v}/{q}").resize((TW, TH)), (x, y))
            dr.rectangle([x, y, x + 58, y + 18], fill="#000"); dr.text((x + 3, y + 1), f"{t:.1f}s", fill="white", font=f2)
    os.makedirs(OUT, exist_ok=True); nome = f"{OUT}/{v}-partes.jpg"; im.save(nome, quality=85); print(nome, im.size)
