# Análise 2: movimento, animação, som e miniatura (vídeos longos "What if…")

Continua a `analise-1.md`. Quadros medidos em tiras densas (12 a 24 qps) guardadas em
`referencias-baixadas/longos/folhas/mov-*.jpg` (fora do git). Tempos abaixo são do vídeo YES (`tUJGboqhx7w`),
salvo indicação.

## 1. Onde a animação cai em relação ao roteiro

| Momento do roteiro | O que a imagem faz | Quando |
|---|---|---|
| Palavra-chave da premissa ("say YES") | anel dourado pulsa em volta do rosto/olhos | começa na palavra, dura ~0,3 s (2,3–2,6 s) |
| "Their eyes glow gold" / "Glow." | olhos trocam para dourado com brilhinhos (estrelas de 4 pontas piscando) | troca seca na palavra "glow"; brilho fica 0,4–0,8 s |
| Fim do efeito da regra | olhos voltam ao normal, expressão muda (franze) | 0,1 s depois do fim da frase |
| Frase de suspense ("And every time…") | corte para close EXTREMO (um olho e meio rosto enchem o quadro), parado | o close entra 1 palavra antes da palavra-chave e segura ~1–2 s |
| "Day one" | plano geral do lugar + cartão DAY N entra | o plano entra na palavra "Day"; o cartão ~0,4 s depois |
| Reação ("It worked!") | pose nova: braços de bloco sobem; push-in curto; estouro de brilho | braços sobem em 4 quadros (0,17 s) na 1ª sílaba; push-in de ~8% em 0,2 s; brilho 0,3 s depois |
| Objeto citado ("ice cream") | objeto entra deslizando pela lateral | 2–3 quadros (0,1 s), na palavra |
| "NO." / perigo | vinheta escura radial fecha sobre o personagem (spotlight) | ~6 quadros (0,25 s) e segura |
| Volta no tempo (teaser → história) | montagem REWIND: ◀◀, imagem lavada/dessaturada, fantasmas, ~1 quadro por plano | ~0,5 s inteiros, a 24 qps ≈ 13 quadros |

Regra prática: **a imagem troca na palavra**, a **reação vem 0,1–0,3 s depois** (tempo de comédia), e o close extremo
segura a frase de suspense sem mexer.

## 2. Como o design é composto (camadas)

De trás para frente:
1. **Cenário desenhado** (casa, cozinha, escola…): vetor chapado, contorno escuro fino (~2 px em 720p), uma sombra
   em tom mais escuro, sem gradiente pesado. Azulejo, armários, janelas com cortina. Paleta clara: azul-céu,
   verde-grama, creme, lilás, vermelho-tomate.
2. **Personagens de blocos**: cabeça quadrada com cantos arredondados (~1/3 da altura do corpo), olhos grandes
   redondos (branco + pupila preta + brilho branco), boca simples, cabelo como "capacete" com 2–3 linhas de mecha.
   Tronco retangular com **símbolo no peito** (o herói tem um raio branco), braços e pernas são blocos que giram no
   ombro/quadril. Contorno escuro, mesma espessura do cenário. Cada personagem tem **uma cor de roupa fixa** (herói
   vermelho-laranja, mãe lilás, pai azul).
3. **Objetos de cena** (tigela de sorvete, bolo, alavanca, botão vermelho): mesmo traço; entram deslizando.
4. **Efeitos**: olhos dourados, brilhinhos de 4 pontas, anel de luz, linhas de velocidade, gotas de suor/lágrima,
   vinheta escura, estouro de brilho circular.
5. **Interface (HUD)**: no canto de cima, ícones redondos que acendem como "conquista" (ex.: 3 círculos: interrogação,
   olho, check verde; o check aparece quando a regra é cumprida). Telas de chat, compra, avisos.
6. **Cartão DAY N**: pílula azul-marinho com borda dourada, texto branco grosso em caixa alta ("DAY ONE") + ícone
   redondo do dia à esquerda + **faixa laranja** embaixo com subtítulo pequeno ("ASK FOR EVERYTHING").
   Fica no terço de cima, sobre o plano geral.
7. **Legenda**: centralizada no meio-baixo do quadro (~65–72% da altura), 1–3 palavras, branco grosso arredondado
   com contorno escuro grosso; palavra-chave colorida (verde em "It WORKED!", amarelo em "say yes?!").

## 3. Lógica da animação (durações e sensação)

