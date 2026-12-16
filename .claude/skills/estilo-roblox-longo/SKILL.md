---
name: estilo-roblox-longo
description: Estilo Roblox em vídeo LONGO (8:20 a 10 min, 16:9) com personagens de blocos em cartoon vetorial. Formato padrão (aprovado): ESCADA numerada no ritmo do canal ThatRobloxNerd — gancho com dores do Roblox em 2ª pessoa, 6 a 10 degraus (LEVEL/DAY/desastre) com cartão próprio, HUD de jogo fixo com contador e barra de itens, ~40 cortes/min, mascote-objeto, clímax que tira tudo, plantar e colher, CTA de palavra proibida e REWIND. Formato alternativo: "What If…" de 5 dias (Skylox). Estudado a partir de 2 vídeos longos de referência (análise quadro a quadro, som, miniatura). Use quando o usuário pedir vídeo longo, episódio de 8–10 minutos, versão horizontal ou "vídeo grande" no estilo Roblox / What if. Para Shorts e Reels verticais (~1 min) use estilo-roblox-e-se; para documentário de objeto use estilo-documentario-colagem.
---

# Estilo "What If…" longo (8–10 min)

Dados brutos e análises: `estilos/roblox-longo/estudo/` (`analise-1.md` números, roteiro e sincronia;
`analise-2.md` movimento, design, som e miniatura; `transcricoes/` palavra por palavra; `cortes/`).
Quadros de referência (fora do git): `referencias-baixadas/longos/folhas/` — `partes/<video>-NN.jpg` é uma folha
por capítulo (índice em `partes/*-indice.md`), `mov-*.jpg` são tiras quadro a quadro das animações.

**Recrie o método, nunca o conteúdo.** Valem todas as regras do canal RewindKid da skill `estilo-roblox-e-se`
(elenco fixo próprio, vozes Kokoro por personagem, CTA temático, REWIND como marca, "não é para crianças",
sem logotipo nem telas reais do Roblox, sem clonar voz). Nada do elenco, das histórias ou das imagens da referência.

## 0. Formato padrão: a ESCADA (aprovado em 2026-12-10)

O vídeo-teste `videos/roblox-longo/noob-torre` ("1 NOOB vs EVERY Roblox BOSS (Level 1 to 100)", 9:19) seguiu o
ritmo do canal ThatRobloxNerd e foi aprovado pelo usuário como "perfeito". **Esse é o formato padrão dos longos.**
O "What If…" de 5 dias (seções 2 a 8, estudado no Skylox) continua valendo como formato alternativo, quando o
usuário pedir. Estudo completo: `estilos/roblox-longo/estudo/canal2-analise.md`. Recrie o método, nunca o
conteúdo: nada dos personagens, nomes, histórias ou imagens do canal de referência.

**Números do formato escada**

| Medida | Alvo (medido no teste) |
|---|---|
| Duração | 8:20 a 10:00 (teste: 9:19) |
| Cortes | ~35 cortes/min + zooms de fala (punch-in) = **~40 trocas/min**, o ritmo não cai no fim; 1º minuto o mais rápido |
| Corte na palavra | ≥ 95% (teste: 99%) |
| Plano mais longo | ≤ 5 s (fora das cenas 3D) |
| Fala | ~165–180 palavras/min, frases de 2 a 6 palavras, muita exclamação |
| Som | −14 LUFS, LRA < 2 |

**Roteiro (espinha)**

