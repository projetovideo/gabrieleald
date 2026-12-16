# Cola cenas3d.js em jogo3d/src/main.js, no lugar das cenas do vídeo anterior. Rode da pasta do vídeo (pode repetir).
import re
m = "jogo3d/src/main.js"; s = open(m, encoding="utf-8").read(); c = open("cenas3d.js", encoding="utf-8").read()
marca = "// ---------------------------------------------------------------- "
a = min(s.index(marca + k) for k in ("a floresta da fogueira", 'o ovo que "cresce"') if marca + k in s); b = s.index("function estado(t)")
s = s[:a] + c + "\n" + s[b:]
s = re.sub(r"const DURS = \{.*?\};", "const DURS = { cresce: 8, abelha: 7, formigas: 7, rola: 7.5, mar: 7, chefe: 7.5, zoom: 7, volta: 7.5, dino: 8, come: 6.5, cortador: 8 };", s)
s = re.sub(r"const ceuCor = .*?;\n", "const ceuCor = ['#3E9BFF', '#9FD6FF', '#EAF7FF'];\n", s, count=1)
open(m, "w", encoding="utf-8").write(s); print("ok", len(s))
