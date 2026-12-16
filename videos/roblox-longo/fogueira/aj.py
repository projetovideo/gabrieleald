import re
f='roteiro/base.py'; s=open(f,encoding='utf-8').read()
s=s.replace("from fundos_elevador import *\nfrom fundos_elevador import _portinhola\n","from fundos_fogueira import *\n")
s=re.sub(r"DUR3 = \{.*?\}",'DUR3 = {"acampa": 7.5, "lago": 7, "bola": 7, "arvores": 6.5, "tiny": 8, "choro": 7, "riso": 7}',s)
a=s.index("def CLOSE_TETO"); b=s.index("# ---------------- monta: cada plano"); s=s[:a]+"CINZA_, BREU_ = CINZA, breu   # CINZA vira a mancha de cinza no montar.py\n\n"+s[b:]
a=s.index("CORES = {"); b=s.index("def montar(titulo)")
s=s[:a]+'''CORES = {**{w: "vermelho" for w in ("FIRE?!", "SHARK!", "Chomp!", "RUN!", "out.", "Gone.", "gone.", "Zero", "cry.", "CRY?", "took", "TOOK", "NOBODY", "TINY.", "monster?", "monster.")}, **{w: "amarelo" for w in ("fire", "fire.", "fire!", "Fire", "log", "log.", "logs", "logs.", "LOGS?!", "light", "light.", "night-light.", "FLASH.", "FWOOOSH!", "cookie", "cookie.", "cookies.", "Cookies,", "Cookie", "crumbs.", "ash")},
         **{w: "ciano" for w in ("WATER!", "water", "water.", "water!", "Rewind", "back.", "back", "tear.", "tear", "snowman.", "snowman!", "drop.", "drops!", "Night", "nights!")}, **{w: "verde" for w in ("survived!", "SAVED", "friend.", "perfectly.", "LEGEND!", "smart.")}, **{w: "rosa" for w in ("eyes", "eyes.", "Tiny", "Tiny.", "TINY?!", "T.", "T?", "giggled.", "LAUGH?", "laughs.", "Kevin", "Kevin.", "Gary", "Gary.", "Granny", "Granny.", "GRANNY?!", "dark.", "DARK?!")}}
'''+s[b:]
s=re.sub(r'fortes=\(.*?\)','fortes=("Oops!", "Chomp!", "Gone.", "Psssh.", "Three.", "Two.", "One.", "Tent!", "Umbrella!", "Hee.", "Fire", "Mommy?")',s)
open(f,'w',encoding='utf-8').write(s)
