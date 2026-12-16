---
name: estilo-evolucao-linha-tempo
description: Estilo "A evolução de… (linha do tempo)" para Shorts verticais educativos de 45 a 65 s, recriado a partir dos Shorts de IA "evolution of…". Um objeto, lugar ou costume atravessa os anos, com uma foto real por época em tela cheia, o ano grande no canto subindo a cada frase e uma mudança por era. Use quando o usuário pedir vídeo, roteiro ou design de "evolução de", "linha do tempo", "como era X em 1900 e hoje", "história do telefone / carro / computador / moda / cidade". No site, é o design evolucao-linha-tempo (motor de cenas, fundo "foto"). Para viver um dia numa época use estilo-pov-epoca; para documentário de um objeto só use estilo-documentario-colagem.
---

# Estilo "A evolução de…" (linha do tempo)

Recrie o **método**, nunca o conteúdo de um canal: nada de imagens, textos ou nomes de canais de referência.

## 1. A ideia
A mesma coisa em 5 a 7 épocas, da mais antiga até hoje. Cada época tem um ano, uma mudança e um detalhe curioso
(peso, preço, tamanho, quem usava). A graça está no contraste e na virada final (o que voltou ou o que vem a seguir).

## 2. Roteiro (100 a 140 palavras)
| Parte | O que se diz |
|---|---|
| Gancho (0–3 s) | "Em [ano], [objeto] era assim." sobre a foto mais antiga |
| 5 a 7 eras | "Em [ano], …": a mudança + um número concreto |
| Hoje | como é agora, em contraste com o gancho |
| Virada | o que voltou do passado ou o que vem a seguir |
| Fecho | uma frase que leva de volta ao ano do gancho, **sem repetir a abertura** (o Short recomeça sozinho) |
3ª pessoa, presente histórico, frases de 6 a 12 palavras. Datas verificáveis; marque [CONFERIR] quando não tiver
certeza. Sem pedido de inscrição.

## 3. Visual
- Uma foto real por era, em tela cheia, com movimento lento (aproximar nos objetos, de lado nas ruas).
- **Ficha** no canto: nome do objeto pequeno e o **ano grande** na cor de destaque (`#38c6f4`), em toda frase com ano.
- Legenda de 1 a 2 palavras, branca com contorno, palavra-chave colorida; `texto_tela` só na virada.
- Buscas em inglês, com o objeto e a época: "Bell telephone 1876", "rotary dial telephone 1960".

## 4. No site
Design `evolucao-linha-tempo` em `designs.json` (gerado por `ferramentas/gerar-designs.py`; o campo `direcao` é o que o
Claude segue ao dirigir as cenas). Motor: `cenas.js` + `api/video.js` (plano versão 3). Capa: `ferramentas/capas-cenas.html`;
amostra: `ferramentas/amostras-designs.json` → `designs/amostras/evolucao-linha-tempo.mp4`.
