# Kit de produção do estilo "What If… Roblox"

Tudo aqui é desenhado ou sintetizado em código: não há imagem, música ou efeito de terceiros. As fontes são OFL e ficam em `fontes/`.

| Arquivo | O que faz |
|---|---|
| `personagens.py` | Elenco em SVG com 14 expressões, chapéus (`coroa`, `faixa`, `bone`, `aureola`) e objetos nas mãos (`tablet`, `celular`). O elenco: `voce`, `mae`, `pai`, `professora`, `vovo`, `noob`, `amigo1`, `amigo2`, `amiga1`, `amiga2`. |
| `cenarios.py` | Fundos 1080×1920: `sala()`, `quarto(noite)`, `lobby(seed)`, `lava(seed)` (obby), `raios(c1, c2)`, `ceu_aberto()`, `tela_cheia(cor)`. |
| `kit.py` | Monta o projeto HyperFrames: as cenas, a legenda automática, o REWIND, o `index.html` e o `roteiro/eventos_som.json`. |
| `kit.css` | Estilo de toda a interface (DAY, onomatopeia, contador, barra, janelas, chat, inscrição, comentários). |
| `voz.py` | Narração com o Chatterbox atuando cada papel, montagem, normalização e tempo por palavra. |
| `sons.py` | Trechos de música por parte, 17 efeitos e o master final em −14 LUFS. |
| `medir.py` | Mede o vídeo renderizado contra os alvos: acontecimentos/10 s, cortes/10 s, queda do som entre as falas, LUFS e 1º quadro. |

## Passo a passo de um vídeo novo

Copie `videos/roblox-e-se/teste-kit/roteiro/` para `videos/roblox-e-se/<nome>/roteiro/` e, de dentro de `videos/roblox-e-se/<nome>/`, siga os passos.

1. **Falas:** edite `roteiro/falas.json`. Cada fala tem `id`, `papel` e `texto`, e pode ter também `pausa` e `seed`.
   - **Papéis:** `narrador`, `day`, `cta`, `crianca`, `mae`, `vovo`, `autoridade`, `sistema`.
2. **Voz:** rode `/opt/vozenv/bin/python ../../../estilos/roblox-e-se/kit/voz.py gerar roteiro/falas.json`. Se faltar o `/opt/vozenv`, rode antes `bash ferramentas/voz/instalar.sh`.
3. **Tempos:** rode `python3 ../../../estilos/roblox-e-se/kit/voz.py tempos roteiro/falas.json`.
   - Uma fala marcada com "CONFIRA" precisa de uma `seed` nova. Gere só ela de novo com `voz.py gerar roteiro/falas.json l07`.
4. **Montagem:** edite `roteiro/montar.py` (as cenas) e rode `python3 roteiro/montar.py`.
5. **Conferência:** rode `hyperframes check` e tire snapshots dos momentos-chave. Leia também o `roteiro/plano_medidas.json` que o `gravar()` imprime: close %, cabeça no 1º quadro e acontecimentos/10 s, com avisos.
6. **Render:** rode `hyperframes render --quality high -o renders/<nome>.mp4`.
7. **Master:** rode `python3 ../../../estilos/roblox-e-se/kit/sons.py master renders/<nome>.mp4`.
8. **Medição:** rode `python3 ../../../estilos/roblox-e-se/kit/medir.py renders/<nome>.mp4 roteiro/tempos.json`. Tudo precisa sair "OK"; os alvos estão na skill, em `referencias/crescimento.md`.

## API de `kit.py`, resumida

Os tempos são sempre em segundos do vídeo. Os helpers do `montar.py` de modelo ajudam a pegar o tempo de cada palavra: `ini(id)`, `pal(id, k)` e `fim(id)`.

```python
v = Video(titulo, fim, tempos)
c = v.cena(id, t0, t1, fundo, zoom=0.06, deslize=0)   # cada cena é um plano
```

### Personagens

