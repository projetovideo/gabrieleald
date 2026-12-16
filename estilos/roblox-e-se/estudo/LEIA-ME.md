# Estudo do estilo "What If… Roblox"

Análise de 9 Shorts de referência, em duas rodadas.

- **1ª rodada:**
  - "never stopped playing";
  - "Dad became Noob King";
  - "Teacher played";
  - "Dad played";
  - "You hacked".
- **2ª rodada:**
  - "Best friend quit";
  - "Mom started playing";
  - "Mom gave you 10 seconds";
  - "Pet swallowed mom".

A 2ª rodada inclui também as lições de um vídeo sobre o crescimento de um canal nesse estilo. Elas estão na seção 5 de `analise/analise-completa.md` e na skill, em `referencias/crescimento.md`.

Os vídeos em si ficam fora do git, em `referencias-baixadas/roblox/`.

| Pasta | O que tem |
|---|---|
| `analise/analise-completa.md` | Relatório completo: tabela de batidas, estrutura do roteiro, arte, câmera, legenda, título DAY, onomatopeias, interface, REWIND, voz e música |
| `analise/medidas/` | Medidas de cada Short com `kit/medir.py` (acontecimentos/10 s, cortes, queda de som entre falas, LUFS) |
| `analise/sinais.json` | Medidas brutas: cortes por segundo, cor, movimento e áudio |
| `transcricoes/` | Transcrição com tempo por palavra (`.json`) e versão legível (`.md`) |
| `folhas/2-quadros-por-segundo/` | Folhas de contato de cada vídeo (1ª rodada) |
| `folhas/1-quadro-por-segundo/` | Folhas da 2ª rodada, com o segundo marcado em cada quadro |
| `folhas/primeiros-quadros-9-refs-e-teste-antigo.jpg` | O 1º quadro dos 9 Shorts ao lado do nosso teste antigo, para comparar o tamanho do rosto |
| `folhas/quadros-cheios/` | Quadros em tamanho real dos momentos típicos |
| `folhas/tiras-de-animacao/` | Sequências quadro a quadro: DAY 1, inscrição e REWIND |
| `audio/` | Gráfico de voz, música e cortes |
| `scripts/` | Scripts que geraram tudo: `transcrever.py`, `sinais.py`, `folhas.py`, `f0.py` (tom da voz), `spk.py` e `simil.py` (timbre) |

As regras para produzir estão na skill `.claude/skills/estilo-roblox-e-se/`.
