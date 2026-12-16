# Estúdio Guiado de Vídeo

Plataforma web que conduz a criação de vídeos em 8 etapas: Oportunidades, Design, Roteiro, Título e miniatura, Áudio, Vídeo, Publicar e Resultados.

**Computador novo?** Siga o [CONFIGURAR.md](CONFIGURAR.md) para instalar tudo e deixar o projeto funcionando como no computador original.

## Como está hoje

| Etapa | Estado |
|---|---|
| Login, projetos na nuvem e créditos | Pronto (Supabase) |
| 1. Oportunidades | Por padrão mostra os melhores temas **de todos os nichos**, ordenados pela pontuação (muita procura e pouca oferta). Um filtro troca para os 10 melhores temas de um nicho. Google Trends junto. Depende da chave `YOUTUBE_API_KEY`; sem ela, mostra dados de demonstração |
| 2. Design | Catálogo dos designs das skills: o "E se…" de personagens em blocos, o documentário de colagem, 3 estilos de Shorts feitos por IA (POV de época, Entrevista impossível, Vlog de criatura) e os 18 motions 3D do atlas. O design define formato, duração, estrutura do roteiro, cores do vídeo e estilo da miniatura |
| 3. Roteiro | O Claude escreve o roteiro no design escolhido, com as regras de retenção dos nossos vídeos, mais 5 títulos e o texto da miniatura. O roteiro aparece na caixa e pode ser editado. Desconta 1 crédito só quando dá certo. Depende da chave `ANTHROPIC_API_KEY` (paga, por uso) |
| 4. Título e miniatura | Títulos do Claude (ou modelos, sem ele) e miniatura desenhada no estilo do design, com a palavra de destaque colorida. Download em PNG |
| 5. Áudio | Narração antes do vídeo: vozes prontas em pt-BR (Piper: Faber, Cadu e Jeff, licença CC0, geradas no navegador) ou a voz da pessoa (arquivo enviado ou gravado no microfone). Fica guardada no navegador (IndexedDB) |
| 6. Vídeo | No design Documentário de colagem, o Claude planeja uma cena por frase e desenha os recortes em SVG (`api/video.js`); o navegador anima (palco escuro, adesivos, cartões, etiquetas, números, legenda amarela) e grava 9:16 com a narração (MP4 no Chrome, senão WebM). Nos outros designs, o motor de cenas (`cenas.js`): o Claude escolhe por frase o fundo (b-roll de arquivo, personagem 2D em cartoon ou cena 3D em three.js com câmera selfie, close, plano ou órbita), o personagem e as sobreposições (microfone, ficha de lugar e ano, nome, título, legenda de 1 a 2 palavras). Navegadores sem WebCodecs caem nas cenas de texto |
| 7. Publicar | Pacote pronto para copiar (título, descrição, hashtags). Publicação automática no YouTube: depende de aprovação do Google |
| 8. Resultados | Métricas digitadas à mão, com uma leitura simples |

## Estrutura

- `index.html`: telas, login, projetos e créditos.
- `recursos.js`: Radar, miniatura, publicação e resultados (rodam no navegador).
- `estudio-av.js`: etapas Áudio e Vídeo (vozes Piper, voz própria, animação da colagem e gravação com a narração).
- `cenas.js`: motor de cenas dos outros designs (b-roll em tela cheia, boneco 2D que fala, 3D low poly, microfone, fichas, HUD de selfie). As capas desses designs saem dele: `ferramentas/capas-cenas.html?d=<id>`.
- Amostras em vídeo dos designs (botão "Ver amostra" na etapa Design): as frases e cenas ficam em `ferramentas/amostras-designs.json`. A narração sai do Kokoro (voz `pm_alex`, em `ferramentas/.venv-voz`) para `ferramentas/amostras-tmp/<id>.wav` e `.json`. Depois abra `http://localhost:3000/ferramentas/amostra-design.html?d=<id>` no Chrome ou no Edge: o servidor local grava `designs/amostras/<id>.mp4` (comprima com o ffmpeg para 540×960). Os créditos das fotos ficam em `designs/amostras/creditos.json`.
- Shorts educativos no motor de cenas (cada um com skill em `.claude/skills/estilo-<id>` e amostra): `evolucao-linha-tempo`, `explica-60s`, `mito-ou-verdade` e `e-se-ciencia`, além de `pov-epoca`, `entrevista-impossivel` e `vlog-criatura`. Capas: `ferramentas/capas-cenas.html?d=<id>&gravar=1`.
- Tipo de vídeo (etapa Roteiro): Short vertical 9:16, vídeo longo horizontal 16:9 de 8 a 10 min, ou o padrão do design. Isso define o formato do título, da miniatura e do vídeo. No vídeo longo, o plano de cenas é pedido em trechos de 40 frases.
- `api/video.js`: o Claude planeja as cenas (colagem: versão 2; motor de cenas: versão 3, guiado pelo campo `direcao` do design) e desenha os recortes. Não desconta crédito; na Vercel exige login. `api/_claude.js` tem o que roteiro e vídeo compartilham (o `_` impede a Vercel de publicar como rota).
- `api/roteiro.js`: confere o login, verifica o saldo, chama o Claude (SDK oficial `@anthropic-ai/sdk`; o modelo fica na constante `MODEL`) e só então desconta o crédito. As regras de roteiro que valem para todo design estão no começo do arquivo.
- `designs.json` e `designs/`: o catálogo da etapa Design e as capas. São gerados por `python3 ferramentas/gerar-designs.py` a partir do atlas da skill motion-3d-por-referencia e de quadros dos nossos vídeos. Rode de novo quando entrar um design novo.
- `package.json` e `vercel.json`: a dependência do SDK e o tempo máximo da função do roteiro (120 s).
- `api/radar.js`: lê o Google Trends e o YouTube. A lista de nichos e a visão geral ficam em cache por 12 horas (a visão geral mede 15 temas, cerca de 1.500 unidades) e o detalhe de cada nicho por 24 horas (cada detalhe custa cerca de 1.000 das 10.000 unidades gratuitas por dia).
- `supabase/setup.sql`: tabelas, regras de segurança (RLS) e funções. Executar uma vez no Supabase.

