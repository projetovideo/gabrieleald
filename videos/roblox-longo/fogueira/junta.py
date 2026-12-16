# Cola cenas3d-a.js + cenas3d-b.js no lugar das cenas do elevador em jogo3d/src/main.js. Rode da pasta do vídeo.
import re
m = "jogo3d/src/main.js"; s = open(m, encoding="utf-8").read(); c = "".join(open(f"cenas3d-{x}.js", encoding="utf-8").read() for x in "ab")
marca = "// ---------------------------------------------------------------- "
a = s.index(marca + ("a floresta da fogueira" if marca + "a floresta da fogueira" in s else "o elevador de vidro")); b = s.index("function estado(t)")
s = s[:a] + c + "\n" + s[b:]
s = re.sub(r"const DURS = \{.*?\};", "const DURS = { acampa: 7.5, lago: 7, bola: 7, arvores: 6.5, tiny: 8, choro: 7, riso: 7 };", s)
s = re.sub(r"const ceuCor = .*?;\n", "const ceuCor = { bola: ['#3D6FC2', '#8FC2F2', '#DCEEFF'], lago: ['#123A66', '#1F5C8F', '#3D86B8'], choro: ['#10142E', '#232C55', '#36406E'], tiny: ['#1A0B3E', '#3D2270', '#5E3A9A'], "
           "arvores: ['#2B0F4E', '#5E2F86', '#8A4FA8'], riso: ['#FF8A5B', '#FFC98A', '#FFE9C0'] }[CENA] || ['#120E3A', '#2E2470', '#4A3A96'];\n", s, count=1)
s = s.replace("if (CENA === 'lava') scene.add(chao);\n", "")
open(m, "w", encoding="utf-8").write(s); print("ok", len(s))
