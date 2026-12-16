---
name: estilo-explica-60s
description: Estilo "Explicado em 60 s (como funciona?)" para Shorts verticais educativos de 40 a 60 s, recriado a partir dos explicadores de um conceito só feitos por IA. Um personagem faz a pergunta que todo mundo já teve; a narração responde em 3 passos numerados com uma foto real por passo e "PASSO 1, 2, 3" grande na tela; fecha com o "aha" e um bônus. Use quando o usuário pedir vídeo, roteiro ou design "explicado", "como funciona", "por que o céu é azul / o avião voa", "ciência do dia a dia", "explicador curto". No site, é o design explica-60s (motor de cenas: cartoon na pergunta e no aha, fotos nos passos). Para quiz use estilo-mito-ou-verdade; para hipóteses científicas use estilo-e-se-ciencia.
---

# Estilo "Explicado em 60 s"

Recrie o **método**, nunca o conteúdo de um canal de referência.

## 1. A ideia
Uma dúvida só, respondida em 3 passos com comparações do dia a dia. O público sai sabendo explicar para outra pessoa.

## 2. Roteiro (100 a 140 palavras)
| Parte | O que se diz |
|---|---|
| Pergunta (0–3 s) | a dúvida em uma frase, com o personagem curioso |
| Passo 1 | o ingrediente básico, com uma comparação concreta (copo de água, bolinha, fila) |
| Passo 2 | o que acontece com ele |
| Passo 3 | por que o resultado é o que a gente vê |
| Aha | a resposta em uma frase curta |
| Bônus | um detalhe que surpreende e deixa uma nova pergunta no ar, que leva de volta ao começo **sem repetir a abertura** |
2ª pessoa, tom de amigo, frases de 6 a 12 palavras, nada de jargão sem explicar. Ciência correta; [CONFERIR] quando
houver dúvida. Sem pedido de inscrição.

## 3. Visual
- Pergunta e aha: o **mesmo** personagem (cartoon ou 3D em close), surpreso na pergunta e feliz no aha.
- Passos: foto real da coisa em ação em tela cheia + `texto_tela` "PASSO 1/2/3" na 1ª frase de cada passo.
- Ficha no canto para números ("VELOCIDADE / 900 KM/H"). Destaque amarelo `#ffd23f` na palavra que explica.

## 4. No site
Design `explica-60s` em `designs.json` (`ferramentas/gerar-designs.py`). Motor: `cenas.js` + `api/video.js`.
Amostra: `designs/amostras/explica-60s.mp4` (roteiro em `ferramentas/amostras-designs.json`).
