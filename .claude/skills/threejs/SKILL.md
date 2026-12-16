---
name: threejs
description: three.js dentro do site do Estúdio Guiado, na etapa 4 (vídeo gravado no navegador de quem usa o site, com MediaRecorder). Use ao criar ou mudar o visual 3D dessa etapa (bonecos low poly, cômodos em corte, partículas, setas, legendas, câmera) e para consultar a API do three.js. Para recriar um motion 3D a partir de uma referência, ou renderizar um vídeo fora do site, use a skill motion-3d-por-referencia.
---

# three.js no Estúdio Guiado

O three.js é uma biblioteca JavaScript (licença MIT) que desenha cenas 3D em WebGL num `<canvas>`. Neste projeto ela substitui o desenho 2D da etapa 4. A gravação continua igual: `canvas.captureStream()` + `MediaRecorder` em `recursos.js` (função `gravar`).

Versão fixada: **three@0.187.0 (tag r187)**. Ao trocar de versão, troque em todos os lugares e atualize `referencias/llms*.txt` a partir da tag nova (`docs/llms.txt` e `docs/llms-full.txt` do repositório).

## Onde está cada coisa

- `referencias/llms.txt`: guia oficial do three.js para IAs (curto). Leia primeiro.
- `referencias/llms-full.txt`: versão longa oficial (~380 KB): exemplos completos de cena e o guia do TSL (shaders do WebGPU). **Não leia inteira**: use `grep -n` pelo assunto e leia só o trecho.
- **Referência de cada classe** (parâmetros, métodos): não está nesses arquivos. Ela está nos comentários JSDoc do código-fonte do pacote npm. Depois de `npm i three@0.187.0` numa pasta de rascunho, procure com `grep -rln "^class NomeDaClasse" node_modules/three/src node_modules/three/examples/jsm` e leia o arquivo. A versão online fica em `https://threejs.org/docs/pages/NomeDaClasse.html.md`, se a rede permitir.
- `referencias/exemplo-cena-em-corte.js`: cena pronta e conferida no estilo dos vídeos de referência (cômodo em corte, boneco low poly, gotas subindo do solo, setas, legenda "Volta"). Parta dela.
- `referencias/conferir-quadros.cjs`: tira prints de quadros sem GPU, para conferir o visual.
- `referencias/LICENSE-three.js.txt`: licença MIT do three.js.

## Como carregar no projeto

O site é HTML puro, sem build. Use import map com o CDN jsDelivr (o mesmo CDN que já carrega o Supabase):

```html
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.187.0/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.187.0/examples/jsm/"
} }
</script>
```

`recursos.js` é script clássico (não módulo). Para usar three nele, carregue um `<script type="module">` que importe o three e exponha o que for preciso em `window`, ou passe a parte 3D para um arquivo módulo próprio (ex.: `video3d.js`) que se registre em `window`.

Use `WebGLRenderer` (mais compatível). WebGPU/TSL só se houver motivo claro.

## Regras para vídeo (gravação no navegador)

1. **Quadro em função do tempo.** Escreva `quadro(t)` em que tudo (poses, partículas, câmera) depende só de `t` em segundos. Nada de `Math.random()` ou acumular estado entre quadros: use sementes fixas (ver `semente(i, k)` no exemplo). Assim o mesmo `t` dá sempre o mesmo quadro, e dá para conferir por print.
2. **Renderer:** `new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true })`, `setPixelRatio(1)` e `setSize(W, H, false)` com as dimensões do formato (720×1280, 1280×720, 900×900, 864×1080). O `captureStream` lê esse canvas.
3. **Enquadramento para todos os formatos:** calcule a distância da câmera pelo `aspect` para caber a largura da cena (ver bloco "caber" no exemplo). Sem isso, o 9:16 fica cortado.
4. **Sombras:** `PCFSoftShadowMap` foi removido no r187; use `THREE.PCFShadowMap`.
5. **Texto e legendas:** desenhe num canvas 2D e use como `CanvasTexture` num `Sprite` (`depthTest: false`, `renderOrder` alto), com `colorSpace = THREE.SRGBColorSpace`. Contorno preto e preenchimento branco, como nos vídeos de referência.
6. **Muitas partículas:** `InstancedMesh`, não um `Mesh` por gota.
7. **Liberar memória** ao trocar de cena ou formato: `geometry.dispose()`, `material.dispose()`, `texture.dispose()`, `renderer.dispose()`.

## Estilo low poly (o visual pedido)

- Material: `MeshStandardMaterial({ flatShading: true, roughness: 0.9 })`, cores chapadas e saturadas.
- Geometrias de poucos lados: `BoxGeometry` (estilo quadrado), `IcosahedronGeometry(r, 0)` e `CylinderGeometry(..., 6 ou 7 lados)` (estilo arredondado).
- Luz: `HemisphereLight` (ambiente) + uma `DirectionalLight` com sombra.
- Boneco: um `Group` com tronco, quadril e cabeça; cada braço e perna é um `Group` pivô no ombro ou quadril, e a peça fica deslocada `-comprimento/2`, para girar pela junta. As poses são rotações em função de `t`.
- Cenários em corte: caixas para solo, laje, paredes do fundo e lateral e teto. A parede da frente fica aberta.
- Câmera: aproximação lenta e leve giro (dá a sensação de vídeo profissional).
- Modelos prontos (GLB) só com licença comercial livre (ex.: CC0 do Quaternius ou Kenney), carregados com `GLTFLoader` de `three/addons/loaders/GLTFLoader.js` e animados com `AnimationMixer` (`mixer.setTime(t)` mantém a regra 1).

## Conferir o visual

O Chromium deste ambiente não tem GPU; o script usa SwiftShader.

1. Numa pasta de rascunho: `npm init -y && npm i three@0.187.0`.
2. Crie `index.html` com import map apontando para `./node_modules/three/build/three.module.js`. Monte a cena e defina `window.cena = { quadro }` e `window.pronto = true`.
3. Rode `node <caminho>/referencias/conferir-quadros.cjs <pasta> 720 1280 0.5,4` e abra os PNGs.

Se o CDN jsDelivr estiver bloqueado na rede do ambiente, isso afeta só o teste aqui, não os usuários: teste com o pacote do npm.
