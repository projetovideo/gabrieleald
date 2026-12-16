# Análise 1: vídeos longos "What if…" no estilo Roblox (Skylox Story)

Base: 2 vídeos (`tUJGboqhx7w` "What If EVERYONE Could Only Say YES to You?", 8m57; `mRDX1aB_6HA` "What If Your MOM
OWNED Roblox?", 8m25). Dados brutos nesta pasta: `transcricoes/` (palavra por palavra com tempo, legenda automática
`en-orig`), `cortes/` (tempo de cada corte, detecção de cena do FFmpeg a 15 qps), `referencias-baixadas/longos/folhas/` (quadros; fora do git por serem imagens de terceiros).
Recrie o MÉTODO, nunca o conteúdo: não use o nome do canal, o protagonista, as histórias nem as imagens deles.

## 1. Números medidos

| Medida | YES | MOM |
|---|---|---|
| Duração | 537 s | 505 s |
| Capítulos no YouTube | 12 | 21 |
| Palavras faladas por minuto | ~147 | ~142 |
| Cortes detectados | 292 | 252 |
| Cortes por minuto | 32,6 | 29,9 |
| Plano mediano | 1,53 s (p10 0,67 · p90 3,47) | 1,60 s (p10 0,73 · p90 3,73) |
| Cortes por minuto, minuto a minuto | 32 31 26 36 44 31 40 28 24 | 33 33 21 25 32 32 31 32 13 |
| Cortes a até 0,15 s do início de uma palavra | 55% | 64% |

Leitura: o ritmo de Short (um corte a cada ~1,5 s) é **mantido os 9 minutos inteiros**; só cai no último minuto
(desfecho calmo). A fala é mais lenta que nos Shorts (~145 ppm), com muitas pausas de diálogo.

## 2. Formato e visual

- **16:9, 1280×720, 60 qps.** Animação 2D vetorial chapada (cartoon limpo, contorno escuro fino, sombras simples
  em tons), personagens "de blocos" no jeito Roblox: cabeça quadrada grande, corpo retangular, braços de bloco.
- **Elenco fixo e reconhecível pela cor**: protagonista (criança, roupa de uma cor forte com um símbolo no peito),
  mãe (roupa lilás), pai (camisa azul), professora, presidente, amigos. Mesmos modelos em todo o vídeo.
- **Cenários desenhados e cheios de detalhe**: fachada da casa, cozinha, sala, sala de aula, estádio, restaurante,
  centro de controle de foguete, montanha-russa, escritório/sede, telas de computador. Paleta clara e saturada,
  luz de dia; noite em azul-arroxeado.
- **Interfaces na tela** (telas de compra, avisos, chat, painéis, notebook, "DEATHS: 0", banner "FAMILY ONLY"):
  reforçam o tema de jogo; no vídeo da mãe, viram motor da história.
- **Planos variados**: plano geral do cenário → plano médio de dois personagens → close enorme do rosto (a cabeça
  enche o quadro) → detalhe de objeto (bolo, teclado, prato, válvula) → aéreo/drone (estádio, cidade, montanha-russa)
  → tela dividida e mosaico (videochamada com vários rostos; "um milhão de vezes" vira grade de dezenas de quadros).
- **Motivo visual da premissa**: um efeito simples e repetível que mostra a regra funcionando (no YES, os olhos ficam
  DOURADOS e brilham sempre que alguém é obrigado a dizer sim; "No glow." no fim mostra a regra acabando).
- **Cartão "DAY N"**: faixa/selo com o número do dia e um subtítulo ("DAY THREE · MISSION CONTROL"), sobre um plano
  geral do lugar do dia. Divide o vídeo em atos.
- **Final "REWIND"**: o último quadro tem o efeito de fita rebobinando (◀◀ REWIND, imagem lavada). Mesmo conceito
  do canal RewindKid do usuário.

## 3. Legendas

- 1 a 3 palavras por vez, centralizadas no terço de baixo (~70% da altura), **branco grosso com contorno escuro**.
- A palavra-chave muda de cor: amarelo, verde, vermelho, azul, rosa, laranja (ex.: "President." azul, "FINAL?"
  amarelo, "launch." vermelho, "three hundred feet" verde, "NO." vermelho, "birthday." rosa).
