---
name: estilo-e-se-ciencia
description: Estilo "E se…? (ciência minuto a minuto)" para Shorts verticais educativos de 50 a 70 s, recriado a partir dos Shorts científicos de hipótese feitos por IA. Uma hipótese impossível ("E se a Lua sumisse?") contada como linha do tempo de consequências ("1 segundo depois", "1 dia depois", "milhões de anos depois"), com fotos reais do espaço e da natureza, cenas 3D e o tempo grande no canto. Use quando o usuário pedir vídeo, roteiro ou design de "e se a Terra / a Lua / o Sol…", "o que aconteceria se", "ciência hipotética", "minuto a minuto". No site, é o design e-se-ciencia. Para "E se…" com personagens de blocos e humor use estilo-roblox-e-se.
---

# Estilo "E se…? (ciência minuto a minuto)"

Recrie o **método**, nunca o conteúdo de um canal de referência.

## 1. A ideia
Uma hipótese impossível vira uma escada no tempo: cada degrau é mais distante e mais surpreendente. A curiosidade
segura até o último degrau.

## 2. Roteiro (110 a 150 palavras)
| Parte | O que se diz |
|---|---|
| Hipótese (0–3 s) | "E se [coisa impossível] agora?" |
| Segundos depois | a primeira consequência que dá para ver |
| Dias depois | o efeito no dia a dia das pessoas |
| Anos depois | o efeito no planeta |
| Muito depois | a consequência que ninguém imagina |
| Fecho | por que isso importa hoje, deixando a hipótese no ar para o Short recomeçar — **sem repetir a abertura** |
2ª pessoa no presente; cada bloco começa com o tempo ("Um dia depois, …"). Ciência de consenso; diga "os cientistas
acham que" nas previsões; sem catástrofe sangrenta. [CONFERIR] quando houver dúvida.

## 3. Visual
- Fotos reais (NASA e natureza, domínio público ou CC) na maioria; 3D com cenário (espaço, neve, praia, deserto) e um
  personagem surpreso quando a frase fala de "você".
- Ficha "DEPOIS DE / 1 SEG, 1 DIA, MILHÕES DE ANOS" em todo bloco (o texto encolhe para caber).
- `texto_tela` com a hipótese no 1º quadro. Destaque verde `#7cf29a` no tempo.

## 4. No site
Design `e-se-ciencia` em `designs.json` (`ferramentas/gerar-designs.py`). Motor: `cenas.js` + `api/video.js`.
Amostra: `designs/amostras/e-se-ciencia.mp4`.
