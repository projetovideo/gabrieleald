# Crescimento: o que faz um vídeo desse estilo passar do teto

Este arquivo junta duas fontes:

- **Um vídeo do YouTube (análise de um criador):** um criador brasileiro mostrou o canal dele, feito com IA no mesmo estilo. Os 3 primeiros vídeos travaram em ~1.850 views cada. Depois de 4 mudanças, um vídeo passou de 211 mil e o seguinte fez 93 mil em 48 h, cerca de 50× o teto.
- **Nossas medições:** 9 Shorts de referência medidos com a mesma ferramenta (`estilos/roblox-e-se/kit/medir.py`). Os números estão em `estilos/roblox-e-se/estudo/analise/medidas/`.

**Hierarquia:** é a lista que o vídeo novo precisa passar antes de ser entregue. O que for regra fica também na `SKILL.md`.

## Por que um vídeo trava

- **O teste do YouTube:** o YouTube mostra um Short novo para um grupo pequeno. Se esse grupo assiste e não desliza, ele mostra para um grupo maior. Se não, para ali.
- **O que três vídeos parados no mesmo número indicam:** "testou e não ampliou". Não é castigo por ser vídeo de IA.
- **Onde está a causa:** no painel do YouTube Studio, no segundo exato em que a curva de retenção cai.

## As 4 diferenças medidas entre o vídeo que trava e o que viraliza

A qualidade da animação não era a diferença. Os dois rodam a 60 qps, os dois usam bonecos de peças que giram, e a câmera do que travava se mexia até mais. O que muda são estas 4 coisas:

| # | Diferença | Vídeo que travou | Referências (nossa medida) | Alvo do kit |
|---|---|---|---|---|
| 1 | **Ritmo:** acontecimentos visuais por 10 s (corte, zoom de repente, troca de expressão) | 4 | 12,9 a 17,2 (média ~15) | **≥ 13 em toda janela de 10 s**; o kit planeja ~18 |
| 2 | **Rosto grande:** % do tempo com a cabeça em ≥ 30% da altura | 0% (corpo inteiro, pequeno) | 16 a 38% ("até um terço") | **≥ 35%**; a receita que funcionou usou ~50% |
| 3 | **Primeiro quadro:** tamanho da cabeça | 1/5 da tela (o corpo inteiro) | quase metade da altura | **cabeça ≥ 40% da altura no quadro 0**, já com o objeto do título |
| 4 | **Som entre as falas:** queda média do volume nos intervalos | 10 a 16 dB ("um buraco") | 5,0 a 10,6 dB (típico 7,5) | **mediana ≤ 8,5 dB**; música 8 dB sob a voz, com ducking de 4 dB |

## O pedido de inscrição no meio derruba a retenção

- **O que aconteceu:** no canal analisado, a curva despencou no segundo do botão de inscrição: de 72% para 30% num vídeo e de 88% para 50% no outro. Quem passava desse ponto ficava até o fim.
- **O que ele fez:** tirou o pedido de inscrição e pôs no fim um pedido de comentário de 1 palavra. Ganhou 1.900 inscritos vindos de um vídeo sem pedir inscrição nenhuma vez.
- **O que as referências fazem:** os 9 Shorts ainda pedem inscrição, sempre como **piada dentro da história e com prêmio** ("Everyone who subscribes gets a pet that doesn't eat their mom"). É uma fala de ~2,5 s, e a cena não para. O botão aparece por cima da ação.
- **Regra do kit:**
  - **Padrão:** sem pedido de inscrição.
  - **Se o usuário quiser:** só como piada com prêmio, em até 2,5 s, com a história andando por baixo. Nunca um "anúncio" que congela a cena.
  - **Conferência:** depois de publicar, ver se a curva cai nesse segundo.

## O final que faz assistir de novo

- **Duração média de 97%:** no vídeo de 211 mil, quem saiu antes foi compensado por quem assistiu duas vezes. É o final emendado no começo trabalhando.
- **Último quadro:** repete o enquadramento do primeiro (mesmo fundo, mesmo close), e o REWIND volta tudo até ele.
- **Fala final:** puxa a primeira ("Plus ten seconds… Not again.", "I fell again!", "Okay… just ONE more like.").
- **CTA de comentário no fim, com 1 palavra só:** carry, loop, gulp, mom. A palavra aparece digitada num teclado de celular, sobre o painel de comentários.

## O que o público é

- **Quem assiste, segundo o YouTube:** quem mais assiste canal de desenho de Roblox é **homem de 35 a 44 anos**, e quase metade do tempo foi numa **TV**.
- **Palpite do autor:** é criança na TV da sala, logada na conta do pai.
- **Consequência:** a piada precisa funcionar para quem tem 10 anos e para quem tem 40. Piadas de mãe ("Em casa a gente conversa"), de pai e de avó pegam os dois. A versão em português pode e deve ter piada local, como a da mãe brasileira.

## Universo que se repete (visto nos 4 Shorts novos)

