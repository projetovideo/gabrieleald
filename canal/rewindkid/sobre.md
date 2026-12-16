# Canal RewindKid: perfil e "sobre"

## Foto de perfil

O arquivo é `perfil-final.png`, com 800×800 px. O YouTube recorta a imagem em círculo e a mostra com 98 px, ou só 40 px nos comentários.

- **Desenho:** o Rewind Kid piscando, com o sorriso convencido, e o ◄◄ na camiseta.
- **Fundo:** raios amarelos.
- **Por que amarelo:** de todas as versões testadas, foi a que mais se destacou em tamanho pequeno. O azul da camiseta se perdia no fundo azul.
- **Alternativa:** `perfil-roxo.png`.

Para regenerar as imagens, rode `python3 canal/rewindkid/perfil.py`.

## Banner

O arquivo é `banner.png`, com 2560×1440 px, e está dentro do limite de 6 MB do YouTube. Para regenerar, rode `python3 canal/rewindkid/banner.py`.

Cada aparelho mostra uma parte diferente do banner:

| Aparelho | O que aparece |
|---|---|
| Celular | Só a área segura do meio, 1546×423 px: o logo ◄◄ REWINDKID, a faixa "New Shorts every day", o Rewind Kid e o Inverted Rewind. |
| Computador | A faixa inteira de 2560×423 px. Entra o resto do elenco: Granny, Mom e Oops à esquerda; Glitch, Dad e Mia à direita. |
| TV | A imagem inteira, com os raios amarelos em volta. |

O banner usa o mesmo amarelo da foto de perfil, para a marca ficar igual nos dois.

## Sobre (colar em YouTube Studio → Personalização → Informações básicas → Descrição)

```
Rewind Kid always wins. Well… almost always. And when it goes wrong? He just hits REWIND. ⏪

Funny animated Roblox stories about the stuff every player knows: lag, bans, admin commands, school, strict moms, and a Granny who's secretly a pro.

Meet the crew:
⏪ Rewind Kid: the pro who never loses (he says)
⏩ Inverted Rewind: his evil twin, way less scary than he thinks
😬 Oops: the unluckiest kid in every server
👾 Glitch: pure chaos, zero plan
👩 Mom • 😎 Dad • 👵 Granny • 💜 Mia

New Shorts every day. Every episode ends with a REWIND… so watch till the end. 👀

Subscribe so you don't get INVERTED. ⏩

Not affiliated with or endorsed by Roblox Corporation.
```

Tem cerca de 650 caracteres, abaixo do limite de 1.000 do YouTube.

## Outros campos

| Campo | Valor |
|---|---|
| Nome | RewindKid |
| Identificador | @RewindKid. Se estiver ocupado, use @RewindKidToons ou @TheRewindKid. |
| Público | "Não, não é conteúdo para crianças". Veja a regra do canal na skill. |
| Idioma do canal | Inglês |
| Palavras-chave (Configurações → Canal) | roblox animation, roblox story, what if roblox, roblox shorts, funny roblox, rewind kid, roblox admin, roblox noob |
| Link | Nenhum por enquanto. Link externo no "sobre" não ajuda Shorts. |

## O que os canais parecidos fazem

Os dados foram coletados em dezembro de 2026, a partir de uma busca no YouTube por "what if roblox".

| Canal | Inscritos | Views por Short (mediana / máx.) | O que o "sobre" faz |
|---|---|---|---|
| Glitch Tales | 59 mil | – | Tem 3 frases. Promete história completa, com "um relógio correndo" e uma reviravolta. Fecha com um pedido de inscrição engraçado ("Subscribe so your avatar doesn't escape without you") e o aviso "not affiliated with Roblox". |
| Blocky What Now | – | 2,9 mil / 22 mil | Tem 2 frases. Diz o tema ("What If" em mundo de blocos) e a frequência ("Shorts quase todo dia"). |
| Mintou Story | 3,3 mil | 2,1 mil / 21 mil | O texto é longo e genérico ("craziest What If stories") e abre com um link de ferramenta. |
| BLOCK TALES | – | 2,0 mil / 13 mil | Lista de tópicos cheia de palavras-chave ("Crazy Roblox What If Stories • Funny Roblox Adventures…"). |

**O que aproveitei:**
- texto curto que diz o que o canal é na primeira linha;
- frequência de postagem;
- pedido de inscrição em forma de piada, com o tema do canal;
- o aviso de que o canal não tem ligação com a Roblox.

**Onde o RewindKid se diferencia:** nenhum desses canais apresenta um **elenco fixo**. Todos usam o genérico "you", "mom" e "noob". O nosso "sobre" vende os personagens, porque um personagem que volta faz o espectador voltar também, e isso pesa na revisão de monetização como conteúdo original e não repetitivo.

**O que evitei:**
- o "Comment/Subscribe" agressivo;
- listas enormes de palavras-chave, que o YouTube trata como spam de descrição;
- links na primeira linha.

**Atenção:** existe o canal "Glitch Tales", com 59 mil inscritos, no mesmo nicho. O nosso Glitch é personagem e não nome de canal, então não há conflito. Mas evite títulos como "Glitch Tales…".

## Instagram

**Bio**

```
⏪ Rewind Kid always wins… almost.
😬 Oops • ⏩ Inverted • 👵 Granny
🎮 New Roblox stories daily
```

**Nome:** "Rewind Kid | Roblox Stories". Pode ser trocado só 2 vezes a cada 14 dias.

**Usuário:** @rewindkid.

**Link:** o canal do YouTube.

**Foto:** `perfil-final.png`.

## Estratégia de postagem

- **Ritmo:** 1 Short por dia nas semanas 1 a 3. Passe para 2 por dia só se a maioria dos vídeos ficar com mais de ~70% de pessoas que ficam sem deslizar.
- **Horário:** das 15h às 19h de Nova York.
- **Lotes:** produza em lotes de 7, mudando o tema e os personagens principais de um vídeo para outro.
- **Envio:** à mão no YouTube Studio, com agendamento. O usuário não quer automação por API por enquanto.