## Configuração

1. **Supabase:** em SQL Editor, rode `supabase/setup.sql`. Em Authentication, URL Configuration, coloque o endereço do site em Site URL.
2. **Vercel, Settings, Environment Variables** (depois de cada mudança, faça Redeploy):
   - `ANTHROPIC_API_KEY`: chave do Claude Console (https://console.anthropic.com). Paga por uso.
   - `YOUTUBE_API_KEY`: chave gratuita da YouTube Data API v3 (Google Cloud Console, APIs e serviços, Biblioteca, YouTube Data API v3, Credenciais, Criar chave de API). Restrinja a chave à YouTube Data API v3. A cota gratuita é de 10.000 unidades por dia.

Nunca coloque chaves secretas dentro dos arquivos do projeto. A URL e a chave publishable do Supabase são públicas por desenho: a segurança vem do login e das regras RLS.

## Rodar no computador (para testar)

Precisa do Node.js 18 ou mais novo. Na pasta do projeto:

1. `npm install` (uma vez).
2. Crie o arquivo `.env.local` na raiz, com uma chave por linha. Ele não vai para o git:
   ```
   YOUTUBE_API_KEY=sua-chave-do-youtube
   ROTEIRO_TESTE=1
   ```
   `ROTEIRO_TESTE=1` faz o botão do roteiro devolver um exemplo, sem chamar o Claude e sem gastar crédito. Para o roteiro de verdade, troque essa linha por uma destas:
   - `ROTEIRO_VIA=claude-code`: usa o Claude Code instalado e logado no computador (a sua assinatura do Claude), sem chave da API. Leva cerca de 1 minuto por roteiro. Só funciona localmente.
   - `ANTHROPIC_API_KEY=sua-chave`: usa a API, como no site (cada roteiro custa).
3. `node ferramentas/servidor-local.js` e abra http://localhost:3000.

O login e os projetos usam o mesmo Supabase do site.

## Dar créditos a um usuário

No Supabase, em SQL Editor:

```sql
update public.profiles set creditos = 100 where email = 'pessoa@exemplo.com';
```

## Como a pontuação de oportunidade é calculada

`pontuação = 0,6 × procura + 0,4 × (100 − oferta)`, de 0 a 100.

- **Procura:** média de visualizações por dia dos vídeos mais vistos que citam o tema. Escala logarítmica: 1.000 views por dia valem cerca de 60 pontos, 100 mil valem 100.
- **Oferta:** quantidade de vídeos novos sobre o tema nos últimos 30 dias, também em escala logarítmica. O YouTube limita esse total, então é uma estimativa.
- Faixas: 70 ou mais é muito alta, de 50 a 69 é boa, abaixo de 50 é disputada.

## Ferramentas de vídeo para o Claude Code

Usadas numa conversa com o Claude Code para produzir vídeos fora do site. Não fazem parte do site.

| Ferramenta | Onde está | Licença e custo |
|---|---|---|
| threejs | `.claude/skills/threejs` | MIT, grátis. Cenas 3D da etapa 4 do site |
| motion-3d-por-referencia e /referencia | `.claude/skills/` | Sem licença declarada no repositório original: uso próprio |
| HyperFrames (HeyGen) | plugin, declarado em `.claude/settings.json` | Apache-2.0, grátis. Envia uma nota de uso à HeyGen, a menos que você recuse |
| Lemo-Opuscar | plugin, declarado em `.claude/settings.json` | Código MIT; guias CC BY-NC 4.0. Os filmes feitos são seus, inclusive para uso comercial; pôr os guias dentro de um produto pago exige licença comercial |
| onetake | `.claude/skills/onetake` | PolyForm Noncommercial: **não pode ser usada em vídeos comerciais** (canal monetizado, clientes) sem a licença paga onetake Pro |
| gbro-collage-broll | `.claude/skills/gbro-collage-broll` | MIT. Precisa de chave paga do Gemini (`GEMINI_API_KEY`) e de um gerador de imagens (foi feita para o Codex) |
| Claude Animation Base | `ferramentas/ClaudeAnimationBase` | MIT. Rode `npm install` na pasta; sem placa de vídeo, use `--soft-gl` |
