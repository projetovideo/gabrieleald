# Estilos de vídeo

Cada estilo tem três partes: o estudo da referência, uma skill com as regras e uma pasta com os vídeos feitos nele. Para escolher, diga o nome do estilo no pedido, por exemplo: "faz um vídeo no estilo Roblox sobre…" ou "faz um documentário de colagem sobre…".

| Estilo | Para quê | Skill | Estudo | Vídeos |
|---|---|---|---|---|
| **Documentário de colagem** | História de um objeto ou fatos curiosos. Vertical, 2–3 min, colagem de recortes e narração calma. | `.claude/skills/estilo-documentario-colagem/` | `estilos/documentario-colagem/estudo/` | `videos/documentario-colagem/` |
| **What If… Roblox (E se…)** | "E se…" com personagens em blocos. Vertical, ~55 s, 5 dias, reviravolta, legenda colorida e REWIND em loop. | `.claude/skills/estilo-roblox-e-se/` | `estilos/roblox-e-se/estudo/` | `videos/roblox-e-se/` |

## O que é comum aos dois

- **Voz:** `ferramentas/voz/`. O Chatterbox é a voz principal, em inglês, e também tem português e espanhol. As amostras ficam em `videos/amostras-voz/`.
- **Vídeo:** HyperFrames, ou seja, HTML + GSAP renderizado quadro a quadro.
- **Direitos:** só material licenciado, de domínio público ou feito em código. Nenhum vídeo de referência entra no repositório: eles ficam em `referencias-baixadas/`, que o git ignora.
