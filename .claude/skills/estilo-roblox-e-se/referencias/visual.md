# Sistema visual

As medidas foram feitas sobre os quadros 720×1280 da referência e convertidas para o nosso formato, 1080×1920. Os quadros estão em `estilos/roblox-e-se/estudo/folhas/`.

## Arte

- **Vetor chapado de cartoon:**
  - contorno #2B2340 de 7 px (em 1080) em tudo;
  - sombra suave em 1 tom mais escuro (multiplicar por 0,85) e brilho branco a 35% nas bordas de cima;
  - nada de textura nem de gradiente forte;
  - fundos com gradiente leve de 2 tons.
- **Personagem em blocos (o "rig" do kit):**
  - **cabeça:** quadrada, 1,0 de largura por 0,92 de altura, cantos com raio de 22% e tom de pele chapado;
  - **olhos:** grandes, com íris escura e um brilho branco;
  - **boca:** curva simples ou aberta com língua;
  - **tronco:** retângulo de 1,2 cabeça de largura por 1,0 de altura;
  - **braços:** blocos de 0,45 × 1,0, que giram no ombro;
  - **pernas:** blocos de 0,55 × 0,9;
  - **cabelo:** uma peça própria, que pode ser ondulada, em coque ou espetada.
- **Expressões, todas trocáveis por classe no kit:**
  - normal, feliz, gargalhada, espantado, chorando (lágrimas em jato), raiva (veia), confiante (um olho fechado);
  - olhos de estrela, olhos de robux (moeda), dormindo (Z), suando.
- **Elenco próprio do kit:**
  - **Você:** cabelo castanho ondulado e roupa vermelha com raio branco.
  - **Mãe:** roupa lilás e coque.
  - **Pai:** bigode e camisa azul.
  - **Professora:** óculos e coque.
  - **Noob:** cabeça amarela, camisa azul e calça verde.
  - **Figurantes:** combinações de cores.

## Paleta

| Uso | Cor |
|---|---|
| Contorno | #2B2340 |
| Pele | #F6D2B0 (clara), #D9A57B (média), #8C5A3C (escura) |
| Noob | cabeça #F5CD30, camisa #1E6FD9, calça #8BC34A |
| "Você" | #E8403A, com raio #FFFFFF |
| Céu do jogo | #7CC8FF → #BFE6FF |
| Grama do jogo | #6CD45A |
| Lava | #FF7A1A → #FFB21A |
| Casa à noite | #2E2A6B → #4B3F8F |
| Pílulas de interface | #1E2140, com contorno #FFFFFF a 25% |
| Verde da legenda | #3BE03B |
| Amarelo | #FFD21F |
| Ciano | #36C8FF |
| Rosa | #FF5DB1 |
| Roxo | #B48CFF |
| Laranja | #FF9A1F |
| Vermelho | #FF3B3B |

**Cor de legenda por personagem:**

- narrador: branco, com a palavra-chave colorida;
- mãe: rosa;
- você: ciano ou verde;
- pai e professora: amarelo;
- sistema: ciano.

## Fontes

Todas são OFL e vêm do npm (`@fontsource/*`). O kit as copia para `assets/fonts/`.

| Uso | Fonte |
|---|---|
| Legenda | **Montserrat 900** |
| "DAY N" | **Luckiest Guy**, com contorno grosso e sublinhado desenhado |
| Onomatopeias (BONK!, POOF!) | **Bangers** |
| Interface do jogo (contadores, botões, painéis) | **Fredoka 600–700** |
| Chat e comandos | IBM Plex Mono 600 |

## Medidas, em 1080×1920

| Elemento | Posição | Tamanho | Animação |
|---|---|---|---|
| Legenda | centro em x; base do texto em y ≈ 1235 (64%), ou seja, centro do bloco em y ≈ 1170 no kit (fica dentro da área segura de TikTok, Reels e Shorts); sobe para y ≈ 700 quando há painel embaixo; até ~700 px de largura | fonte de 104 px (encolhe até 72 px em bloco longo), contorno de 8 px, sombra (0, 7 px) #000 a 60% | pop: escala 0,82 → 1,06 → 1 em 0,12 s; palavra forte: 0,7 → 1,12 → 1 em 0,16 s |
| "DAY N" | centro em y ≈ 600 (30%); x à esquerda (x ≈ 330) ou ao centro | fonte de 190 px, contorno de 12 px, sublinhado de 14 px | letras escrevem em 0,25 s (máscara da esquerda para a direita), sublinhado se desenha em 0,15 s, fica 0,5 s, some em 0,1 s; anel branco que expande junto |
| Onomatopeia | perto da ação, girada de −15° a 15° | 110–150 px, contorno de 9 px, com balão de explosão branco ou amarelo atrás | pop de 0,6 → 1,15 → 1 em 0,15 s, fica 0,5 s |
| Contador do jogo | topo, centro em y ≈ 230 | pílula de 560 × 130, número de 84 px | número sobe de forma exponencial em 0,6 s, com escala 1,15 no fim e "+1" verde subindo |
| Botão de inscrição | centro, em y ≈ 1120 (logo acima da legenda) | pílula vermelha #E62117 de 520 × 120, texto branco de 54 px | aparece com pop, a mão clica 0,3 s depois (escala 0,92), vira branca "✓ SUBSCRIBED" e o sino balança; selo do prêmio aparece 0,25 s depois |
| Painel de comentários | topo, de y 150 a 900, com margem de 40 | cartão branco com raio de 28, título "Comments 16.6K", 4 comentários | a palavra é digitada letra a letra (0,06 s por letra), o comentário entra com fundo amarelo claro e os likes sobem |
| Chat do jogo | topo, de y 140 a 420 | caixa #1E2140 a 85%, raio de 22, texto mono de 34 px | comando digitado a 0,05 s por letra, Enter pisca, a mensagem `[SYSTEM]` aparece |
| Janela de sistema (HACKER DETECTED e outras) | centro | 860 × 520, com faixas pretas e amarelas | entra com escala de 0,5 → 1 e tremida, com fundo vermelho piscando |
| REWIND | rótulo em x 60, y 120 | IBM Plex Mono de 44 px, "◄◄ REWIND" | 0,7 s: 1 quadro de cada cena, de trás para a frente; saturação 0,4, linhas de VHS, aberração cromática de 4 px; termina no 1º quadro |

