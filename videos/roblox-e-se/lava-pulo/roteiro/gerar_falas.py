# "Every time I JUMP… the LAVA rises?!": falas do Short. Rode da pasta do vídeo.
# Plantado: a jangada de madeira que não afunda (l06). Subtrama: o Oops viciado no trampolim (causa o problema e,
# no fim, os pulos dele viram a solução). Virada: a lava que mata vira o elevador. Loop: "Boing." → 1º quadro.
import json
F = [
 ("narrador", "What if every time you JUMP in Roblox… the LAVA rises?", .3),
 ("rewind", "Easy. Then I just won't jump.", .3),
 ("narrador", "The WIN button was at the top. Fifty blocks up.", .3),
 ("glitch", "Hehehe… CHAOS! Jump, jump, JUMP!", .3),
 ("narrador", "Jump one. The lava rose one block.", .3),
 ("narrador", "Only one thing didn't sink. A little wooden raft.", .34),
 ("oops", "Guys! I found a TRAMPOLINE!", .28),
 ("narrador", "Boing. Boing. Boing.", .3),
 ("narrador", "Jump twenty. The lava ate the first island.", .3),
 ("mia", "Oops! STOP JUMPING!", .28),
 ("oops", "I can't! It's too FUN!", .3),
 ("narrador", "Jump forty. Inverted froze on a pillar.", .3),
 ("inverted", "Smart players don't jump. Bye, NOOB!", .3),
 ("narrador", "Then Glitch tickled him.", .3),
 ("inverted", "Hehe… no… NOOO!", .4),
 ("narrador", "The lava was at Rewind's shoes.", .3),
 ("narrador", "And the little raft… was floating right next to him.", .4),
 ("rewind", "Wait. The lava goes UP… so the raft goes UP!", .3),
 ("rewind", "Everybody on the raft! Oops… JUMP!", .3),
 ("oops", "Finally!", .28),
 ("narrador", "Jump eighty. Ninety. NINETY-NINE!", .3),
 ("narrador", "The lava carried them all the way to the top.", .3),
 ("narrador", "Ding! YOU WIN.", .34),
 ("mia", "You turned the lava into an ELEVATOR!", .3),
 ("oops", "So… can I jump now?", .4),
 ("narrador", "Comment RAFT if you'd ride the lava too!", .3),
 ("rewind", "Oops, NO—", .1),
 ("narrador", "Boing.", .3),
]
o = [{"id": f"l{i:02}", "papel": p, "texto": t, "pausa": pa} for i, (p, t, pa) in enumerate(F, 1)]
for f in o:
    pass   # l15: "OOF!" no fim fazia o Chatterbox repetir em loop; o OOF fica escrito na cena 3D
json.dump(o, open("roteiro/falas.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sum(len(f["texto"].split()) for f in o), "palavras")
