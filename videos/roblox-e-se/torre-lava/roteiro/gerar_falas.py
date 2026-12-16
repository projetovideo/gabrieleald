# "Every FLOOR I climb… the LAVA gets FASTER?!": falas do Short. Rode da pasta do vídeo.
# Junta o que deu certo nos Shorts com mais de 1.000 views: torre + lava + regra que cresce + Mom com tempo + 3D.
# Plantado: o elevador quebrado (l04) que o Oops promete consertar (subtrama). Virada: elevador não é "subir".
# Loop: "Which button is DOWN?" → 1º quadro.
import json
F = [
 ("narrador", "What if every FLOOR you climbed in Roblox… made the LAVA faster?", .3),
 ("mom", "Rewind. Dinner in sixty seconds. Then the phone is MINE.", .3),
 ("rewind", "Sixty seconds? I only need thirty.", .3),
 ("narrador", "Twenty floors. One elevator. Out of order.", .3),
 ("oops", "I'll fix it! I'm GREAT with buttons!", .3),
 ("narrador", "Floor one. The lava woke up.", .3),
 ("narrador", "Floor five. The lava got faster.", .3),
 ("mia", "Rewind! It's catching UP!", .3),
 ("narrador", "Then Inverted climbed like a rocket.", .3),
 ("inverted", "Floor ten! Eleven! Twelve! Too EASY!", .3),
 ("narrador", "Every floor he climbed… the lava went faster.", .3),
 ("narrador", "Vroooom.", .3),
 ("inverted", "Wait… no… NOOO!", .4),
 ("mom", "Thirty seconds, Rewind.", .3),
 ("narrador", "Rewind froze. If he climbed, the lava got faster.", .3),
 ("rewind", "So… we can't climb.", .4),
 ("narrador", "Then… ding.", .3),
 ("oops", "I fixed it! The elevator WORKS!", .3),
 ("rewind", "An elevator isn't CLIMBING!", .3),
 ("narrador", "Everybody jumped in. Floor fifteen. Eighteen. TWENTY!", .3),
 ("narrador", "And the lava? Slow as a snail.", .3),
 ("narrador", "Ding! YOU WIN.", .34),
 ("mom", "Ten seconds… Huh. Dinner's ready.", .3),
 ("oops", "So… I'm the hero?", .3),
 ("rewind", "Today? Yes. Today you're the hero.", .4),
 ("narrador", "Comment ELEVATOR if you'd take it too!", .3),
 ("oops", "Uh… guys? Which button is DOWN?", .3),
]
o = [{"id": f"l{i:02}", "papel": p, "texto": t, "pausa": pa} for i, (p, t, pa) in enumerate(F, 1)]
for f in o:
    if f["id"] == "l20": f["seed"] = 11   # semente 3 repetia "Twenty"
json.dump(o, open("roteiro/falas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(f["texto"].split()) for f in o), "palavras")