- Palavras de impacto em CAIXA ALTA ("YES.", "NO.", "FINAL?", "SWISH!", "AGAIN!", "MY kid!").
- Troca seca na fala (a legenda acompanha cada palavra ou par de palavras).

## 4. Roteiro: a fórmula longa (igual nos dois)

Narrador em **segunda pessoa** ("This is you", "You close your eyes"), presente do indicativo, frases curtas, com
falas dos personagens no meio (marcadas `>>` na legenda: mãe, pai, chefe, criança).

| Bloco | YES (tempo) | O que faz |
|---|---|---|
| 1. Pergunta + trailer | 0–33 s | "What if…" + quem é afetado ("Mom, Dad, your teacher, even the President") + **prévia das escaladas** ("You'll win a final, save a rocket launch, climb a roller coaster 300 ft…") + **gancho de fim** ("But by day five, you'll want to hear one little word more than anything.") |
| 2. Vida normal (o problema) | 33–49 s | Mostra o contrário da premissa: todo mundo diz "No." para tudo (montagem rápida, mosaico "a million times") |
| 3. O desejo / o gatilho | 49–66 s | Aniversário, velas, desejo (no MOM: o botão errado na compra de Robux) |
| 4. Funcionou! | 66–91 s | Primeiro teste pequeno e engraçado (sorvete no café da manhã) e a regra visual (olhos dourados) |
| 5. Dia 1 a Dia 3 | 91–280 s | **Um dia = um capítulo de ~40–60 s**, cada um com um lugar novo e uma escalada maior: pedir tudo → final de futebol → restaurante chique → centro de controle de foguete. Cada dia tem mini-arco: pedido → efeito → piada/consequência |
| 6. A virada | 280–304 s | O poder começa a dar errado ou perder a graça ("Nobody wants to play" – os amigos não brincam porque são obrigados) |
| 7. Dia 4: o clímax de perigo | 304–445 s | O bloco mais longo (~2 min): situação de risco grande (presos a 300 pés na montanha-russa), tensão, resolução usando o poder de um jeito novo |
| 8. Dia 5: desfazer | 445–537 s | O protagonista quer de volta o que perdeu (ouvir "não"), desfaz o desejo; final quente com a família; "No glow." = regra acabou; REWIND |

No MOM (21 capítulos), a mesma espinha com capítulos mais curtos (15–40 s) e dias com 2–3 subcenas cada:
pergunta → o botão errado → sede → botão vermelho → Dia 1 (todo mundo dormindo, hora do almoço no Japão) → Dia 2
(mãe joga: sopa de lava, obby mais difícil, um bloquinho) → Dia 3 (martelo de ban, luta de espadas, fones fora) →
Dia 4 (construir a festa) → Dia 5 (a maior festa, algo quebra tudo, perseguição, quem é o hacker, só uma pessoa)
→ melhor aniversário → na manhã seguinte.

Regras que aparecem nos dois:
- **5 dias**, cada um maior que o anterior; o 4º é o perigo; o 5º desfaz e ensina.
- O **trailer do começo promete as cenas grandes** que vêm depois (retenção por expectativa).
- **Família no centro** (mãe, pai) e um tom bondoso no fim (moral leve, sem sermão).
- Capítulos com títulos de curiosidade ("Stuck 300 feet up", "Who is the hacker?").
- Humor visual a cada poucas frases (reação exagerada, olhos esbugalhados, lágrimas de alegria, "Ha!").

## 5. Sincronia fala ↔ imagem

- Um corte por oração ou por fala de personagem; 55–64% dos cortes caem a até 0,15 s de uma palavra.
- A imagem ilustra literalmente a frase: "Mom." → a mãe; "Your teacher." → a professora; "Even the President." →
  o presidente; "Ten candles." → close do bolo; "a million times" → mosaico.
- Listas viram montagem rápida (um plano por item, ~0,7 s cada).
- Diálogo: plano/contraplano (quem fala aparece), close na reação.

## 6. O que ainda falta analisar (próxima sessão)

- [x] Plano a plano
- [x] Movimento (ver analise-2.md)

- [x] Som
- [x] Miniatura e título
- [x] Comparação com os Shorts (skill estilo-roblox-longo, seção 8)
- [x] Viabilidade (skill estilo-roblox-longo, seção 9)

