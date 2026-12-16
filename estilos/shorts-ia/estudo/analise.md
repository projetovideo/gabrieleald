# Estudo: Shorts feitos por IA (2026-12-10)

Fonte da busca: YouTube (yt-dlp, `ytsearch`), mais artigos sobre a tendência (POV histórico, vlog de criatura, entrevista
de rua com IA). Vídeos baixados só para medir, em `referencias-baixadas/ia-shorts/` (fora do git). Folhas de quadros
(1 quadro a cada 2 s) em `referencias-baixadas/ia-shorts/folhas/`.

| Ref. | Formato | Duração | Visualizações | Cortes | Fala |
|---|---|---|---|---|---|
| A. "The Victorian Era, AI generated" | montagem de época sem narração | 70,7 s | 57 mil | 12 planos, **um a cada 5,1 s, cravado** | nenhuma: só música |
| B. "AI asks the Tudors what life was like" | entrevista de rua no passado | 64,1 s | 251 mil | 8 blocos, **um a cada 8,0 s, cravado** | 138 palavras, ~130 ppm |
| C. "Bigfoot VLOG – Cooking Pizza" | vlog de criatura em selfie | 61 s | 747 mil | ~11 planos de 2 a 8 s | 106 palavras, ~105 ppm |

## O que os três têm em comum

1. **O bloco de 5 a 8 s é a unidade.** Vem do limite dos geradores de vídeo (clipes de 5 s ou 8 s). Cada bloco é uma
   ideia completa: uma pergunta e a resposta, um passo da receita, um lugar da cidade. Ritmo bem mais lento que o
   RewindKid (13 acontecimentos a cada 10 s); a atenção vem da **premissa** e do realismo, não da edição.
2. **Premissa impossível + atividade banal.** Uma criatura lendária faz pizza com dicas de culinária; um camponês de
   1500 dá entrevista de rua com microfone. O humor é o contraste.
3. **Câmera de quem está lá.** Selfie com bastão e lente olho de peixe (C), microfone entrando pela lateral (B), câmera
   na altura dos olhos andando pela rua (A). O público "está" na cena.
4. **Personagem novo a cada bloco** (B, A) ou o mesmo anfitrião com o grupo crescendo (C: sozinho → a esposa → os amigos
   → festa). Escalada simples.
5. **Gancho no 1º quadro sem apresentação:** B abre já com a pergunta; C abre com o bordão "Welcome back to the show";
   A abre já na rua.
6. **Legenda:** B usa 1 a 2 palavras brancas em caixa alta, serifa, sem caixa, no terço de baixo. C e A não têm legenda
   (C fala; A é música). Para Shorts com som desligado, a legenda de 1 a 2 palavras é a escolha certa.
7. **Fim:** B termina na última piada (sem CTA, o loop volta à 1ª pergunta); C diz "Thanks for watching!" com o grupo
   inteiro; A escurece até o preto.
8. **Som:** B e A a −20 LUFS (baixo); C com fala. Nos nossos, master a −14 LUFS.

## Roteiro de B (forma, não o conteúdo)

Pergunta curta do repórter (1 a 2 s) → resposta em 2 tempos: queixa comum + detalhe da época que vira piada sombria ou
absurda ("…e isso foi antes do café"). 8 personagens: trabalhador, guarda, mulher do povo, médico da peste, acusada de
bruxaria, nobre, padeiro, fazendeiro. Cada um é um ofício e uma dor da época.

## Roteiro de C (forma)

Bordão do programa → por que vai cozinhar hoje (motivo pessoal absurdo) → elogio fora de hora → 3 dicas de tutorial
ditas com seriedade → prova ("a melhor da floresta") → chegam os outros → festa → "Obrigado por assistir".

## Montagem de A (forma)

Plano geral da cidade → transporte → rua com lampiões → fábricas → criança trabalhando → rico na poltrona → operários
→ bar → escritório → guarda noturno → ponte e cartão-postal → mercado → cortiço → escurece. Do geral para as pessoas,
do rico para o pobre, do dia para a noite.

## Como recriamos sem gerador de vídeo

Não temos (nem queremos) clipes de IA de terceiros. O site recria o método com o que é livre e feito em código:
- fotos e pinturas de época em domínio público (Wikimedia Commons) com movimento de câmera lento (b-roll);
- personagens 2D desenhados em código (boneco cartoon com expressão e boca que fala);
- cenas 3D em three.js (boneco low poly com câmera selfie olho de peixe), gravadas no navegador.
Skills: `estilo-pov-epoca`, `estilo-entrevista-impossivel`, `estilo-vlog-criatura`.
