# Estudo: vídeos longos "What if… Roblox" (8 a 10 min)

Pedido do usuário (2026-12-08): analisar minuciosamente vídeos longos de referência, como foi feito com o
documentário de colagem, para depois reproduzir um resultado parecido (novo design para vídeos longos).

Referências (canal Skylox Story, inglês, 1280×720, 60 qps). Arquivos em `referencias-baixadas/longos/` (fora do git):
- `tUJGboqhx7w` — "What If EVERYONE Could Only Say YES to You? 😱" — 537 s, 12 capítulos
- `mRDX1aB_6HA` — "What If Your MOM OWNED Roblox? 😱" — 505 s, 21 capítulos

Como baixar de novo: `yt-dlp` (winget) com `--ffmpeg-location` do FFmpeg do winget, `-f "bv*[height<=720]+ba"`,
`--write-info-json`. Legendas: pedir só `en-orig` depois (o YouTube devolveu 429 quando pedi várias de uma vez).

## Progresso
- [x] yt-dlp instalado, vídeos e info.json baixados
- [x] legendas en-orig → transcricoes/ (texto por frase + palavras.json)
- [x] folhas de quadros (referencias-baixadas/longos/folhas/, fora do git) e cortes (cortes/)
- [x] análise 1 (números, visual, legendas, fórmula do roteiro, sincronia) → analise-1.md
- [x] análise 2: movimento quadro a quadro, design em camadas, tempos de animação, som (LUFS, trilha, vozes), miniatura → analise-2.md
- [x] folhas por capítulo (referencias-baixadas/longos/folhas/partes/, com índice) e miniaturas
- [x] skill .claude/skills/estilo-roblox-longo/SKILL.md (fórmula, sincronia, design, animação, som, diferenças p/ Shorts, produção)
- [x] Python 3.12 instalado (winget)
- [x] kit 16:9 em estilos/roblox-longo/kit/ (longo.py + cenarios16.py) e piloto videos/roblox-longo/piloto-rebobinar (50 s, 32 planos, −14 LUFS). Rodar com ferramentas/.venv-voz (Kokoro, faster-whisper), PYTHONUTF8=1, FFmpeg do winget no PATH, npx hyperframes render.
- [x] canal 2 (ThatRobloxNerd): canal2-analise.md — mais rápido (~45 cortes/min, ~180 ppm), HUD fixo com contador, escada numerada, sem 3D real
- [ ] próximo: aprovação do usuário; narração ainda ~180 ppm (alvo 145); episódio completo 8–10 min capítulo por capítulo
- Episódio 1: videos/roblox-longo/rebobinar-ep01 (8:33, renders/ e publicacao.md).
