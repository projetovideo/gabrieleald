# Prepara as imagens de arquivo (Library of Congress, domínio público; ver CREDITOS.md).
# Uso: python3 roteiro/preparar_imagens.py <pasta_com_*.orig.jpg>
import sys, os
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFilter

src = sys.argv[1]
os.makedirs("assets/img", exist_ok=True)
def abrir(n):
    im = Image.open(os.path.join(src, n + ".orig.jpg")); im.load(); return im.convert("RGB")
def sepia(im):
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    return ImageOps.colorize(g, black=(28, 20, 14), white=(244, 232, 210), mid=(150, 122, 92))
def frac(im, x0, y0, x1, y1):
    w, h = im.size; return im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
def salvar(im, nome, maxw=1400):
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    elif im.width < 800: im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
    im.save(f"assets/img/{nome}.jpg", quality=88); print("ok", nome, im.size)

# mapa-múndi colorido de 1818: só o mapa; versão "azul" (o oceano em destaque) e versão "no escuro"
m = frac(abrir("mapa1818"), 0.035, 0.035, 0.965, 0.70)
salvar(m, "mapa1818")
g = ImageOps.autocontrast(m.convert("L"), cutoff=1)
salvar(ImageOps.colorize(g, black=(6, 22, 48), white=(120, 190, 235), mid=(30, 90, 150)), "mapa1818_azul")
salvar(ImageOps.colorize(g, black=(0, 0, 0), white=(40, 52, 66), mid=(10, 16, 24)), "mapa1818_escuro")
salvar(frac(abrir("mapa1875"), 0.02, 0.03, 0.98, 0.97), "mapa1875")
salvar(sepia(frac(abrir("luar"), 0.075, 0.07, 0.49, 0.86)), "luar")
lb = frac(abrir("luar_bering"), 0.05, 0.04, 0.95, 0.70)
salvar(lb, "luar_bering")
# "mar de leite": a água (metade de baixo) fica branca-azulada e brilhante
br = lb.copy(); w, h = br.size
mask = Image.new("L", br.size, 0); ImageDraw.Draw(mask).rectangle((0, int(h * 0.52), w, h), fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(h * 0.06))
leite = Image.new("RGB", br.size, (228, 242, 250))
salvar(Image.composite(Image.blend(br, leite, 0.78), br, mask), "luar_bering_brilho")
salvar(sepia(frac(abrir("serpente1617"), 0.0, 0.0, 1.0, 1.0)), "serpente1617")
salvar(sepia(frac(abrir("iceberg"), 0.0, 0.0, 1.0, 1.0)), "iceberg")
salvar(frac(abrir("onda"), 0.0, 0.0, 1.0, 1.0), "onda")
salvar(sepia(frac(abrir("beebe"), 0.03, 0.03, 0.97, 0.94)), "beebe")