| Bloco | Tempo | O que faz |
|---|---|---|
| 1. Gancho | 0–25 s | promessa do título dita de cara ("Now imagine… only a sock") + **3 dores do Roblox em 2ª pessoa** em montagem rápida + a pergunta ("How does a noob win this?") |
| 2. Modo noob | ~25–80 s | quem é o herói (3ª pessoa a partir daqui), o jogo aleatório, o item ridículo inicial = **o mascote-objeto** (a meia "Steve") |
| 3. Escada | até fim −90 s | **6 a 10 degraus anunciados** (LEVEL 1/10/25/50/75/90/99/100, DAY 1→100, desastre 1→8), 30–60 s cada. Dentro: ameaça → tentativa que dá errado (piada) → solução esperta ou fofa → vitória → **drop de item** com cartão de raridade → contador sobe |
| 4. Clímax | últimos ~90 s | o chefe final **tira tudo** ("ITEMS: NONE.") e o herói vence com o que foi plantado no começo (o mascote) |
| 5. Final | ~30 s | redenção ou laço com o começo, recompensa, piada final, **CTA de palavra proibida** ("nobody comment Steve"), REWIND |

Regras: narrador em 3ª pessoa (só o gancho em 2ª); bordão repetido 3–5 vezes; onomatopeias faladas em cima do efeito
(BONK!, OOF!); contagem dramática; 10 a 20 referências que todo jogador do Roblox reconhece (chat "####", lag,
admin, ban, speed coil, tycoon, obby, Robux, AFK…), sempre redesenhadas, nunca tela real; o herói vence por
esperteza ou gentileza, não por força. Uma referência de Roblox a cada 20–30 s.

**HUD fixo (o vídeo inteiro, menos nas cenas 3D e no REWIND)** — modelo pronto em
`videos/roblox-longo/noob-torre/roteiro/pecas.py` (`hud_html`) e `montar.py`:
- canto superior esquerdo: cartão do chefe/degrau atual (avatar + nome + LEVEL), troca a cada capítulo;
- topo-centro: o contador do formato (8 círculos de chefe que viram ✓, DAY N/100, PLAYERS LEFT…);
- embaixo: barra de itens de 4 a 6 espaços que enche a cada drop; no clímax os itens ganham "BANNED"/somem;
- composição separada (`compositions/hud.html`) num host com z-index acima das cenas e abaixo da legenda.

**Repertório de planos a mais que o formato 5 dias**: cartão de drop com raridade (COMMON/RARE/LEGENDARY), fundo de
raios colorido para reação ou vitória, placa de sistema ("ITEMS: NONE"), selo carimbado, grade multiplicada para
números grandes (x64), chat com "####", contador rolando, tela dividida antes/depois, onomatopeia gigante.

**Ritmo na montagem (como o teste chegou a ~40/min)**: um plano por oração, corte antecipando a palavra; em planos
2D com mais de 2,4 s, zoom de fala alternando escala 1,16 ↔ 1,0 em palavras a cada ~1,4 s (`tl.set` no `#id-pulo`,
lista `PUNCH` do `montar.py`); 5 cenas 3D de 8–9 s (torre, arena de cada chefe grande, topo) usadas em vários planos.

**Miniatura do formato escada** (v2 aprovada pelo usuário em 2026-12-10 — é o padrão; parta dela e troque só elenco, números e cenário; fonte `noob-torre/miniatura/montar.py`, a v1 reprovada em `montar-v1.py`):
- **herói em close**: cabeça ~40% da altura, corpo cortado no peito pela borda de baixo, braços para cima;
- **expressão de pavor bem forte**: boca de grito virada para baixo (arco em cima, base reta) com língua,
  sobrancelhas de medo (ponta de dentro para cima), 2–3 gotas de suor grandes, linhas de susto em volta da cabeça
  (função `medo()`); boca vazia ou sorriso grande foram reprovados;
- **palavras por extenso**: "LEVEL 1" e "LEVEL 100" (nunca "LV"), palavra pequena branca em cima e número enorme
  embaixo, verde (fácil) à esquerda e dourado (difícil) à direita;
- **fundo detalhado de jogo** (não só um desfoque liso): cenário 2D das ilhas de dia de um lado e da torre de noite
  do outro, corte diagonal, desfoque leve (~3 px), raios, clarão atrás da cabeça, Robux voando, raios;
- **vilão sem texto em cima**: o chefe final grande e bravo (olhos inclinados brilhando), sem placa ou martelo
  escrito ("BAN" foi reprovado); mascote e o primeiro chefe pequenos num canto;