## Câmera e corte

- **Plano novo a cada 0,6 a 0,8 s:** o corte cai na palavra que a cena ilustra, 0,02 a 0,08 s antes.
- **Todo plano se mexe:** zoom lento de 1,00 → 1,06 durante o plano, ou um deslize lateral de 30 a 60 px.
- **Palavra forte:** pulo de zoom de 1,0 → 1,12 em 0,1 s, que volta em 0,25 s.
- **Impacto:** a imagem treme por 0,25 s com amplitude de 14 px, junto com um flash branco a 30% e a onomatopeia.
- **Close de reação:** o rosto do personagem ocupa 70% da tela. Usado nas falas de 1 palavra ("NOOO!", "Dad…").
- **Transição entre mundos:** o chicote lateral leva 0,15 s, com desfoque de movimento. Para entrar no jogo, a imagem mergulha na tela do tablet.

## Catálogo de planos (o vocabulário visual)

1. **Close de reação** do protagonista ou da autoridade, com a expressão trocando na palavra.
2. **Plano médio da casa:** dois personagens no sofá, na mesa, na cama ou na porta.
3. **Ponto de vista do tablet ou do celular:** mãos segurando a tela, com o jogo dentro.
4. **Praça do jogo:** lobby com plataforma de spawn e avatares figurantes.
5. **Multidão:** centenas de figurantes, que crescem em ondas.
6. **Objeto em destaque:** um detalhe com fundo de raios de sol (coroa, prato de espaguete, hambúrguer).
7. **Interface em tela cheia:** chat, painel, janela de sistema ou boletim.
8. **"VS" em tela dividida:** dois lados em diagonal com "VS" no meio.
9. **Silhueta com explosão de cor:** para "EXPLODES!" e "BOOM".
10. **Plano aéreo do mapa:** visto de cima, com o personagem voando ou gigante.

## Catálogo de interface (do kit)

- **Contadores:**
  - `contador` (robux, followers, burgers, noob army, fails, lawns);
  - `cronometro` (PLAYTIME);
  - `barra` (SCREEN TIME e outros de progresso).
- **Chat e janelas:**
  - `chat` e `comando` (digitação);
  - `balao` (fala sobre um avatar);
  - `janela-sistema` (SYSTEM MESSAGE, ACCESS GRANTED, HACKER DETECTED, NEW WORLD RECORD, WINNER!, PURCHASED).
- **Painéis:**
  - `leaderboard`;
  - `servidores`;
  - `boletim`.
- **Telas de fim e CTA:**
  - `inscrever`;
  - `comentarios`;
  - `rewind`.

## Interface vista nos 4 Shorts novos

Todas as interfaces abaixo são desenhadas do zero no kit, no espírito dos jogos, sem copiar telas reais.

| Interface | Uso na história | No kit |
|---|---|---|
| Lista de amigos com carimbo "DECLINED" / "RETURN TO SENDER" | rejeição em escalada | `janela(tipo="alerta")` + `onomatopeia` (carimbo) |
| Contador de jogadores no servidor ("Players: 1 → 1,000") | multidão chegando | `contador(icone="pessoas")` |
| Contador de falhas ("FAILS: 3 → 9,999") | obby impossível | `contador(icone="caveira")` |
| Barra de vida do chefão ("NOOB KING", HP) | luta com o Noob King | `barra(rotulo="NOOB KING")` |
| Ranking com coroa nº 1 | "number one on every leaderboard" | `janela` + `contador` |
| Ovo chocando: "LEGENDARY! 0.001%" | pet raro | `janela(tipo="vitoria")` + `flash` |
| Loja / gamepass "+10 SECONDS — BUY" | compra que salva | `janela(tipo="compra")` |
| Saldo de robux negativo (−5,778) | a mãe gastou seus robux | `contador(…, para=-5778)` |
| Mensagem do servidor "[SERVER] Grandma has joined the game." | gancho de continuação | `chat(sistema=…)` |
| Relógio fixo no topo (0:10 → 0:01) | variação de contagem regressiva | `contador` mantido o vídeo todo |
| Painel de comentários com teclado de celular embaixo | CTA final de 1 palavra | `comentarios(teclado=True)` |

**Enquadramento:** o close das referências mostra cabeça, ombros e braços, quase sempre com o objeto do jogo nas mãos (tablet, celular, chinelo, relógio). No kit é `rosto(…, segura="tablet")`. A cabeça fica entre 30 e 50% da altura. Também aparece "a tela dentro da tela": o jogo visto dentro do tablet.
