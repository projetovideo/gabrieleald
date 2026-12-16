# "I stole the RAREST egg… and every STEP makes it BIGGER?!": falas do Short. Rode da pasta do vídeo.
import json
F = [
 ("narrador", "What if you stole the RAREST egg in Roblox… and every STEP made it BIGGER?", .34),
 ("mom", "Put it back, honey. That egg has a mother.", .28),
 ("rewind", "Mom, relax. It's just an EGG.", .34),
 ("narrador", "One hundred steps to his base.", .3),
 ("narrador", "Step one. Tiny egg. Way too easy.", .3),
 ("oops", "Uh… Rewind? Who is THAT?", .3),
 ("narrador", "The guardian woke up.", .3),
 ("rewind", "RUN!", .3),
 ("narrador", "Step twenty. The egg was bigger than his HEAD.", .3),
 ("rewind", "Why is it getting so HEAVY?!", .3),
 ("narrador", "Step fifty. Inverted stole it.", .3),
 ("inverted", "Ha! Mine now!", .28),
 ("narrador", "He took ONE step.", .28),
 ("narrador", "Splat.", .38),
 ("oops", "Guys… something inside is KNOCKING.", .34),
 ("narrador", "Step ninety. The egg was bigger than a HOUSE.", .3),
 ("rewind", "Fine! Then I'll ROLL it!", .3),
 ("narrador", "Ninety-eight. Ninety-nine…", .3),
 ("narrador", "One hundred! And then… crack.", .34),
 ("rewind", "Please be a dragon. Please be a dragon.", .34),
 ("mia", "Mama?", .4),
 ("rewind", "No, no, no. I am NOT your mama.", .3),
 ("narrador", "Then Inverted stole the chick.", .3),
 ("rewind", "HEY! That's MY BABY!", .3),
 ("narrador", "Now there were TWO angry guardians.", .34),
 ("mom", "See, honey? Now YOU'RE the mom.", .34),
 ("narrador", "Comment MAMA if you would keep the chick!", .3),
 ("rewind", "Wait… is that ANOTHER egg?", .3),
]
o = []
for i, (p, t, pa) in enumerate(F, 1):
    f = {"id": f"l{i:02}", "papel": p, "texto": t, "pausa": pa}
    if t == "Mama?": f["filtro"] = "rubberband=pitch=1.5:tempo=0.95"     # o pintinho: voz da Mia mais aguda
    o.append(f)
json.dump(o, open("roteiro/falas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(f["texto"].split()) for f in o), "palavras")
