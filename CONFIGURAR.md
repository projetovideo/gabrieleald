# Configurar o projeto em outro computador

Este guia é para o Claude Code (ou uma pessoa) deixar um computador novo pronto para fazer o mesmo que o computador original: produzir os vídeos do canal RewindKid e rodar o site Estúdio Guiado de Vídeo.

O computador original usa Windows 11, PowerShell e uma placa NVIDIA RTX 3060 de 12 GB. Os comandos abaixo são de PowerShell. Siga na ordem e confira cada passo antes de ir para o próximo.

## 1. Programas

| Programa | Versão no computador original | Como instalar | Para quê |
|---|---|---|---|
| Git | qualquer recente | `winget install Git.Git` | baixar o projeto |
| Node.js | 26 (o mínimo é 18) | `winget install OpenJS.NodeJS` | site, HyperFrames, cenas 3D |
| Python | 3.12 | `winget install Python.Python.3.12` | vozes, sons, montagem |
| ffmpeg | 9.1 | `winget install Gyan.FFmpeg` | juntar áudio e vídeo |
| Google Chrome | atual | `winget install Google.Chrome` | renderizar HyperFrames e as cenas 3D (`render.mjs`); o Edge também serve, ou defina `CHROME_PATH` |
| eSpeak NG | atual | `winget install eSpeak-NG.eSpeak-NG` | pronúncia do Kokoro |
| Claude Code | atual | https://claude.com/claude-code | quem produz os vídeos |

Opcionais: `winget install yt-dlp.yt-dlp` e `winget install mikf.gallery-dl`, usados para baixar vídeos de referência para estudo (eles ficam fora do git, em `referencias-baixadas/`).

**Placa de vídeo:** as vozes do Chatterbox (episódios longos) usam CUDA, com pico de cerca de 4 GB de memória da placa. Sem placa NVIDIA, use só o Kokoro ou troque `cu124` por `cpu` em `ferramentas/voz/requirements-chatter.txt` (fica bem mais lento).

Depois de instalar, feche e abra o terminal e confira:

```powershell
git --version; node -v; py -3.12 --version; ffmpeg -version | Select-Object -First 1; espeak-ng --version
```

## 2. Baixar o projeto

Coloque o projeto na Área de Trabalho, com o mesmo nome de pasta:

```powershell
cd $HOME\Desktop
git clone https://github.com/projetovideo/gabrieleald.git
cd gabrieleald
```

## 3. Claude Code e plugins

Abra o Claude Code dentro da pasta `gabrieleald` e confie na pasta. O arquivo `.claude/settings.json` já declara os plugins, e o Claude Code oferece instalá-los: **hyperframes**, **lemo-opuscar**, **ponytail** e **claude-code-setup**. Aceite todos.

Se ele não oferecer, instale um por um dentro do Claude Code:

```
/plugin marketplace add heygen-com/hyperframes
/plugin install hyperframes@hyperframes
/plugin marketplace add lemomo-ai/lemo-opuscar
/plugin install lemo-opuscar@lemolab
/plugin marketplace add DietrichGebert/ponytail
/plugin install ponytail@ponytail
```

As skills próprias do projeto (estilos do RewindKid, motion 3D, documentário de colagem e outras) já vêm em `.claude/skills/` e funcionam sem instalar nada.

## 4. Dependências do Node

Instale em todas as pastas que têm `package.json` (raiz, cenas 3D de cada vídeo, atlas de motion 3D e a ferramenta de animação):

```powershell
Get-ChildItem -Recurse -Filter package.json -File | Where-Object { $_.FullName -notmatch 'node_modules' } | ForEach-Object { Push-Location $_.DirectoryName; npm install; Pop-Location }
```

O HyperFrames roda com `npx hyperframes` (o computador original usa a versão 0.10.46). Confira com `npx hyperframes --version`.

## 5. Ambientes Python das vozes

São dois ambientes separados, com as versões exatas do computador original:

```powershell
py -3.12 -m venv ferramentas\.venv-voz
ferramentas\.venv-voz\Scripts\python.exe -m pip install -r ferramentas\voz\requirements-voz.txt
```

```powershell
py -3.12 -m venv ferramentas\.venv-chatter
ferramentas\.venv-chatter\Scripts\python.exe -m pip install -r ferramentas\voz\requirements-chatter.txt
```

- `.venv-voz`: Kokoro (vozes do elenco), faster-whisper (tempo de cada palavra) e as ferramentas de áudio. Os scripts dos vídeos chamam `ferramentas/.venv-voz/Scripts/python.exe`.
- `.venv-chatter`: Chatterbox, a voz mais expressiva dos episódios longos.

O `ferramentas/voz/instalar.sh` é a versão para Linux, da sessão na nuvem. No Windows, use os comandos acima.

Teste rápido (a primeira vez baixa os modelos, o que demora alguns minutos):