> **Atenção (canal RewindKid):** o elenco, os bordões e os objetos citados nesta seção são do canal de referência. São só estudo: não use nos nossos vídeos. Veja "Canal RewindKid" na `SKILL.md`.

- **Elenco fixo:** o mesmo "você" (camisa vermelha com raio, cabelo castanho), a mesma mãe (bobes, roupão lilás, pantufa de coelho), o Noob King como chefão, a vovó "GrandmaGamer".
- **Bordões que voltam:** "Ten seconds. Then you go to bed." aparece em 3 vídeos. O chinelo da mãe é a arma. Os robux da mãe somem.
- **Continuações:**
  - o pet que a mãe comprou com os seus robux, no fim de "Mom started playing", vira o vídeo "Your PET swallowed your MOM";
  - "And then grandma logged in" planta o próximo vídeo;
  - "But Mr. Fluffles is still hungry" planta outro.
- **Regra:** cada vídeo termina com um gancho que pode virar o próximo. Quando um vídeo estoura, a continuação dele é a próxima ideia.

## Variações da escalada

- **Dias:** Day 1–5, o padrão.
- **Contagem regressiva:** "Second ten… Second nine…", com um relógio 0:10 fixo no topo durante o vídeo todo. É a variação do vídeo dos 10 segundos.
- **Mais dias, não menos:** o criador trocou 3 dias por 5, mais absurdos a cada um, como na referência.

## Linha de montagem (o que entregar a cada vídeo)

1. Roteiro aprovado pelo usuário, com a lista de planos (o que aparece, quanto dura, em que palavra entra). O vídeo de 211 mil tinha **49 s e 64 trocas de plano**.
2. Vídeo a 60 qps, com ~4 efeitos sonoros por segundo de fala. O de referência tinha 222 efeitos em 49 s.
3. **Medição antes de entregar.** Rode `kit/medir.py` no render e leia o `roteiro/plano_medidas.json`. Corrija o que não bater com os alvos acima.
4. Título (a pergunta "What if…" em caixa alta na palavra-chave), descrição e texto do Instagram.
5. Postar o **mesmo arquivo** no Shorts e no Reels. No canal analisado, um vídeo fez mais no Reels (22 mil) do que no YouTube (19 mil).

## Depois de publicar: 48 h e 3 números

| Número | Onde | Leitura |
|---|---|---|
| **Engajamento dos espectadores** (% que ficou × deslizou) | YouTube Studio → o Short → Análise | **≥ 80%**. Se estiver baixo, o problema é o começo: 1º quadro, gancho, rosto. |
| **Duração média / curva de retenção** | mesma tela | Procure o **degrau**, a queda grande num segundo exato, e veja o que tinha naquele segundo. Perto de 100% indica que o loop está funcionando. |
| **Ações** (curtidas, comentários, inscritos vindos do vídeo) | mesma tela | Se os dois de cima estão bons e as views não sobem, falta um motivo para agir: a palavra do comentário, o gancho da continuação. |

## Números reais do canal RewindKid

### Vídeo 1: admin-oops (61,7 s)

Resultado: **26,1% ficaram** (73,9% deslizaram) e **duração média de 0:42**, ou 68% do vídeo.

**1. Os 26,1% vêm do começo, não do meio.** Quem desliza sai no 1º segundo. As causas:
- O 1º quadro mostrava o **Oops**, um coadjuvante que o público novo não conhece.
- O objeto do título era um celular pequeno com um ícone de "play".
- Entre 1,5 s e 3 s a tela mostrava só o celular, sem rosto.
- O conflito só aparecia na fala.

**2. Os 0:42 são uma média, não o segundo em que o público saiu.** Mesmo assim, o roteiro tem um ponto de saída claro aos ~40 s:
- O fim da rivalidade principal (Inverted se bane, "NOOO! I've been INVERTED!", aos 40,1 s) soa como o final.
- Depois vem "Day five!", que anuncia mais do mesmo.
- O Day 5 traz um problema novo (o servidor cai) e dois personagens não plantados (Mom e Granny).
- O clímax veio aos 42 s, quando a regra é aos 24–30 s.
- O vídeo passou dos 58 s.

**3. Buracos de som** de 37 e 32 dB aos 24,3 s e aos 46,7 s. O erro era do `sons.py`: os trechos "alegre3" e "cta" ficavam mudos entre as notas. Já foi corrigido.

**Regras que saíram daqui (valem para todo vídeo novo):**
- **1º quadro = o protagonista (Rewind Kid) em close + o conflito escrito na tela** (janela, pedido, placar). Nunca só um objeto.
- **Uma pergunta aberta do 1º segundo ao fim** ("quem vira noob?", "quem ganha?"), de preferência com placar ou contador fixo no topo. Ela só se responde nos últimos ~8 s.
- **A rivalidade principal se resolve no fim, nunca no meio.** O que se resolve no meio é uma rodada, não a história.
- **Nenhum personagem novo depois da metade do vídeo.** Quem decide o final aparece nos primeiros 6 s.
- **Duração de 50 a 55 s.**

### Vídeo 2: batalha-mia

Feito com as regras acima. Preencha aqui os números de 48 h.
