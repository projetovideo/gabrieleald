# Miniaturas dos longos: 13 referências do canal analisado

As imagens ficam em referencias-baixadas/longos/thumbs-skylox/ (fora do git).

## O que se repete em todas

**Título**
- Fica no alto: à esquerda ou à direita, nunca no centro.
- Tem 2 a 3 linhas, levemente inclinado (−2° a −4°).
- Fonte cartoon grossa e arredondada (usamos Luckiest Guy).
- Linha pequena: degradê branco → azul-claro, contorno azul-marinho.
- Linha grande, com a palavra-chave e "?!": degradê amarelo-claro → dourado → laranja, contorno marrom-escuro.
- As duas linhas têm uma borda branca grossa por fora e um relevo escuro deslocado ~9% para baixo (efeito 3D).

**Herói**
- O protagonista ocupa ~40–45% da largura, no centro ou à esquerda, cortado na cintura pela borda de baixo.
- A cabeça ocupa ~1/3 da altura.
- Os braços ficam quase sempre abertos ou levantados em V (mãos acima dos ombros). Os braços têm reflexo brilhante.

**Expressões**
- Herói: olhos redondos enormes com pupila pequena, boca em "O" e gota de suor (susto). A alternativa é o sorrisão.
- Secundários: olhos de estrela ou moeda (euforia), sorriso debochado ou susto. Sempre há contraste de reações.

**Contorno e brilho**
- Todos os personagens e objetos têm um contorno branco de adesivo (~8–10 px em 1280).
- Por trás, um brilho colorido (amarelo-quente ou da cor do tema).

**Fundo**
- O cenário do episódio fica levemente desfocado e saturado.
- Raios de sol saem de trás do herói, com clarão claro no centro e vinheta escura nas bordas.

**Interface**
- Sempre há 1 cartão de "jogo": celular ou TV com a cena, contador (PLAYERS, moedas), aviso BANNED ou botão "E STEAL".
- O cartão tem fundo azul-marinho, borda clara e números brancos.

**Extras**
- Brilhos de 4 pontas espalhados.
- Um objeto-símbolo grande e brilhante (ovo, troféu, martelo de ban, moedas).

## Aplicado no RewindKid
- Arquivo: videos/roblox-longo/rebobinar-ep01/miniatura/montar.py (v2), que gera renders/miniatura-v2.jpg.
- Funções reaproveitáveis:
  - `pose()`: braços girados no ombro e reflexo;
  - `adesivo()`: contorno branco e brilho, via filtro SVG feMorphology;
  - `titulo()`: 4 camadas (relevo, borda branca, contorno escuro, degradê).
- Expressão nova no kit: `susto` (olhos grandes, boca "O", suor).

## Ajustes da v3 (pedidos do usuário)

**Fundo:** rua completa, desfocada só 3,5 px. Tem casas coloridas ao longe, casa principal, árvores com frutas, sol, nuvens, cerca branca com flores, postes acesos, calçada, asfalto com faixa amarela e faixa de pedestre.

**Luz de várias fontes:**
- raios claros saindo de trás do herói;
- clarão quente atrás do herói;
- feixe vertical de luz;
- brilho azul-claro atrás da TV;
- sol;
- bolhas de luz;
- vinheta leve.

**Neon dos personagens:** contorno branco (dilate 10) e 4 halos (6, 16, 34 e 70 px). O halo é amarelo-ouro no elenco e azul-claro no herói.

**Título:** escrever ROBLOX como palavra-chave dourada ("REWIND REAL LIFE IN / ROBLOX?!"). É só texto na nossa fonte, nunca o logotipo.
