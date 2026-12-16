---
name: estilo-pov-epoca
description: Estilo "Você acorda em… (POV de época)" para Shorts verticais de 60 a 80 s, recriado a partir dos Shorts de história feitos por IA (montagem de época, "POV: you wake up in…"). B-roll de época em tela cheia (pinturas e fotos antigas em domínio público) com câmera lenta, ficha de lugar e ano, legenda branca de 1 a 2 palavras, narração em 2ª pessoa no presente. Use quando o usuário pedir vídeo, roteiro ou design "POV", "você acorda em", "como era a vida em [época]", "um dia na Idade Média / em Roma / em 1890", "estilo vídeo de IA de história". No site, é o design pov-epoca (motor de cenas, fundo "foto"). Para entrevista com gente de outra época use estilo-entrevista-impossivel; para documentário de objeto use estilo-documentario-colagem.
---

# Estilo POV de época ("Você acorda em…")

Estudo: `estilos/shorts-ia/estudo/analise.md` (referência A: montagem vitoriana, 12 planos de 5,1 s cravados, só música;
e a tendência "POV: you wake up in…" de contas de história feitas por IA). Recrie o **método**, nunca o conteúdo:
nada de imagens, textos ou nomes de canal das referências.

## 1. A ideia
O público vira o protagonista: "Você acorda em Londres, 1890." Um dia inteiro numa época, do acordar até a noite,
com uma imagem de época por frase. A graça é o detalhe sensorial e o perigo comum da época, sem sangue.

## 2. Roteiro (130 a 170 palavras, 60 a 80 s)
| Parte | Tempo | O que se diz |
|---|---|---|
| Gancho | 0–3 s | "Você acorda em [lugar], [ano]." + 1 detalhe estranho ("…e o seu quarto tem 6 pessoas.") |
| Manhã | 3–15 s | o que você vê, cheira e come |
| Trabalho | 15–30 s | o seu ofício e quanto ganha (um número) |
| Perigo | 30–45 s | a ameaça comum (doença, imposto, guarda, fome) dita sem sangue |
| Noite | 45–60 s | de onde vem a luz, onde você dorme |
| Virada | 60–70 s | o detalhe que ninguém imagina |
| Fecho | último | "Você aguentaria um dia?" e volta à imagem do gancho (loop) |
2ª pessoa no presente, frases de 6 a 12 palavras, uma imagem por frase, do geral para o detalhe. Datas e números
verificáveis; marque [CONFERIR] quando não tiver certeza. Sem pedido de inscrição.

## 3. Visual (medido nas referências e no motor do site)
- **Plano de 4 a 6 s** por frase (a referência crava 5,1 s); corte seco com piscar branco curto.
- **Foto em tela cheia** com movimento lento: aproximar, afastar ou panorâmica lateral (paisagem larga anda de lado).
- Cor da época: leve sépia (0,22), contraste 1,08, grão de filme e vinheta.
- **Ficha** no canto de cima: lugar pequeno branco + ano grande na cor de destaque (`#e8b04a`).
- **Legenda** de 1 a 2 palavras, Montserrat 900 branca em caixa alta com contorno preto, a 72% da altura; a
  palavra-chave na cor de destaque.
- Trilha suave sintetizada + whoosh nos cortes; master −14 LUFS.

## 4. Materiais
Fotos e pinturas de época em domínio público ou CC BY (Wikimedia Commons, via `/api/broll`); os créditos vão
automaticamente para a descrição na etapa Publicar. Buscas em inglês, concretas: "medieval market painting",
"Victorian London street 1890". Uma foto errada é pior que repetir a anterior (o motor repete).

## 5. No site
Design `pov-epoca` em `designs.json` (gerado por `ferramentas/gerar-designs.py`, campo `direcao` = o que o Claude
segue ao dirigir as cenas). Motor: `cenas.js` (fundo "foto") + `api/video.js` (versão 3 do plano). Capa:
`ferramentas/capas-cenas.html?d=pov-epoca`.
