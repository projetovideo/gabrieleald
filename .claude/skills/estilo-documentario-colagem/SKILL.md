---
name: estilo-documentario-colagem
description: Estilo de edição "documentário de colagem" para vídeos verticais de 2 a 3 minutos que contam a história de um objeto (o que é, de onde veio, por que importa), estudado a partir de 5 vídeos de referência. Use quando o usuário pedir um vídeo, roteiro, storyboard ou edição "nesse estilo", "no estilo dos vídeos de referência", "documentário de colagem", "estilo dos ovos Fabergé / moka / Pyrex / camuflagem / roxo", ou quiser recriar a sincronia roteiro-animação, o design ou o ritmo desses vídeos. Traz a fórmula do roteiro, as regras de sincronia, o sistema de design medido, os tempos de animação e o catálogo de técnicas. Para vídeos "What if…" em estilo Roblox, use estilo-roblox-e-se.
---

# Estilo documentário de colagem

Estudo feito sobre 5 vídeos de referência (Instagram, 1080×1920, 23,976 qps, 2:35 a 3:00): ovos Fabergé
(`Df44_BmB9JZ`), roxo tírio (`Dfv0pTGPj54`), moka (`DfkKWihtwpz`), camuflagem (`DfaMpcwhu2Z`) e Pyrex
(`DfUhbUThlG5`). Os dados brutos ficam em `estilos/documentario-colagem/estudo/` na raiz do repositório:
- transcrições palavra por palavra com tempo (`transcricoes/`);
- análise plano a plano (`analise/*-planos.md`) e notas visuais (`analise/*-notas.md`);
- folhas de quadros (`folhas/`): 1 quadro por segundo de cada vídeo, as partes de cada vídeo e o catálogo de técnicas.

Recrie o **método**, nunca o conteúdo: não use o nome da série, o rosto, o cenário, os textos nem as imagens
dos vídeos de referência. O apresentador, o nome da série, o tema e as imagens são do usuário.

## 1. A ideia em uma frase

Um apresentador conta, rápido (~200 palavras por minuto), a história de **um objeto comum que esconde uma história
extraordinária**. A tela mostra quase sempre esse objeto e provas reais (fotos de arquivo, documentos, mapas),
recortados sobre um fundo escuro de "museu". Cada frase muda a imagem. O apresentador aparece só em ~15% do tempo,
para as frases de virada.

## 2. Fórmula do roteiro (o mesmo esqueleto nos 5 vídeos)

| Parte | Tempo | O que se diz | Exemplo de forma |
|---|---|---|---|
| 1. Gancho | 0 a ~15 s | "Olha esse/essas [objeto]." + 2 ou 3 fragmentos descrevendo o objeto banal + o paradoxo ("Mesmo assim…") + uma aposta alta + a pergunta | "Olhe este ovo. Branco liso, 6 cm. Sem diamantes. … Então como um ovo de Páscoa branco virou um tesouro de 33 milhões?" |
| 2. Vinheta da série | ~15 a 23 s | "Este é [série], episódio N, e hoje vamos falar de [tema]." | no apresentador, com o título da série na tela |
| 3. Ponte | 2 a 5 s | leva ao começo da história num lugar inesperado | "Para entender o Pyrex, você tem que começar numa ferrovia." |
| 4. Origem | ~25 a 60 s | ordem cronológica; uma data a cada 2 ou 3 frases; pessoas apresentadas com papel + nome ("um químico da Corning chamado Eugene Sullivan") | frases de 5 a 12 palavras, muitas começando com "Então", "Mas", "Em 1908" |
| 5. Virada / crença falsa | ~1 a 2 frases | o apresentador derruba o que o público acha | "Então o Pyrex da sua cozinha é vidro de ferrovia, certo?" / "Não exatamente." |
| 6. Escalada | ~60 a 140 s | dinheiro, números, guerra, disputa, perda; cada número vira um gráfico ou contador | "Mais de 4.000 navios britânicos foram pintados assim." |
| 7. Fechamento | últimos ~15 s | volta ao objeto ou ao número do gancho (laço) ou dá uma dica prática; última frase curta e de efeito; **sem pedido de inscrição** | "Mas as estimativas chegam a 33 milhões." |

Números de referência: 500 a 600 palavras; 195 a 202 palavras por minuto; frases curtas; frases de uma palavra
para impacto ("Boro." / "Dazzle."); o apresentador fala as frases de virada, de sentimento ou de piada ("Maria adorou.",
"Mas ele tinha uma regra.").

## 3. Sincronia roteiro ↔ animação (a regra principal)

1. **Toda mudança de imagem nasce numa palavra.** 84 a 95% dos cortes caem a até 0,15 s do início de uma palavra,
   em mediana **0,02 a 0,08 s antes** dela (o corte antecipa a fala). 64 a 92% caem no começo de frase ou oração.
2. **A imagem mostra o substantivo que está sendo dito, na hora em que é dito.** "ovo" → o ovo; "Alexandre III" →
   o retrato; "Riga" → a linha do mapa chega em Riga; "amarelo, verde, azul" → o objeto muda de cor a cada palavra.
