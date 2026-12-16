# Análise do canal 2 (ThatRobloxNerd), comparado com o Skylox Story

**Vídeos analisados (4)**

| id | Formato | Duração | Views | Capítulos |
|---|---|---|---|---|
| F27iOO-bK-k | origem de regras reais do Roblox | 6:32 | 533 mil | 12 |
| 4jN96_cYVp0 | sobreviver a 8 desastres | 7:34 | 339 mil | 9 |
| 5GtOADzF1jo | noob vs 7 níveis de hacker | 9:34 | 210 mil | 9 |
| njwrKPgAQqE | 100 dias só com um tijolo | 6:04 | 35 mil (recém-postado) | 7 |

**Onde está o material bruto** (fora do git, em `referencias-baixadas/canal2/`):
- `folhas/`: 1 quadro a cada 2 s;
- `cortes/`: detecção de cena;
- `audio/`;
- `hd/`: quadros em alta.

Recrie o MÉTODO, nunca o conteúdo: não use os personagens (Nugget, Bean, Blaze, Kevin, Bricky), os nomes, as histórias nem as imagens deles.

## 1. Números medidos

| Medida | tijolo | hacker | desastres | regras | Skylox (média) |
|---|---|---|---|---|---|
| Cortes por minuto | 43,8 | 47,0 | 37,3 | 24,6* | ~31 |
| Plano mediano | 1,28 s | 1,17 s | 1,38 s | 2,04 s* | ~1,55 s |
| Maior plano | 3,6 s | 4,6 s | 5,6 s | 10,1 s | ~8 s |
| Cortes no 1º minuto | 66 | 57 | 46 | 37 | ~33 |
| Fala (palavras por minuto) | ~185–200 | ~165–180 | ~170–185 | ~155–170 | ~145 |
| Loudness / LRA | −14,0 / 1,9 | −14,0 / 1,7 | −14,0 / 1,9 | −14,0 / 1,8 | −14,1 / <4 |
| Voz: F0 mediana | 258 Hz | 250 Hz | 271 Hz | 254 Hz | narrador ~110–170 Hz |
| Voz: quadros acima de 300 Hz | 36% | 35% | 40% | 32% | só a criança |

\* O vídeo das regras usa muitos planos sobre o mesmo fundo, em que só o personagem ou o texto muda. O detector conta menos do que a realidade; nas folhas há troca visual a cada ~2 s.

Os cortes foram medidos com scdet a limiar 6, juntando cortes a menos de 0,25 s um do outro. A fala vem da legenda automática, que perde palavras; por isso o valor real fica um pouco acima do medido.

**Leitura dos números:**
- É **mais rápido que o Skylox**: ~45 cortes por minuto contra ~31, e fala ~180 ppm contra ~145.
- O ritmo não cai no fim.
- Os vídeos são mais curtos: 6 a 9,5 min.
- O som é ainda mais comprimido, com LRA menor que 2.

## 2. Miniatura

Padrão comum às 4:

**Herói**
- O noob amarelo fica no centro, cortado no peito pela borda de baixo.
- A cabeça ocupa ~35–40% da altura.
- Os braços ficam abertos ou levantados (mãos para cima, em pânico ou em festa).
- Usa sempre um "acessório-ideia" que conta o vídeo: cone na cabeça, broto na cabeça, coroa com capa e medalha.

**Expressão**
- Susto ou nervoso: olhos enormes, pupila pequena, dentes cerrados ou boca "O" com língua rosa, gota de suor azul na têmpora.
- Ou presunção: sobrancelha arqueada e sorriso de lado.
- No contraste antes/depois, o herói do antes aparece chorando.

**Título**
- 1 a 2 palavras grandes, sempre com "?!" ou com número: "FAULT?!", "IMPOSSIBLE?!", "DAY 100", "LEVEL 1 / LEVEL 100".
- Letra cartoon grossa com degradê amarelo-claro → laranja, contorno marrom e relevo escuro embaixo.
- A palavra pequena de apoio ("ALL HIS") vem em branco → azul-claro com contorno azul-marinho.
- Fica no alto: centro ou direita.
- Uma vez aparece verde (LEVEL 1, o "fácil") contra dourado (LEVEL 100, o "difícil").
- É **igual ao padrão Skylox que já usamos**.

