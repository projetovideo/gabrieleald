# Estudo do estilo de edição dos vídeos de referência

Material de estudo para a skill `.claude/skills/estilo-documentario-colagem`, que resume as regras. Aqui ficam os
dados de onde elas saíram. Os vídeos originais não estão no repositório (pasta `referencias-baixadas/`, ignorada pelo
git); as imagens destas folhas são quadros reduzidos, só para estudo.

| Código | Tema | Duração | Palavras | Cortes |
|---|---|---|---|---|
| Df44_BmB9JZ | Ovos Fabergé | 2:58 | 591 | 45 |
| Dfv0pTGPj54 | Roxo tírio | 2:45 | 544 | 32 |
| DfkKWihtwpz | Moka | 2:46 | 560 | 34 |
| DfaMpcwhu2Z | Camuflagem | 2:40 | 539 | 37 |
| DfUhbUThlG5 | Pyrex | 2:35 | 504 | 53 |

## Pastas

- `transcricoes/`: transcrição palavra por palavra (`.md` legível e `.json` com início e fim de cada palavra), feita
  com faster-whisper `medium.en` neste ambiente. Nomes próprios raros podem vir com a grafia errada (ex.: "Lozhan"
  por Lausanne, "Correselo" por Carosello).
- `analise/*-planos.md`: análise plano a plano automática: cada corte, a fala dentro do plano, se é apresentador ou
  visual, e os trechos com movimento na tela; no topo, as estatísticas de sincronia.
- `analise/*-notas.md`: análise visual quadro a quadro feita olhando as folhas: o que aparece, como se move e em qual
  palavra.
- `analise/design-medido.md` e `analise/tempos-medidos.md`: cores, posições e tamanhos medidos em pixels, e durações
  de animação medidas a 12 quadros por segundo.
- `folhas/1-quadro-por-segundo/`: 1 quadro por segundo de cada vídeo, com o tempo marcado e os cortes em vermelho.
- `folhas/partes/`: cada vídeo decomposto nas 6 partes do roteiro, com 6 quadros por parte.
- `folhas/catalogo-de-tecnicas-*.jpg`: as 43 técnicas visuais do estilo, uma imagem e um nome para cada.
- `folhas/tiras-de-animacao/`: 2 a 3 segundos a 12 quadros por segundo de animações-chave, para medir tempo e curva.

## Como refazer a análise

Os scripts usados estão em `scripts/`: `transcrever.py` (Whisper), `sinais.py` (cortes e movimento a partir do
ffmpeg), `apresentador.py` (detecta o apresentador pela cor do fundo), `correlacao.py` (cortes × palavras e tabelas
de planos), `folhas.py`, `partes.py` e `catalogo.py` (folhas de quadros).
