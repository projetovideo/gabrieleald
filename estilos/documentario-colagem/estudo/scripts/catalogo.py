import subprocess, sys, os, textwrap
from PIL import Image, ImageDraw, ImageFont
E, SRC, OUT = sys.argv[1:4]
itens = [l.strip().split("|") for l in open(E + "/catalogo.txt") if l.strip()]
os.makedirs(E + "/cat", exist_ok=True)
TW, TH, LAB, COLS = 270, 480, 64, 5
f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
tiles = []
for i, (v, t, rot) in enumerate(itens, 1):
    p = f"{E}/cat/{i:02d}.jpg"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", t, "-i", f"{SRC}/{v}.mp4", "-frames:v", "1", "-vf", f"scale={TW}:{TH}", p], check=True)
    tiles.append((p, f"{i}. {rot}", f"{v} · {float(t):.1f} s"))
por = 25
for pg in range(0, len(tiles), por):
    lote = tiles[pg:pg + por]; rows = (len(lote) + COLS - 1) // COLS
    im = Image.new("RGB", (COLS * TW + (COLS + 1) * 10, 70 + rows * (TH + LAB + 10)), "#141210"); d = ImageDraw.Draw(im)
    d.text((14, 18), f"Catálogo de técnicas do estilo ({pg // por + 1}/{(len(tiles) + por - 1) // por})", fill="#F8DC00", font=ft)
    for k, (p, rot, src) in enumerate(lote):
        x = 10 + (k % COLS) * (TW + 10); y = 70 + (k // COLS) * (TH + LAB + 10)
        im.paste(Image.open(p), (x, y))
        linhas = textwrap.wrap(rot, 27)[:2]
        for j, l in enumerate(linhas): d.text((x + 2, y + TH + 4 + j * 20), l, fill="white", font=f1)
        d.text((x + 2, y + TH + 46), src, fill="#9a9087", font=f2)
    nome = f"{OUT}/catalogo-de-tecnicas-{pg // por + 1}.jpg"; im.save(nome, quality=85); print(nome, im.size)