| Animação | Duração medida | Sensação |
|---|---|---|
| Personagem falando/reagindo | **pose a pose**: segura a pose 0,3–1,5 s, troca em 2–4 quadros | cartoon de TV, leve, legível |
| Braços de bloco subindo (alegria) | 4 quadros (~0,17 s), passa um pouco do ponto e volta | energia, "yes!" |
| Troca de expressão (olhos/boca) | troca seca, 0 a 1 quadro | timing de piada |
| Respiração/idle | quase nada: leve balanço da cabeça ou do corpo a cada ~1 s | não fica morto, mas não distrai |
| Câmera em planos gerais | deriva lenta (pan/zoom de ~2–4% por segundo) | dá vida ao cenário parado |
| Close extremo | totalmente parado | tensão, ênfase |
| Push-in de reação | ~8% em 0,2 s, ease-out | "punch" cômico |
| Entrada do cartão DAY N | pílula surge com escala (0,8→1,05→1) em ~4 quadros; ícone 1 quadro depois; faixa laranja estica do centro em ~2 quadros com flash dourado; tudo assenta em ~0,3 s | "capítulo novo", empolgação de jogo |
| Objeto entrando | 2–3 quadros deslizando da lateral | rápido, sem distrair da fala |
| Brilho dourado / estrelas | estrelas piscam 0,4–0,8 s; anel pulsa ~0,3 s | mágico |
| Spotlight escuro ("NO.") | ~0,25 s fechando, segura | drama, "não" pesado |
| REWIND | ~0,5 s, 1 quadro por plano, ◀◀ + dessaturação + fantasma | volta no tempo, assinatura do formato |
| Transições | ~95% corte seco; REWIND só na volta do teaser e no final | economia; o ritmo vem dos cortes |

Sensação geral: **desenho animado de TV infantil com ritmo de Short**: corte a cada ~1,5 s, mas cada plano é calmo
(poses seguradas, câmera que mal se move). A energia vem da troca de plano, da troca de expressão e dos efeitos
de brilho, não de animação corporal complexa. Isso é ótimo para produzir: dá para fazer com **personagens em peças
(cabeça, tronco, braços, pernas) e poses pré-desenhadas**.

## 4. Som (medido com FFmpeg + script em `scratchpad`)

| Medida | YES | MOM |
|---|---|---|
| Loudness integrada | **−14,1 LUFS** | −14,1 LUFS |
| Faixa de loudness (LRA) | 2,8 LU | 3,7 LU |
| Áudio | Opus 48 kHz estéreo ~130 kbps | igual |
| Fala (RMS mediano em 100 ms) | −16,6 dBFS | −16,7 dBFS |
| Nível nas pausas da fala (mediana) | −27 dBFS | −25,5 dBFS |
| Quadros quase em silêncio (< −50 dB) | 0,2% | 0,4% |

- **Mixagem muito comprimida e alta** (−14 LUFS = padrão do YouTube; LRA < 4): volume constante do começo ao fim.
- **Trilha contínua por baixo**, nunca some: nas pausas fica ~10–11 dB abaixo da voz. Só ganha destaque em
  momentos marcados ("[music]" na legenda automática perto do clímax e do final).
- **Efeitos sonoros** nas pausas: picos isolados acima de −20 dB em ~16 pontos por vídeo (whoosh de corte, brilho
  da regra, estouros, risadas "[laughter]"). Usados com parcimônia, nos eventos visuais grandes.
- **Mais de uma voz** (diferente dos Shorts): a altura da voz por fala mostra
  - narrador masculino grave (~110–170 Hz) para quase todo o texto;
  - criança/herói agudo (~320–440 Hz) nas falas `>>` do protagonista ("Can I have ice cream…", "It worked.", "Mom, no.");
  - mãe em tom médio (~200–290 Hz) ("Yes? Why did I say yes?").
  Parece elenco de vozes sintéticas consistentes: uma voz por personagem, sempre a mesma.

## 5. Miniatura e título

- Título: **"What If [situação absurda com alguém próximo]? 😱"**, curto, com caixa alta numa palavra ("EVERYONE",
  "MOM", "OWNED").
- Miniatura (1280×720):
  - texto de 2–3 linhas no **canto superior esquerdo**, letras grossas arredondadas: linhas de cima menores em
    azul-claro com contorno branco e sombra; **a palavra final enorme em amarelo-dourado com contorno marrom** e "?!"
    ("YES?!", "ROBLOX?!");
  - o **herói grande no centro ou embaixo**, com expressão exagerada (sorriso enorme ou susto com lágrima),
    contorno branco grosso de adesivo;
  - **elenco ao redor** com o efeito da premissa visível (todos com olhos dourados) ou o antagonista cômico com
    expressão de "plano" (mãe com crachá OWNER e sorriso maroto);
  - um **objeto-símbolo** da história (botão vermelho brilhando, TV com o presidente);
  - fundo = cenário do vídeo **desfocado** com raios de luz saindo do centro e brilhinhos;
  - nada de texto além do título; cores saturadas; leitura em 1 segundo.

## 6. Diferenças para os Shorts (`estilo-roblox-e-se`)

Ver a seção correspondente na skill `estilo-roblox-longo` (criada a partir deste estudo).
