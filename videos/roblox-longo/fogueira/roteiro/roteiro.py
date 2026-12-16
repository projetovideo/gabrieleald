# "This Roblox FOREST has 1 rule: NEVER let the FIRE go out". Mistério "quem roubou a lenha?" (sem laço no tempo):
# cada lenha que some traz o monstro mais perto. Quem leva é a Granny: o monstro (Tiny) tem medo de escuro e ela dá a ele
# uma luz de dormir. Plantado cedo: cinza na mão da Granny, migalhas, risada + clarão quando o Oops cai, placa assinada "T".
# Linha: papel|texto · "#Título" abre capítulo · "~0.8" no fim do texto = pausa depois da fala.
import json
L = """
#The fire
narrador|This forest has one rule.
narrador|Never let the fire go out.
oops|Look! I brought WATER!
rewind|Oops, NO!
oops|Oops!
mia|You threw water on the FIRE?!
oops|It looked thirsty!
narrador|Five logs. Now there are four.
narrador|And in the trees... something opened its eyes.
rewind|What is THAT?
narrador|It was five hundred feet away.
narrador|Now it's four hundred.
narrador|When the fire gets smaller... it gets closer.
day|Survive ninety-nine nights!
glitch|With FOUR logs?!
#Night 1: Somebody took it
day|Night one!
narrador|Five friends. Five tents. One fire.
narrador|And one very old sign.
rewind|Never let the fire go out. Signed... T.
mia|Who is T?
narrador|Nobody knew.
glitch|And what happens if it DOES go out?
narrador|Nobody knew that either.
granny|Cookies, anyone?
narrador|Granny always brings cookies.
narrador|Mia guarded the fire.
narrador|Glitch guarded the snacks.
glitch|The snacks are safe. In my belly.
narrador|And Oops tripped on a marshmallow.
narrador|Far away, in the dark... something giggled.
rewind|Did the forest just LAUGH?
mia|Go to sleep, Rewind.
narrador|Four logs went to sleep.
narrador|Three logs woke up.
rewind|Somebody TOOK one!
narrador|And next to the fire... cookie crumbs.
narrador|Everybody looked at Oops.
oops|Why is it always me?!
narrador|Now YOU look. Look at their hands.
narrador|One of these five has ash on their fingers.
narrador|Did you see it? Shhh. Don't tell them.
narrador|Three hundred feet.
#Night 7: The lake
day|Night seven!
narrador|They needed more wood.
narrador|And the only wood was across the lake.
narrador|Granny stayed to guard the fire. With her eyes closed.
narrador|They had one boat. Glitch built it.
rewind|Is this boat made of PIZZA BOXES?
glitch|EXTRA LARGE pizza boxes!
narrador|Halfway across, the water got dark.
narrador|Something was swimming under them.
oops|Aww! What a big doggy!
mia|Oops, that's a SHARK!
narrador|This is Kevin. The lake shark.
narrador|Forty feet long. Favorite food... pizza.
narrador|Everybody looked at the boat.
glitch|Uh oh.
narrador|Chomp! There goes the front.
narrador|Chomp! There goes the back.
narrador|Four friends. One slice of boat.
narrador|Then Oops stood up.
rewind|Oops, SIT DOWN!
oops|Relax! I have a plan!
narrador|He did not have a plan.
narrador|He slipped. He spun. He landed on the shark's nose.
oops|Um... hi?
narrador|And in the trees... that giggle. Again.
narrador|Kevin's nose was very, very itchy.
narrador|Ah... ah... ACHOO!
narrador|They flew all the way back to camp.
mia|Did we get any wood?
narrador|They got zero wood.
rewind|At least we still have three logs.
narrador|They had two.
granny|I saw nothing, dear. I was asleep.
narrador|More crumbs. And this time... a footprint.
narrador|A footprint as big as a car.
glitch|It was HERE?!
narrador|Two hundred feet.
#Night 23: The snowball
day|Night twenty-three!
narrador|It was snowing. A lot.
narrador|Mia wore six blankets.
narrador|Glitch was an ice cube.
narrador|And Oops made a new friend.
oops|His name is Snowy. He's shy.
rewind|That's it! We hide a log INSIDE the snowman!
mia|Wow. That's actually smart.
narrador|It was not smart.
narrador|Because Oops wanted a hug.
narrador|The snowman leaned. The snowman rolled.
narrador|The snowman got BIGGER.
narrador|It ate Mia. It ate Glitch. It ate a tree.
narrador|Now it was the size of a house.
narrador|And it was rolling straight to the fire!
rewind|No! The fire!
narrador|Ten feet. Five feet...
narrador|And then, a giant paw came out of the dark.
narrador|It stopped the snowball. With one finger.~0.5
narrador|And then it was gone.
mia|The monster just... SAVED us?
glitch|Monsters don't SAVE people!
rewind|Wait. The log! Check the snowman!
narrador|No log. Just a cookie.
narrador|One log left. One hundred feet.
#Night 40: The echo
day|Night forty!
narrador|They found a cave. Warm. Dry. Very dark.
mia|Hello?
echo|Hello?
narrador|Just an echo.
glitch|I'm the best!
echo|No, you're not.
narrador|Not an echo.
narrador|It was a bat. With a tiny microphone.
echo|I'm Gary. I do all the echoes.
echo|Three hundred years. Nobody ever says thank you.
granny|Thank you, dear!
echo|I'm not crying. YOU'RE crying.
rewind|Gary! Did you see the monster?
echo|The big guy? Sure. He comes every night.
echo|He always asks the same question.
rewind|What question?
echo|Is anybody... awake?
narrador|Nobody slept that night.
#Night 50: Don't blink
day|Night fifty!
rewind|Everybody watches the last log. ALL night.
narrador|But the forest looked... different.
mia|Was that tree always there?
narrador|Rewind blinked.
narrador|The tree was closer.
rewind|NOBODY BLINK!
narrador|The trees only move when you don't look.
glitch|My eyes are CRISPY!
narrador|You try it. Don't blink. Three... two... one...
narrador|You blinked.
narrador|So did Oops.
narrador|Now the trees were inside the camp.
narrador|And one of them sat in Granny's chair.
granny|Excuse me. That's MY chair.
narrador|Granny did something terrible.
narrador|She showed them her vacation photos.
granny|This is me at the beach. This is the beach without me.
narrador|Nine hundred photos.
narrador|The trees begged for mercy.
narrador|Then they ran home.
rewind|Granny, you're a LEGEND! Granny?
narrador|Her chair was empty.
narrador|And deep in the forest... a little orange light was walking.
#Who took the logs?
narrador|Emergency meeting!
narrador|Clue one. Cookie crumbs.
narrador|Clue two. A giant footprint.
narrador|Clue three. When Oops falls, the forest laughs.
glitch|It's Oops!
oops|I can't steal! I drop EVERYTHING!
mia|It's Glitch! He ate the snacks!
glitch|Snacks are not LOGS!
narrador|So Rewind used his power.
narrador|Once a day, he can turn back time.
rewind|Let me run that back.~2.2
#Night 1, again
narrador|Night one. Again.
narrador|But this time, Rewind did not sleep.
narrador|He was inside a bush.
narrador|Mia. Sleeping. Glitch. Sleeping.
narrador|Oops. Sleeping... upside down.
narrador|And then... a tent opened.
narrador|Fluffy slippers.
narrador|Purple glasses.
narrador|A bag of cookies.
rewind|GRANNY?!
narrador|The ash was on her fingers. The whole time.
narrador|Granny picked up a burning log.
narrador|And she walked into the dark.
narrador|Rewind followed the little light.
narrador|Four hundred feet. Three hundred. Two hundred.
narrador|And then, he saw it.
narrador|Giant horns. Giant claws. Giant teeth.
narrador|And a giant... teddy bear.
granny|Here you go, Tiny. Your night-light.
tiny|Thank you, Granny.
rewind|TINY?!
narrador|Tiny. Thirty feet tall. Six years old.
narrador|Afraid of... the dark.
rewind|The MONSTER is afraid of the DARK?!
tiny|It's VERY dark.
narrador|So that's why he came closer.
narrador|Small fire, more dark. More dark, scared Tiny.
narrador|He wasn't hunting them. He wanted the light.
rewind|Wait. So who wrote the sign?
tiny|Me. T. For Tiny.
narrador|It was never a warning.
narrador|It was a bedtime rule.
rewind|And what happens if the fire goes out?
tiny|I cry.
rewind|That's it? You CRY?
granny|Oh, dear. You don't want that.
#Night 99: The storm
day|Finally, night ninety-nine!
narrador|One more night. One last log.
narrador|Rewind told everybody about Tiny.
glitch|A monster with a TEDDY BEAR? Suuure.
narrador|And then... one drop.
narrador|Two drops.
narrador|ALL the drops!
mia|Cover the fire!
narrador|Umbrella! Gone.
narrador|Tent! Gone.
narrador|Oops! Also gone.
narrador|The flame got smaller. And smaller.
narrador|Psssh.~0.6
narrador|The fire went out.~0.8
narrador|Zero feet.~0.5
mia|It's right behind me... isn't it?
narrador|Thirty feet of monster. One very small voice.
tiny|It's... dark.
glitch|He DOES have a teddy bear!
narrador|His lip started shaking.
granny|Don't cry, sweetie. Don't cry...
narrador|One tear.
narrador|One tear was as big as a swimming pool!
narrador|There goes the tent. There goes the other tent.
narrador|If Tiny REALLY cries... the whole forest goes under water!
narrador|So Rewind turned back ten seconds.
narrador|It was still raining. Psssh. Again.
rewind|That did NOT help!
day|Big cry in ten seconds!
rewind|Think! Wet logs. No matches. No sun...
narrador|And then, he remembered.
narrador|When Oops falls, the forest laughs.
narrador|And when it laughs... there's a FLASH.
rewind|Tiny! What happens when you laugh?
tiny|Fire comes out. It's embarrassing.
rewind|Oops! I need you to FALL!
oops|I trained my whole LIFE for this!
narrador|Five seconds!
narrador|Oops jumped. And he landed... perfectly.
oops|I did it! I didn't fall!
glitch|The ONE time, Oops! The ONE time!
narrador|Three! Two!
narrador|And then, one of Granny's cookies rolled by.
narrador|Oops stepped on it.
narrador|He slipped. He spun. He bounced off Glitch.
narrador|He landed in a bucket.~0.9
tiny|Hee.~0.4
tiny|Hehehe! Hehe!
tiny|Ha ha ha ha ha!
narrador|FWOOOSH!
narrador|The fire came back. As big as a house!
narrador|Even the rain went home.
narrador|And then... the sun came up.
day|You survived! Ninety-nine nights!
#Rule number two
narrador|Tiny never went back to the dark.
narrador|Now he sleeps right next to the fire.
narrador|He snores. The tents fly away. Every night.
glitch|Worth it.
narrador|Kevin got a pizza.
narrador|Gary got a bigger microphone.
echo|THANK YOU! Thank you. Thank you.
narrador|And they fixed the old sign.
mia|Rule two. Never let Oops carry water.
oops|That's fair.
narrador|Everybody went to sleep. No more eyes in the dark.~0.5
narrador|Except... those.~0.5
tiny|Um... that's not me.
narrador|Bigger eyes. MUCH bigger eyes.
tiny|Mommy?
narrador|Wait. What?!
narrador|Whatever you do, do not comment the word TINY.
narrador|His mommy can read.
"""
FILTRO = {"tiny": "rubberband=pitch=1.22:formant=shifted", "echo": "aecho=0.8:0.6:90|180:0.35|0.18"}
falas, caps, n = [], [], 0
for linha in L.strip().splitlines():
    if linha.startswith("#"): caps.append({"n": len(caps) + 1, "titulo": linha[1:], "primeira": n + 1}); continue
    papel, texto = linha.split("|"); n += 1
    texto, _, p = texto.partition("~")
    f = {"id": f"l{n:03d}", "papel": papel, "texto": texto, "pausa": float(p) if p else 0.3, "_p": bool(p)}
    if papel in FILTRO: f["filtro"] = FILTRO[papel]
    falas.append(f)
for c in caps[1:]:
    f = falas[c["primeira"] - 2]
    if not f["_p"]: f["pausa"] = 0.6
for f in falas: del f["_p"]
json.dump(falas, open("roteiro/falas.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
json.dump(caps, open("roteiro/capitulos.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
if __name__ == "__main__":
    print(n, "falas ·", sum(len(f["texto"].split()) for f in falas), "palavras ·", len(caps), "capítulos ·", sorted({f["papel"] for f in falas}))
    for f in falas: print(int(f["id"][1:]), f["papel"][:4], f["texto"])
