# Prepara as fotos de arquivo (Library of Congress e Wikimedia Commons; ver CREDITOS.md):
# recorta, reduz para no máximo 1400 px e aplica um sépia leve nas fotos antigas.
# Uso: python3 roteiro/preparar_imagens.py <pasta_com_*.orig.jpg>
import sys, os
from PIL import Image, ImageOps, ImageEnhance

src = sys.argv[1]
os.makedirs("assets/img", exist_ok=True)

def abrir(n):
    im = Image.open(os.path.join(src, n + ".orig.jpg")); im.load(); return im.convert("RGB")

def sepia(im):
    g = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    return ImageOps.colorize(g, black=(28, 20, 14), white=(244, 232, 210), mid=(150, 122, 92))

def frac(im, x0, y0, x1, y1):   # recorte por fração da imagem
    w, h = im.size; return im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))

def salvar(im, nome, maxw=1400):
    if im.width > maxw: im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    elif im.width < 700: im = im.resize((700, round(im.height * 700 / im.width)), Image.LANCZOS)
    im.save(f"assets/img/{nome}.jpg", quality=88); print("ok", nome, im.size)

# Santos-Dumont, retrato de 1902 (LoC): só a foto, sem o passe-partout; e o rosto para o adesivo
nadar = sepia(frac(abrir("santos_nadar"), 0.20, 0.18, 0.72, 0.73))
salvar(nadar, "santos_nadar")
salvar(frac(nadar, 0.20, 0.02, 0.80, 0.02 + 0.6 * nadar.width / nadar.height), "santos_retrato")
salvar(sepia(frac(abrir("santos_demoiselle"), 0.02, 0.02, 0.98, 0.97)), "santos_demoiselle")
salvar(sepia(frac(abrir("14bis_voo"), 0.0, 0.0, 1.0, 1.0)), "14bis_voo")
salvar(frac(abrir("balao_caricatura"), 0.0, 0.0, 1.0, 1.0), "balao_caricatura")   # desenho original, cor do papel
salvar(sepia(frac(abrir("wright_irmaos"), 0.02, 0.03, 0.98, 0.97)), "wright_irmaos")
salvar(sepia(frac(abrir("wright_flyer_1903"), 0.07, 0.03, 0.98, 0.88)), "wright_flyer_1903")
v = abrir("vital")
salvar(sepia(frac(v, 0.03, 0.05, 0.97, 0.95)), "butantan")
salvar(sepia(frac(v, 0.665, 0.03, 0.935, 0.395)), "vital")
l = sepia(abrir("landell"))
salvar(l, "landell")
salvar(ImageEnhance.Brightness(ImageOps.grayscale(l).convert("RGB")).enhance(0.5), "landell_cinza")
