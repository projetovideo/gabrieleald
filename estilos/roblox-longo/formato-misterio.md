# Formato MISTÉRIO COM LAÇO (longo, 16:9)

Aprovado pelo usuário em 2026-12-12 ("gostei bastante do vídeo", "ficou muito boa essa thumb nova"). Resultado no YouTube **ainda não medido**.
Modelo: `videos/roblox-longo/elevador` ("This Roblox ELEVATOR Has 1 Rule: NEVER Press the RED BUTTON!", 9:19).
É irmão do formato escada (skill `estilo-roblox-longo`, seção 0): mesmo visual, HUD, ritmo, vozes e final REWIND. Muda a história.
**Reusar a estrutura, nunca a mesma história com outra roupa.**

## Ideia em uma frase
Uma regra absoluta é quebrada no começo; coisas sem explicação ajudam ou assustam a turma em cada andar; no fim, o herói volta no tempo e descobre que
quem fazia tudo aquilo era ele mesmo.

## Estrutura (tempos do elevador)
| Bloco | Tempo | O que faz |
|---|---|---|
| Regra + quebra | 0:00–0:25 | regra do título no 1º segundo; botão apertado aos 4 s; "Not me!"; 5 jogadores, mas a placa diz 6; 1º cabo arrebenta aos 22 s |
| 3 andares com pista | 0:25–3:47 | lugar, cor e perigo novos em cada um (gato gigante, esconde-esconde, não ria), ~65 s cada; sempre sobra 1 ajuda sem dono (lã, bilhete, porta que abre) |
| Reunião | 3:47–4:28 | recapitula as pistas, votação errada, olhos na portinhola; pergunta direta ao público |
| 2 andares estranhos | 4:28–5:44 | mais curtos; pistas que apontam para o herói (pegada igual à dele); aviso enigmático no escuro |
| Queda | 5:44–6:18 | falsa vitória, o excesso de peso (6 > 5) derruba tudo; único uso do poder |
| Revelação | 6:18–7:12 | ele acorda em cima do elevador: é o nº 6; o resto da placa ("TOO LATE") aparece |
| Refazer as pistas | 7:12–7:54 | cada pista em 5–15 s, vista do outro lado, com uma piada nova |
| Solução + volta calma | 7:54–8:42 | a regra proibida era a saída; cada ponta solta paga |
| Epílogo | 8:42–9:19 | nova pergunta ("Passengers: one"), palavra proibida, REWIND |

## Regras que fizeram funcionar (na produção; audiência ainda a confirmar)
- Promessa do título na tela no 1º segundo; 1º andar em até 25 s.
- Contador que **diminui** (5 cabos) + um número errado sempre visível (PASSENGERS 6) no HUD.
- Pista principal à vista desde o início (a lâmpada que tapa a placa).
- Cada andar com cor e fundo próprios; 6 clipes 3D de 7–9 s nos momentos grandes.
- ~38 cortes/min (~42 trocas com zooms); plano 2D mais longo 3,9 s; −14 LUFS.

## Miniatura (v2 aprovada): `elevador/miniatura/montar.py`
- Uma **cena da história**, não um objeto sozinho (a v1, só o botão, foi reprovada: "apenas um botão na tela com a mesma posição da thumb anterior").
- Perigo à esquerda (elevador torto, cabos soltos, 4 amigos gritando) + mistério (silhueta preta, olhos amarelos) + herói à direita em close, fazendo a ação proibida.
- Texto curto que completa o título em vez de repetir: "FLOOR 100". Herói troca de lado e de pose em relação à miniatura anterior.
- Halo do herói fraco quando a mão passa sobre outro objeto, senão apaga a cor dele. Conferir em 246×138.

## Conferência antes de entregar (o que deu defeito)
- Voz: transcrever **cada fala isolada** e o áudio final; o Chatterbox repetiu 2 falas ("He closed his eyes", "Three"). Dá para silenciar na faixa e remixar sem renderizar.
- Ver 1 quadro de cada plano. Defeito pequeno: `render --start X --end Y` (os dois) a partir de um quadro-chave e emendar com concat.
- Remix: converter as 3 faixas para estéreo antes do loudnorm, senão sai mono.
- Render completo: ~2h30.
