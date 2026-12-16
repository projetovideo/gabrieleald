# "This Roblox ELEVATOR has 1 rule: NEVER press the RED BUTTON". Mistério com viagem no tempo (não é escada de chefes):
# 5 jogadores entram, a placa diz 6. Cada andar deixa uma pista do 6º passageiro; no fim ele é o próprio Rewind, vindo
# do futuro, e a segunda metade mostra as mesmas cenas pelo lado dele. Abertura rápida: botão em 3 s, 1º andar em ~25 s.
# Linha: papel|texto · "#Título" abre capítulo · "~0.8" no fim do texto = pausa depois da fala.
import json, re
L = """
#The red button
narrador|This elevator has one rule.
narrador|Never press the red button.
elevator|Red button pressed.
mia|WHO pressed it?!
oops|Not me! For once, not me!
narrador|Five players got in.
narrador|But the sign says... six.
narrador|Somebody else is in here.
elevator|Going up. Have a terrible day.
narrador|One hundred floors. Five cables.
narrador|And on every floor... one cable snaps.
#Floor 7: Something purred
day|Floor seven!
narrador|The doors opened. A kitchen.
narrador|A normal kitchen.
narrador|Except the spoon was bigger than the elevator.
mia|Why is everything so big?
rewind|It's not big. We're TINY!
narrador|And then, the floor purred.
narrador|Floors don't purr.
narrador|Cats do.
narrador|Princess Fluffy. Weight: nine thousand pounds.
granny|Here, kitty kitty!
mia|Granny, NO!
narrador|The cat didn't look at Granny.
narrador|The cat looked at Oops.
narrador|Oops was holding a tuna sandwich.
glitch|Drop the sandwich!
oops|But I'm hungry!
narrador|So was the cat.
narrador|Run!
narrador|Past the toaster. Under the spoon. Over the butter.
narrador|Never run over butter.
narrador|Wheee! Splat.
narrador|They were cornered. One giant paw went up.
mia|Rewind! Use your power!
narrador|Rewind can turn back time. Ten whole minutes.
rewind|I only get ONE a day!
narrador|The paw came down...
narrador|And then, something rolled off the top shelf.
narrador|A giant ball of yarn.
narrador|The cat forgot they existed.
narrador|Cats.
narrador|They ran back to the elevator.
rewind|Who threw that yarn?
narrador|Nobody answered.
narrador|Because nobody threw it.
narrador|Snap! Four cables left.
#Floor 23: Hide and seek
day|Floor twenty-three!
narrador|A toy store. At night.
narrador|And in the middle, one robot with one big eye.
seeker|I am the Seeker. I count to ten.
seeker|One. Two. TEN!
glitch|That's CHEATING!
narrador|Everybody hide!
narrador|Mia hid behind a teddy bear.
narrador|Glitch pretended to be a lamp.
narrador|Granny sat on a shelf, with a price tag.
granny|Ninety-nine cents? How rude!
narrador|Oops covered his own eyes.
oops|If I can't see him, he can't see me.
narrador|And Rewind found the perfect box.
narrador|But there was a note on it.
narrador|Not the boks.
mia|Who can't spell box?
glitch|Rewind can't spell box.
rewind|I didn't write that!
narrador|He jumped behind the curtain instead.
narrador|One second later... CRUNCH!
narrador|The Seeker sat on the box.
narrador|Flat. Like a pancake.
narrador|Somebody just saved him. Again.
seeker|I found you. I found you. I found the lamp.
granny|Good game! Now it's YOUR turn to hide.
seeker|Really? Nobody ever lets me hide!
narrador|The Seeker ran away, very happy.
narrador|Granny counted to ten.
narrador|And then they just... left.
elevator|Doors closing. That was mean.
narrador|Snap! Three cables left.
#Floor 40: Don't laugh
day|Floor forty!
narrador|This floor had one sign.
narrador|Do not laugh.
glitch|Easy. I never laugh.
narrador|Because on floor forty, every laugh makes your head grow.
narrador|You can play too. If you laugh, you lose.
narrador|Oops walked in. And slipped on a banana.
mia|Ha ha ha ha!
narrador|Pop! Mia's head got bigger.
oops|Your head is a watermelon!
narrador|Pop! So was his.
granny|Why did the noob bring a ladder?
glitch|Don't say it.
granny|To get to the next LEVEL!
narrador|Glitch tried to hold it in.
narrador|He held it for one second. Two seconds.
glitch|Pfff... HA HA HA!
narrador|POP! Bigger than a car.
narrador|Now everybody was laughing.
narrador|And nobody fit through the elevator door.
elevator|Doors closing in five seconds.
mia|We're stuck outside!
narrador|All five of them. Outside.
narrador|The elevator was empty.
narrador|Four. Three. Two.
narrador|And then, inside the empty elevator...
narrador|somebody pressed OPEN.~0.7
narrador|Nobody laughed anymore.
narrador|And nothing shrinks a big head like being scared.
narrador|Pop. Pop. Pop. Pop. Pop.
narrador|Snap! Two cables left.
#Who is number six?
rewind|Emergency meeting!
narrador|Somebody threw the yarn.
narrador|Somebody wrote the note.
narrador|Somebody pressed open.
mia|One of us is lying.
narrador|Everybody looked at Glitch.
glitch|Why does everybody always look at ME?!
mia|Your name is Glitch.
narrador|They voted.
narrador|Two votes for Glitch. Two votes for Oops.
narrador|Granny voted for the cat.
elevator|Passengers: six.
narrador|Rewind counted again.
narrador|Mia. Oops. Glitch. Granny. Me.
rewind|That's five!
narrador|Then he heard a tiny sound. Above his head.
narrador|The hatch in the ceiling was open.
narrador|Just a little.
narrador|And two eyes were looking down.~0.6
narrador|Blink.
narrador|Gone.
narrador|So who do YOU think it is?
#Floor 66: Upside down
day|Floor sixty-six!
narrador|The doors opened, and everybody fell.
narrador|Up.
narrador|Gravity was upside down.
oops|I'm standing on the ceiling!
granny|My dentures are flying!
narrador|Come back, teeth!
narrador|Then Rewind saw something in the dust.
narrador|Footprints. On the ceiling.
narrador|Somebody was here before them.
narrador|He put his shoe next to one.
narrador|Same size.
narrador|Same shape.
narrador|Same chewing gum, on the same heel.
rewind|Okay. That's creepy.
narrador|But now they had a bigger problem.
narrador|The elevator was all the way up there. On the floor.
glitch|How do we jump DOWN to go UP?
narrador|And then, a rope came out of the hatch.
narrador|Already tied. Perfect knot.
narrador|They climbed. One by one.
oops|Thanks, rope!
rewind|You're welcome!
narrador|Oops stopped.
oops|Guys? The rope said you're welcome.
mia|Ropes don't talk, Oops.
narrador|Snap! ONE cable left.
#Floor 99: Lights out
day|Floor ninety-nine!
narrador|No light.
narrador|No sound.
narrador|Only eyes.
narrador|Mia's eyes. Glitch's eyes.
narrador|Granny's glasses.
narrador|Oops had his eyes closed.
oops|It's less scary this way.
narrador|And right next to Rewind...
narrador|one more pair.~0.5
rewind|Who... are you?
narrador|The eyes came closer.
narrador|And they whispered.
inverted|When it falls... press rewind.
narrador|When WHAT falls?
narrador|The lights came back.
narrador|Nobody was there.
#Floor 100: The fall
day|Floor one hundred!
narrador|The very top.
narrador|Stars. Clouds. A big golden trophy.
mia|We made it!
elevator|Maximum passengers: five.
elevator|Passengers today: six.
elevator|That is too many.
narrador|Snap.~0.6
narrador|No cables left.
granny|I left the stove on!
narrador|One hundred floors. Straight down.
narrador|Ninety. Eighty. Seventy!
narrador|When it falls, press rewind.
narrador|Rewind had one rewind. Just one.
narrador|He closed his eyes.
narrador|And he pressed it.~0.9
#The sixth passenger
narrador|Ten minutes earlier.
narrador|Rewind landed on something hard. And cold.
narrador|The roof of an elevator.
narrador|He looked down, through the hatch.
narrador|Five players got in.
narrador|Mia. Oops. Glitch. Granny.
narrador|And... Rewind.
rewind|Wait. That's ME!
elevator|Passengers: six.
rewind|I'm number six?!
narrador|It was him. The whole time, it was him.
narrador|And from up there, he could see something else.
narrador|The sign. The one with the rule.
narrador|A lamp was covering the last two words.
narrador|Never press the red button...
narrador|too late.~0.7
rewind|Too LATE?!
narrador|It wasn't a trap.
narrador|It was a checkpoint!
narrador|And somebody had to press it. Right now.
narrador|Rewind took off one shoe.
narrador|He tied it to a string.
narrador|Swing. Miss.
narrador|Swing. Miss.
narrador|Swing... BOOP!
elevator|Red button pressed.
mia|WHO pressed it?!
rewind|Sorry!
#Fixing everything
narrador|Now he knew everything that was going to happen.
narrador|And he had a lot of work to do.
narrador|Floor seven. He climbed the shelf, and pushed the yarn.
rewind|Why is yarn so HEAVY?!
narrador|Floor twenty-three. He found a pen, and wrote a note.
rewind|How do you spell box? B. O. K. S. Perfect!
narrador|Floor forty. He jumped down, and pressed open.
narrador|Floor sixty-six. He forgot about the gravity.
rewind|Aaah! Not again!
narrador|So THAT'S where the footprints came from.
narrador|Then he threw the rope.
oops|Thanks, rope!
rewind|You're welcome! Oh no. I talked.
narrador|Floor ninety-nine. In the dark.
narrador|He was face to face with himself.
rewind|Do I always look that scared?
narrador|He used his spookiest voice.
inverted|When it falls... press rewind.
#The last fall
narrador|Floor one hundred. Again.
elevator|Maximum passengers: five.
elevator|Passengers today: six.
rewind|Wait. I'M the extra one?
rewind|I broke the elevator?!
narrador|Snap.
narrador|Down, down, down!
narrador|The other Rewind closed his eyes. Pressed his button.
narrador|And he was gone.
elevator|Passengers: five.
narrador|Rewind dropped through the hatch.
rewind|Hi!
mia|You were just THERE!
rewind|No time! Hold on!
narrador|Thirty. Twenty. Ten!
narrador|If he was wrong about that button...
narrador|Three.
narrador|Two.
narrador|One.~1.1
elevator|Checkpoint loaded.
narrador|They were standing in the lobby.
narrador|Not one scratch.
narrador|Granny was still screaming.
rewind|Granny. We landed.
granny|I know. I'm having fun!
#Passengers: one
mia|So the yarn was you?
rewind|Yep.
glitch|And the note?
rewind|Yep.
mia|You STILL can't spell box.
narrador|Princess Fluffy kept the yarn.
narrador|Oops finally ate his sandwich.
narrador|And on floor twenty-three, the Seeker is still hiding.
seeker|I am SO good at this.
elevator|Thank you for riding. Have a... slightly less terrible day.
narrador|Five players walked out.
narrador|The doors closed on an empty elevator.~0.5
elevator|Passengers: one.~0.6
narrador|Wait. What?
narrador|Whatever you do, do not comment the word SIX.
narrador|Number six can read.
"""
falas, caps, n = [], [], 0
for linha in L.strip().splitlines():
    if linha.startswith("#"): caps.append({"n": len(caps) + 1, "titulo": linha[1:], "primeira": n + 1}); continue
    papel, texto = linha.split("|"); n += 1
    texto, _, p = texto.partition("~")
    falas.append({"id": f"l{n:03d}", "papel": papel, "texto": texto, "pausa": float(p) if p else 0.3, "_p": bool(p)})
for c in caps[1:]:
    f = falas[c["primeira"] - 2]
    if not f["_p"]: f["pausa"] = 0.6
for f in falas: del f["_p"]
json.dump(falas, open("roteiro/falas.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
json.dump(caps, open("roteiro/capitulos.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
if __name__ == "__main__": print(n, "falas ·", sum(len(f["texto"].split()) for f in falas), "palavras ·", len(caps), "capítulos ·", sorted({f["papel"] for f in falas}))