- 3 a 5 elementos no total, tudo com contorno branco de adesivo e halo.

**Produção**: copie `videos/roblox-longo/noob-torre/roteiro/` como modelo (`roteiro.py` → `falas.json`;
`pecas.py` elenco extra, peças SVG, fundos e HUD; `montar.py` planos, punch-ins e HUD; `voz_ep.py` registra os
papéis novos no kit de voz sem editar o kit; `sons_ep.py` trilha por capítulo). Ao rodar `roteiro.py` de novo,
os `filtro`/`seed` editados à mão no `falas.json` se perdem: passe-os para o `roteiro.py`.

## 1. Números-alvo (formato alternativo "What If…" 5 dias)

| Medida | Alvo |
|---|---|
| Duração | 8:20 a 10:00 |
| Formato | 1920×1080 (referência 1280×720), 30 ou 60 qps |
| Palavras | 1.150 a 1.400 (~145 por minuto; mais lento que o Short) |
| Cortes | ~30 por minuto, plano mediano 1,5 s (p10 0,7 s · p90 3,5 s), mantido até o último minuto |
| Corte na palavra | ≥ 55% dos cortes a até 0,15 s do início de uma palavra |
| Capítulos | 12 a 21 no YouTube, cada um com título de curiosidade |
| Som | −14 LUFS integrados, LRA < 4, trilha contínua ~10 dB sob a voz, nunca silêncio |

## 2. Roteiro: a espinha (os dois vídeos estudados seguem igual)

| Bloco | % do vídeo | O que acontece |
|---|---|---|
| 1. Pergunta + trailer | 0–6% (~30 s) | "What if…" + quem é afetado (lista rápida de personagens, um plano cada) + **prévia das 3 cenas grandes** que virão + gancho "But by day five, …" |
| 2. Vida normal | 6–9% | o contrário da premissa, em montagem rápida (o problema do dia a dia) |
| 3. Gatilho | 9–12% | "This is you, and today is your birthday." O desejo / o botão errado / o acidente que liga o poder |
| 4. Primeiro teste | 12–17% | teste pequeno e engraçado + **a regra dita em voz alta** + o **efeito visual da regra** (o motivo que se repete) |
| 5. Dias 1–3 | 17–52% | um dia = 40–60 s (ou 2–3 subcenas de 15–30 s), cada um num **lugar novo e maior**; mini-arco pedido → efeito → piada |
| 6. Virada | 52–57% | o poder perde a graça ou fere alguém (consequência emocional, sem sermão) |
| 7. Dia 4: perigo | 57–83% | o bloco mais longo (~2 min): risco grande, tensão, o herói resolve com **habilidade própria** (não com o poder) |
| (meio) piada de inscrição | ~60% | se usar: uma frase com prêmio do tema ("everyone who subscribes gets their own…"), 3–4 s, com ação por baixo |
| 8. Dia 5: desfazer | 83–95% | o herói desfaz o poder com uma ideia esperta que **paga algo plantado no começo**; final quente em família; o motivo visual some ("No glow.") |
| 9. CTA + epílogo | 95–100% | "Comment [palavra do tema] if…" e **epílogo com a virada final** (o poder/o problema passa para outra pessoa: "Wait, what?") → REWIND |

Regras de escrita: narrador em 2ª pessoa no presente, frases de 2 a 10 palavras, uma ideia por frase; falas de
personagem curtas no meio; repetições cômicas em 3 ("Glow. Glow. Glow. Yes. Nothing."); números concretos
("50,000 people", "300 feet"); bordão do motivo dito sempre igual ("Their eyes glow gold."). Cada dia aumenta o
lugar e a escala; um personagem secundário tem um fio próprio que paga no fim (o pai sem óculos → o hacker é o pai).

## 3. Sincronia fala ↔ imagem

