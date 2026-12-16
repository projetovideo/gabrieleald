# Voz e som

## Voz

O que foi medido na referência (detalhes na seção 3 de `estilos/roblox-e-se/estudo/analise/analise-completa.md`):

- **Uma voz só:** masculina, jovem e muito animada. Faz narrador e personagens; 96 de 99 frases caem no mesmo grupo de timbre.
- **Faixa de tom:** p10 de ~130 Hz e p90 de ~430 Hz.
  - narração: 110 a 230 Hz;
  - criança gritando: 360 a 470 Hz;
  - mãe: ~360 Hz.
- **Ritmo:**
  - dentro da frase: 170 a 250 palavras por minuto;
  - pausa entre frases: 0,35 a 0,45 s (0,8 s antes da piada);
  - total: 110 a 157 palavras por minuto.

### Nossa voz: Chatterbox, voz padrão

- **Timbre:** é a mais parecida com a referência, com similaridade 0,856 contra 0,69 a 0,83 das vozes do Kokoro.
- **Ferramenta:** `ferramentas/voz/narrar.py`, que precisa do `/opt/vozenv`. Se faltar, rode `bash ferramentas/voz/instalar.sh`.
- **Uma frase por arquivo:** frases curtas saem com entonação mais estável. Gere com `torch.manual_seed` fixo para poder repetir o resultado.
- **Parâmetros por papel:** a tabela fica na `SKILL.md` (exaggeration, cfg_weight e ajuste do `rubberband`).
- **Conferência:** transcreva cada arquivo com o faster-whisper `small`. Se o texto não bater, gere de novo com outra semente. O Chatterbox às vezes engole uma palavra ou repete o fim.
- **Medida do tom:** use `estilos/roblox-e-se/estudo/scripts/f0.py` na narração montada. O alvo é p90 ≥ 350 Hz e mediana entre 200 e 260 Hz.

O teste da receita está em `videos/amostras-voz/13_atuacao_roblox_teste.mp3`. Nele a mediana ficou em 230 Hz e o p90 em 307 Hz, ainda abaixo da referência. Para chegar perto, suba as falas de criança para `pitch=1.5` (+7 semitons) e use exaggeration 1,0 nos gritos.

### Montagem da narração

1. Gere os arquivos `l01.wav`, `l02.wav` e seguintes e aplique o ajuste de cada papel.
2. Corte o silêncio das pontas: `silenceremove=start_periods=1:start_threshold=-45dB`, e o mesmo no fim com `areverse`.
3. Junte as frases com as pausas do roteiro.
4. Normalize com `loudnorm=I=-14.5:TP=-1.5`.
5. Transcreva com tempos por palavra. É daí que saem o tempo de cada legenda e de cada corte.

## Música

- **Trechos curtos de desenho animado, um por parte:** gancho, cada Day, CTA, Day 5 tenso e final.
  - O tempo fica entre 103 e 117 BPM.
  - Os timbres são baixo pizzicato, marimba, sinos e um synth simples.
  - Um trecho tenso (graves e cordas em tremolo) serve para o Day 5.
- **Troca no corte do "DAY N":** a música troca junto com o título. Use uma virada curta de bateria ou um "ding" de transição.
- **Pausa de comédia:** a música **para de repente** na piada ("The whole server leaves.") e volta 1 a 2 s depois. Use grilos ou silêncio.
- **Nível:** a música fica ~12 dB abaixo da voz. Se usar ducking, a música desce mais 3 dB enquanto a voz soa.
- **Origem:** gere os trechos em código (o `sons.py` do kit) ou use o catálogo do HeyGen (`/media-use`, com login). Nunca use música de terceiros sem licença.

## Efeitos

Coloque um efeito em quase todo corte. A referência tem de 2 a 3,4 ataques por segundo.

| Efeito | Quando |
|---|---|
| whoosh | corte com movimento, chicote, voo |
| pop / plim | legenda forte, objeto que aparece, balão |
| ding / sino | "DAY N", conquista, "SUBSCRIBED" |
| clique | botão, digitação (um por letra, bem baixo) |
| caixa registradora / moedas | robux, dinheiro, contador subindo |
| bonk / batida | onomatopeia de impacto |
| boom / explosão | "EXPLODES!" e reviravoltas |
| alarme | HACKER DETECTED, perigo |
| grilos | silêncio de comédia |
| multidão (yay / risada) | servidor reagindo |
| fita rebobinando | REWIND final (0,7 s, tom subindo) |

## Mixagem final

- **Volume:** −14 LUFS integrado e pico de −1 dBTP.
- **Níveis:** voz a −14,5 LUFS; música 12 dB abaixo; efeitos 4 a 8 dB abaixo da voz, sem nunca cobrir uma palavra.
- **Volta ao começo:** os últimos 0,7 s (REWIND) emendam no primeiro som do vídeo. Faça um fade curto de 30 ms para não estalar no loop.