```powershell
ferramentas\.venv-voz\Scripts\python.exe -c "from kokoro import KPipeline; KPipeline(lang_code='a'); print('kokoro ok')"
```

```powershell
ferramentas\.venv-chatter\Scripts\python.exe -c "import torch; print('cuda', torch.cuda.is_available())"
```

## 6. Site Estúdio Guiado de Vídeo

Siga as seções "Configuração" e "Rodar no computador" do [README.md](README.md). Em resumo:

1. Crie `.env.local` na raiz, uma chave por linha. **Este arquivo nunca vai para o git.** As chaves usadas são `YOUTUBE_API_KEY`, `ANTHROPIC_API_KEY` (ou `ROTEIRO_VIA=claude-code` para usar a assinatura do Claude Code), `ROTEIRO_TESTE=1` para testar sem gastar e, só para a skill gbro-collage-broll, `GEMINI_API_KEY`. Peça as chaves ao dono do projeto ou crie as suas.
2. Rode `node ferramentas/servidor-local.js` e abra http://localhost:3000. No Claude Code, a configuração `estudio` de `.claude/launch.json` faz o mesmo.
3. O site publicado fica na Vercel, com as chaves em Settings, Environment Variables. O banco é o Supabase do `supabase/setup.sql`.

## 7. Memória do Claude (as decisões do canal)

O Claude Code do computador original guarda, fora do projeto, as decisões e os números do canal: desempenho de cada vídeo, miniatura aprovada, formato padrão dos longos, horários de postagem, regras do projeto. Sem essa memória, o Claude sabe *como* fazer os vídeos (pelas skills), mas não *o que já funcionou*.

Ela **não está no git**, porque este repositório é público. Para levar:

1. No computador original, copie a pasta `%USERPROFILE%\.claude\projects\C--Users-Pichau-Desktop-gabrieleald\memory` (por pendrive, nuvem particular ou outro meio privado).
2. No computador novo, abra o Claude Code na pasta do projeto uma vez e feche. Isso cria `%USERPROFILE%\.claude\projects\<nome>`, em que `<nome>` é o caminho da pasta com `:\` e `\` trocados por `-` (exemplo: `C:\Users\Ana\Desktop\gabrieleald` vira `C--Users-Ana-Desktop-gabrieleald`).
3. Cole a pasta `memory` dentro dela.

## 8. O que não veio no git e como recriar

| O quê | Onde ficava | Como recriar |
|---|---|---|
| Narrações dos vídeos | `videos/*/*/roteiro/vozes/`, `assets/voice/` | `roteiro/gerar_voz.py` ou `estilos/roblox-longo/kit/voz_chatter.py` (com `.venv-chatter`), depois `voz.py montar` e `voz.py tempos` (com `.venv-voz`); o passo a passo está na skill `estilo-roblox-longo` |
| Referência de timbre do elenco | `roteiro/ref/<papel>.wav` | veio no git só a do vídeo mais recente, em `videos/roblox-longo/lava-botao/roteiro/ref/`; copie essa pasta para os vídeos novos |
| Música e efeitos | `assets/audio/` | `roteiro/sons_ep.py` (são sintetizados em código) |
| Clipes 3D | `assets/3d/` | `node render.mjs video --p=cena=NOME` na pasta `jogo3d` do vídeo |
| Vídeos prontos | `renders/` | render do HyperFrames, depois de recriar vozes, sons e clipes |
| Vídeos de referência de terceiros | `referencias-baixadas/` | baixe de novo com yt-dlp se for estudar; **nunca** ponha no git |
| Quadros de estudo de vídeos de terceiros | `estilos/*/estudo/folhas/` | os scripts em `estilos/*/estudo/scripts/` refazem a partir das referências |

Vídeos novos não dependem de nada disso: o roteiro gera voz, som e 3D do zero.

## 9. Conferência final

O computador está pronto quando tudo isto funciona:

- [ ] `npx hyperframes --version` responde.
- [ ] O teste do Kokoro imprime `kokoro ok` e o do Chatterbox imprime `cuda True` (ou você decidiu usar só CPU).
- [ ] `node render.mjs at 1 --q=rascunho --w=640` dentro de `videos/roblox-longo/lava-botao/jogo3d` gera uma imagem.
- [ ] http://localhost:3000 abre o Estúdio Guiado e o botão de roteiro responde (com `ROTEIRO_TESTE=1`).
- [ ] No Claude Code, a lista de skills mostra `estilo-roblox-longo`, `estilo-roblox-e-se` e os plugins do HyperFrames.
- [ ] A memória foi copiada (passo 7), se você quer continuar de onde o computador original parou.

## Regras que valem em qualquer computador

- Chaves secretas só em `.env.local` ou na Vercel, nunca em arquivos do projeto.
- Vídeos, áudios e imagens de terceiros nunca entram no git. O `.gitignore` já bloqueia vídeo e áudio; confira imagens antes de cada commit.
- Respostas e textos do projeto em português.