3. **Números viram animação na própria palavra do número**: contador rolando, grade que multiplica, cartão de preço,
   placar. O contador começa na palavra e termina em ~0,5 s.
4. **Nomes e lugares viram rótulo** na hora em que são ditos (etiqueta datilografada, rótulo pequeno digitando, círculo
   + nome sobre a foto). Datas viram etiqueta ou ficha "ano" no canto.
5. **Uma frase, um plano; uma oração, um evento.** Plano mediano de 2,3 a 3,9 s; dentro do plano, 1 a 4 eventos
   (entrada, rótulo, troca, zoom) → algo muda a cada ~1 a 1,5 s. Há movimento na tela em 61 a 84% do tempo.
6. **Apresentador**: 12 a 15 aparições de 1 a 3,5 s (mediana 1,5 a 2,5 s), 14 a 18% do tempo. Entra para: a 1ª frase do
   gancho, a vinheta da série, as viradas ("Mas…", "Não exatamente."), frases emocionais e, às vezes, a última frase.
   Sobre ele vai texto cinético com as palavras-chave, e então a legenda amarela some.
7. **Callbacks**: a imagem do gancho volta quando o roteiro volta a ela ("Que nos traz de volta àquela cozinha…").
8. **Legenda**: blocos de 1 a 5 palavras, trocados por corte seco exatamente na fala.

## 4. Sistema de design (medido em 1080×1920)

**Fundo "museu"**: marrom-quase-preto quente com vinheta radial forte e um foco de luz no centro-alto. Bordas
`#191411`–`#2A231E`, meio `#332C25`–`#403630`. Os objetos ficam "num palco escuro", com sombra suave embaixo.

**Camadas** (de trás para frente): fundo → imagem de arquivo (cartão, faixa ou tela cheia) → objeto recortado
(PNG sem fundo) → desenho de linha / setas / círculos → rótulos e etiquetas → legenda.

**Tipografia**
- Legenda: sans bold arredondada (SF Pro / Inter Bold), ~52 px, amarelo `#F8DC00`, sobre uma pílula quase preta
  `#16110C` a ~85–90% de opacidade, ~75 px de altura, folga lateral de ~10 px, cantos ~8 px. Centro em **y = 1300 px
  (68% da altura)**, centralizada.
- Texto cinético (sobre o apresentador): branco, sans semibold ~60 px; a palavra-chave numa serifa itálica
  (Instrument Serif / Playfair Italic) ~70 px, na linha de baixo, com leve brilho. Centro a ~57% da altura.
- Pergunta-título no topo (alguns vídeos, 0 a 6 s): branca, 2 linhas, y ≈ 10% da altura, sans ou serifa, com caixa
  escura translúcida.
- Números: sans médio branco. Ficha no canto: ano pequeno (~28 px) em cima e número grande (~90 px) embaixo, em
  x ≈ 7%, y ≈ 9–15% da altura.
- Etiquetas: papel branco-creme, texto preto em caixa alta tipo máquina de escrever, levemente tortas, com sombra.
- Rótulos de lugar/data: branco pequeno (~26 px), canto superior esquerdo, duas linhas ("Roma, 54–68 d.C.").

**Materiais visuais**
- Objeto-herói recortado (foto real, sem fundo), centralizado na metade de cima.
- Fotos de arquivo como **cartões**: borda branca de ~8 px, rotação de −4° a +4°, sombra, empilhando.
- Fotos em **faixa** (letterbox) no meio do quadro, com bordas desfocadas e o fundo escuro ao redor.
- Retrato-adesivo: pessoa recortada com borda branca (sticker) sobre um disco bege.
- **Cor seletiva**: a cena em preto e branco ou dessaturada, só o objeto-tema em cor.
- Desenho de linha branco (contornos, rotas, setas, círculos e elipses "à mão").
- Papel bege envelhecido para desenho técnico, patente, ilustração científica, página de livro.
- Marca-texto amarelo sobre texto de documento (jornal, livro, site).
- Cenas encenadas: bonecos 3D simples ou de papelão com rosto de foto antiga, em dioramas com luz quente única.

## 5. Lógica da animação (tempos medidos a 12 qps)

