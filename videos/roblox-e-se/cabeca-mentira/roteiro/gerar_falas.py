# "Someone STOLE the egg… and every LIE makes your HEAD BIGGER?!": falas do Short. Rode da pasta do vídeo.
import json
F = [
 ("narrador", "What if every time you LIED in Roblox… your HEAD got BIGGER?", .3),
 ("mia", "Somebody stole my golden egg! Rewind?!", .26),
 ("rewind", "Not me! I never even touched it.", .24),
 ("narrador", "Pop!", .3),
 ("rewind", "Okay, I touched it. But only ONCE!", .22),
 ("narrador", "Pop! Pop!", .28),
 ("rewind", "Fine! But I did NOT steal it!", .34),
 ("narrador", "No pop. So… who did?", .32),
 ("narrador", "Suspect one. Inverted.", .26),
 ("inverted", "Please. I NEVER lose.", .24),
 ("narrador", "Bigger than a CAR.", .28),
 ("inverted", "And I have a MILLION friends!", .24),
 ("narrador", "And he floated away.", .34),
 ("narrador", "Suspect two. Oops.", .26),
 ("oops", "It was me! I'm the thief!", .26),
 ("narrador", "Pop! Wait… he lied about THAT?", .28),
 ("oops", "I just wanted to help.", .32),
 ("narrador", "Then Mom joined the server.", .28),
 ("mom", "Rewind. Did you do your homework?", .4),
 ("rewind", "Yes?", .24),
 ("narrador", "Bigger than a HOUSE.", .28),
 ("mom", "And did you brush your teeth?", .3),
 ("rewind", "Every. Single. Day.", .24),
 ("narrador", "Bigger than the whole MAP!", .32),
 ("mia", "Rewind… do you LIKE me?", .4),
 ("rewind", "What?! No! We're just friends!", .26),
 ("narrador", "They could see it from the MOON.", .34),
 ("mia", "Well… I looked EVERYWHERE for my egg.", .3),
 ("narrador", "Pop!", .34),
 ("rewind", "Wait. YOU lied?!", .28),
 ("narrador", "And the egg fell right off her back.", .28),
 ("oops", "It was there the WHOLE time?!", .28),
 ("narrador", "Go back and look!", .28),
 ("narrador", "Comment NEVER if you never lie!", .3),
 ("rewind", "I will never lie again.", .3),
]
o = [{"id": f"l{i:02}", "papel": p, "texto": t, "pausa": pa} for i, (p, t, pa) in enumerate(F, 1)]
for f in o: f.update({"l19":{"seed":11},"l22":{"seed":11},"l24":{"seed":7}}.get(f["id"], {}))     # refeitas: o whisper acusou
json.dump(o, open("roteiro/falas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(o), "falas", sum(len(f["texto"].split()) for f in o), "palavras")