**Composição: 3 tipos**
1. Herói + placas ou símbolos de proibido ao lado (regras).
2. Herói entre 2 ameaças que dividem o fundo em duas cores (lava laranja × onda azul).
3. Antes → depois:
   - foto polaroid "DAY 1", triste e escura, à esquerda;
   - seta vermelha curva;
   - herói rei "DAY 100" no centro;
   - zumbi rico à direita.

Variante do tipo 3: **tela dividida fácil × difícil**:
- metade clara e verde com o vilão fraco, metade escura roxa com néon e o vilão forte;
- noob sorridente no meio, na divisa.

**Luz (medida na grade 3×3 de luminância)**
- A área mais clara é o **centro, atrás da cabeça do herói** (0,70–0,73 contra 0,50 nos cantos).
- Raios de sol largos saem de trás do herói, num azul-céu com clarão claro.
- Nas miniaturas divididas, a luz é um **contraste lado contra lado**: esquerda clara (0,65) contra direita escura (0,30). O olho vai direto para a divisa, onde está o herói.
- Todos os objetos têm **luz de cima**: reflexo brilhante em faixas no topo da cabeça, nos braços e no cone (efeito "plástico/vinil"). Também têm contorno branco grosso de adesivo, que separa a figura do fundo.
- Saturação média ~0,56, alta. Quase nada de preto (1–5%). ~10–15% de branco quase puro: contornos, brilhos e estrelas de 4 pontas.

**O que mais chama a atenção** (em ordem):
1. O rosto grande com expressão exagerada no centro claro.
2. O "?!" ou o número do título.
3. O acessório absurdo (cone, broto, coroa).
4. O contraste de duas metades, ou o antes/depois que conta a história sem ler.
5. Fundo limpo: cada miniatura tem 3 a 5 elementos, menos poluída que a do Skylox.

## 3. Voz

**Uma voz principal clara e aguda, jovem e muito enérgica**, não um narrador grave:
- mediana de ~255 Hz;
- 1/3 do tempo acima de 300 Hz;
- picos de 450–600 Hz nos gritos e nas vozes de personagem.

Faz o narrador e quase todos os personagens, trocando timbre e altura:
- vilões e "pros" debochados, mais graves e arrastados;
- o noob ingênuo e animado, agudo;
- objetos fofos, muito agudos ou mudos.

**Narração em 3ª pessoa** ("Nugget walked…", "Bean picked the speed coil"). Só o **gancho é em 2ª pessoa**, com dores que todo jogador conhece: "You join a game and a zombie gets you…", "You say hi to your dad and the chat tags it."

**Entonação:**
- frases curtíssimas de 2 a 5 palavras;
- muita exclamação;
- quebra cômica seca no fim ("I am NOT naming it.", "Is that a rule? / It is now.", "Good boy.");
- onomatopeias faladas em cima do efeito ("BONK!", "OOF!", "HEAVE!", "PFFFT!");
- contagem dramática ("Fifty. Ninety-nine. One hundred.");
- câmera lenta com a voz arrastada ("SLOW-MO");
- falas de personagem com grito ou choro exagerado.

**Comparação com o Skylox:**
- Skylox: narrador masculino grave, mais calmo, ~145 ppm, com vozes separadas por papel.
- Este canal: uma voz aguda, rápida, de desenho animado, ~180 ppm.

**Para nós:** a voz do usuário como referência do Chatterbox, mais aguda e animada no gancho e nas falas do herói, já cobre isso.

## 4. Como o vídeo é feito: 2D, 3D, camadas

**3D real: nenhum identificado.** Tudo é **2D vetorial com acabamento "2,5D"**:
- degradê suave e reflexo brilhante em faixas em cada bloco (aparência de brinquedo de plástico);
- contorno escuro;
- sombra de contato embaixo dos personagens.

A profundidade vem de:
1. Cenários desenhados em perspectiva: ilhas flutuantes, arenas, baseplate de studs em ponto de fuga, cidade em vista aérea.
2. **Desfoque de profundidade** no fundo atrás do personagem (quadros em `hd/`).
3. Paralaxe e zoom de câmera, escala de multidão, partículas (moedas R$, confete, cubos).

