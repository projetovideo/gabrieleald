---
name: estilo-mito-ou-verdade
description: Estilo "Mito ou verdade? (quiz)" para Shorts verticais educativos de 45 a 60 s, recriado a partir dos quizzes rápidos feitos por IA. Uma afirmação famosa na tela, um segundo para pensar e a resposta grande ("MITO!" ou "VERDADE!") com a prova numa foto real; 3 a 4 rodadas da mais fácil para a mais surpreendente. Use quando o usuário pedir vídeo, roteiro ou design de "mito ou verdade", "quiz", "você sabia", "verdade ou mentira", "crenças populares". No site, é o design mito-ou-verdade (motor de cenas: cartoon nas perguntas, fotos nas respostas). Para explicar um conceito em passos use estilo-explica-60s.
---

# Estilo "Mito ou verdade?"

Recrie o **método**, nunca o conteúdo de um canal de referência.

## 1. A ideia
O público joga junto: cada rodada é uma aposta ("eu sei essa!"), e a resposta traz uma prova com número. Rende
comentários com o placar.

## 2. Roteiro (100 a 140 palavras)
| Parte | O que se diz |
|---|---|
| Rodada 1 (0–3 s) | "Mito ou verdade: [afirmação como o povo diz]?" já no 1º quadro |
| Resposta 1 | começa com "Mito!" ou "Verdade!" + a prova em uma frase com número |
| Rodadas 2 e 3 | a mesma forma, cada uma mais surpreendente |
| Rodada final | a que quase todo mundo erra |
| Fecho | "Comenta quantas você acertou" e uma frase que puxa a próxima rodada (que é a primeira, quando o Short recomeça) — **nunca repete a abertura** |
Equilibre mitos e verdades. Provas verificáveis; [CONFERIR] quando houver dúvida.

## 3. Visual
- Afirmação: o **mesmo** personagem cartoon, surpreso, com `texto_tela` "MITO OU VERDADE?" e a ficha "RODADA / 1".
- Resposta: foto real da prova em tela cheia, `texto_tela` "MITO!" ou "VERDADE!", destaque no número.
- Cor de destaque `#ff4f7b`.

## 4. No site
Design `mito-ou-verdade` em `designs.json` (`ferramentas/gerar-designs.py`). Motor: `cenas.js` + `api/video.js`.
Amostra: `designs/amostras/mito-ou-verdade.mp4`.
