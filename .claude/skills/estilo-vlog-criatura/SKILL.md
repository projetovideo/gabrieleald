---
name: estilo-vlog-criatura
description: Estilo "Vlog de criatura (selfie 3D)" para Shorts verticais de 50 a 70 s, recriado a partir dos Shorts de IA em que uma criatura lendária grava o próprio vlog com bastão de selfie ("…VLOG – Cooking"). Criatura em 3D low poly (monstro peludo, robô, alienígena, dinossauro, gato) com câmera selfie olho de peixe, HUD de gravação, tarefa banal com dicas de tutorial e festa no fim. Use quando o usuário pedir vídeo, roteiro ou design de "vlog de monstro", "criatura que cozinha", "um dia na vida de um [bicho]", "selfie", "vlog estilo IA", ou um tutorial com humor apresentado por um personagem. No site, é o design vlog-criatura (motor de cenas, fundo "3d", câmera "selfie"). Para personagens de blocos em "E se…" use estilo-roblox-e-se.
---

# Estilo Vlog de criatura

Estudo: `estilos/shorts-ia/estudo/analise.md` (referência C: 61 s, 106 palavras, ~105 ppm, 747 mil visualizações;
planos de 2 a 8 s, selfie com lente olho de peixe). Recrie o **método**, nunca o conteúdo: a criatura, o nome do
programa e a receita são nossos; nada de personagem de terceiros.

## 1. A ideia
Uma criatura impossível faz algo banal do jeito de um vlogueiro: "Bem-vindos de volta ao [programa]!". O humor é
a seriedade das dicas + um motivo pessoal absurdo + a festa que cresce.

## 2. Roteiro (100 a 140 palavras)
| Parte | O que se diz |
|---|---|
| Bordão (0–2 s) | "Bem-vindos de volta ao [nome do programa]!" já em selfie |
| Motivo | por que vai fazer a tarefa hoje (motivo pessoal absurdo) |
| 3 passos | um por bloco de ~8 s, cada um com "Dica rápida: …" dita com seriedade |
| Prova | o resultado e um exagero ("a melhor da floresta") |
| Chegam os outros | os amigos aparecem, vira festa |
| Fecho | "Obrigado por assistir!" com o grupo todo na selfie |
1ª pessoa, a criatura fala, tom animado; frases de 4 a 10 palavras. Nada perigoso de verdade; nada de marca.

## 3. Visual (motor 3D do site)
- **Mesmo personagem em todas as cenas** (tipo, cor e roupa fixos).
- Câmera **selfie** na maioria: bastão saindo da mão, fov 84, leve tremor de mão, vinheta redonda de lente,
  HUD "● REC 00:12" e cantos de visor. **Plano** quando a tarefa precisa aparecer inteira; **close** na reação.
- Boca mexe no ritmo da fala; expressão feliz, com surpreso ou medo no imprevisto.
- Objeto na mão em cada passo (pizza, panela, bolo…); "PASSO 1/2/3" como título grande.
- Grupo: 0 até os amigos chegarem; depois 2 a 4 colegas da mesma espécie, cores variadas, acenando.
- Cenários prontos: floresta (com fogueira), cidade, casa, cozinha, praia, espaço, neve, deserto, castelo, escola, palco.

## 4. No site
Design `vlog-criatura` (`designs.json`, campo `direcao`). Motor: `cenas.js` (`criar3d`, three.js 0.170 via CDN,
gravado quadro a quadro com WebCodecs) + `api/video.js` (versão 3). Capa: `ferramentas/capas-cenas.html?d=vlog-criatura`.
