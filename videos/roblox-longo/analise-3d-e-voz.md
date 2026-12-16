# Análise: trechos 3D "dentro do jogo" e dublagem do canal de referência (teste, nada aplicado às skills)

O vídeo pedido (i-pKkZtw7Ko) não pôde ser baixado nem aberto. O YouTube pediu verificação de robô (CAPTCHA).
A análise usou o vídeo da mãe (mRDX1aB_6HA), do mesmo canal, que tem os mesmos tipos de trecho 3D:
- obby de lava, 160–210 s;
- arena de espadas, ~250 s;
- festa com multidão, ~320 s;
- tobogã.

As folhas estão em referencias-baixadas/longos/folhas/3d/.

## Como são os trechos 3D
- **É 3D de verdade, não vídeo gerado por IA.**
  - A câmera gira em volta do personagem com paralaxe correta.
  - A geometria não deforma entre quadros.
  - O mesmo cenário aparece de vários ângulos.
  - O personagem gira 360° (com borrão de movimento), pula em arco e pousa.
- **Personagens de blocos** com rosto 2D (decalque), contorno escuro fino e sombreado suave, não "toon" duro.
- **Cenário:**
  - lava pintada, laranja saturado, com manchas claras e escuras;
  - pilares azul-marinho saindo da lava;
  - plataformas coloridas;
  - céu lilás → pêssego, com sol estourado (brilho) e nuvenzinhas;
  - névoa no horizonte.
- **Interface 2D por cima:**
  - nome do jogador sobre a cabeça;
  - placa "STAGE 20 / 50 / LAST STAGE" no canto e também placas 3D no mundo;
  - "DEATHS: 0";
  - brilhos de 4 pontas no pouso.
- **Ritmo:**
  - cada plano dura 1 a 3 s;
  - a câmera quase sempre se move devagar;
  - o pose muda na palavra ("Hop." = pulo).
- **Ferramenta provável:** motor 3D (Blender, Unity ou Roblox Studio com material próprio). Não dá para confirmar só pelo vídeo.

## Como recriar
1. **three.js em código** (recomendado, testado em videos/roblox-longo/prototipo-3d):
   - é de graça e fica sempre igual ao nosso elenco;
   - render rápido (6,5 s de vídeo em 20 s na RTX 3060);
   - a cena vira um vídeo que entra no HyperFrames como clipe.
2. **IA para os objetos** (opcional):
   - gerador de modelo 3D (Hunyuan3D-2 roda local; Meshy e Tripo são pagos) para props como troféu, bolo, carro, exportados em GLB e carregados no three.js;
   - IA de imagem para texturas e céu.
3. **IA de vídeo** (Veo, Kling, Runway): não recomendo para o personagem principal.
   - O boneco muda de rosto e de proporção entre planos.
   - Custa por segundo.
   - Serve só para planos curtos sem o nosso elenco.

## Dublagem: medido (40 s de cada; a referência tem música por baixo, então os números dela são aproximados)

| | Referência | Nossa atual (Kokoro) | Kokoro dirigido (teste B) |
|---|---|---|---|
| Tom mediano | 174 Hz | 126 Hz | 160 Hz |
| Faixa de tom (p10–p90) | −8 … +15 st | −4 … +9 st | −7 … +3 st |
| Saltos de tom > 3 st entre sílabas | 12% | 5% | 5% |
| Tempo com fala | 73% | 61% | 72% |
| Trechos de fala por minuto | 143 | 102 | 128 |

**Conclusão:**
- Dirigir o Kokoro corrige o ritmo (menos pausa, mais frases por minuto) e a altura da voz.
- A melodia (subir e descer o tom com emoção) é limite do próprio Kokoro.
- Para chegar perto da referência é preciso um modelo de voz expressivo:
  - **Chatterbox:** gratuito, roda na RTX 3060, tem controle de "exagero" da emoção e usa uma voz de referência nossa, sem clonar pessoa real.
  - **ElevenLabs v3:** pago, com marcações como [excited] e [laughs]. É provavelmente o tipo de voz que o canal usa.

## Rodada 2

**Personagem 3D**
- O rosto e o ◄◄ apareciam em todos os lados dos blocos. A causa: o kit 3D guarda um material por cor, então o desenho ia para todo bloco da mesma cor.
- Correção: a face com desenho usa um material próprio. A nuca ganhou cabelo e a faixa WIN ficou legível dos dois lados.

**Demonstração 2D + 3D** (videos/roblox-longo/demo-2d3d)
- Sequência: pergunta em 2D → tablet e PLAY → clipe 3D do obby (vídeo dentro do HyperFrames) → reação da Granny em 2D → close do Rewind em 2D.
- As falas do trecho 3D caem nos tempos do clipe: o pulo na palavra "jump", o pouso em "LAND".

**Voz C** (Chatterbox, na RTX 3060, ~3,6 GB de memória da placa)

| | Tom mediano | Faixa de tom | Saltos > 3 st | Tempo com fala |
|---|---|---|---|---|
| Referência | 174 Hz | −8 … +15 st | 12% | 73% |
| Nossa atual | 126 Hz | −4 … +9 st | 5% | 61% |
| C | 139 Hz | −6 … +7 st | 6% | 66% |

Limite: o Chatterbox copia a entonação do áudio de referência, e a nossa referência é o Kokoro (monótono). O próximo passo seria uma referência expressiva:
- uma voz gravada pelo usuário, atuando como narrador;
- ou uma voz licenciada.
