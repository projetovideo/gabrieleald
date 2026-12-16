# Teste no estilo do canal 2 (estudo canal2-analise.md): "1 NOOB vs EVERY Roblox BOSS (Level 1 to 100)".
# Escada de 8 chefes, gancho com 3 dores do Roblox em 2ª pessoa, narração em 3ª pessoa, mascote-objeto (Steve, a meia,
# dano zero) plantado no começo e que resolve o clímax, CTA de palavra proibida. Gera roteiro/falas.json e capitulos.json.
# Linha: papel|texto · "#Título" abre capítulo.
import json
L = """
#Only a sock
narrador|You join an obby and touch one red brick. Oof.
narrador|You open an egg, and you get... a rock.
narrador|You finally beat a boss, and the server shuts down.
narrador|Now imagine fighting every boss in Roblox.
narrador|Level one... to level one hundred.
narrador|With zero Robux. No sword.
narrador|And one old sock.
narrador|Ten thousand players tried.
narrador|Nobody made it to the top.
narrador|Except the worst player on the server.
#Noob mode
narrador|This is Rewind. Usually.
narrador|Today, he's a noob.
rewind|Oops! What did you press?
oops|The big red button. It said DON'T.
narrador|Reset account. Everything gone.
narrador|His skins. His pets. His nine thousand Robux.
narrador|All that was left was a yellow face.
rewind|I look like a banana.
narrador|So Rewind did the only thing a noob can do.
narrador|He joined a random game.
narrador|Boss Tower.
narrador|One hundred levels. Eight bosses.
narrador|And one rule on the door.
narrador|Beat a boss, and you keep what it drops.
glitch|Noob spotted! Free kill!
narrador|Pros everywhere. Diamond swords. Golden wings.
narrador|Rewind checked his inventory.
narrador|One slot.
narrador|One item.
narrador|Old Sock. Rarity: common. Damage: zero.
glitch|Ha! Zero damage! Useless!
rewind|He's not useless.
rewind|His name is Steve.
narrador|Steve did not say anything. Steve is a sock.
#Level 1: The Slime
day|Level one!
narrador|The first boss was a slime.
narrador|Small. Green. Very wobbly.
narrador|Ten pros jumped in at the same time.
narrador|Swords. Lasers. Fireballs.
narrador|The slime split in two.
narrador|Then four.
narrador|Then sixty-four.
glitch|Why are there MORE of them?!
narrador|Every hit made more slimes.
narrador|Rewind couldn't hit anything.
narrador|So he didn't.
narrador|He just sat down. Next to the slime. With Steve.
narrador|And the slime stopped.
narrador|It wasn't angry.
narrador|It was cold.
narrador|Rewind put the sock on it, like a tiny hat.
rewind|Better?
narrador|The slime purred.
narrador|All sixty-four slimes jumped back into one.
narrador|And it gave up.
narrador|Boss defeated. One out of eight.
narrador|Drop: Bouncy Boots.
#Level 10: Speedy
day|Level ten!
narrador|Level ten was Speedy.
speedy|Catch me if you can, noob!
narrador|Speed: nine hundred ninety-nine.
narrador|He ran around the whole map. In one second.
narrador|The pros chased him.
narrador|Nobody touched him.
narrador|Rewind didn't chase.
narrador|He put Steve on the floor.
narrador|Right in the middle of the track.
glitch|What is that going to do?
narrador|Speedy came around the corner at full speed.
narrador|Saw a sock.
speedy|Is that a SOCK?
narrador|Slipped.
narrador|Spun.
narrador|And flew right off the edge of the map.
narrador|Into the void.
narrador|Boss defeated. Two out of eight.
narrador|Drop: Speed Coil.
rewind|Good job, Steve.
glitch|It's just a sock! That was luck!
#Level 25: The Lava Golem
day|Level twenty-five!
narrador|The floor is lava.
narrador|Not the game. The actual floor.
narrador|And standing in it, the Lava Golem.
golem|Nobody. Touches. My. Floor.
narrador|Every ten seconds, the lava rose.
narrador|The pros climbed on chairs. On tables. On each other.
narrador|Rewind had Bouncy Boots.
narrador|Boing. Boing. Boing.
narrador|He bounced from couch, to lamp, to bookshelf.
narrador|But the Golem was too hot to touch.
narrador|Swords melted. Shields melted.
glitch|My diamond sword! It cost four thousand Robux!
narrador|Then Rewind noticed something.
narrador|The Golem was crying.
narrador|Lava tears.
golem|Everybody steps on my floor... and nobody says hi.
narrador|Rewind bounced down. Right next to him.
rewind|Hi!
narrador|Steve waved. Well, Steve flopped. Close enough.
narrador|The lava cooled into a nice, warm floor.
narrador|Boss defeated. Three out of eight.
narrador|Drop: Gravity Coil.
#Level 50: The Tycoon King
day|Level fifty!
narrador|The Tycoon King had everything.
narrador|A thousand droppers. A golden castle.
narrador|And a pile of Robux taller than the tower.
king|Kneel, noob! I'm the richest player in Roblox!
narrador|He threw Robux at the pros. Bonk. Bonk.
narrador|Every coin knocked someone out.
narrador|Pros started selling him their swords.
narrador|Then their wings.
narrador|Then their usernames.
glitch|I'm now called Player nine nine seven two!
narrador|The King looked at Rewind.
king|And what will YOU sell me?
narrador|Rewind held up Steve.
king|A sock? Ha! What's it worth?
narrador|Rewind checked the price tag.
narrador|Zero Robux.
narrador|The King laughed so hard he pressed BUY.
narrador|And the moment he did...
narrador|his inventory was full.
narrador|One million items. Plus one sock.
narrador|The castle couldn't hold it.
narrador|The droppers overflowed.
narrador|Robux everywhere.
narrador|The King was buried in his own money.
king|Help! Too... rich!
narrador|Rewind pulled him out. And asked for one thing back.
rewind|Can I have my sock?
narrador|Boss defeated. Four out of eight.
narrador|Drop: one Robux. The King was very generous.
#Level 75: The Lag Monster
day|Level seventy-five!
narrador|Level seventy-five was... loading.
narrador|Still loading.
narrador|The Lag Monster.
lag|Your ping... is mine.
narrador|FPS sixty. Thirty. Two.
narrador|Everything froze.
narrador|The pros teleported backward every time they moved.
glitch|I pressed jump ten minutes ago!
narrador|By the way, if this video is lagging right now...
narrador|it's not your internet. It's him.
narrador|Rewind had one secret move left.
narrador|The thing he was named after.
narrador|The Rewind button.
narrador|Three seconds back in time. Once.
narrador|He pressed it.
narrador|Three seconds back. Before the Lag Monster loaded.
narrador|Rewind unplugged the router.
lag|No connection... no... me...
narrador|The Lag Monster was gone.
narrador|Boss defeated. Five out of eight.
narrador|But the Rewind button was cracked.
narrador|Rewinds left: zero.
rewind|Okay. No more do-overs.
#Level 90: The Chat Ghost
day|Level ninety!
narrador|The Chat Ghost lived inside the chat filter.
ghost|Say anything. I dare you.
narrador|Every word turned into hashtags.
glitch|Guys, attack on three! One, two...
narrador|Hashtag, hashtag, hashtag.
narrador|Nobody could make a plan.
narrador|Nobody could ask for help.
narrador|Two pros attacked each other by accident.
narrador|Rewind didn't type.
narrador|He did an emote.
narrador|Wave.
narrador|Point.
narrador|Dance.
narrador|Everyone copied him.
narrador|Fifty players, dancing in the same direction.
narrador|Right at the Ghost.
ghost|No words? I can't filter dancing!
narrador|Boss defeated. Six out of eight.
narrador|Drop: Emote Pack.
#Level 99: Inverted Rewind
day|Level ninety-nine!
narrador|Level ninety-nine looked familiar.
inverted|Hello, little noob.
narrador|Inverted Rewind. Rewind's evil copy.
narrador|He copies every move you make. But better.
narrador|Rewind jumped. Inverted jumped higher.
narrador|Rewind threw the Speed Coil. Inverted threw it back.
narrador|Rewind danced. Inverted danced better.
inverted|I can copy anything you do!
narrador|So Rewind did nothing.
narrador|Nothing at all.
narrador|And Inverted did nothing better.
narrador|Five minutes.
narrador|Ten minutes.
narrador|Nineteen minutes.
inverted|Why are we waiting?
narrador|Twenty minutes.
narrador|You have been idle for twenty minutes. Disconnected.
narrador|Inverted got AFK kicked.
narrador|Rewind wiggled one finger. Just in time.
narrador|Boss defeated. Seven out of eight.
#Level 100: Banhammer
day|Level one hundred.
narrador|The top of the tower.
narrador|And standing there, the biggest admin bot ever made.
narrador|Banhammer.
banhammer|Rule one. Anyone who does damage... gets banned.
narrador|The last pros charged.
narrador|Diamond sword. Banned.
narrador|Golden wings. Banned.
narrador|Fireball. Banned.
glitch|I didn't even hit him yet!
narrador|Banned.
narrador|Then Banhammer turned to Rewind.
narrador|Bouncy Boots. Banned.
narrador|Speed Coil. Banned.
narrador|Gravity Coil. Banned.
narrador|One Robux. Banned.
narrador|Rewind button. Already broken.
banhammer|Items: none. Plan: none. Way out: none.
narrador|Rewind looked at his hand.
narrador|One item left.
narrador|Steve.
banhammer|Scanning. Old Sock. Damage...
narrador|Zero!
banhammer|Error. Cannot ban. Target is not dangerous.
narrador|Steve hopped forward.
narrador|One hop.
narrador|Two hops.
narrador|Nobody stopped him. Steve wasn't dangerous.
narrador|He hopped up Banhammer's arm.
narrador|Onto the control panel.
narrador|And landed on one big red button.
narrador|Unban all.
banhammer|No, no, NOOO!
narrador|Swords came back. Wings came back. Players came back.
narrador|Every boss Rewind beat.
narrador|All of them, standing behind one noob.
narrador|And one sock.
narrador|Boss defeated. Eight out of eight.
#The ending
narrador|Ten thousand players tried Boss Tower.
narrador|One noob finished it.
narrador|Rewind got everything back. His skins. His pets. His Robux.
narrador|But he stayed a noob. Just for today.
narrador|The Slime got a real hat.
narrador|Speedy got a sock-proof track.
narrador|The Golem got friends who say hi.
narrador|The King opened a shop where everything costs zero.
narrador|Even Glitch said sorry.
glitch|Fine. Steve is not useless.
narrador|That night, Rewind got home.
granny|Has anybody seen my sock?
narrador|Rewind stared at Steve.
narrador|Steve looked at Rewind.
rewind|Nope.
narrador|Whatever you do, do not comment STEVE.
narrador|He'll get a big head.
rewind|He doesn't have a head.
narrador|Comment it anyway.
"""
falas, caps, n = [], [], 0
for linha in L.strip().splitlines():
    if linha.startswith("#"): caps.append({"n": len(caps) + 1, "titulo": linha[1:], "primeira": n + 1}); continue
    papel, texto = linha.split("|"); n += 1
    falas.append({"id": f"l{n:03d}", "papel": papel, "texto": texto, "pausa": 0.3})
for c in caps[1:]: falas[c["primeira"] - 2]["pausa"] = 0.9
json.dump(falas, open("roteiro/falas.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
json.dump(caps, open("roteiro/capitulos.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
print(n, "falas ·", sum(len(f["texto"].split()) for f in falas), "palavras ·", len(caps), "capítulos ·", sorted({f["papel"] for f in falas}))