- `c.boneco(quem, a, b, x, y, h, expr, chapeu, segura, espelhar, entrada="corte|pop|esquerda|direita|cai")`
- `c.rosto(quem, a, b, x, y, h, expr, segura="tablet|celular")`: close com cabeça, ombros e braços. Com `h=1300` a cabeça ocupa ~42% da altura, que é o tamanho do 1º quadro.
- Animações: `c.expressao(el, t, nome)`, `c.braco(el, t, "e|d", ang)`, `c.acenar(el, t, dur)`, `c.comemora(el, t)`, `c.pula(el, t)`.
- `c.multidao(a, b, n, y0, y1, seed, entrada_onda=t)`: figurantes.

### Movimento de câmera e de peças

- Câmera: `c.tremer(t)`, `c.pulo_zoom(t)`, `c.flash(t)`.
- Peças: `c.pop(el, t)`, `c.desliza(el, t, dx)`, `c.cai(el, t)`, `c.some(el, t)` e `c.mover(el, t, dur, x=…, y=…, rotation=…)`.

### Texto de tela

- `c.day(n, t)`: título DAY N.
- `c.onomatopeia(txt, t, x, y, cor, tam)`.
- `c.balao(txt, a, b, x, y)`.
- `c.nome(txt, a, b, x, y, coroa)`.
- `c.objeto(html, a, b, x, y, w)`: um emoji ou um SVG.

### Interface do jogo

- `c.contador(rotulo, de, para, a, b, t_conta, icone)`.
- `c.barra(rotulo, de, para, a, b, infinito)`.
- `c.chat(linhas, a, b, comando, t_cmd, sistema)`.
- `c.janela(tit, txt, a, b, tipo="sistema|alerta|vitoria|compra")`.
- `c.inscrever(a, b, t_clique, premio)`.
- `c.comentarios(palavra, a, b, t_digita, teclado=True)`: painel de comentários com teclado de celular. As teclas acendem ao digitar.

### Legenda, REWIND e gravação

- `v.legendas_auto(cores={"PALAVRA": "amarelo"}, fala_cor={"l02": "rosa"}, fortes=(...), altos=[(t0, t1)])`.
  - As cores são `branco`, `verde`, `amarelo`, `ciano`, `rosa`, `roxo`, `laranja` e `vermelho`.
- `v.completar_ritmo()`: onde passar 0,75 s sem acontecimento, insere um zoom de repente na palavra mais próxima. Rode depois de montar as cenas e antes de `gravar`.
- `v.punch(t)`: zoom de repente na cena que está no ar em t.
- `v.relatorio()`: close %, cabeça no 1º quadro e acontecimentos/10 s. O `gravar()` já chama.
- `v.rewind(dur=0.7)`.
- `v.gravar(".")`.

### Som

- Sons extras pontuais: `v.som(t, nome, vol)`. O kit já marca sozinho os sons de cortes, pops, DAY, contadores, cliques e outros.
- `sons.musica(saida, fim, trechos=[(t0, t1, tipo)], pausas=[(t0, t1)], voz=...)`.
- `sons.efeitos(saida, fim, "roteiro/eventos_som.json")`.
- `python3 sons.py amostras PASTA`: grava uma amostra de cada efeito e de cada trecho, para ouvir.

## Cuidados

- **Som sem buraco:** a música fica 8 dB sob a voz, com ducking de 4 dB. Na pausa de comédia, use `v.som(t, "grilos")`, nunca silêncio.
- **Área segura:** a legenda fica centrada em y ≈ 1170 e com até ~700 px de largura. Mantenha UI e objetos entre x 140–900 e y 240–1300, porque a direita tem a coluna de botões do TikTok e do Shorts.
- **Texto que muda com o tempo:** use `c.textos(sel, [(t, "texto")])`, nunca `tl.call`, porque o renderizador busca quadros com seek.
- **Marca e personagens:** não use logo nem telas reais do Roblox, nem os personagens do canal de referência.