1. **Um plano por oração ou por fala.** A imagem mostra literalmente o substantivo dito ("Mom." → a mãe).
2. **Listas viram montagem**: um plano de ~0,7 s por item.
3. **Diálogo**: plano/contraplano; quem fala aparece; a reação vem num close 0,1–0,3 s depois da fala.
4. **O motivo da regra** (efeito visual da premissa) entra **seco na palavra-gatilho** e fica 0,4–0,8 s.
5. **Frase de suspense** = close extremo parado (um olho enche o quadro), entra uma palavra antes da palavra-chave.
6. **Cartão DAY N** entra ~0,4 s depois da palavra "Day", sobre o plano geral do lugar do dia.
7. **Legenda**: 1–3 palavras, troca seca na fala.

## 4. Design (camadas, de trás para frente)

1. **Cenário** desenhado em vetor chapado, contorno escuro fino, sombra em tom; lugares cheios de detalhe (casa,
   cozinha, escola, estádio, cozinha de restaurante, centro de controle, parque, escritório). Planos aéreos e em
   perspectiva para as cenas grandes (montanha-russa vista de cima, estádio, mundo do jogo).
2. **Personagens de blocos**: cabeça quadrada arredondada grande, olhos redondos com brilho, boca simples, cabelo
   "capacete"; tronco com **símbolo no peito**; braços e pernas são blocos que giram no ombro/quadril; **uma cor
   de roupa fixa por personagem**. No RewindKid, o elenco é o da skill `estilo-roblox-e-se`.
3. **Objetos** no mesmo traço (entram deslizando na palavra).
4. **Efeitos**: motivo da regra (olhos que brilham, anel de luz), brilhinhos de 4 pontas, gota de suor, linhas de
   velocidade, vinheta escura de "NO.", estouro de brilho.
5. **Interface de jogo**: placas de sistema ("CAN'T BAN: OWNER LAPTOP"), painel de ícones de conquista no topo,
   telas de computador, avisos amarelo-pretos, contadores.
6. **Cartão DAY N**: pílula azul-marinho com borda dourada + "DAY ONE" branco grosso + ícone redondo do dia à
   esquerda + **faixa laranja embaixo com subtítulo** ("ASK FOR EVERYTHING"). Terço de cima.
7. **Legenda**: branca grossa arredondada, contorno escuro grosso, ~68% da altura, palavra-chave colorida
   (amarelo, verde, vermelho, azul, rosa), CAIXA ALTA nas palavras de impacto.

Tipos de plano (ver folhas por capítulo): geral do lugar · médio de 2 personagens · close de rosto (a cabeça enche
metade do quadro) · close extremo de olho · detalhe de objeto/painel · aéreo/drone · por cima do ombro · tela
dividida / mosaico de videochamada · tela de computador ou de sistema · ação em perspectiva (corpo girando no ar).

## 5. Animação (medida quadro a quadro)

| Animação | Duração | Sensação |
|---|---|---|
| Personagem | **pose a pose**: segura 0,3–1,5 s, troca em 2–4 quadros | cartoon de TV, legível |
| Braços sobem (alegria) | ~0,17 s, passa do ponto e volta | energia |
| Troca de expressão | seca (0–1 quadro) | timing de piada |
| Idle | balanço leve de cabeça/corpo a cada ~1 s | vivo sem distrair |
| Câmera em plano geral | deriva lenta, 2–4% por segundo | dá vida ao cenário |
| Close extremo | parado | tensão |
| Push-in de reação | ~8% em 0,2 s, ease-out | "punch" cômico |
| Cartão DAY N | pílula escala 0,8→1,05→1 em ~4 quadros, ícone 1 quadro depois, faixa estica do centro em ~2 quadros com flash; assenta em ~0,3 s | capítulo novo, clima de jogo |
| Objeto entrando | 2–3 quadros, da lateral | rápido |
| Motivo da regra | troca seca + estrelas piscando 0,4–0,8 s / anel pulsa 0,3 s | mágico |
| Spotlight "NO." | fecha em ~0,25 s e segura | drama |
| REWIND | ~0,5 s, 1 quadro por plano, ◀◀ + dessaturação + fantasma | volta no tempo (fim do trailer e final) |
| Transição | ~95% corte seco | o ritmo vem dos cortes |