| Animação | Duração | Curva e sensação |
|---|---|---|
| Troca de legenda | 0 (corte seco) | precisa, marca o ritmo da fala |
| Push-in contínuo em todo plano | o plano inteiro, 2–4% de escala por segundo | nada fica parado; sensação de "câmera de documentário" |
| Entrada de objeto | ~0,4 s, desfoque de movimento, vindo de fora do quadro | ease-out forte, **sem quique**; o que já estava desliza para abrir espaço ao mesmo tempo |
| Entrada de cartão de foto | ~0,25 s; começa girado ~8° e com 110% de escala | ease-out; assenta firme, como foto jogada na mesa |
| Etiqueta datilografada | ~0,25 s deslizando + ~0,1 s de ajuste de rotação | aterrissa junto com o nome falado |
| Contador | ~0,5 s; dígitos da esquerda para a direita, cada um com fade e desfoque vertical | odômetro; começa na palavra do número |
| Texto cinético | ~0,1–0,15 s por palavra (fade de cinza para branco) | karaokê: a palavra aparece quando é dita |
| Troca de cor por palavra | ~0,25–0,33 s de dissolve, 0,1–0,2 s depois da palavra | transformação mágica, não corte |
| Desenho de linha (contorno, rota) | 0,5–2 s, traço progressivo | acompanha a frase; a rota chega ao lugar na palavra do lugar |
| Saída de rótulo ou ficha | ~0,15–0,2 s de fade | discreta |
| Transição entre planos | quase sempre corte seco; às vezes um wipe por um objeto (tecido sobe, pilha varre) ou zoom que atravessa um círculo | economia; o movimento está dentro do plano |

Sensação geral: **curiosidade de museu**. Calmo no movimento (zoom lento, entradas sem quique, sem tremor), rápido na
informação (uma ideia por segundo). Humor pontual (balões de fala em objetos, frases secas do apresentador).

## 6. Catálogo de técnicas (43, com exemplos em `estilos/documentario-colagem/estudo/folhas/catalogo-de-tecnicas-*.jpg`)

- **Objeto**: recortado no palco escuro · comparação lado a lado · transformação no mesmo plano (abre, revela) ·
  objeto que abre e revela fotos · objeto fatiado para explicar um conceito · escala exagerada (pessoa pequena,
  objeto gigante) · multiplicação em grade para números grandes · grade de testes (10 de 10 quebram).
- **Arquivo e prova**: cartões de foto empilhados · faixa letterbox · círculo + nome sobre foto · retrato-adesivo com
  ano · página de livro ou jornal com marca-texto · tela de notebook com a busca e o artigo · lente circular ou
  periscópio · vídeo de arquivo P&B em faixa.
- **Texto e dados**: legenda amarela · texto cinético com serifa itálica · ficha ano + número + grade · placar com
  contornos vazios · etiqueta de papel com preço · cartão de preço empilhando valores · etiquetas datilografadas ·
  pergunta-título no topo · título da série sobre o apresentador.
- **Diagramas**: desenho de linha branca · diagrama em corte animado · diagrama físico com setas · gráfico de
  comparação com escala · contorno traçado sobre o objeto · pincel que pinta sobre a foto.
- **Mapas**: mapa com rota animada · mapa escuro com círculo + objeto · círculo do mapa que vira janela.
- **Cor e luz**: dessaturação seletiva · cor que muda a cada palavra · sombras projetadas na parede · overlay de fogo.
- **Encenação**: cena 3D simples com rótulo de lugar · bonecos de papelão com rosto de foto · diorama com luz quente ·
  balões de fala em objetos.

## 7. Como produzir neste repositório

- **Ferramenta**: HyperFrames (plugin instalado; HTML + GSAP renderizado quadro a quadro) é o encaixe natural para a
  colagem 2D; cenas encenadas em 3D ou diorama podem vir da skill `threejs` ou `motion-3d-por-referencia` e entrar
  como vídeo.
- **Ordem**: roteiro pela fórmula da seção 2 → narração gravada → transcrição palavra por palavra (faster-whisper
  `medium.en`, ou um modelo multilíngue para português) → lista de planos com um plano por frase e eventos presos às
  palavras (seção 3) → busca dos materiais → montagem → conferência por folha de quadros a 1 qps contra
  `estilos/documentario-colagem/estudo/folhas/`.
- **Materiais**: fotos de arquivo em domínio público ou com licença (Wikimedia Commons, Library of Congress,
  acervos de museus); objetos fotografados pelo próprio usuário ou com licença; nunca imagens tiradas dos vídeos de
  referência.
- **No site (Estúdio Guiado, etapa Vídeo)**: `api/video.js` faz o Claude dirigir frase por frase (foto com moldura
  recorte/cartão/disco/faixa, desenho de linha, documento, texto, manter; `junto` para lado a lado; extras presos à
  palavra), `api/broll.js` busca no Wikimedia Commons só PD/CC0/CC BY (`tipo=recorte` traz PNG), e `colagem.js` monta
  quadro a quadro (WebCodecs + mp4-muxer, trilha e efeitos sintetizados). Nunca gravar em tempo real: trava.
- **O que mais pesa na qualidade** (reanálise de 2026-12-08): objeto recortado grande com contorno branco é o visual
  principal; fotos de arquivo em P&B neutro e grandes; quando a imagem fica, o enquadramento muda (close); objetos se
  acumulam lado a lado; foto errada é pior que nenhuma (exigir que o título bata com a busca).
- **Antes de entregar, confira**: a legenda troca na fala; cada número tem animação; cada nome ou lugar tem rótulo;
  nenhum plano fica parado; o apresentador aparece só nas viradas; o final volta ao gancho.
