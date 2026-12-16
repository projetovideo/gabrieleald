# "This Roblox OBBY Gets HARDER Every Time I DIE!". Escada de MORTES (0 → 100): cada morte, o Glitch puxa a alavanca e
# o obby ganha um obstáculo. Pista escondida: onde alguém morre fica um bloco cinza com carinha e nome ("OOF block").
# Os blocos do Oops (sempre caindo um pouco mais longe e mais alto) viram a escada até o botão. Virada: o Oops, que
# "estraga tudo", construiu a ponte. Mascote: o frango de borracha Kevin (squeak). Aposta: camiseta "I LOVE REWIND".
# Linha: papel|texto · "#Título" abre capítulo · "~0.8" no fim do texto = pausa depois da fala.
import json
L = """
#The obby
narrador|You know that obby. The one where you die on the FIRST jump.
narrador|The kill brick you didn't see.
narrador|The lag that drops you right into the lava.
narrador|Now imagine an obby that gets HARDER... every time you die.
narrador|Death one: the floor turns into lava.
narrador|Death fifty: the blocks get as small as a coin.
narrador|Death seventy-five: HIM.
guardian|NOBODY... BEATS... MY OBBY!
narrador|How do you win an obby that never gets easier?
narrador|And why does Oops leave something behind... every time he dies?
#Death 0: The bet
day|Death zero!
narrador|A sunny island. Ten easy jumps. One golden button at the top.
narrador|And one sign.
mia|This obby gets HARDER every time you die.
inverted|My obby. I built it. And nobody has EVER won.
rewind|Ten jumps? I could do this with my eyes closed.
inverted|Then let's make a bet.
inverted|If you win... I wear THIS.
narrador|A pink shirt. It said: I love Rewind.
mia|Oh, I NEED to see that.
inverted|But if I win... your name becomes NOOB. Forever.
rewind|Deal!
narrador|And next to the button, there was Glitch.
glitch|Hehehe... CHAOS!
narrador|Glitch had one job. Every time someone died, he pulled the lever.
narrador|The DIFFICULTY lever.
oops|Can I go first? Please? I'm super good at obbies!
mia|You fell off the loading screen.
oops|That was ONE time.
narrador|Every player got a free starter item.
narrador|Rewind got a speed coil. Mia got a jump boost.
narrador|Oops got a rubber chicken.
oops|I'm calling him Kevin.
narrador|Squeak.
rewind|Okay. Three... two... one... GO!
narrador|Oops took one step. His shoelace was untied.
narrador|He did not jump. He just... fell.
oops|OOF!
#Death 1: The floor is lava
day|Death one!
narrador|Ding! The counter went up. Deaths: one.
narrador|Glitch pulled the lever.
glitch|Hehehe!
narrador|And the grass started to glow. Orange.
rewind|Lava. Classic. Easy.
narrador|Oops respawned at the start. Kevin too.
mia|Wait. What's that gray block?
narrador|Right where Oops fell, there was a little gray block.
narrador|With a sad face. And a name. Oops.
inverted|Decoration. Ignore it.
narrador|Remember that block. Nobody else did.
rewind|Watch and learn. Let me run that back!
narrador|Rewind jumped. One. Two. Three. Perfect.
narrador|Then Oops jumped right after him.
oops|Kevin, hold on!
narrador|He landed on Rewind's head.
rewind|Oops, get OFF!
narrador|They both fell.
rewind|OOF!
oops|OOF!
narrador|Ding. Ding. Deaths: three.
mia|Three?! We just STARTED!
inverted|Pull it, Glitch! Pull it!
glitch|Pulling! Pulling! Hehehe!
#Death 5: The spinning bar
day|Death five!
narrador|The island got bigger. The jumps got longer.
narrador|And in the middle... a giant spinning bar.
glitch|Weee! Spin, spin, spin!
mia|Okay. We wait for the bar. Then we run.
narrador|Mia waited. One... two... NOW!
narrador|She made it. Mia was on the other side.
mia|You guys are SO slow.
narrador|Rewind ran. The bar came back.
narrador|BONK.
narrador|Rewind flew. Very, very far.
rewind|I meant to do that!
narrador|Oops did not run. Oops hugged the bar.
oops|Kevin! We're FLYING!
narrador|Around. And around. And around.
narrador|And into the lava.
oops|OOF.
narrador|Another gray block. Same sad face. Same name.
narrador|But this one was a little further. And a little higher.
mia|Hey, Oops. Do you ever die in the same place twice?
oops|I never die in the same place! I'm creative!
narrador|Ding. Ding. Ding. Deaths: ten.
#Death 10: The glass blocks
day|Death ten!
narrador|Now every block was made of glass.
narrador|Step on one, and it breaks in one second.
inverted|Fun fact. Half of them are FAKE.
rewind|Which half?
inverted|That's the fun part!
narrador|Rewind looked closely. The real ones had a tiny crack.
rewind|Crack. No crack. Crack. EASY!
narrador|Jump. Jump. Jump. Rewind was almost there.
narrador|And then... the lag hit.
narrador|The whole world froze. For three seconds.
rewind|NO! Not the LAG!
narrador|Ping: nine thousand.
narrador|When the game came back, he was already in the lava.
rewind|OOF.
narrador|Mia laughed so hard, she fell too.
mia|OOF!
oops|Don't worry, guys! I'll save you!
narrador|He did not save them.
oops|OOF.
narrador|Now YOU look. Look at the gray blocks of Oops.~0.5
narrador|One. Then two. Then three. Each one a little higher.~0.7
narrador|Did you see it? Nobody in the game did.
narrador|Deaths: twenty-five.
#Death 25: The rising lava
day|Death twenty-five!
narrador|Now the lava doesn't wait. The lava RISES.
narrador|One block every ten seconds.
mia|We have to go UP! Fast!
narrador|Inverted went first. Of course. He knew every jump.
inverted|My obby, my rules! See you at the top, NOOB!
rewind|He's cheating! He has a golden speed coil!
inverted|It's not cheating. It's PREMIUM.
narrador|Then Glitch pulled the lever. By accident.
glitch|Oops. Wrong lever. Hehehe.
narrador|The speed coil turned into a SLOW coil.
narrador|Inverted moved like a snail. A very sad snail.
inverted|Glitch... WHY?!
glitch|Chaos doesn't pick sides, boss!
narrador|The lava touched his shoe.
inverted|OOF!
rewind|Ha! Now you know how it feels!
narrador|Then the lava touched Rewind's shoe.
rewind|...OOF.
narrador|Only one player was still alive. Oops.
narrador|He looked at Kevin. Kevin looked at him.
oops|Kevin. I'm scared.
narrador|Squeak.
narrador|He stepped on Kevin. He slipped.
oops|OOF!
narrador|One more gray block. Higher than all the others.
#Death 50: Five more minutes
day|Death fifty!
narrador|The obby was so hard now, the sign changed color.
narrador|Difficulty: NIGHTMARE.
narrador|And then, a message in the chat.
narrador|Mom joined the game.
mom|Rewind. Phone. Down. NOW.
rewind|Mom! I'm in the middle of something!
mom|Five more minutes. Then bed.
narrador|A timer appeared. Five minutes.
inverted|Tick, tock, NOOB!
narrador|Now the blocks were tiny. As small as a coin.
narrador|And they moved. Left. Right. Left.
mia|I can't even SEE them!
narrador|Mia jumped. Missed.
mia|OOF.
narrador|Rewind jumped. Missed.
rewind|OOF.
narrador|Inverted jumped. Missed.
inverted|OOF! Hey! It's MY obby!
glitch|Not anymore, boss! Hehehe!
narrador|And Oops? Oops just walked into the lava.
mia|Oops! WHY?!
oops|I was tired of waiting!
narrador|Look at the lava now. Count the gray blocks.~0.5
narrador|They're not random. They make a line.~0.6
narrador|Deaths: seventy-five.
#Death 75: The Guardian
day|Death seventy-five!
narrador|The whole island shook.
narrador|Something huge climbed out of the lava.
narrador|A block. As big as a building. With angry red eyes.
guardian|I AM THE OBBY GUARDIAN!
guardian|NOBODY... TOUCHES... MY BUTTON!
mia|Okay. Nobody touch his button.
oops|Kevin, say hi.
narrador|Squeak.
guardian|...Hi.
narrador|Then the Guardian punched the obby.
narrador|The jumps flew everywhere. Like popcorn.
narrador|Now there was no path. Just lava. And the button. Far, far away.
rewind|Three minutes left!
narrador|Rewind took his speed coil. He ran. He jumped the longest jump of his life.
narrador|And he landed... on the Guardian's nose.
guardian|Ah... ah... ACHOO!
narrador|He sneezed Rewind into the sky.
rewind|OOOOOF!
narrador|Inverted tried to talk to it.
inverted|Guardian! It's me! Your creator!
guardian|Who?
narrador|BONK.
inverted|OOF.
narrador|Mia tried to sneak past it. On tiptoes.
guardian|I SEE YOU.
mia|OOF.
narrador|Deaths: ninety-nine.
#Death 99: The impossible jump
day|Death ninety-nine!
narrador|One minute left.
narrador|The button was one hundred blocks away. Over the lava.
mia|Nobody can jump that far. Nobody.
rewind|Then we lost. My name is Noob now.
inverted|Noob. Noob! I love it!
narrador|Oops sat down next to the lava. With Kevin.
oops|Sorry, guys. Every time, it's me.
oops|I die. It gets harder. It's all my fault.
narrador|Rewind looked at the lava. At all the gray blocks.
narrador|Every place where Oops had died. One block. Then another. Then another.
rewind|Wait. Oops. Where did you die the first time?
oops|At the start. On the first jump.
rewind|And the second time?
oops|A little further.
rewind|And the third? And the fourth?
oops|A little further. A little higher.
narrador|Rewind zoomed out.~0.4
narrador|Ninety-nine gray blocks. One after another.
narrador|Going up. Over the lava. All the way to the button.
mia|It's a STAIRCASE!
rewind|Oops! You didn't fail ninety-nine times!
rewind|You built us a BRIDGE!
oops|I... did?
narrador|But there was one gap. The very last step.
narrador|One block was missing. Right before the button.
mia|We need one more death.
narrador|Everybody looked at Oops.
oops|For the team. Kevin, you stay with Rewind.
#Death 100: The last block
day|Death one hundred!
narrador|Oops ran up the gray steps. Over the lava.
narrador|Thirty seconds left.
guardian|NOBODY... TOUCHES...
narrador|Rewind squeezed Kevin. Squeak!
guardian|Kevin?
narrador|The Guardian looked down. Just for one second.
narrador|And Oops jumped. Right into the gap.
oops|For the TEAAAM!
oops|OOF!
narrador|Ding. Death one hundred.
narrador|And the last gray block appeared. Right where it was missing.
rewind|Let me run that back!
narrador|Rewind ran. Up the steps. Ninety-eight. Ninety-nine. One hundred!
narrador|Ten seconds. Five. Three...
narrador|He jumped. And slapped the golden button.
narrador|Ding.~0.5
narrador|YOU WIN.
#The winner
narrador|Fireworks. Confetti. Even the Guardian clapped.
guardian|Good job... tiny friend.
narrador|Oops respawned at the top. Kevin was waiting for him.
oops|We did it, Kevin!
rewind|No. YOU did it, Oops.
narrador|And Inverted had to keep his promise.
narrador|The pink shirt. I love Rewind.
inverted|This is the worst day of my life.
mia|It looks GREAT on you!
glitch|Hehehe! Screenshot!
narrador|Click.
narrador|Then Mom walked in.
mom|Time's up. Bed. NOW.
rewind|Yes, Mom.
narrador|Rewind looked at the sign one last time.
narrador|It had changed.
mia|Now it gets harder... every time you WIN.
narrador|The ground started to glow. Orange.
rewind|Oops...
oops|What? I didn't do anything!
narrador|Whatever you do... do NOT comment OOF.
narrador|Glitch is watching. And he still has the lever.
"""
FILTRO = {"guardian": "rubberband=pitch=0.62:tempo=0.82,aecho=0.8:0.7:70|140:0.4|0.25"}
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