Os planos gerais de mapa, vistos de cima e em perspectiva, parecem 3D, mas os contornos e o sombreado mostram que são ilustrados.

**Nossa vantagem:** nosso 3D em three.js cobre exatamente esses planos de "mapa / arena / ilha", que eles desenham.

**Camadas fixas (HUD de jogo o vídeo inteiro)**
- **Canto superior esquerdo**: cartão do personagem atual (avatar + nome + LV) ou contador de Robux.
- **Topo-centro / direita**: o **contador de progresso do formato**:
  - PLAYERS LEFT 8.000 → 1;
  - DISASTER com 8 bolinhas que viram ✓;
  - RULES 0 → 1.000.000;
  - "DELETING GAME 23% → 99%";
  - 🚩 reports 1/100 → 100/100.
- **Canto superior direito**: botão de report 🚩 (vira arma da história no final).
- **Embaixo**: barra de itens de 4 espaços, que se enche à medida que o herói ganha itens.
- **Legenda** no terço de baixo:
  - 1 a 3 palavras, branco grosso com contorno escuro;
  - palavra-chave colorida (amarelo, vermelho, verde, roxo, rosa, azul);
  - CAIXA ALTA no impacto.

**Repertório de planos (por ordem de frequência):**
1. Plano médio do personagem no cenário.
2. Close enorme do rosto, a cabeça enchendo o quadro.
3. **Cartão de interface**:
   - janela de tutorial e pop-up;
   - chat com "####";
   - tela de cadastro, amizade e comentários;
   - loja (GEAR SHOP, AVATAR SHOP, Revive-thru);
   - carta de raridade com barras SPEED/POWER;
   - tabela de chances COMMON/RARE/EPIC/LEGENDARY;
   - leaderboard;
   - barra de carregamento;
   - botão DELETE.
