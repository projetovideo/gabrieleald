# Chama o voz.py do kit com os papéis novos deste vídeo (o kit avalia PAPEIS mesmo quando a fala traz "filtro").
import sys, os, runpy
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "estilos", "roblox-e-se", "kit")))
import voz
for p in ("speedy", "golem", "king", "lag", "ghost", "banhammer"): voz.PAPEIS.setdefault(p, (0.6, 0.4, ""))
getattr(voz, sys.argv[1])(sys.argv[2])
