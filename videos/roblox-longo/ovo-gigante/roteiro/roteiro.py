# "My 1 ROBUX Egg Gets BIGGER Every Level (1 to 100)". Escada: a cada nível o ovo fica maior e abre "um mapa novo".
# Virada: o ovo nunca cresceu, quem encolheu foi a turma. A selva é a grama, o deserto é a toalha do piquenique, a montanha
# é o bolo, o mar é a limonada, a caverna é o sapato do pai e o chefão gigante é a mãe.
# Plantado cedo: café na palavra da etiqueta, o pai usa pinça, botão cinza REBIRTH, ovo dourado que cheira a chocolate,
# abelha amiga do Oops, nugget de dinossauro. Nada da história do Short (guardiã, passos, Mama, pintinho).
# Linha: papel|texto · "#Título" abre capítulo · "~0.8" no fim do texto = pausa depois da fala.
import json
L = """
#The egg
narrador|This egg cost one Robux.
narrador|This is level one.
narrador|This is level twenty-five.
narrador|This is level fifty.
narrador|And THIS... is level one hundred.
rewind|It's LOOKING at me!
narrador|Nobody knew what was inside.
narrador|And nobody saw the one word missing on the tag.
narrador|Can YOU find it before level one hundred?
#Level 1: One Robux
day|Level one!
narrador|A sunny garden. A picnic. A big cake.
narrador|And Dad's egg shop.
inverted|The golden one! One MILLION Robux!
narrador|It was gold. It was shiny. And it smelled like chocolate.
rewind|I have... one Robux.
dad|Then you get that one.
narrador|Dad picked it up with kitchen tongs.
mia|Why the tongs?
dad|No refunds.
rewind|The tag says... it GETS bigger every level!
mia|There's coffee on that word.
rewind|It's fine! I can read!
oops|I'm naming it Nugget!
mia|You can't name an egg Nugget.
oops|It was that or Ketchup.
inverted|Ugly egg! Poke. Poke. Poke.
narrador|Everybody touched the egg. Everybody except Dad.
narrador|And on the egg, there was one gray button.
mia|Rebirth. Locked until level one hundred.
oops|What does it do?
rewind|Nothing! It's locked! Now... level UP!
narrador|Rewind gave it a hug. Level two!
narrador|Mia sang a song. Level three!
narrador|Oops dropped it on his foot. Level TEN!
narrador|And the whole world went white.
#Level 10: The jungle
day|Level ten!
mia|Whoa. Where are we?
narrador|The garden was gone. This was a jungle.
narrador|Green trees, taller than a house.
rewind|A new map! I unlocked a NEW MAP!
narrador|And the egg was as tall as Rewind.
oops|Nugget! You got so BIG!
mia|These trees have no branches.
narrador|Mia opened her notebook. Weird thing number one.
narrador|Then they heard a helicopter.
inverted|Finally! My private helicopter!
narrador|It was not a helicopter.
narrador|It had wings. And stripes. And a tail like a SWORD.
rewind|RUN!
narrador|A bee! As big as a cow!
oops|Nice cow. Niiice cow.
narrador|It landed on Oops. It sniffed him.
narrador|And it licked the ketchup off his face.
oops|I think... she's my best friend now.
rewind|This game has AMAZING graphics!
narrador|Now YOU look. One thing in this jungle does not belong here.
narrador|Look behind the trees. It's orange.~0.7
narrador|Did you see it? They didn't.
narrador|One giant drop of water fell on the egg.
narrador|Ding! Ding! Ding!
#Level 25: The red desert
day|Level twenty-five!
narrador|Now the egg was as big as a car.
narrador|And the ground was red. And white. In perfect squares.
rewind|The CHECKERS Desert! Legendary map!
inverted|It's soft. Why is the desert SOFT?
mia|Weird thing number two.
narrador|Then, the ground started to march.
narrador|Ants. One hundred ants. As big as dogs.
oops|Awww! Puppies!
narrador|The puppies picked up the egg.
rewind|HEY! That's my Nugget!
narrador|And they ran.
rewind|How do you stop one hundred ants?!
mia|Ants always follow a line.
narrador|So Mia drew one. With ketchup.
narrador|The line went left. The ants went left.
narrador|The line made a circle. The ants made a circle.
narrador|And the line ended... at Inverted.
inverted|Why am I covered in KETCHUP?!
narrador|One hundred ants dropped the egg. And picked up Inverted.
inverted|You'll hear from my LAWYER!
narrador|And then, the egg... giggled.
rewind|Did it just LAUGH?
narrador|Ding! Ding! Ding!
#Level 40: Candy Mountain
day|Level forty!
narrador|The egg was as big as a house.
narrador|And in front of them... a pink mountain. With sprinkles.
oops|This is the best day of my LIFE!
narrador|On the top, there was a tower. And the tower was on fire.
mia|Who puts a candle on a mountain?
narrador|Weird thing number three.
narrador|They pushed the egg up. And up. And up.
narrador|And on the top of the mountain, somebody was waiting.
inverted|You've been... INVERTED!
narrador|He had a crown. He had one hundred ants. He had frosting in his hair.
inverted|I am the KING of this mountain!
rewind|You were gone for TWO MINUTES!
inverted|And that egg... goes DOWN!
narrador|He pushed the egg. The egg didn't move.
narrador|He kicked the egg. The egg didn't move.
narrador|Oops sneezed.
oops|Oops.
narrador|The egg rolled!
narrador|Down the frosting! Over the sprinkles! Faster! FASTER!
rewind|NUGGEEEET!
narrador|Rewind ran on top of it. Backwards. Screaming.
narrador|It jumped off the mountain...
narrador|...and it landed in something wet.
#Level 50: The yellow sea
day|Level fifty!
narrador|The egg was as big as a ship.
narrador|Good. Because now they needed a ship.
narrador|All around them, there was a sea. A bright yellow sea.
mia|Nobody drinks the yellow water.
oops|Too late. It's LEMONADE!
narrador|Weird thing number four.
narrador|Inverted sailed next to them. On his golden egg.
inverted|My egg is better! My egg is... sweating?
narrador|Eggs don't sweat. Chocolate does.
narrador|Then it got cold. Very cold.
rewind|ICEBERG!
mia|Icebergs are not CUBES, Rewind!
rewind|This one is premium!
narrador|CRUNCH! The egg got its first crack.
narrador|And inside the egg... something moved.~0.4
narrador|Tap. Tap. Tap.
rewind|Hello? Nugget?
narrador|Tap. Tap.
oops|She says hi!
narrador|BOOM.~0.4
narrador|BOOM.~0.4
narrador|Something was walking. Something HUGE.
narrador|And then, somebody picked up the sea.
mia|You can't pick up a SEA!
narrador|The sea tilted. Everybody slid.
narrador|They fell for ten seconds. Into the dark.
#Level 75: The cave
day|Level seventy-five!
narrador|The egg was as big as a castle.
narrador|And they were in a cave. It was warm. It was soft. And...
oops|EWWW! Who did THAT?
narrador|The smell had a color. It was green.
rewind|It smells like... cheese.
mia|It smells like your DAD.
narrador|Inverted fainted. He woke up. He fainted again.
narrador|And the egg was stuck in the door.
rewind|Everybody, push!
narrador|One. Two. Three!
narrador|POP!
mia|Rewind. Look at the cave.
narrador|The cave had shoelaces.
rewind|Cool design!
narrador|Rewind was very good at Roblox. He was not good at clues.
#Level 90: The final boss
day|Level ninety!
narrador|The egg was as big as a mountain.
narrador|BOOM. BOOM. BOOM.
narrador|The footsteps were back. And a shadow covered everything.
giant|WHERE... ARE... YOU?
inverted|It's the FINAL BOSS!
narrador|The giant had legs like towers. And a metal sword as big as a bus.
rewind|We fight together! CHAAARGE!
narrador|They attacked the giant's shoe.
narrador|Punch! Kick! Bite!
narrador|The giant scratched her foot.
narrador|And everybody flew.
giant|REWIND... DINNER...
rewind|Wait. How does the boss know my NAME?
mia|And why does the boss make... dinner?
narrador|Nobody moved.
mia|Rewind. Give me the tag.
#Level 99: The missing word
day|Level ninety-nine!
narrador|Mia opened her notebook.
mia|Trees with no branches. That was GRASS!
mia|A soft desert with red squares. The picnic blanket!
mia|A candle on a mountain. The CAKE!
mia|A yellow sea, with ice cubes. Lemonade!
mia|And that cave was your dad's SHOE!
oops|I knew it smelled like family.
narrador|Then Mia cleaned the coffee off the tag.
narrador|It did not say, it GETS bigger.
narrador|It said... it LOOKS bigger.
rewind|The egg never grew.
mia|WE got smaller.
narrador|Everybody who touched the egg. That's why Dad used tongs!
narrador|And the final boss...
mom|Rewind! Dinner! Where are those kids?
narrador|...was Mom. With a spatula.
narrador|Rewind Kid was smaller than an ant.
inverted|I'm THIS big?!
narrador|And then, behind them... crack.
#Level 100: It hatches
day|Level one hundred!
narrador|The egg opened.
narrador|First, one eye. Bigger than a door.
narrador|Then, the teeth.
oops|Nugget is a DINOSAUR!
oops|A DINO... NUGGET!
mia|Okay. That name is perfect.
nugget|Rawr?
narrador|She was a baby. She was cute. And she was hungry.
rewind|RUUUN!
narrador|They ran across the desert. They ran into the jungle.
narrador|Nugget thought it was a game.
narrador|And Oops tripped. Of course he did.
oops|Go without me! Tell the bee I love her!
narrador|The big mouth opened...
narrador|And somebody jumped in front of Oops.
narrador|Inverted. With his golden egg.
inverted|It cost a million Robux...
inverted|But it IS chocolate.
narrador|He closed his eyes. And he threw it.
narrador|Gulp.
narrador|Nugget stopped. Nugget smiled. Nugget burped.
narrador|And she licked Inverted from his shoes to his hair.
inverted|I hate this. ...Do it again.
#The lawn mower
narrador|But they were still tiny. And far away, they heard Dad.
dad|Huh. This grass is too tall.
narrador|VROOOOM!
mia|He's cutting the JUNGLE!
rewind|DAD! STOP! DOWN HERE!
narrador|To Dad, that sounded like a mosquito.
oops|Guys! The gray button isn't gray anymore!
narrador|Rebirth. Unlocked.
mia|Rebirth sends you back to level ONE!
rewind|And at level one... we were BIG!
narrador|But the button was on top of the shell. Too high to climb.
narrador|The mower was ten steps away. Five steps. Three!
narrador|And then they heard a helicopter.
oops|My BEE!
narrador|Rewind jumped on the bee. Up! Up! UP!
rewind|Let me run that back!
narrador|And he jumped.~0.4
narrador|Click.
narrador|Ninety! Seventy-five! Fifty! Forty! Twenty-five! Ten!
#Back to level 1
day|Level one!
narrador|The mower stopped. One inch from Rewind's shoe.
dad|Huh. Where did you guys come from?
rewind|You sold me a SHRINKING egg!
dad|It was one Robux.
narrador|And in Rewind's hand, there was one tiny dinosaur.
nugget|Rawr.
narrador|As big as... a nugget.
mom|Who left FOOTPRINTS on my cake?!
narrador|Tiny footprints. All the way to the top.
oops|The mountain was delicious.
mia|Wait. Where is Inverted?
tinyinv|I am still the KING of this mountain!
narrador|He missed the Rebirth. He was eating.
oops|No problem! One more click!
mia|NO! Read the back of the tag!
narrador|Never... press... Rebirth... twice.
narrador|Click.
oops|Oops.
gigoops|Guys? Why is the house so SMALL?
narrador|Whatever you do, do not comment the word NUGGET.
narrador|She will think it's dinner.
"""
FILTRO = {"giant": "rubberband=pitch=0.62:tempo=0.82,aecho=0.8:0.7:70|140:0.4|0.25", "nugget": "rubberband=pitch=1.1:formant=shifted",
          "tinyinv": "rubberband=pitch=1.5:formant=shifted", "gigoops": "rubberband=pitch=0.68:tempo=0.9,aecho=0.8:0.7:80|150:0.35|0.2"}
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
