# "The LAVA Rises Every Minute in This Roblox Tower… Who Pressed the BUTTON?!". Formato MISTÉRIO (estilos/roblox-longo/formato-misterio.md).
# Regra quebrada no 1º segundo: alguém aperta o botão da lava; a cada minuto: DING (micro-ondas) → CLICK → a lava sobe.
# Pista à vista desde o começo: a setinha roxa de mouse no canto da tela. Culpada: a MÃE, no "parent mode" do outro tablet,
# chamando para o jantar. Plantado: a plataforma TEAM JUMP (6 jogadores; eles são 5) → a mãe é a 6ª e todos sobem.
# Diferente do elevador (laço no tempo do próprio herói): aqui o REWIND só serve para seguir a seta para fora do jogo.
# Linha: papel|texto · "#Título" abre capítulo · "~0.8" no fim do texto = pausa depois da fala.
import json
L = """
#The lava button
narrador|This Roblox tower has ONE rule.
narrador|NEVER press the lava button.
narrador|Click.
narrador|Somebody pressed it.
rewind|Not me!
mia|Not me!
oops|Not me!
inverted|Not me!
glitch|Hehehe... not me!
narrador|Five players. Five "not me".
narrador|And now... the lava rises EVERY minute.
narrador|One hundred floors. The WIN button is at the top.
narrador|So who pressed the button? And why does it always click... right after a DING?
#Floor 1: The team pad
day|Floor one!
narrador|The lava was slow. For now.
narrador|A giant timer floated in the sky. Fifty-nine. Fifty-eight.
rewind|One minute per floor? Easy. I can climb ten floors a minute.
inverted|I can climb TWENTY.
mia|Guys. Look at this.
narrador|On the floor there was a golden pad. It said: TEAM JUMP.
narrador|Six players stand on it... and it launches everyone to the top.
oops|We're five! We just need one more!
inverted|Nobody joins this server. Nobody likes this tower.
glitch|Hehehe. I like it.
narrador|Five out of six. The pad stayed dark.
narrador|Remember that pad.
narrador|Then, in the corner of the screen... something small moved.
narrador|A little purple arrow. Like a mouse cursor.
narrador|Nobody saw it. Except you.
narrador|Ding.
narrador|Click.
narrador|The lava rose. One floor.
rewind|CLIMB! GO, GO, GO!
#Floor 10: Candy jumps
day|Floor ten!
narrador|Floor ten was made of candy. Pink jelly blocks. Lollipop poles.
mia|It's SO cute!
oops|Is it edible?
mia|Oops, no.
narrador|Oops licked a lollipop pole.
narrador|His tongue got stuck.
oops|My tongue is STUCK!
rewind|Oops! The lava is coming!
narrador|The timer said: ten... nine...
narrador|Mia grabbed one arm. Rewind grabbed the other.
narrador|POP! The tongue came free.
narrador|And they jumped. Jelly block. Jelly block. Jelly block.
narrador|Ding.
narrador|Click.
narrador|The lava ate the candy floor. All of it.
oops|My lollipop...
narrador|Then Mia found something.
narrador|A sticky note. Purple. Stuck on a candy wall.
mia|It says... FIVE MORE MINUTES?
inverted|With a question mark. That's a threat.
narrador|Everybody looked at Glitch.
glitch|Hehehe... what? I don't even have fingers!
narrador|He did have fingers.
#Floor 25: The ice floor
day|Floor twenty-five!
narrador|Floor twenty-five was ice. Slippery, shiny, blue ice.
narrador|Inverted went first. Of course.
inverted|Watch and learn, Rewind.
narrador|He ran. He slid. He spun.
narrador|Three times.
narrador|Right off the edge.
inverted|NOOOO!
narrador|OOF.
narrador|He respawned. On floor one.
narrador|Right next to the lava.
inverted|I'm FINE!
narrador|Rewind looked at the ice. Then at his shoes.
rewind|Socks. Ice is easier in socks.
narrador|Nobody knows why that worked. But it worked.
narrador|They slid all the way across. Like penguins.
mia|Wheee! So FAST!
narrador|And Inverted climbed back up. Twenty-five floors. Very angry.
inverted|I... am... BACK.
narrador|Then a sound came from somewhere.
narrador|Not from the game.
narrador|Ding.
rewind|What was that? A level up?
oops|It sounds like my mom's microwave.
narrador|Click. The lava rose.
narrador|Rewind looked at the timer. It said zero.
narrador|It ALWAYS said zero when it clicked.
narrador|And every click came right after a ding.
rewind|Ding. Click. Every minute. Someone is doing this on purpose.
#Floor 50: The laser floor
day|Floor fifty!
narrador|Floor fifty was dark. Red lasers everywhere.
glitch|Hehehe... my favorite floor!
narrador|Glitch jumped through the lasers. Zap. Zap. Zap.
narrador|It didn't even hurt. He was already glitchy.
mia|How do we get through?
oops|Easy! We just... dance!
narrador|Oops did a dance. A very bad dance.
narrador|And somehow... he dodged every single laser.
oops|I'm a NATURAL!
narrador|So they all danced. Rewind. Mia. And Inverted, very angry.
inverted|This is SO embarrassing.
narrador|At the end of the floor, there was a big screen.
narrador|It showed the lava button. Up close.
narrador|And under the button, very small... a label.
narrador|Half of it was melted by the lava.
mia|It says... P. A. R...
rewind|Parkour? Party?
narrador|The rest was gone.
narrador|Ding.
narrador|Click.
narrador|This time the lava rose TWO floors.
glitch|Hehehe... somebody is getting impatient!
narrador|Glitch was right. And he didn't even know why.
#Who pressed the button?
narrador|Floor fifty-one. The lava was ten floors below.
rewind|Okay. Meeting. Right now.
narrador|Rewind put every clue on a wall.
narrador|One. A purple arrow in the corner of the screen.
narrador|Two. A purple sticky note. Five more minutes.
narrador|Three. A ding. Then a click. Every single minute.
narrador|Four. A melted label. P. A. R.
inverted|It's Glitch. Obviously. Glitch is purple.
glitch|I'm PINK and GREEN!
mia|And he loves chaos.
glitch|Okay. That part is true.
oops|Let's vote!
narrador|They voted. Four votes. Glitch.
narrador|Glitch went to the timeout block. Hands up. No buttons.
glitch|Hehehe... this is SO unfair!
narrador|They waited.
narrador|Fifty-nine. Fifty-eight...
narrador|Three. Two. One.
narrador|Ding.
narrador|Click.
narrador|Glitch's hands were up the whole time.
mia|It wasn't Glitch.
glitch|TOLD YOU!
narrador|So... who do YOU think pressed the button?
narrador|Look again. The answer has been on the screen since the very first second.~0.8
#Floor 75: The kitchen floor
day|Floor seventy-five!
narrador|Floor seventy-five looked weird.
narrador|A giant fridge. A giant stove. A giant table.
oops|It's a KITCHEN obby!
narrador|They jumped from plate to plate. Spoon to spoon.
narrador|And in the middle of the table... a giant plate of spaghetti.
mia|Why is there spaghetti in a lava tower?
rewind|Why does it smell like... REAL spaghetti?
narrador|Rewind's stomach growled. Loudly.
narrador|He hadn't eaten in four hours.
narrador|Then a message popped up in the chat. In purple.
narrador|It said: DINNER.
inverted|Dinner? That's not a clue. That's a word.
narrador|Then Rewind saw something that made him freeze.
narrador|Under the message, there was a name.
narrador|The message came from... Rewind's own account.
mia|Rewind?! YOU pressed it?!
rewind|I didn't! I've been here the whole time!
inverted|I KNEW it! The hero is always the villain!
narrador|Ding.
narrador|Click.
narrador|Three floors this time.
#Floor 99: Lights out
day|Floor ninety-nine!
narrador|Then everything went dark.
narrador|No lights. No music. Only the glow of the lava.
oops|Guys? I can't see my feet.
mia|Hold hands!
narrador|They held hands. All five. In a line.
narrador|And one by one, they jumped in the dark.
narrador|Then a voice came. From very, very far away.
narrador|Not a game voice. A REAL voice.
mom|Rewind... I'm counting...
rewind|...Mom?
narrador|No. It couldn't be.
narrador|Moms don't play Roblox.
#The last minute
narrador|Floor one hundred. The WIN button was right there.
rewind|We made it! RUN!
narrador|Ten steps. Nine. Eight.
narrador|Ding.
narrador|Click.
narrador|And this time, the lava didn't rise one floor.
narrador|It rose ALL of them.
mia|RUUUN!
narrador|Too late.
narrador|Mia. OOF. Oops. OOF. Inverted. OOF. Glitch. OOF.
narrador|Only Rewind was left. On one tiny block. With lava all around.
narrador|And he still had one thing.
narrador|The REWIND button.
rewind|Let me run that back.
#The purple arrow
narrador|Everything went backwards.
narrador|The lava went down. The floors came back. The candy came back.
narrador|All the way to the very first second.
narrador|And this time, Rewind didn't look at the button.
narrador|He looked at the corner of the screen.
narrador|The purple arrow.
narrador|It moved. It clicked the button.
narrador|And Rewind followed it... out of the game.
narrador|Out of the screen. Out of his tablet.
narrador|Into the kitchen.
narrador|There was a second tablet on the counter.
narrador|Right next to the microwave.
narrador|And right next to the tablet... was Mom.
mom|Dinner's ready. I said it ONE time.
narrador|Ding. The microwave.
mom|Two times.
narrador|Click. The lava button.
mom|FIVE times!
rewind|MOM?! You pressed the lava button?!
mom|Parent mode. It came with the game.
narrador|The melted label. P. A. R.
narrador|PARENT.
#Every clue was Mom
narrador|Now everything made sense.
narrador|The purple arrow? Mom's mouse.
narrador|The sticky note? It was on Rewind's door. Since this morning.
mom|Five more minutes? You said that at LUNCH.
narrador|The ding? The microwave. Every minute, heating the spaghetti again.
mom|I heated that spaghetti NINE times.
narrador|The kitchen floor? Mom built it. In the game editor. Last night.
mom|It took me three hours. And you didn't even eat the spaghetti.
narrador|The message from Rewind's account?
mom|You left your account open on my tablet.
rewind|That was a long time ago!
mom|Yesterday.
narrador|And the voice on floor ninety-nine? That was just Mom. Down the hall.
mom|Rewind! I'm COUNTING!
narrador|Every. Clue. Was. Mom.
#Six players
narrador|Rewind looked at his tablet.
narrador|His friends were still in the tower. And the lava was still rising.
rewind|Mom. I'll come to dinner. I promise.
rewind|But my friends are stuck. And we need one more player.
narrador|Remember the golden pad? On floor one?
narrador|Six players stand on it... and it launches everyone to the top.
narrador|They were five.
mom|You want ME... to play?
rewind|Just one minute. Please?
narrador|Mom sighed. A very, very long sigh.
mom|One minute. Then dinner.
narrador|Mom joined the game.
narrador|Her avatar had glasses, a ponytail... and a wooden spoon.
oops|Is that... Rewind's MOM?
inverted|Why is her avatar SO cool?
narrador|Six players on the pad.
narrador|Six out of six.
narrador|The pad turned gold.
narrador|BOING!
narrador|All six flew up. Past the candy. Past the ice. Past the lasers. Past the kitchen.
narrador|Floor one hundred.
narrador|And who touched the WIN button first?
narrador|Mom.
narrador|YOU WIN!
mom|Huh. That was easy.
inverted|She never played before! How is she SO good?!
mom|I built the kitchen floor, sweetie.
#Dinner
narrador|Five minutes later, Rewind was at the table.
narrador|Real spaghetti. Not virtual.
rewind|Thanks, Mom.
mom|You're welcome. Now eat. It was heated nine times.
narrador|And then Dad walked in. Holding Mom's tablet.
dad|Hey. What does this big red button do?
rewind|DAD, NO!
narrador|Click.
narrador|In a tower far away... the lava woke up again.
oops|Not me!
narrador|Whatever you do... do NOT comment DINNER.
narrador|Mom is watching. And the microwave is still on.
"""
FILTRO = {}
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
