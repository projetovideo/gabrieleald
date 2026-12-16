---
name: estilo-entrevista-impossivel
description: Estilo "Entrevista impossível" para Shorts verticais de 55 a 70 s, recriado a partir dos Shorts de IA de entrevista de rua no passado ("AI asks the Tudors…"). Um repórter de microfone entrevista gente de outra época, bichos, objetos ou alienígenas; um bloco de ~8 s por entrevistado, pergunta curta e resposta com a piada no fim; microfone entrando pela lateral e nome no canto. Use quando o usuário pedir vídeo, roteiro ou design de "entrevista com…", "repórter no passado", "entrevistei um camponês / um dinossauro / um planeta", "street interview de IA". No site, é o design entrevista-impossivel (motor de cenas: foto-retrato de época ou personagem 3D/2D, sempre com microfone). Para POV de época sem entrevista use estilo-pov-epoca.
---

# Estilo Entrevista impossível

Estudo: `estilos/shorts-ia/estudo/analise.md` (referência B: 64 s, 8 blocos de 8,0 s cravados, 138 palavras, ~130 ppm,
251 mil visualizações). Recrie o **método**, nunca o conteúdo: perguntas, piadas e personagens são nossos.

## 1. A ideia
A forma de uma entrevista de rua de hoje (microfone, pergunta casual) aplicada a quem não pode dar entrevista.
O humor nasce do contraste: queixa comum de trabalho + o detalhe da época que vira piada.

## 2. Roteiro (120 a 150 palavras)
- **Sem apresentação**: a 1ª pergunta já no 1º quadro.
- **7 a 8 entrevistados**, um por bloco de ~8 s: pergunta do repórter (até 8 palavras, 1–2 s) → resposta em 2 tempos
  (queixa comum + detalhe que vira piada, 3–5 s) → respiro de meio segundo.
- Marque as vozes: `REPÓRTER:` e o papel (`FERREIRO:`). Um ofício e uma dor por entrevistado; do mais comum ao mais absurdo.
- **Fim** na melhor piada, sem CTA: o loop volta à 1ª pergunta.
- Piadas que crianças possam ouvir; nada de violência real nem sangue; fatos da época corretos.

## 3. Visual
- **Microfone** em toda cena, entrando pela lateral direita no 1º bloco e balançando de leve.
- Pergunta: foto da rua ou do lugar (paisagem). Resposta: **retrato** de época (pintura ou foto antiga do ofício),
  cortado no rosto, com **etiqueta** do papel e ano no canto de baixo ("PADEIRO, 1540").
- Entrevistado que não existe em foto (bicho, alienígena, objeto): personagem 3D em close (ou 2D cartoon).
- Legenda de 1 a 2 palavras branca com contorno, palavra da piada na cor de destaque (`#ffcf33`).
- Corte seco a cada bloco, whoosh; "pop" quando o microfone entra; "tipo" na etiqueta.

## 4. No site
Design `entrevista-impossivel` (`designs.json`, campo `direcao`). Motor: `cenas.js` (microfone, etiqueta, retrato)
+ `api/video.js` (versão 3). Capa: `ferramentas/capas-cenas.html?d=entrevista-impossivel`.