## 6. Som

- Mixagem alta e comprimida: −14 LUFS, LRA 3–4, fala em ~−16 dBFS RMS.
- **Trilha contínua** sob toda a fala, ~10–11 dB abaixo; muda de clima por capítulo (alegre, tenso no Dia 4,
  emotiva no Dia 5); sobe nos momentos sem fala (comemoração, final).
- **Efeitos com parcimônia** (~15–20 grandes por vídeo + pequenos): whoosh, brilho da regra, estouro, multidão,
  risadas. Diferente do Short, não é efeito a cada segundo.
- **Uma voz por personagem**, sempre a mesma: narrador grave (~110–170 Hz), herói criança aguda (~320–440 Hz),
  mãe média (~200–290 Hz). No RewindKid: a tabela de vozes Kokoro da skill `estilo-roblox-e-se`.

## 7. Miniatura e título

- Título: "What If [situação absurda com alguém próximo]? 😱", uma palavra em CAIXA ALTA.
- Miniatura: 2–3 linhas de texto no canto superior esquerdo (linhas pequenas azul-claro de contorno branco; a última
  palavra ENORME amarelo-dourada com contorno marrom e "?!"); herói grande com expressão exagerada e contorno
  branco de adesivo; elenco ao redor mostrando o efeito da premissa; um objeto-símbolo; cenário do vídeo desfocado
  com raios de luz e brilhinhos. Leitura em 1 segundo.

## 8. O que muda em relação aos Shorts (`estilo-roblox-e-se`)

| | Short | Longo |
|---|---|---|
| Formato | 1080×1920 | 1920×1080 |
| Duração / palavras | 60–120 s / 110–300 | 8–9,5 min / 1.150–1.400 |
| Ritmo | corte a cada 0,6–0,8 s, ≥ 13 acontecimentos/10 s | corte a cada ~1,5 s; planos calmos, pose a pose |
| Abertura | close do herói com o conflito escrito | pergunta + trailer das cenas grandes + "by day five" |
| Dias | ~4,5 s cada | 40–60 s cada, lugar novo por dia, Dia 4 de ~2 min |
| Cartão DAY | pincel amarelo à mão | pílula azul-marinho + faixa laranja com subtítulo |
| Rosto grande | ≥ 35% do tempo | menos; mais planos gerais e aéreos para dar escala |
| Música | trechos curtos por Day, efeito ~4/s | trilha contínua por capítulo, efeitos esparsos |
| Final | CTA + REWIND em loop com o 1º quadro | CTA + epílogo com virada + REWIND |
| Extra | — | capítulos com títulos, miniatura 16:9, piada de inscrição opcional no meio |

## 9. Como produzir

1. **Roteiro** pela seção 2, em `videos/roblox-longo/<slug>/roteiro/` (mesmas colunas do Short: id, quem fala,
   emoção, texto, cena, palavra colorida) + lista de capítulos. Mostre ao usuário antes de produzir.
2. **Voz**: `estilos/roblox-e-se/kit/voz.py` (Kokoro, uma voz por papel) → narração + tempos por palavra.
3. **Cenas**: o kit `estilos/roblox-e-se/kit/` (HyperFrames + personagens vetoriais em código) numa versão 16:9.
   Renderize **um capítulo por composição** (30–100 s cada) e junte com FFmpeg (concat), para não estourar
   memória e poder refazer só um capítulo.
   - Cenários: `cenarios.py` ampliado para 16:9; lugares grandes (estádio, montanha-russa, mundo do jogo) com as cenas 3D (seção "Cenas 3D") ou com a
     skill `motion-3d-por-referencia`/three.js em estilo toon, ou imagens geradas se houver crédito (`/media-use`).
   - Pose a pose: biblioteca de poses por personagem (neutro, fala, susto, alegria braços para cima, bravo, triste,
     apontando, segurando objeto) trocadas em 2–4 quadros.
