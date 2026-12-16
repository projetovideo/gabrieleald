# Episódio 2 (longo, 16:9): "What If The WHOLE WORLD Became GROW A GARDEN?" — gera roteiro/falas.json e roteiro/capitulos.json.
# Linha: (papel, texto) · "#Título" abre capítulo. Pausa padrão 0,45 s; 0,9 s no fim de capítulo.
import json
L = """
#What if the whole world became Grow a Garden?
narrador|What if the whole world turned into Grow a Garden?
narrador|You plant one tiny seed in your backyard.
narrador|Five seconds later...
narrador|a carrot the size of a car.
rewind|No way.
narrador|Your mom's kitchen grows pumpkins.
narrador|Your school becomes one giant garden.
narrador|And your whole town turns into a million little plots.
narrador|You'll find a golden fruit worth one million coins,
narrador|survive a thunderstorm that zaps everything you own,
narrador|and climb a beanstalk taller than the clouds.
narrador|But by day five,
narrador|you'll want one thing more than anything.
narrador|A slow, boring, normal little flower.
#Just dirt
narrador|This is you. Rewind Kid.
narrador|You play Grow a Garden every single day.
rewind|Plant. Pop. Harvest. Easy money!
narrador|But your real backyard?
narrador|Just dirt.
narrador|And one tiny sunflower.
narrador|Granny planted it forty days ago.
narrador|It's still the size of your thumb.
granny|Some things take time, sweetie.
rewind|Time is boring, Granny.
mom|Vegetables. Eat them. Now.
rewind|Ugh. Vegetables.
narrador|Then there's Mia. She waters her plants twice a day.
mia|Look! A new leaf!
narrador|One leaf. After a whole week.
narrador|And Oops.
oops|I planted a bean in my shoe!
narrador|Nothing grew. Except the smell.
#The World Seed
narrador|One night, the shop in your game restocks.
narrador|Eleven fifty-nine.
narrador|There's a seed you've never seen before.
narrador|The World Seed.
narrador|Price: zero coins.
narrador|You tap it.
narrador|A window pops up.
narrador|Plant in: the whole world?
rewind|Uh... yes?
narrador|Your screen flashes green.
narrador|And the lights go out.
#It actually WORKS
narrador|The next morning, your backyard looks different.
narrador|It's made of perfect little squares.
narrador|And there's a seed shop on your street.
narrador|Restock in five minutes.
narrador|You grab a carrot seed.
narrador|You push it into the dirt.
narrador|One.
narrador|Two.
narrador|Three.
narrador|Four.
narrador|Five.
narrador|Pop!
rewind|IT WORKS!
narrador|The rule is simple.
narrador|Plant it. Wait five seconds. Harvest.
narrador|Plus fifty coins.
narrador|Mom takes one bite.
mom|This is the best carrot I've ever had.
rewind|Mom. You said vegetables.
mom|Shh. Give me another one.
#Day 1: Grow everything
day|Day one.
narrador|You plant everything you can find.
narrador|Tomatoes. Pop.
narrador|Watermelons. Pop.
narrador|A pineapple taller than Dad.
dad|Who put a pineapple on my car?
narrador|You sell to the whole street.
narrador|Ten coins.
narrador|A hundred.
narrador|Ten thousand coins.
narrador|Oops tries again.
oops|Bean. Shoe. Five seconds.
narrador|Pop.
narrador|A whole tree comes out of his sneaker.
oops|Best. Day. Ever.
narrador|Even Mia is impressed.
mia|My tomatoes took a week. Yours took five seconds.
rewind|Welcome to the future.
narrador|Mia smiles. But only a little.
#Day 2: The whole town
day|Day two.
narrador|It's not just your backyard anymore.
narrador|The school field is plots.
narrador|The parking lot is plots.
narrador|The whole town is one giant garden.
narrador|And everyone's playing.
narrador|Your teacher grows apples instead of grading tests.
glitch|I hacked the sprinklers! Free water for everyone!
narrador|Then, at night, you hear footsteps.
narrador|Someone is in your garden.
narrador|Inverted Rewind.
inverted|Your garden. My coins.
narrador|He steals every single watermelon.
rewind|Hey! Those are mine!
inverted|In this game, stealing is allowed.
narrador|He's right. It is.
narrador|So Glitch builds you a trap.
narrador|A sprinkler. Pointing straight up.
narrador|Splash.
inverted|My cape!
#Day 3: The golden fruit
day|Day three.
narrador|There's a rumor going around town.
mia|Someone saw a golden fruit by the old water tower!
narrador|Golden fruit is the rarest mutation in the game.
narrador|It's worth one million coins.
narrador|Everyone runs.
narrador|Inverted runs faster.
narrador|But you know a shortcut.
narrador|Through Granny's backyard.
narrador|There it is.
narrador|A golden apple, glowing in the sun.
rewind|One. Million. Coins.
narrador|You buy Mom a car made of pumpkin.
narrador|You buy Dad a pineapple that doesn't land on his car.
narrador|You buy Oops new shoes. Seed-free.
narrador|You're the richest kid in town.
#Nothing is special anymore
narrador|But something feels wrong.
narrador|It's Mia's birthday.
narrador|You grow her a cake.
narrador|Five seconds. Pop.
mia|Thanks.
narrador|She doesn't even look at it.
mia|When everything grows in five seconds, nothing is special.
narrador|And Granny is sitting in the backyard.
narrador|Next to her tiny sunflower.
narrador|The only thing in the world that won't grow fast.
granny|It doesn't belong in a game, sweetie.
rewind|Then I'll make it belong.
narrador|You plant one last seed in your golden plot.
narrador|A Giant Bean.
narrador|Grow time: five seconds.
narrador|Size: unknown.
#Day 4: The storm
day|Day four.
narrador|The sky turns dark.
narrador|A message appears over the whole town.
narrador|Weather event: thunderstorm.
narrador|Lightning hits the plots.
narrador|Zap.
narrador|Every plant that gets hit turns electric.
narrador|Shocked mutation.
narrador|Worth more coins.
narrador|So everyone stands in the rain, waiting to get zapped.
oops|Zap me! Zap me!
narrador|Then lightning hits your golden plot.
narrador|The Giant Bean.
narrador|It doesn't grow in five seconds.
narrador|It grows in one.
narrador|Up.
narrador|And up.
narrador|And UP.
narrador|Right under Granny's house.
mia|Rewind! Granny's still inside!
narrador|The beanstalk lifts the whole house into the clouds.
granny|Rewind? Is it supposed to do this?
narrador|There's no ladder.
narrador|There's no item in the shop for this.
narrador|There's only you.
narrador|And a thousand hours of obby practice.
rewind|Okay. It's just an obby.
narrador|Leaf one. Jump.
narrador|Leaf two. Jump.
narrador|The wind pushes you sideways.
narrador|You hold on to the stem.
narrador|Leaf ten.
narrador|Leaf twenty.
narrador|And there's Inverted Rewind.
narrador|Climbing the other side.
inverted|The golden bean at the top is mine!
narrador|At the top, there are two things.
narrador|A golden bean worth ten million coins.
narrador|And Granny's house, sliding off the edge.
narrador|You don't even think.
narrador|You grab Granny's hand.
narrador|Inverted grabs the bean.
narrador|The house tips.
narrador|You pull Granny onto the biggest leaf.
narrador|And you ride it down like a slide.
narrador|Through the clouds.
narrador|Through the rain.
narrador|Right back into the backyard.
granny|Best ride since nineteen eighty-five.
narrador|Somewhere above you, Inverted is still holding his bean.
inverted|Uh... how do I get down?
#Day 5: Some things take time
day|Day five.
narrador|You know this world has to end.
narrador|But there's no undo button.
narrador|No settings.
narrador|No way out.
narrador|Then you remember what Granny said.
granny|Some things take time, sweetie.
narrador|The game makes everything grow in five seconds.
narrador|But what if you plant something that can't?
narrador|You dig up Granny's tiny sunflower.
narrador|The only real plant left.
narrador|And you put it in your plot.
narrador|One.
narrador|Two.
narrador|Five.
narrador|Nothing.
narrador|Ten.
narrador|Nothing.
narrador|A window pops up.
narrador|Error. Grow time: forever?
narrador|The game freezes.
narrador|The squares melt back into grass.
narrador|The shop disappears.
narrador|No plots. No coins. No glow.
narrador|Just dirt.
narrador|And one tiny sunflower.
#Forty days later
narrador|So you and Granny water it.
narrador|Every day.
narrador|Mia helps.
narrador|Oops helps. Mostly with his shoes off.
narrador|And forty days later...
narrador|it blooms.
rewind|It's the best flower I've ever seen.
granny|Because you waited for it.
mom|Vegetables. Eat them.
rewind|Okay, okay. Just one carrot.
narrador|Comment GARDEN if you'd still plant the World Seed.
#The next morning
narrador|The next morning, Glitch finds something in the trash.
narrador|An empty seed packet.
narrador|The World Seed.
glitch|There's one seed left inside.
narrador|Across town, Inverted Rewind finally gets down from the beanstalk.
narrador|He opens his tablet.
narrador|The shop restocks.
narrador|New item.
narrador|The Rewind Seed.
inverted|Wait. What does this one do?
"""
falas, caps, n = [], [], 0
for linha in L.strip().splitlines():
    if linha.startswith("#"): caps.append({"n": len(caps) + 1, "titulo": linha[1:], "primeira": n + 1}); continue
    papel, texto = linha.split("|"); n += 1
    falas.append({"id": f"l{n:03d}", "papel": papel, "texto": texto, "pausa": 0.5})
for c in caps[1:]: falas[c["primeira"] - 2]["pausa"] = 1.4
json.dump(falas, open("roteiro/falas.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
json.dump(caps, open("roteiro/capitulos.json", "w", encoding="utf-8"), indent=0, ensure_ascii=False)
print(n, "falas ·", sum(len(f["texto"].split()) for f in falas), "palavras ·", len(caps), "capítulos ·", sorted({f["papel"] for f in falas}))