4. **Fundo de raios** (sunburst) colorido atrás do personagem, para reação, vitória ou revelação.
5. Plano geral do mapa ou da arena.
6. **Tela dividida** em 2, 3 ou 4 painéis (antes/depois, VS, tentativas #5 #6 #7).
7. Grade multiplicada para números grandes ("x87 dragões", "x10.000", 100 botões de report).
8. Folha de caderno com desenho de palitinho ("he walks…") para explicar uma mecânica.
9. Mapa visto de cima com rota tracejada vermelha.
10. Texto-onomatopeia gigante inclinado (BONK!, CRUNCH!, OOF!, SLIIIDE!, NOT, NO WALLS!).
11. Selo carimbado (SOLD OUT, SKIPPED, NOT SHARING, TOO FAMOUS!, GONE).

**Elementos que aparecem em quase todo plano:**
- **Setas com rótulo** apontando para algo ("◀ YOU", "◀ THE EDGE", "◀ HIDING");
- **etiquetas pequenas** sobre a cabeça (nome do jogador, "NEW", "BRB");
- **marcadores de tempo e velocidade** ("▶▶ x60", "SLOW-MO", "2 MIN AGO", "FLOOR CAM").

## 5. Estrutura (igual nos 4)

| Bloco | Tempo | O que faz |
|---|---|---|
| 1. Gancho | 0–20 s | Promessa do título dita de cara ("This noob survived 100 days with only a brick"). Depois **3 dores reconhecíveis do Roblox em 2ª pessoa**, em montagem rápida. Depois a pergunta ("How does a noob win this?") e o "fato chocante" ("10.000 players tried… the only one who made it was the worst player"). |
| 2. Escada | 20 s → fim −40 s | **6 a 11 degraus anunciados** (dias 1/20/50/99/100, níveis 1/10/25/50/75/90/99/100, desastres 1→8, regras 1→4). Cada degrau é um capítulo de 30–60 s com cartão próprio (DAY N, LV N, nome do desastre). O espectador sabe quantos faltam. |
| 3. Dentro de cada degrau | 30–60 s | ameaça → tentativa que dá errado (piada) → solução esperta ou fofa do noob → vitória pequena → contador sobe. |
| 4. Clímax | últimos ~90 s | O vilão mais forte. Tudo parece perdido: "ITEMS: NONE / PLAN: NONE / WAY OUT: ?". O noob vence com algo plantado lá no começo (o botão de report do tutorial, o tijolo, a pedra Kevin). |
| 5. Final | ~30 s | Redenção do vilão ("now he lost them fair and square", "the shopkeeper said sorry"). Recompensa (1.000.000 Robux, LV 2). Revelação de laço ("o noob era a conta antiga do seu pai"). Piada final e **CTA de comentário proibido**: "nobody comment Kevin", "comment SKIP if you made it this far", "comment a name for the brick / I am NOT naming it", "nobody comment the word cone". |

**Elementos recorrentes que prendem:**
- **Mascote-objeto com rosto**: pedra Kevin, tijolo Bricky, cone. É fofo, mudo, sofre e salva o dia; vira piada recorrente e assunto dos comentários.
- **Bordão** repetido 3–5 vezes: "Is that a rule? / It is now.", o pop-up do tutorial que o noob sempre pula.
- **Plantar e colher**: o detalhe bobo do minuto 1 resolve o clímax.
- **Um "LIKE" meta** no meio do vídeo, encaixado na história.

## 6. Informação reconhecível do Roblox (muita, e é o motor)

Cada vídeo usa 10 a 20 referências que todo jogador viveu, sem tela real do jogo, tudo redesenhado:
- noob amarelo e Bacon Hair;
- chat que vira "####";
- kick por AFK de 20 min;
- números no fim do nome de usuário;
- botão de report e ban;
- admin com /freeze;
- obby com checkpoint e "stage 24/24";
- speed coil e gravity coil;
- Natural Disaster Survival (lava, enchente, tornado, lag, gravidade zero);
- ovo de pet com chances de raridade e pet lendário;
- Robux e loja de avatar;
- lag e FPS caindo;
- "invisible wall" e "the void";
- "Anchored ✓" nas propriedades do Studio;
- leaderboard;
- tutorial que todo mundo pula;
- servidor cheio;
- hackers por tipo (speed, fly, noclip, god mode, invisível, copy, admin).

O espectador **reconhece e se sente esperto**. Cada referência é um mini "eu já vi isso".

## 7. Por que vicia (resumo)

1. **Velocidade**:
   - troca de imagem a cada ~1,2–1,4 s;
   - fala ~180 ppm;
   - nenhum plano parado além de ~5 s;
   - o 1º minuto é o mais rápido.
2. **Progresso visível**: o contador do HUD e os capítulos numerados ("faltam 3") funcionam como barra de progresso de jogo.
3. **Reconhecimento**: piadas internas do Roblox a cada 20–30 s.
4. **Torcida pelo azarão**: o pior jogador vence pela gentileza ou pela esperteza, não pela força.
5. **Mascote fofo e bordão**: carinho e repetição.
6. **Recompensa visual constante**: moedas, confete, "+1.000.000", carimbos, cartas de raridade.
7. **Comentário provocado**: palavra proibida, nomear o mascote, "comment SKIP".

## 8. Comparação rápida com o Skylox e o que adotar

| | Skylox | Canal 2 | Proposta para nós |
|---|---|---|---|
| Premissa | "What if…" familiar, 5 dias | escada numerada (níveis, dias, desastres, regras) | manter os 5 dias **ou** testar a escada com 6–10 degraus |
| Narrador | 2ª pessoa, grave, 145 ppm | 3ª pessoa com gancho em 2ª, agudo, ~180 ppm | gancho com 3 dores em 2ª pessoa; subir para ~165 ppm |
| Cortes | ~31/min | ~45/min | subir para ~38–42/min, sobretudo no 1º minuto |
| HUD | cartões soltos | HUD fixo com contador que escala | **adotar**: contador fixo do formato + barra de itens |
| 3D | — | nenhum (2,5D desenhado) | manter nosso 3D nos planos de mapa e arena: é um diferencial |
| Final | epílogo + REWIND | redenção + laço + CTA de palavra proibida | REWIND continua; somar o CTA de palavra proibida |
| Miniatura | herói + cartão de jogo + muitos extras | herói + 1 ideia (?! ou antes/depois ou dividida) | testar a versão dividida e a antes/depois, com menos elementos |

**Duração:** eles postam de 6 a 9,5 min. Nós mantemos 8:20–10 min, como combinado, porque a partir de 8 min o YouTube libera anúncios no meio do vídeo. O ritmo precisa ser o deles: mais denso, sem encher linguiça.