4. **Som**: `kit/sons.py` com trilha contínua por capítulo, ducking ~10 dB, master −14 LUFS.
5. **Conferência**: folha de quadros por capítulo comparada com `referencias-baixadas/longos/folhas/partes/`;
   cortes/min e corte-na-palavra com o mesmo método de `estilos/roblox-longo/estudo/cortes/`; loudness.
6. **Entrega**: título, miniatura 1280×720, descrição com capítulos (tempos), "não é para crianças".

Instalação no Windows deste computador: Python 3.12 (winget), `pip install kokoro soundfile` + espeak-ng
(winget `eSpeak-NG.eSpeak-NG`), `faster-whisper` para tempos de palavra, FFmpeg (já instalado), HyperFrames via
`npx hyperframes` (Node já instalado). O kit foi escrito na sessão da nuvem com caminhos Linux (`/opt/vozenv`,
`python3`): ajuste para `python` e um venv local antes de usar.

## Miniatura do formato 5 dias (atualizado com 13 referências)
Para o formato escada, use a miniatura da seção 0.
Siga `estilos/roblox-longo/estudo/miniaturas.md` e parta de `videos/roblox-longo/rebobinar-ep01/miniatura/montar.py`. Os elementos são:
- título de 2 linhas: azul-claro em cima, dourado com "?!" embaixo, borda branca e relevo;
- herói grande de braços abertos para cima, expressão `susto`;
- elenco reagindo com olhos de estrela ou susto, todos com contorno branco de adesivo e brilho;
- cartão de interface;
- brilhos;
- fundo do episódio desfocado com raios.

## Personagens atuando e cenários detalhados (pedido do usuário depois do episódio 1)

**Gestos automáticos.** No kit longo (`CenaLonga`), `boneco()` e `rosto()` mexem os braços sozinhos, conforme a expressão:

| Gesto | Expressões | O que faz |
|---|---|---|
| fala | normal, serio, confiante | braços gesticulando |
| alegre | feliz, gargalhada | um braço para cima, balançando |
| festa | estrela, moeda | os dois braços para cima, pulsando |
| susto | espanto, grito, susto | braços para cima, tremendo |
| raiva | raiva | braços batendo |
| triste | triste, chorando | braços caídos e cabeça balançando |

- Quem entra na cena com `pop`, `esquerda` ou `direita` dá **oi** antes de começar o gesto.
- `gesto=None` desliga; `gesto="festa"` força um gesto.
- Se o roteiro chamar `braco`, `acenar`, `comemora` ou `oi` no mesmo personagem, o gesto automático para antes.

**Cenários.**
- Todo cenário de `cenarios16.py` ganhou luz: topo mais claro, base e cantos mais escuros.
- Os cenários do dia a dia ganharam objetos pequenos de fundo: plantas, quadros, estantes, relógio, tapete, bandeirinhas, árvores, postes, hidrante, banco, cerca, sol e casas vizinhas.
- Esses objetos são funções `_planta`, `_quadro`, `_estante`, `_relogio`, `_tapete`, `_arvore`, `_arbusto`, `_poste`, `_cerca`, `_hidrante`, `_banco`, `_bandeirinhas` e `_feixe`. Use-as nos cenários novos.
- Demonstração em `videos/roblox-longo/demo-gestos`.

## Cenas 3D "dentro do jogo" no meio do vídeo 2D (aprovado no episódio 2)

O episódio mistura a história em 2D com cenas 3D do jogo que os personagens estão jogando, como o Skylox faz. Modelo pronto: `videos/roblox-longo/mundo-horta-ep02`.

**Projeto 3D:** `mundo-horta-ep02/jogo3d/` (three.js, base da skill `motion-3d-por-referencia`). Copie a pasta para o episódio novo e troque as cenas.
- Uma página só; cada cena é escolhida por `?cena=NOME`. O render de uma cena: `node render.mjs video --p=cena=NOME` gera `out/jogo.mp4`; renomeie para `assets/3d/NOME.mp4`.
- Já vem pronto:
  - personagens de blocos do elenco (`boneco('rewind'|'mia'|'oops'|'granny'|'inverted')`) com `pose()`, rosto 2D só na face da frente e contorno escuro;
  - plantas, canteiros, casas, cerca e árvores;
  - interface por cima: nome sobre a cabeça, placar de moedas, faixa de evento, textos "+50" subindo e brilhos.
- Regra: a face com desenho (rosto, símbolo do peito) usa material **próprio**. O `M()` guarda um material por cor; se a face reaproveitar esse material, o desenho vai para todos os lados do bloco.
- Confira cada cena com `node render.mjs at T --q=rascunho --w=640 --p=cena=NOME` antes do vídeo final. O personagem precisa ser checado de frente, de lado e de costas (`--cam=az,el,dist,x,y,z,fov`).
- Antes de montar, recodifique os clipes com quadro-chave a cada segundo (`ffmpeg -i X.mp4 -c:v libx264 -crf 16 -r 30 -g 30 -an`). Sem isso, o render do HyperFrames falhou ao extrair quadros.

**Na montagem** (ver `roteiro/planos.py` do episódio 2):
- `P3(t, V3("cena", ini))` cria um plano em tela cheia com o clipe.
- `V3("cena", sync=(t_no_clipe, t_absoluto))` escolhe o início para a ação do clipe (pouso, pegar a maçã, raio) cair na palavra.
- Por cima do 3D valem os mesmos elementos 2D: cartão DAY, legenda, janelas.
- Medida do episódio 2: 7 clipes de 7 a 10 s, usados em cerca de 25 planos.
- Use o 3D nos momentos "de jogo": a primeira vez que a premissa funciona, plano aéreo de escala, o evento raro, o perigo do dia 4 e a solução do dia 5. O resto continua em 2D, com closes e reações.

## Vozes no Chatterbox, na placa de vídeo (episódio 2 em diante)

Mais expressivo que o Kokoro sozinho. Usa a RTX 3060 com teto de 75% da memória; o pico foi 3,6 GB.
1. `roteiro/ref/PAPEL.wav`: cerca de 12 s da voz Kokoro de cada papel, juntando falas de episódios anteriores. É voz sintética do canal; não se clona ninguém.
2. Gerar as vozes: `ferramentas/.venv-chatter/Scripts/python.exe estilos/roblox-longo/kit/voz_chatter.py`, rodado da pasta do vídeo. As falas vão para `roteiro/vozes/<id>.wav`.
3. Juntar e medir: `voz.py montar` e depois `voz.py tempos` (com `.venv-voz`).
4. Confira todos os **CONFIRA**. O Chatterbox às vezes repete a frase em loop: no episódio 2, "Zap me!" saiu repetido dezenas de vezes. Ponha `"seed": 11` na fala e gere só esse id de novo.
5. O Chatterbox fala mais rápido que o Kokoro. Para chegar a 8:20, use pausa de 0,5 s entre falas e 1,4 s no fim de capítulo.

Quando o usuário mandar a gravação da própria voz, ela substitui a referência do narrador.

## Miniatura: rosto do herói (decisão do usuário)
No formato escada vale a seção 0 (boca de grito de pavor com sobrancelhas e suor). Abaixo, a regra do formato 5 dias.
- Fica a boca de **espanto**. O sorriso grande com dentes foi reprovado.
- Dentro da boca vai uma **língua**: elipse rosa. Boca vazia fica estranha.
- Função `lingua()` em `mundo-horta-ep02/miniatura/montar.py`. O svg do boneco tem uma boca para cada expressão; a troca precisa valer para todas.
- O fundo pode ser um quadro da cena 3D do episódio, desfocado.
